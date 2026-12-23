#!/usr/bin/env python3
"""把 previews-src/*.html 截成 previews/*.png。需要 playwright + chromium（只有重做預覽圖才需要）。
用法：uv run --with playwright tools/render_previews.py [卡片名稱 ...]"""
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "previews-src", ROOT / "previews"

def main():
    from playwright.sync_api import sync_playwright
    names = sys.argv[1:] or sorted(p.stem for p in SRC.glob("*.html"))
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for n in names:
            kind = n.split("-")[0]
            vp = {"cover": (1280, 720), "photo": (800, 1000), "illustration": (1200, 900)}.get(kind, (2300, 700))
            pg = b.new_page(viewport={"width": vp[0], "height": vp[1]})
            pg.goto((SRC / f"{n}.html").as_uri()); pg.wait_for_timeout(300)
            if kind in ("cover", "photo", "illustration"):
                pg.screenshot(path=str(OUT / f"{n}.png"))
            else:  # 輪播/影片：只截捲出來的橫條
                el = pg.query_selector(".strip")
                el.screenshot(path=str(OUT / f"{n}.png"))
            print("ok", n)
        b.close()
main()
