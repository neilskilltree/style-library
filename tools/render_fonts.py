#!/usr/bin/env python3
"""照 fonts.json 把每個內建字型排成一張樣張，存到 previews/fonts/，給看板用。
字型檔從網路抓到暫存資料夾，不放進 repo。
用法：uv run --with playwright tools/render_fonts.py"""
import json, tempfile, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = "講到哪裡，就畫到哪裡 AI 5:00"
STROKE = {"iansui": 2, "chenyuluoyan": 2, "huninn": 1}  # 只有一種粗細的字，描邊加粗

def main():
    fonts = json.loads((ROOT / "fonts.json").read_text(encoding="utf-8"))
    out = ROOT / "previews" / "fonts"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 900, "height": 200})
        for f in fonts:
            urllib.request.urlretrieve(f["url"], Path(tmp) / "font")
            (Path(tmp) / "a.html").write_text(f"""<meta charset="utf-8"><style>
              @font-face {{ font-family: sample; src: url(font); font-weight: 100 900; }}
              body {{ margin: 0; }} #s {{ display: inline-block; padding: 8px 6px; white-space: nowrap; color: #222;
              font: {f['weight']} 48px/1.3 sample; -webkit-text-stroke: {STROKE.get(f['id'], 0)}px #222; }}
              </style><span id="s">{SAMPLE}</span>""", encoding="utf-8")
            page.goto((Path(tmp) / "a.html").as_uri())
            if not page.evaluate("document.fonts.load('48px sample', '講').then(l => l.length)"):
                raise SystemExit(f"{f['name']} 的字型檔讀不到")
            page.locator("#s").screenshot(path=out / f"{f['id']}.png")
            print(f["name"])
        browser.close()

main()
