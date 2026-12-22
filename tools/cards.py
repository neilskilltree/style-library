"""讀卡片的共用程式（board 和 MCP 都用這個）。只用標準函式庫。"""
import re
from pathlib import Path

TYPES = ["video", "photo", "carousel", "cover", "illustration"]
TYPE_LABEL = {"video": "影片", "photo": "照片", "carousel": "輪播貼文", "cover": "封面", "illustration": "插畫"}

def parse_card(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path} 缺少開頭的 --- 設定區")
    meta, body = {}, m.group(2).strip()
    for line in m.group(1).splitlines():
        if ":" not in line or line.startswith("#"):
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip() for x in re.split(r"[,，]", v[1:-1]) if x.strip()]
        meta[k] = v
    def section(title):
        s = re.search(rf"^##\s*{title}[^\n]*\n(.*?)(?=^##\s|\Z)", body, re.S | re.M)
        return s.group(1).strip() if s else ""
    card = {
        "name": meta.get("name", path.stem),
        "title": meta.get("title", path.stem),
        "type": meta.get("type", path.parent.name),
        "tags": meta.get("tags", []),
        "preview_kind": meta.get("preview_kind", "mock"),
        "source": meta.get("source", ""),
        "license": meta.get("license", ""),
        "colors": meta.get("colors", []),
        "fonts": meta.get("fonts", []),
        "order": section("一句話指令"),
        "rule": section("系統規則"),
        "notes": section("導演筆記"),
        "prompt_en": section("英文提示詞"),
        "body": body,
        "raw": text,
        "file": str(path),
    }
    return card

def load_cards(cards_dir: Path) -> list:
    cards = [parse_card(p) for p in sorted(Path(cards_dir).rglob("*.md"))]
    names = [c["name"] for c in cards]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        raise ValueError(f"卡片名稱重複：{dup}")
    return cards
