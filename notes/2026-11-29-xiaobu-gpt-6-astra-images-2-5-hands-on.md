---
id: "2026-11-29-xiaobu-gpt-6-astra-images-2-5-hands-on"
title: "YouTube「GPT-6 Astra＋Images 2.5 繁中日常情境實測」評估"
source_url: "https://www.youtube.com/watch?v=GcCawfhktPc"
source_platform: "YouTube"
author: "小步學習"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-11-30"
source_review: full
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 14
tags:
  - gpt-6-astra
  - gpt-image-2-5
  - computer-use
  - sketch
  - youtube
status: archived
cluster: 2
cluster_role: "日常實測案例"
short_title: "GPT-6+Images2.5 實測"
---

# YouTube「GPT-6 Astra＋Images 2.5 繁中日常情境實測」評估

- **來源連結**：[GPT-6 實測｜生圖變強、會自己操作網頁，真的比較好用嗎？](https://www.youtube.com/watch?v=GcCawfhktPc)（發布日期 `2026-09-10`、片長 `8:54`、10,671 次觀看、94 讚、14 則留言）
- **發布平台 / 作者**：`YouTube` / `小步學習`
- **分析日期**：`2026-09-10` 影片／`2026-11-29` 分析
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

- **逐字稿與說明欄**：已透過 `python -m yt_dlp` 下載完整繁體中文字幕（`GcCawfhktPc.zh-TW.vtt`，涵蓋 `00:00`–`08:54` 全片）與說明欄（附 GPT-Image 圖像案例／提示詞網站 `https://gpt-image2.canghe.ai/`）。
- **作者圖片**：無（影片來源，已讀完整逐字稿）。
- **作者與網友留言重點**（已讀取 `14/14` 則，含 7 則主留言與 7 則作者回覆）：
  - `@simonliu749` 詢問是否需付費版；影片作者 `@inspiredcanvas_m` 留言轉述當時方案差異：**GPT-6 Astra 屬付費方案限定：Plus 方案可在 Work 和 Codex 使用，一般 Chat 裡的 GPT-6 則需 Pro 以上方案**（屬二手資訊，尚未取得官方文件核實）。
  - 其餘 12 則為觀眾感謝與互動回覆，無技術勘誤。
- **對分析的影響**：留言區補充了作者對當時（`2026-09`）Chat / Work / Codex 方案權限的二手轉述（Plus vs. Pro，尚未經官方文件核實）；逐字稿第 `07:22`–`07:28` 分鐘確認高鐵訂票實測中途曾因原指定日期無法訂票而由人類介入重新調整日期後才完成（完成與停止點位於 `07:28`–`07:39`），屬於「人機協作（human-in-the-loop）」完成而非全自動一次到底。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者背景）**：`小步學習`（繁體中文 AI 教學頻道），面向日常工作與一般使用者進行實測。
- **What（實測項目）**：
  1. **Chat（GPT-5.6）vs. Work（GPT-6 Astra）vs. Codex（GPT-6 Astra）同提示詞生圖對照**（影片作者依官方說法推測三者皆呼叫 Images 2.5，實際模型版本未取得呼叫紀錄或官方對照核實）：於「繁體中文資訊圖卡」與「YouTube 縮圖」兩輪測試中，作者主觀偏好 Chat（畫面元素較豐富），Work 與 Codex 結果接近（Work 設計細節略多）。
  2. **Images 2.5 三項應用實測**：
     - **白板轉資訊圖表**：先語意拆解白板上的日期、時間、人數與流程，再重組為設計感圖表。
     - **手機版 Sketch**：於 ChatGPT App 輸入 `@` 選「繪圖」叫出畫板（手繪愛心卡片、室內照片標註窗邊臥榻位置），作為精準空間參考。
     - **精準局部修改與多輪一致性**：以「週末手作市集海報」連續改三輪（第 1 輪改日期 → 第 2 輪改時間 → 第 3 輪補「雨天照常舉行」標籤），未修改區域維持穩定不重洗版面。
  3. **Work 內建 Computer Use 實測**：於台灣高鐵官網查詢台北→台中班次（10:30 前抵達最晚班次＋前後各一班比較），一路操作至訂票輸入個資前停下（未送出交易）。
  4. **外部資源**：分享提示詞靈感庫 `https://gpt-image2.canghe.ai/`（依成圖反查原始提示詞）。
- **Why（解決痛點）**：驗證官方規格與 Benchmark 之外，一般日常繁中工作流（簡報圖卡、白板整理、多輪海報編修、網頁訂票前置）是否真的更好用。
- **How（實測流程）**：
  ```text
  生圖對照：Chat (5.6) vs Work (6 Astra) vs Codex (6 Astra) ──▶ Images 2.5 單輪與三輪局部編修
  網頁操作：Work Computer Use ──▶ 高鐵查班次 ──▶ 遇日期不可訂（人工調整）──▶ 停在輸入個資前
  ```
- **When & Where（適用場景）**：繁中社群視覺設計、白板會議紀錄視覺化、手繪草圖輔助改圖、需人工把關付款／個資的網頁多步驟前置操作。
- **Key Metrics / Numbers**：無量化基準數據（質性實測：海報三輪局部修改保持一致、高鐵訂票經一次人工調期後到達個資頁）。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - 本倉庫已有 [`2026-11-26-guijilab-gpt-6-astra-computer-use-eval.md`](2026-11-26-guijilab-gpt-6-astra-computer-use-eval.md)、[`2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md`](2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md) 與 [`2026-11-27-ai-practitioners-gpt-image-2-5-eight-workflows.md`](2026-11-27-ai-practitioners-gpt-image-2-5-eight-workflows.md) 深入盤點 GPT-6 Astra Computer Use 與 Images 2.5 能力及風險。
- **落差與採納判斷**：
  - **值得參考的部分**：台灣在地高鐵訂票流程實測（「停在輸入個資前」的安全停止點設定）、手機 `@繪圖` Sketch 空間標註互動，以及 `gpt-image2.canghe.ai` 提示詞圖庫可作為生圖參考。
  - **不適用的部分**：屬於功能演示而非工程自動化框架（無程式碼、API 或可複用腳本），高鐵實測亦需人工介入調期；既有筆記已覆蓋相關技術評估。

---

## 3. 評估結論與待辦事項

- **結論**：本片補強了 GPT-6 Astra（Work Computer Use）與 Images 2.5 在台灣繁體中文日常情境（白板整理、三輪海報微調、高鐵查票）的質性實測紀錄，以及影片作者對當時 Plus/Pro 方案權限的二手轉述（尚未官方核實），與現有筆記互補，無須新增本機開發任務，歸檔至集群 2 備查。
- **待辦事項**：無。
