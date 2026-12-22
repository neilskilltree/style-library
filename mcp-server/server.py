#!/usr/bin/env python3
"""風格庫 MCP server（stdio）。只用 Python 3 標準函式庫，不用安裝任何套件。

工具：
  search_styles(query, type?)  找風格卡（可只給 type 列出該類全部）
  get_style(name)              取一張卡的完整內容

卡片資料夾位置：環境變數 STYLE_LIBRARY_DIR，或第一個命令列參數；
都沒給就用「這個檔案的上一層/cards」，所以整個資料夾搬到哪都能用。
"""
import json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from cards import load_cards, TYPES, TYPE_LABEL  # noqa: E402

def cards_dir() -> Path:
    p = os.environ.get("STYLE_LIBRARY_DIR") or (sys.argv[1] if len(sys.argv) > 1 else None)
    base = Path(p).expanduser() if p else HERE.parent
    return base / "cards" if (base / "cards").is_dir() else base

def bigrams(s):
    s = "".join(s.lower().split())
    return {s[i:i + 2] for i in range(len(s) - 1)} or set(s)

def score(card, query):
    q = query.strip().lower()
    if not q:
        return 1
    hay_main = " ".join([card["name"], card["title"], " ".join(card["tags"])]).lower()
    hay_all = (hay_main + " " + card["order"] + " " + card["rule"] + " " + card["notes"] + " " + card.get("prompt_en", "")).lower()
    s = 0
    if q in hay_main: s += 10
    if q in hay_all: s += 4
    for tok in q.split():
        if tok in hay_main: s += 5
        elif tok in hay_all: s += 2
    qb = bigrams(q)
    if qb:
        s += 6 * len(qb & bigrams(hay_main)) / len(qb)
        s += 3 * len(qb & bigrams(hay_all)) / len(qb)
    return s if s >= 1.5 else 0

def brief(c):
    return f"- {c['name']}｜{c['title']}｜{TYPE_LABEL.get(c['type'], c['type'])}｜感覺：{'、'.join(c['tags'])}\n  指令：{c['order']}"

def tool_search(args):
    query = str(args.get("query", "") or "")
    typ = args.get("type")
    cards = load_cards(cards_dir())
    if typ:
        cards = [c for c in cards if c["type"] == typ]
    ranked = sorted(((score(c, query), c) for c in cards), key=lambda x: -x[0])
    hits = [c for s, c in ranked if s > 0]
    if not hits:
        return "沒有找到符合的卡。可用類型：" + "、".join(TYPES) + "。試試用感覺詞（例如：輕快、乾淨、有重點）搜尋，或把 query 留空列出全部。"
    return f"找到 {len(hits)} 張（用 get_style 取完整內容）：\n" + "\n".join(brief(c) for c in hits[:10])

def tool_get(args):
    name = str(args.get("name", "")).strip()
    cards = load_cards(cards_dir())
    low = name.lower()
    for key in ("name", "title"):
        for c in cards:
            if c[key].lower() == low:
                return c["raw"]
    part = [c for c in cards if low and (low in c["name"].lower() or low in c["title"])]
    if len(part) == 1:
        return part[0]["raw"]
    pool = part or cards
    return f"找不到「{name}」" + ("，有多張接近：\n" if part else "。目前有這些卡：\n") + "\n".join(f"- {c['name']}｜{c['title']}" for c in pool)

TOOLS = [
    {"name": "search_styles",
     "description": "搜尋風格庫的卡片（影片 video、照片 photo、輪播貼文 carousel、封面 cover、插畫 illustration）。插畫卡是畫風，可以和其他類型的卡一起用。可用感覺詞或主題搜尋；query 留空會列出全部。回傳卡名、感覺標籤和一句話指令。",
     "inputSchema": {"type": "object", "properties": {
         "query": {"type": "string", "description": "感覺或主題，例如「輕快」「教學封面」"},
         "type": {"type": "string", "enum": TYPES, "description": "只找這一類（選填）"}},
         "required": ["query"]}},
    {"name": "get_style",
     "description": "用卡名（英文 name 或中文 title）取得一張風格卡的完整內容：感覺標籤、一句話指令、系統規則、導演筆記。做影片、照片、輪播、封面或插畫前，先取卡再照著做。",
     "inputSchema": {"type": "object", "properties": {
         "name": {"type": "string", "description": "卡名，例如 video-bounce-flat 或 彈跳色塊"}},
         "required": ["name"]}},
]
HANDLERS = {"search_styles": tool_search, "get_style": tool_get}
SUPPORTED = ["2025-06-18", "2025-03-26", "2024-11-05"]

def reply(id_, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": id_}
    msg["error" if error else "result"] = error or result
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()

def handle(msg):
    method, id_, params = msg.get("method"), msg.get("id"), msg.get("params") or {}
    if id_ is None:  # 通知，不回覆
        return
    if method == "initialize":
        want = params.get("protocolVersion")
        reply(id_, {"protocolVersion": want if want in SUPPORTED else SUPPORTED[0],
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "style-library", "version": "0.1.0"}})
    elif method == "ping":
        reply(id_, {})
    elif method == "tools/list":
        reply(id_, {"tools": TOOLS})
    elif method == "tools/call":
        fn = HANDLERS.get(params.get("name"))
        if not fn:
            return reply(id_, error={"code": -32602, "message": f"沒有這個工具：{params.get('name')}"})
        try:
            text, bad = fn(params.get("arguments") or {}), False
        except Exception as e:  # 讀卡片失敗等
            text, bad = f"錯誤：{e}", True
        reply(id_, {"content": [{"type": "text", "text": text}], "isError": bad})
    else:
        reply(id_, error={"code": -32601, "message": f"不支援：{method}"})

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            handle(json.loads(line))
        except json.JSONDecodeError:
            reply(None, error={"code": -32700, "message": "JSON 格式錯誤"})

if __name__ == "__main__":
    main()
