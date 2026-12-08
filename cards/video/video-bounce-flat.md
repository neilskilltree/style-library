---
name: video-bounce-flat
title: 彈跳色塊
type: video
tags: [輕快, 親切, 乾淨]
preview_kind: mock
source: 參考 MG Styles 15 的 01 Flat Vector（https://github.com/Vincentwei1021/mg-styles-15），只取觀念，重寫成小模組，沒有複製原文或程式
license: 原作 MIT，© 2026 Vincentwei1021；本卡文字為自寫
---

## 一句話指令
做一支輕快又乾淨的教學短片，畫面是幾個彩色色塊一個一個彈出來講重點，看起來很親切、不嚇人。

## 系統規則
每個東西出場都是「先縮一下、衝出去、再彈回來」，而且同一時間只有一個主角在動，其他的晚一點點依序跟上。

## 導演筆記
- 底色乾淨，用 3 到 4 個很亮的顏色，不要漸層。
- 彈的感覺可以用這條曲線：cubic-bezier(0.34, 1.56, 0.64, 1)。
- 後面的東西比前面的晚 0.05 到 0.1 秒出現就夠了，太慢會拖。
- 換場景時用一塊顏色掃過去，不要淡入淡出。
- 一支短片只講一件事，例如「ChatGPT 是什麼」。
