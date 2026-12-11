---
id: "2026-12-11-bnext-fc-muse-hands-on-soul-eval"
title: "數位時代／未來商務《Meta Muse 教學實測（5105／92505 雙站整併）》評估：Soul 對話約定 vs Connectors 硬邊界與 3 大玩法"
source_url: "https://www.bnext.com.tw/article/92505/muse-tutorial-hands-on"
source_urls:
  - "https://www.bnext.com.tw/article/92505/muse-tutorial-hands-on"
  - "https://fc.bnext.com.tw/articles/view/5105"
source_platform: "數位時代 BusinessNext / 未來商務"
author: "李先泰 (Terry Lee)"
analyzed_at: "2026-12-11"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-11"
source_images: 7
source_replies: 0
source_review_note: "2026-12-11 透過瀏覽器完整讀取數位時代 92505（2026-12-11 08:16 更新，無留言區）與未來商務 5105（2026-12-10，全文出自數位時代同源轉載）並確認兩者為同篇實測文之雙站刊載，予以無損合併歸檔。視覺與 DOM 檢視全部圖片（5105 擷取 7 張；92505 因跨網域廣告 iframe 無法對 fig2/fig3 單獨截圖，已由 5105 完整補齊）。"
status: archived
cluster: 1
cluster_role: "Muse教學與Soul"
short_title: "Muse教學與Soul邊界"
tags:
  - muse-bot
  - meta-muse
  - soul-md
  - prompt-engineering
  - bnext
---

# 數位時代／未來商務《Meta Muse 教學實測（5105／92505 雙站整併）》評估：Soul 對話約定 vs Connectors 硬邊界與 3 大玩法

- **來源文章（同源雙站整併）**：
  - [數位時代《Muse是什麼？實測Meta爆紅AI助理》](https://www.bnext.com.tw/article/92505/muse-tutorial-hands-on)（`2026-12-11 08:16` 更新，作者：`李先泰`）
  - [未來商務《Meta Muse台灣可以下載了！免費額度大方，實測3大玩法有多好用？》](https://fc.bnext.com.tw/articles/view/5105)（`2026-12-10`，註明出自數位時代）
- **分析日期**：`2026-12-11`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（閉源 SaaS 入門教學與實測紀錄，維持既有不導入決議）
- **相關交叉參照**：
  - [`notes/2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md`](2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md)（`2026-12-10` 台灣正式上線實測）
  - [`notes/2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md`](2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)（同媒體 Muse 連接器與 15 Skills 專篇）

---

## 0. 原始資料盤點（市場數據、6 步設定與 3 大實測玩法）

- **產品背景與對比數據**：Meta 於 `2026-09-08` 推出 Muse 獨立 App，上線 `22 天`下載破 `500 萬`次；`2026-12-10` 上架台灣 App Store 與 Google Play（`92505` 另提及 `Claude Duet` 亦已開放台灣用戶）。文內對比需註冊且月費 `$100 USD` 的 Grok Bot、OpenAI `Dots`（GPT-6 Astra）與估值 `100 億美元`的 `Instinct`。
- **核心定位與 6 步設定流程**：
  1. 本質為擁有專屬虛擬電腦（檔案系統＋終端機）且可背景執行的 AI Agent，採「交辦」而非單輪問答。
  2. 關閉訓練：`設定 → 資料控制項 → 關閉「協助改善我們的 AI 模型」`。
  3. 權限控管：同 Meta 帳號中心下 FB/IG/Threads 自動串接；信箱／行事曆初次建議設為「只讀取、不代為執行動作」。
  4. `Soul` 與 `Memory`（`Identity` 分頁）：寫入台灣時區、繁中、先結論後說明、付款／訂位／對外發訊前須明確同意等 7 條約定；**作者明確提醒 `Soul` 只是對話層約束，真正硬權限邊界仍取決於 Connectors 設定**。
  5. 指令公式：`任務 ＋ 資料範圍 ＋ 完成標準 ＋ 交付形式`（產出存入 `Library` 為 `Artifacts`）。
  6. 抽查來源連結並在原對話另存 `-v2` 迭代，卡住可至 `Activity` 排查。
- **三大進階玩法實測**：
  - **平日晨間簡報**（`Upcoming` 排程，實測成功建立週二 07:00 任務卡）。
  - **PChome 24h 價格與庫存追蹤**：實測抓取 `Apple iPhone 18 Pro (256GB) 超值組`（`NT$45,200`，原價 `45,890`，缺貨中），設定**每 `6 小時`檢查一次**（即時性受限於輪詢週期）。
  - **IG 收藏轉 5 天旅遊行程 PDF**：直接讀取同屬 Meta 生態之 IG 收藏貼文（僅附 Prompt，未附對話實拍）。

---

## 1. 對現有系統的啟發與歸檔決議

- **再次印證硬邊界與軟約束分層**：文章指出的「`Soul` 只是對話層約定，實際讀寫權限仍由 `Connectors` 決定」，完全吻合本庫「不可把安全邊界寄託在系統提示詞，必須由工具／連接器權限硬隔離」之核心原則。
- **不導入結論不變**：Muse 雖具高免費額度與便利的消費端網頁瀏覽能力，但仍屬閉源雲端託管代理；維持 `archived` 存檔，不開立待辦。
