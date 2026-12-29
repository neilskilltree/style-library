# 授權與來源說明

- 18 張卡的文字都是自己寫的。看板和 MCP server 也都是自己做的；預覽圖都是自己做的。
- 3 張影片卡（彈跳色塊、貼紙解說、形狀變身）參考了 MG Styles 15
  （https://github.com/Vincentwei1021/mg-styles-15，MIT，© 2026 Vincentwei1021）的風格觀念。
  只取觀念，沒有複製原文或程式碼。授權全文見 `MG-Styles-15-MIT-LICENSE.txt`，來源也寫在每張卡的 source / license 欄位。
- **Lemo-Opuscar（https://github.com/lemomo-ai/lemo-opuscar）沒有使用。**
  它的授權是分開的：說明文件（所有 .md 和繪圖提示詞）是 CC BY-NC 4.0（不可商用），
  只有影片成品、海報、劇照是 CC BY 4.0，程式碼是 MIT。風格卡的文字屬於前者，Neil 的頻道是商業用途，所以不拿來改寫。
  之後如果要加，請先確認授權，或只重新創作不抄文字。
- 2 張影片卡（毛絨毛線世界、岩彩國風）的畫風取自 Alibaba Cloud 官方 Wan 3.0 demo
  （YouTube 530CbkxogZc，約 02:50–03:05）。卡片文字是自己寫的，只沿用業界通用的畫風名稱（plush、Chinese rock-color painting／岩彩）。
  原本的預覽圖是這支 demo 的截圖，屬第三方內容，公開前已移除；這兩張卡在看板上顯示「預覽圖待補」。

- 影片卡「柔和科技風」（2026-12-21 新增）的節奏和版面學自傑森所長（@jasonxtsai）的短影音「四個 AI 代理差在哪？」。
  這支片是在 motion-library 復刻練習用的，原片、原片的角色和截圖都沒有放進這裡。
  預覽片 `previews/video-soft-tech.mp4` 和預覽圖是用自己做的零件、自己寫的文字重新做的，沒有角色。
  字型是 Google Fonts 的 Noto Sans TC、Noto Serif TC、Newsreader，都是 SIL OFL 授權。
- 插畫卡「蠟筆 Q 版」（2026-12-22 新增）的畫風參考 Lauren Tan 的演講投影片（AI Engineer 頻道，YouTube O_zcc6Xl12g），
  影片沒有寫插圖作者。這裡只用文字記錄畫法和原片時間點，原圖、截圖和原圖的角色都沒有放進來。
  預覽圖是 Neil 自己的角色 8 張（2026-12-23 定稿第一張，2026-12-25 補齊其他 7 張）：以他自己的卡通頭像為起點，用 AI 繪圖工具（vidIQ、ChatGPT、Google Flow）生成，再手動修過；
  生成時沒有上傳 Lauren 的原圖。膚色是參考原圖取的色，其中幾張的姿勢和構圖也參考了原圖，角色和配角都換成 Neil 自己的。
- 影片卡「手繪筆記風」（2026-12-27 新增）的節奏和版面學自 Grace Leung 的「Build Your First AI Agent in 20 Minutes」（YouTube）。
  原片、原片的角色和截圖都沒有放進這裡。預覽片和預覽圖用自己做的零件、自己寫的文字重新做，沒有角色。
- 影片卡「亮色 3D 小房間」（2026-12-29 新增）的運鏡學自 @genai.jeffrey 的短影音「AI Office」，「每個房間都是真的工作場所」學自 @career.goglobal 的短影音（都在 Instagram）。
  原片、原片的角色和截圖都沒有放進這裡。預覽片和預覽圖裡的房間、機器人和文字都是自己做的，3D 用 Three.js（MIT）畫，字型是源泉圓體（SIL OFL）。
- `fonts.json` 的 7 個內建字型都是 SIL OFL 授權，可以免費商用。repo 裡只有下載網址和樣張圖片，沒有字型檔。
- 另外 5 張影片卡（彈跳色塊、毛絨毛線世界、岩彩國風、形狀變身、貼紙解說）在 2026-12-21 標成「舊版靈感」，
  因為它們不是從復刻合格的作品整理出來的，只當靈感參考。

## 公開前檢查（2026-12-08）

- 已移除 2 張 Alibaba Wan 3.0 demo 截圖：`previews/video-plush-yarn.png`、`previews/video-rock-color.png`。
- 已移除看板截圖 `board/board-screenshot.png`，因為裡面也拍到上面兩張 demo 截圖。
- 看板 `index.html` 內嵌的圖片重新檢查過：只剩 12 張自己做的預覽圖，沒有 demo 截圖。
- Lemo-Opuscar 的文字沒有用在任何卡片；整個資料夾只有這份說明提到它的名字。
- 其餘 12 張預覽圖都是從 `previews-src/` 的 HTML 畫面截出來的自製示意圖或版面圖。
- 3 張影片卡參考 MG Styles 15 的風格觀念，該專案是 MIT 授權，授權全文附在 `MG-Styles-15-MIT-LICENSE.txt`。
