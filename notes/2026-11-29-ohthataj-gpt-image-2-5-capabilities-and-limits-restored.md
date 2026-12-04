---
id: "2026-11-29-ohthataj-gpt-image-2-5-capabilities-and-limits-restored"
title: "YouTube「GPT Image 2.5 解析度實測、模板問答與局部改圖限制」評估"
source_url: "https://www.youtube.com/watch?v=3UROE9rzuHg"
source_platform: "YouTube"
author: "欸那個AJ"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-04"
source_review: full
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 26
tags:
  - gpt-image-2-5
  - image-editing
  - resolution
  - templates
  - youtube
status: archived
cluster: 2
cluster_role: "生圖實測與限制"
short_title: "AJ實測Images2.5限制"
---

# YouTube「GPT Image 2.5 解析度實測、模板問答與局部改圖限制」評估

- **來源連結**：[有神快拜...最新GPT Image 2.5 生圖能力打爆其他對手！這已經是無所不能的程度了，GPT 6 Astra的熱度被超越！【欸那個AJ】](https://www.youtube.com/watch?v=3UROE9rzuHg)（發布日期 `2026-09-11`、片長 `11:27`、35,300 次觀看、463 讚、26 則留言）
- **發布平台 / 作者**：`YouTube` / `欸那個AJ`
- **分析日期**：`2026-09-11` 影片／`2026-11-29` 分析
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

- **逐字稿與章節**：已透過 `python -m yt_dlp` 下載完整繁體中文字幕（`3UROE9rzuHg.zh-TW.vtt`，涵蓋 `00:00`–`11:27` 全片，另附英文字幕 `3UROE9rzuHg.en.vtt`）與 9 段章節。
- **作者圖片**：無（影片來源，已讀完整逐字稿）。
- **作者與網友留言重點**（已讀取 `26/26` 則，含置頂留言與互動回覆）：
  - `@DANNIXZONE` 反駁實測：回報使用相同思考模型與相同提示詞仍**無法還原影片中的「台北市木柵路三段 169 巷」真實街景**，指出真實地點街景還原具備不穩定／不可穩定複現性。
  - `@hungry266` 留言回報頻繁遭遇提示詞不合規而遭拒生成（觸發原因與是否屬誤判尚未查證）。
  - `@ohthataj` 置頂留言附短網址導流索取指令手冊（`https://user345735.pse.is/9lkr56`，未點擊外連，不採信未展開內容）。
- **對分析的影響**：逐字稿與留言區直接平衡了影片標題的誇張宣稱——包含實測 `16:9` 下載解析度僅 `1672 × 941`（`72 dpi`；影片作者另聲稱低於 Gemini 預設輸出，惟比較條件未交代、尚未獨立核對）、`9:16` 長頁生成耗時約 `12` 分鐘且需重試排除異常版本，以及網友對真實街景複現失敗的實測反駁。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者背景）**：`欸那個AJ`（繁體中文 AI 應用評測頻道）。
- **What（實測項目與關鍵發現）**：
  1. **雙模型模式與輸出解析度實測**：指出 GPT Image 2.5 提供精準／極速兩種取向；實測 `16:9` 輸出下載為 **`1672 × 941`、`72 dpi`**（**影片作者另稱仍低於 Gemini 預設解析度，屬作者單方比較說法、尚未獨立核對**；因原片未交代比較的 Gemini 型號、使用介面、比例與解析度設定，且依 [Google Gemini Image Generation 官方文件](https://ai.google.dev/gemini-api/docs/image-generation)，Gemini 區分多款影像模型與多種輸出尺寸，需補齊條件後才能建立基準比較結論）。
  2. **互動式 Template 問答氣泡與「分享提示詞範本」**：Template 會在送出前以多題選項引導補齊需求（空間用途、保留物件、室內或厚塗水粉風格）再組裝進輸入框；另有「分享提示詞範本」可只分享 Prompt 結構而不附帶圖片。
  3. **透明背景雙路徑**：除後製「移除背景」外，實測在生成 Prompt 加入「把背景變成透明通道」有機會一次直出透明 PNG。
  4. **四點同時標註改圖**：影片示範於網站 mockup 圖同時標記 4 處註解替換人物／物件，作者示範呈現未標記區域大致維持原貌（屬影片示範／作者宣稱效果，尚未驗證前後檔案是否逐像素一致）。
  5. **9:16 長銷售頁生成**：作者要求生成 `9:16` 長頁，說明包含 Hero、服務、YouTube 內容、CTA 四種內容區塊，約耗時 `12` 分鐘且出現異常版本需捨棄重選（各素材實際比例與實際拼接流程待觀看影片畫面確認）。
  6. **真實街景對照與複現爭議**：影片展示依地址生成之建物與 Google Maps 街景相符，但留言區 `@DANNIXZONE` 以相同模型與提示詞實測無法複現。
- **Why（解決痛點）**：檢驗 GPT Image 2.5 在實際設計工作（比例切換、去背、多點精修、一頁式募資圖）中的可用度與限制。
- **How（實作流程）**：
  ```text
  Web 版圖像模式 ──▶ Sketch 手繪 / Template 互動問答 ──▶ 生成初稿
        │
        ├──▶ 編輯模式：多點標註局部修改 / 擦除 / 移除背景 / 切換 16:9
        └──▶ 分享模式：「分享提示詞範本」（僅分享 Prompt 結構）
  ```
- **When & Where（適用場景）**：社群圖卡、募資／銷售長圖原型、需局部多點修改的視覺 mockup。
- **Key Metrics / Numbers**：`16:9` 下載實測解析度 `1672 × 941`（`72 dpi`）；`9:16` 長頁（含四種內容區塊）實作耗時約 `12` 分鐘。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - [`2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md`](2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md)、[`2026-11-27-ai-practitioners-gpt-image-2-5-eight-workflows.md`](2026-11-27-ai-practitioners-gpt-image-2-5-eight-workflows.md) 與 [`2026-11-29-dannie-tech-chatgpt-images-2-5-five-workflows.md`](2026-11-29-dannie-tech-chatgpt-images-2-5-five-workflows.md)：共同構成 GPT Image 2.5 的完整實測圖譜。
- **落差與採納判斷**：
  - **值得採納的實測參考**：實測下載解析度（`1672 × 941`, `72 dpi`）、Prompt 直出透明通道寫法（「把背景變成透明通道」）、以及 Template 互動問答拆解需求之 UX 設計。
  - **不適用 / 需保留懷疑的部分**：真實街景還原具高度不確定性（網友複現失敗），且 `9:16` 長頁生成仍需人工抽卡（12 分鐘內出現異常版本）；本片無程式或工具鏈產出，無須建立本機開發任務。

---

## 3. 評估結論與待辦事項

- **結論**：本片補充了 GPT Image 2.5 的實際輸出解析度數據（`1672 × 941`）、Template 互動問答機制、四點同時局部改圖與網友對街景複現失敗的反駁紀錄；既有筆記已覆蓋相關技術評估，無須新增開發任務，歸檔至集群 2 備查。
- **待辦事項**：無。
