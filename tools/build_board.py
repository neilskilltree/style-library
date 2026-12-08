#!/usr/bin/env python3
"""把 cards/ 變成獨立看板：同時寫入 board/index.html 和根目錄 index.html（圖片嵌在檔案裡，單檔可帶走，也可放上 GitHub Pages）。
只用標準函式庫（有裝 Pillow 會自動把預覽圖縮小，沒裝也行）。
用法：python3 tools/build_board.py"""
import base64, html, io, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cards import load_cards, TYPES, TYPE_LABEL

ROOT = Path(__file__).resolve().parent.parent

def img_uri(name):
    p = ROOT / "previews" / f"{name}.png"
    if not p.exists():
        return ""
    data, mime = p.read_bytes(), "image/png"
    try:
        from PIL import Image
        im = Image.open(p).convert("RGB")
        im.thumbnail((1000, 1000))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=85); data, mime = buf.getvalue(), "image/jpeg"
    except ImportError:
        pass
    return f"data:{mime};base64," + base64.b64encode(data).decode()

def render_page():
    cards = load_cards(ROOT / "cards")
    cards.sort(key=lambda c: (TYPES.index(c["type"]) if c["type"] in TYPES else 99, c["name"]))
    data = []
    for c in cards:
        row = {k: c[k] for k in ("name", "title", "type", "tags", "preview_kind", "source", "license", "order", "rule", "notes", "prompt_en", "raw")}
        row["path"] = f"cards/{c['type']}/{c['name']}.md"
        row["img"] = img_uri(c["name"])
        data.append(row)
    tpl = (Path(__file__).resolve().parent / "board-template.html").read_text(encoding="utf-8")
    out = (tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
              .replace("__TL__", json.dumps(TYPE_LABEL, ensure_ascii=False))
              .replace("__N__", str(len(cards))))
    return out, len(cards)

def main():
    out, n = render_page()
    (ROOT / "board").mkdir(exist_ok=True)
    (ROOT / "board" / "index.html").write_text(out, encoding="utf-8")
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    nojekyll = ROOT / ".nojekyll"
    if not nojekyll.exists():
        nojekyll.write_text("", encoding="utf-8")
    print(f"已產生 board/index.html 和 index.html（{n} 張卡，{len(out)//1024} KB）")

main()
