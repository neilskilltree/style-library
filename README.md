# 風格庫（style-library）

一個可以帶走的風格卡資料夾，不綁任何 bot。

平常這樣用：用瀏覽器打開看板 → 選卡 → 貼上這次的文案 → 按「複製給 Agent」→ 貼到 Claude 或 Codex。MCP 是額外選項，不是必要。

## 怎麼用看板

1. 用瀏覽器打開 `index.html`（或 `board/index.html`）。不需要網路，也不需要伺服器。
2. 在卡片右上角按「選這張」。不同類型可以一起選。需要的話，在下方托盤幫每張卡指定角色（文字、顏色、動態、版面、整體）。
3. 選要做的類型（封面、輪播貼文、照片、影片、單張插畫），把腳本或文案貼進框裡。尺寸、語言、頁數是選填。
4. 按「複製給 Agent」，會得到一份完整說明（含每張卡的指令和規則），直接貼給 Claude 或 Codex。
5. 若對方已經能讀這個資料夾，或之後有 GitHub Pages 網址，可以用「複製短版」：只放卡片路徑和文案，比較短。

影片卡點開可以播放預覽片。影片沒有嵌進看板，所以要跟 `previews/` 資料夾放在一起才播得出來；只帶走單一個 `index.html` 時會顯示靜止圖。

改完卡片後，執行 `uv run tools/build_board.py`，會同時更新 `index.html` 和 `board/index.html`。

## 裡面有什麼

```
style-library/
├─ index.html          看板（GitHub Pages 也用這份）
├─ board/index.html    同一份看板
├─ cards/              風格卡（純文字 .md），分 video / photo / carousel / cover / illustration
├─ fonts.json          內建字型清單（中文，都能免費商用）
├─ previews/           預覽圖 PNG（影片卡也可以放一支會動的 mp4）
├─ previews-src/       預覽圖的 HTML 原始檔
├─ mcp-server/         MCP server（選用）
├─ tools/              產生看板、重做預覽圖
└─ licenses/           授權與來源說明
```

卡片路徑是固定的，例如 `cards/cover/cover-big-word.md`。

## 一張卡長這樣

只有四塊：感覺標籤、一句話指令、一條系統規則、（選填）導演筆記。

```
---
name: cover-big-word        ← 英文卡名，也是檔名
title: 大字直球
type: cover                 ← video / photo / carousel / cover / illustration
tags: [直接, 醒目]
preview_kind: real          ← real=真實範例圖，mock=示意圖
colors: [#1d2b53, #ffd23f]  ← 選填：主色。沒寫的話看板從預覽圖自動取色
fonts: [Noto Sans TC]       ← 選填：用到的字型
source: 自寫
license: 自寫，歸 Neil 所有
---

## 一句話指令
（一句可以直接貼給 AI 的話）

## 系統規則
（一條最重要、可以重複使用的規則）

## 導演筆記
（選填：給執行的 AI 看的小提醒）
```

看板上，標了「舊版靈感」的卡預設藏起來，按「顯示舊版靈感」才會出現；沒有預覽圖的卡排在最後。

寫卡的原則：寫「感覺」和「一條可重複用的規則」，不要整支影片或整張圖照抄；皮（顏色、字、圖）要能換。

## 影片卡

- 新的影片卡一定要來自 motion-library 復刻合格的作品，並附一支會動的預覽，放在 `previews/卡名.mp4`。
  第一張是「柔和科技風」（`cards/video/video-soft-tech.md`）。
- 預覽片只放定案的那一版，壓到 0.5 MB 以內（例如 960×540），不然 Git 歷史會越來越大。
- 卡片只寫這個風格認得出來的關鍵。版面、角色、顏色、字型都要能換，不要把預覽片的排法寫成規則。
- 一張卡只有一種畫風，預覽片裡也不要混進別張卡的畫風。
- 預覽片裡的文字和角色要是自己的，不放原片的角色和截圖，因為這個 repo 是公開的。
- 舊的 5 張影片卡標成「舊版靈感」，只當靈感參考，不再往下加。

## 字型

- 內建字型列在 `fonts.json`：源泉圓體、芫荽、辰宇落雁體、粉圓、昭源環方、思源黑體、思源宋體。字型檔不放進 repo，用的時候照 `url` 下載。
- 每張風格卡寫自己預設的字型。做的時候可以在看板換掉標題字型；影片字幕預設用源泉圓體。
- 要增減字型：改 `fonts.json`，執行 `uv run --with playwright tools/render_fonts.py` 重做樣張，再執行 `uv run tools/build_board.py`。

## 插畫卡

- 插畫卡記的是「畫風」：線條、上色、配色、人物比例。它不限成品，可以和影片、輪播、封面卡一起選，例如「一頁一招」配「蠟筆 Q 版」。
- 別人的原圖不放進這個 repo，因為這裡是公開的。預覽圖要用自己的圖。
- 插圖要動起來時，動作做成 motion-library 的零件，這裡只管畫風。

## 新增一張卡

1. 複製 `cards/` 底下任一張，放進對應類型資料夾，改檔名和開頭的 name（不能重複）、title、type、tags，再寫指令和規則。
2. （選填）要有預覽圖：在 `previews-src/` 放一個同名 `.html`，執行 `uv run --with playwright tools/render_previews.py 卡名`。沒有圖，看板上會顯示「預覽圖待補」，卡片照樣能用。
3. 執行 `uv run tools/build_board.py`。

## 放到 GitHub Pages（還沒發布）

這個資料夾已經準備好了：根目錄有 `index.html`、`.nojekyll`，以及可直接打開的 `cards/`。

1. 把整個資料夾建成一個 GitHub repo。
2. 在 repo 的 Settings → Pages，來源選根目錄。
3. 網站上線後，打開 `index.html`，把檔案最上面的 `BASE_URL` 改成網站根網址，例如 `https://你的帳號.github.io/style-library/`。這樣「複製短版」才會是完整連結。留空則用相對路徑。

這份尚未推上 GitHub，也還沒有實際的 Pages 網址。

## MCP（選用）

如果希望 Claude Desktop 或 Codex 自己搜卡、取卡，可以再接 MCP。看板流程不需要這一步。

Claude Desktop 設定檔（Mac：`~/Library/Application Support/Claude/claude_desktop_config.json`；Windows：`%APPDATA%\Claude\claude_desktop_config.json`）：

```json
{
  "mcpServers": {
    "style-library": {
      "command": "python3",
      "args": ["/完整路徑/style-library/mcp-server/server.py"]
    }
  }
}
```

Windows 的 `command` 改成 `python`，路徑用 `C:\\Users\\你\\style-library\\mcp-server\\server.py`。改完後完全關掉再打開。

Codex：

```
codex mcp add style-library -- python3 /完整路徑/style-library/mcp-server/server.py
```

或在 `~/.codex/config.toml`：

```toml
[mcp_servers.style-library]
command = "python3"
args = ["/完整路徑/style-library/mcp-server/server.py"]
```

重開後輸入 `/mcp` 看有沒有接上。

server 會自動找「它自己上一層的 cards 資料夾」。整個資料夾搬走，只要改上面的路徑。也可以設環境變數 `STYLE_LIBRARY_DIR`，或在 args 最後多加一個路徑。測試：`pip install mcp` 後執行 `python3 mcp-server/test_client.py`。

## 授權

見 `licenses/NOTICE.md`。
