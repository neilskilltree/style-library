---
name: video-soft-tech
title: 柔和科技風
type: video
tags: [乾淨, 柔和, 好懂, 不露臉, 有零件]
preview_kind: real
colors: [#f9f8f8, #421836, #d6efe0, #f2958a, #cbaedb, #9accf2]
fonts: [Noto Sans TC, Noto Serif TC, Newsreader]
source: 自寫。節奏和版面學自傑森所長（@jasonxtsai）「四個 AI 代理差在哪？」，在 motion-library 逐格復刻並由 Neil 看過合格（2026-12-21）。預覽片的文字是自己寫的，也沒有放原片的角色
license: 卡片文字和預覽片都是自己做的，歸 Neil 所有；字型是 Google Fonts 的 Noto Sans TC、Noto Serif TC、Newsreader（SIL OFL）
---

## 一句話指令
做一支直式的不露臉解說短片，淺色乾淨的畫面，一段講一件事、一段一個主色，畫面上的卡片、手機和圖表跟著旁白一個一個出現，字幕唸到哪個字，那個字才變清楚。

## 系統規則
版面固定不動：上方一排頁籤，下面一行大標題，中間是主畫面，最下面是字幕；換段落時只換主色和中間的主畫面，用圓形從中間擴散開來換場，不要硬切。

## 導演筆記
- 這張卡來自復刻合格的作品，零件都在 motion-library 的 `components/`，可以直接拿來用。
- 會動的預覽：`previews/video-soft-tech.mp4`（12 秒）。它的原始檔是 `previews-src/video-soft-tech/index.html`，用 motion-library 的零件組出來的。
- 尺寸：直式 1080×1920，每秒 60 格。
- 位置：頁籤約在畫面上緣往下 300，標題中心約 445，字幕中心約 1520。
- 背景：開場和結尾用米白漸層（#f9f8f8 → #f1eef4）。中間每段換一種主色，例如深紫（#421836）、淺藍、薄荷綠（#d6efe0）、暖色漸層。背景、標題重點字、字幕重點字用同一個主色。
- 字型：中文用 Noto Sans TC，標題可以用 Noto Serif TC；英文用 Newsreader，重點可以變斜體。
- 標題的重點字換顏色，或用粉紅 → 淡紫 → 淺藍的漸層（#f2958a → #cbaedb → #9accf2）。
- 卡片是白色或半透明白，圓角約 28 像素，陰影很淡。
- 動作：進場大多是快出、慢慢停下，只有小東西會稍微彈一下。同一組東西一個接一個出來，大約間隔 0.5 秒，跟著旁白走。
- 換場：圓形從一個點擴散開來，0.25 秒蓋滿畫面。
- 回顧：前面做過的畫面縮成小卡排在上面，再用一次，不用重畫。
- 角色：原片有會揮手、會跳的角色，這張卡不附角色圖。正式影片要用自己的角色。
- 適合：介紹 AI 工具、比較幾種做法、一步一步的教學。不適合：要露臉的口播、需要精確數字的數據圖。
- 用到的零件：progress-tabs（頁籤）、two-tone-title（雙色標題）、clearing-captions（逐字變清楚的字幕）、portrait-cards（直卡）、task-cards（工作卡打勾）、phone-checklist（手機清單）、phone-approval（手機批准）、chart-grid（四宮格圖表）、laptop-window（筆電）、option-pills（選項標籤）、handoff-steps（接力步驟）、recap-cards（回顧小卡）、icons-into-laptop（圖示掉進電腦）、character-actor（角色動作，要換成自己的角色圖）。
