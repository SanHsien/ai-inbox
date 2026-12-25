---
id: "2026-12-25-lifehacker-timyang-class-break-timer-eval"
title: "丫打.TimYang《留一點時間：上課休息倒數＋照片輪播》案例評估：brainstorm 規格問答與零外連本機檔案 API 實查"
source_url: "https://ai.lifehacker.tw/work/class-break-timer-slideshow/"
source_urls:
  - "https://ai.lifehacker.tw/work/class-break-timer-slideshow/"
  - "https://local-alarm-slideshow.tim-agent0113.workers.dev/"
source_platform: "ai.lifehacker.tw (超級 AI 個體)"
author: "丫打.TimYang"
analyzed_at: "2026-12-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-25"
source_images: 4
source_replies: 0
source_review_note: "2026-12-25 已完整讀取正文（發布日 2026-12-04）、4/4 張文章配圖，並實查部署網址 local-alarm-slideshow.tim-agent0113.workers.dev（HTTP 200，23,098 bytes）之原始碼確認零外連與零上傳 API；無公開 GitHub 倉庫，頁尾 GitHub 留言區未登入讀取。"
status: archived
cluster: 3
cluster_role: "規格問答小工具"
short_title: "brainstorm本機鬧鐘輪播"
tags:
  - codex
  - brainstorm-skill
  - vibe-coding
  - offline-html
  - file-system-access-api
  - ai-agent-case
  - lifehacker-tw
---

# 丫打.TimYang《留一點時間：上課休息倒數＋照片輪播》案例評估

- **來源連結**：[上課休息倒數＋旅遊照片輪播（`ai.lifehacker.tw`）](https://ai.lifehacker.tw/work/class-break-timer-slideshow/)（移除原網址之訂閱者追蹤參數 `ck_subscriber_id`）
- **線上成品實查**：[`local-alarm-slideshow.tim-agent0113.workers.dev`](https://local-alarm-slideshow.tim-agent0113.workers.dev/)（HTTP `200`、`23,098` bytes，約 `23 KB`）
- **發布平台 / 作者**：`ai.lifehacker.tw (超級 AI 個體)` / `丫打.TimYang`（培訓教練，發布日 `2026-12-04`）
- **分析日期**：`2026-12-25`
- **當前狀態**：`⚪ 已封存 (Archived)`（輕量 Vibe Coding 入門範例，無待辦需求）
- **相關交叉參照**：
  - [`notes/2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md`](2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md)（同批 Codex 單檔工具案例）

---

## 0. 原始資料盤點與原始碼核對

- **作者圖片（`4/4` 張文章配圖，不含頁尾推薦作品封面）**：
  - 圖 1、圖 4：主介面與展開設定區（測試狀態列顯示 `fixtures · 2 張可用候選照片，1 張無法讀取，1 個不支援檔案已略過`；間隔防呆提示 `換圖間隔限制為 3~120 的整數秒，已恢復為 10 秒`）。
  - 圖 2：未選照片時的初始首頁，明示「照片留在你的電腦，不會上傳」。
  - 圖 3：全螢幕模式（保留照片原始比例不裁切，倒數、預計響鈴時間與控制按鈕固定底部）。
- **部署頁原始碼實查（`23,098 bytes`）**：
  - 外部 `http(s)://` URL 數量：**`0`**。
  - `fetch(` / `XMLHttpRequest` / `sendBeacon` 呼叫：**`False`（全無）**。
  - 本機讀取機制：採 `showDirectoryPicker`（Chromium 唯讀資料夾選取）搭配 `webkitdirectory` 備援與 `URL.createObjectURL`，證實「照片只在本機讀取、不會上傳」屬實。
- **網友留言重點**：頁尾需 GitHub 登入，未讀取。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：丫打.TimYang（業務培訓教練）搭配 Codex。
- **What**：「留一點時間」單頁網頁工具（也可直接開本機 `index.html`），整合本機照片資料夾隨機輪播、倒數／響鈴與全螢幕顯示。
- **Why**：過去休息時間需用看圖軟體播旅遊照片，再另外拿麥克風提醒剩餘時間，希望能合在同一個畫面處理。
- **How**：先以課程的 **`brainstorm` skill** 進行問答釐清規格（因此想到提供「指定幾點幾分」與「幾分鐘後」兩種設定方式），再由 Codex 實作與補上 30 項功能測試。
- **Key Metrics / Numbers**：單頁約 `23 KB`、零外連請求、30 項功能測試通過；**作者誠實標註尚未實際帶進課堂試用**（發表時預計兩週後使用）。

---

## 2. 啟發與適用性評估

- **值得肯定處**：
  - 清楚展示「先用規格問答（`brainstorm` / `/grill-me` 同類模式）收斂邊界再實作」對非工程師的有效性。
  - 邊界處理紮實：取消選取／讀取失敗保留原照片、不支援檔案略過、換圖間隔防呆（`3~120` 秒）、明確揭露「重整或關閉分頁會停止鬧鐘」與「尚未現場實測」。
- **限制**：無公開倉庫與自動化回歸測試腳本；跨瀏覽器顯示的系統資料夾「上傳」按鈕文字屬瀏覽器限制，無法由網頁端改寫。

---

## 3. 歸檔決議

- **維持 `archived`**：屬於五篇 `ai.lifehacker.tw` 案例中最輕量的單點工具示範，已完成一手零外連核實，無須另開待辦。
