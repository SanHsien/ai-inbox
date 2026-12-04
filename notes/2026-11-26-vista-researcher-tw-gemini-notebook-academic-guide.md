---
id: "2026-11-26-vista-researcher-tw-gemini-notebook-academic-guide"
title: "RESEARCHER.TW《Gemini Notebook 學術用法指南（101 頁）》評析：兩層語料抽屜、草稿出處體檢、三項幻覺實測與五大踩雷防線"
source_url: "https://deck.researcher.tw/decks/gemini-notebook-research-guide/#1"
source_platform: "deck.researcher.tw (研究者基地)"
author: "Vista Cheng（鄭緯筌）"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-04"
source_review: full
source_images: 29
source_replies: 0
source_reviewed_at: "2026-11-26"
source_review_note: "已透過內建瀏覽器完整讀取 deck.researcher.tw/decks/gemini-notebook-research-guide/ 全部 101 頁正文、28 張自製 SVG 圖表（含 aria-label）與第 101 頁書籍封面點陣圖；簡報頁面無留言區（0 則）。"
status: archived
cluster: 3
cluster_role: "學術語料庫工作流"
short_title: "GeminiNotebook學術指南"
tags:
  - gemini-notebook
  - notebooklm
  - academic-research
  - literature-review
  - zotero
  - grounding
  - hallucination
---

# RESEARCHER.TW《Gemini Notebook 學術用法指南（101 頁）》評析：兩層語料抽屜、草稿出處體檢、三項幻覺實測與五大踩雷防線

- **來源簡報**：[`deck.researcher.tw/decks/gemini-notebook-research-guide/#1`](https://deck.researcher.tw/decks/gemini-notebook-research-guide/#1)（作者：Vista Cheng 鄭緯筌／研究者基地，共 101 頁；完整長文見 `researcher.tw/articles/gemini-notebook-research-guide`）
- **分析日期**：`2026-11-26`
- **當前狀態**：`🔴 待辦 (Pending)`
- **相關交叉參照**：
  - [`notes/2026-10-17-academic-reading-framework.md`](./2026-10-17-academic-reading-framework.md)（5W1H + CQR + KSU 學術論文精讀框架）
  - [`templates/academic-reading-prompt.md`](../templates/academic-reading-prompt.md)（本庫學術閱讀提示詞範本目標文件）
  - [`notes/2026-11-07-gemini-notebook-official-api-mcp-preview.md`](./2026-11-07-gemini-notebook-official-api-mcp-preview.md)（Gemini Notebook 官方 API / MCP 預覽版評估）
  - [`notes/2026-11-24-cultiwise-gemini-notebook-shorts-video-eval.md`](./2026-11-24-cultiwise-gemini-notebook-shorts-video-eval.md)（Gemini Notebook 中文短影音實測）

---

## 0. 原始資料盤點（101 頁結構、實測數字與五大方法論）

- **版本與額度基線（p.9–16，2026 年 9 月資料）**：
  - `2026-07-16` NotebookLM 更名為 **Gemini Notebook**（`notebook.google.com`），公布達 3,000 萬用戶／60 萬組織並加入原生程式碼分析沙箱；免費版每本 50 來源／100 本／每日 50 提問／每日 3 語音摘要，AI Pro 升至每本 300 來源／500 本／每日 500 提問，但**單一來源上限皆為 `500,000 words`（官方英文單位，不等同 50 萬中文字；見 [官方說明](https://support.google.com/gemininotebook/answer/16269187?hl=en)）或本機上傳 200MB**。
- **能力邊界（「三件做得到」vs「四件做不到」，p.17–26）**：
  - 做得到：答案鎖定來源並附跳轉原文引用；跨來源橫向比較（測量方式／結論矛盾／定義差異）；多形態輸出（4 種語音摘要、影片摘要、心智圖、測驗與學習指南）。
  - 做不到：`Discover sources` 僅為網頁搜尋非學術資料庫（無 DOI 驗證）；引用可追溯但**不保證正確**；不能外包研究缺口與理論對話選擇；無官方 Zotero／Mendeley 或完整筆記本匯出。
- **架構設計三決定（p.27–40，區分作者經驗建議與官方規格）**：
  1. **一本對一個問題（作者經驗建議）**：簡報作者依實務經驗認為單本超過 **20 篇**來源後回答易平均化，建議將學位論文拆為 4 本（如理論對話 8–15 篇／方法論／實證資料／投稿與規範）；惟此數字無比較實驗支持通用門檻，實務應依研究問題、來源密度與回答驗證結果調整分組。
  2. **兩層來源結構＋掃描檔前檢**：外圍層（Staging ~30 篇，僅做篩選）→ 核心層（Production 8–15 篇，用於產出句子，同屬作者經驗配置）；簡報作者回報無文字層掃描 PDF 會讀不到內容且不報錯（**尚未經一手官方文件獨立證實為必然限制**，見 [官方匯入說明](https://support.google.com/gemininotebook/answer/16215270?hl=en)），建議上傳後抽查來源辨識內容，必要時先做 OCR。
  3. **隱私與帳號分水嶺（2026-11-28 依官方方案頁補齊）**：**個人帳號（免費版與個人 AI Pro / Ultra）**若對回答按讚／倒讚送出意見回饋，相關提問、來源與輸出可能由人工審閱並最長保留 3 年；**合資格之 Google Workspace、Google Workspace for Education 以及透過 Google Cloud 啟用的企業方案**則享有免人工審閱與不用於模型訓練的資料保障（見 [官方方案與隱私說明](https://support.google.com/gemininotebook/answer/16213268?hl=en)）。此外 `Chat View` 分享僅隱藏來源介面，不等同底層內容存取撤銷。
- **五種學術用法與四大 Prompt 約束（p.41–62）**：
  - 四大約束：① 限定範圍、② 寫死輸出欄位、③ 強制標註篇名與段落出處、④ **允許說「無法確認，不要推測」**。
  - 涵蓋：7 欄文獻矩陣＋操作型定義分組、方法論步驟分歧拆解、質性逐字稿「附原話」追問、**草稿上傳做出處體檢＋單獨開本聽批判版語音摘要**，以及口試前兩週百萬 Token 審稿人模擬。
- **三項實證幻覺／遺漏數字（p.23、p.74–80，2026-11-28 依原始論文補齊實驗條件）**：
  - **Tozuka et al. (`arXiv:2410.10869`)**：100 個虛構肺癌分期案例中，**95 個案例的引用位置判定適當**（案例層級比例）；完整 TNM 分期判斷正確率為 **86%**。
  - **Hagar, Agustianto & Diakopoulos (2025, [`arXiv:2509.25498v1`](https://arxiv.org/html/2509.25498v1))**：2025 年針對 300 份新聞與公開文件語料庫之實驗，當時的 NotebookLM 在 **15 次回答中有 2 次（2/15 ≈ 13%）含幻覺**（同實驗 Gemini 2.5 Pro 與 ChatGPT 為 40%），而在該 **2 次出錯回答中平均含 3 個幻覺**，並出現「把學者觀點改寫成『研究顯示』」的詮釋越界——此數據受小回答分母（15 次）、新聞任務與 2025 年版本限制，不代表現行產品或一般學術任務的固定錯誤率。
  - **Samaan et al. (2026 預印本，[PMID: 42396330](https://pubmed.ncbi.nlm.nih.gov/42396330/))**（57 篇 / 1,710 格）：格層級正確率 **91.17%**，該流程耗時 **17.7 人時**，對比作者依既有文獻基準**推估之人工工時 165.1 人時**（非同場人工對照實測），主要錯誤型態為**遺漏（抽取不完整）**；匹茲堡大學實測 3 篇火星火山學語音摘要則全在結尾段出錯。
- **外部串接與五大踩雷（p.81–95）**：
  - 用 **Zotero MCP** 取代 `Discover sources` 找文獻；用一次性腳本把多篇 PDF 合併為帶分隔標記的 Markdown（順便 OCR＋省來源額度），輸出矩陣轉 CSV 並與 Zotero 對帳存本地版控。
  - 個人 Google 帳號已有官方 [Gemini Notebook API 與官方 MCP 公開預覽](https://developers.google.com/notebook/docs)（[Quickstart](https://developers.google.com/notebook/docs/quickstart) 載明更新日期 2026-11-19，目前僅支援個人 Google 帳號、尚不支援 Workspace 帳號；與企業版 Enterprise API 分開），支援建立與管理筆記本及匯入來源，但讀取筆記本資訊與產生成品仍列在 [官方路線圖](https://developers.google.com/notebook/docs/roadmap)（尚無完整讀取、問答或生成能力不等於沒有公開 API）。至於社群工具（`roomi-fields/notebooklm-mcp` 使用未公開內部介面與瀏覽器備援、`tmc/nlm` 使用逆向協定、`PleasePrompto` 主要驅動 Chrome 並於 2026/9/10 封存）均屬**非官方自動化工具，依賴逆向協定或瀏覽器操作，缺乏官方相容性保障**（是否違反特定條款須依適用條款另行查證），不建議放進不可出錯的交稿流程。

---

## 1. 與本專案現有架構的對照與啟發

1. **與 `5W1H-CQR-KSU` 及 `academic-reading-prompt.md` 高度互補**：
   - 本庫既有 [`templates/academic-reading-prompt.md`](../templates/academic-reading-prompt.md) 聚焦單篇論文精讀與 CQR 拆解；本簡報補齊了**多篇跨文獻語料庫（8–15 篇核心層）**的操作紀律，特別是**「草稿上傳做出處反查」**與**「四大約束（強制『無法確認』退路）」**，可直接納入範本與學術 SOP。
2. **「外圍層 → 核心層」與「上傳後抽查 PDF 文字辨識」屬於實務前處理建議**：
   - 作者建議按研究問題拆分筆記本以減少語料稀釋，以及上傳掃描 PDF 時抽查辨識結果（必要時先做 OCR），呼應本庫「預防靜默品質退化」與「控管上下文雜訊」原則。

---

## 2. 拆解出的待辦任務 (Action Items)

- [ ] **`T-20261126-03`**｜**[優先級：低]** 將《Gemini Notebook 學術用法指南》之「外圍／核心兩層語料切分、四大約束（含『無法確認』退路）、草稿出處反查與掃描 PDF 抽查／引用遺漏對帳紀律」補入 `templates/academic-reading-prompt.md`
  - **狀態**：⚪ 不做（學術論文閱讀工作流非本機工程與變現核心需求，暫不增補範本）
  - **目標範圍**：`C:\GitHub\ai-inbox\templates\academic-reading-prompt.md`（收錄於集群 3）
  - **執行步驟**：
    1. 在 `templates/academic-reading-prompt.md` 新增「多篇跨文獻語料庫與草稿反查模組」，納入 7 欄文獻矩陣 Prompt、四大約束（範圍／欄位／出處／「找不到就填無法確認」）與「草稿上傳做逐段出處體檢」步驟。
    2. 補註實務防呆提醒：依研究問題與回答驗證結果切分語料本（註明作者經驗建議核心層約 8–15 篇，非通用硬上限）、上傳掃描 PDF 後抽查辨識結果（必要時先 OCR），以及引用定位與抽取遺漏風險須回原文核對（若引述 2025 新聞語料 2/15 幻覺實驗或 Samaan 預印本須附實驗條件）。
  - **驗收標準（DoD）**：`templates/academic-reading-prompt.md` 完成上述模組補充且不破壞既有 5W1H-CQR-KSU 結構，執行 `python tools/verify_inbox.py` 驗證通過。
