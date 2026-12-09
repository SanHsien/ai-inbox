---
id: "2026-12-06-raymondhouch-podcast-ai-transcription-subtitle-eval"
title: "雷蒙《Podcast 訪談精華稿 AI 寫作流 × Gemini AI Studio 字幕生成》（含 10 張文章配圖與 12 分鐘 YouTube 字幕教學核對）"
source_url: "https://raymondhouch.com/lifehacker/digital-workflow/podcast-ai-transcription-tips/"
video_url: "https://www.youtube.com/watch?v=TZHu811aViM"
source_platform: "raymondhouch.com (雷蒙三十) ＋ YouTube (柚智夫妻 X 雷蒙三十)"
author: "侯智薰（雷蒙 / Raymond Hou）"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 10
source_replies: 0
source_review_note: "2026-12-06 已完整讀取文章全文（2025-08-14 發布、2025-10-30 更新；轉貼連結尾端之 #171】... 錨點不影響本篇主體），視覺判讀 10/10 張文章實作截圖（含 Notion AI Meeting Notes、Gemini 2.5 Pro 對話截圖與排版前後對照）；以 WordPress REST API（post=33123）確認文章留言為 0 則；並以 yt-dlp --compat-options no-certifi 取得嵌入 YouTube 影片 TZHu811aViM（755 秒、57,001 次觀看）之官方 zh-TW 字幕全文（341 行）及置頂／前 5 則實測留言。"
status: done
cluster: 2
cluster_role: "音訊轉寫字幕流"
short_title: "Podcast轉寫與AI字幕流"
tags:
  - transcription
  - subtitles
  - srt
  - gemini-ai-studio
  - notion-ai
  - video-workflow
  - bilingual
---

# 雷蒙《Podcast 訪談精華稿 AI 寫作流 × Gemini AI Studio 字幕生成》（含 10 張文章配圖與 12 分鐘 YouTube 字幕教學核對）

> [!NOTE] 資料來源：已完整讀取 [`raymondhouch.com/lifehacker/digital-workflow/podcast-ai-transcription-tips/`](https://raymondhouch.com/lifehacker/digital-workflow/podcast-ai-transcription-tips/) 全文與 `10` 張文章配圖，並以 `yt-dlp --compat-options no-certifi` 取得文內嵌入 YouTube 影片 [`TZHu811aViM`](https://www.youtube.com/watch?v=TZHu811aViM)（`12:35` / `755` 秒、`57,001` 次觀看）之官方 `zh-TW` 字幕（`341` 行、`4,134` 字）與前 5 則 YouTube 留言（含作者置頂 Notion 提示詞連結）。文中另有付費課程（《AI 協作高手訓練營》與 `TRIRO` 模型）與羅技 MX Master 4 團購業配段，本筆記已予以剝離不重複推廣。

- **來源連結**：
  - 主文章（`2025-08-14` 發布，`2025-10-30` 更新）：[10 分鐘完成 Podcast 訪談精華稿：我的 AI 寫作助手流程](https://raymondhouch.com/lifehacker/digital-workflow/podcast-ai-transcription-tips/)（註：使用者原始貼上的網址帶有 `#171】...` 錨點片段，實際對應兩篇獨立文章，此篇聚焦音訊轉文章與字幕工程）
  - 嵌入 YouTube 影片（`2025-10-24`）：[影音工作者必看！99% 準確度，免費 AI 字幕生成方法公開，完整教學（超越剪映）](https://www.youtube.com/watch?v=TZHu811aViM)
  - 影片置頂提示詞文件：[raymondhouch.notion.site/ai-subtitle](https://raymondhouch.notion.site/ai-subtitle)
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md)（本庫現有 `yt-dlp`＋`tools/video_transcript.py` `faster-whisper` GPU 轉寫規範）
  - [`notes/2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md`](./2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md)（本地端 Whisper／Breeze-ASR 字幕管線比較）
  - [`notes/2026-11-02-opencut-open-source-capcut-alternative-video-editor.md`](./2026-11-02-opencut-open-source-capcut-alternative-video-editor.md)（開源本地剪輯與字幕替代選項）

---

## 0. 原始資料盤點（10 張配圖、文章 0 留言與 YouTube 字幕＋社群實測）

- **文章配圖（`10/10` 張網格視覺檢視）**：
  - `pc_3`：`Notion` 頁面斜線指令 `/meet` 呼叫 `AI Meeting Notes` 之即時錄音介面截圖。
  - `pc_5`：單靠語音轉文字後的未經編排密麻文字牆（與 `pc_4/pc_9/pc_10` 發布版結構化圖文形成對比）。
  - `pc_6`：`Google Docs` 中的 `12` 題標準 Podcast 訪談問題架構參考文件。
  - `pc_1/pc_2/pc_7/pc_8`：`Gemini 2.5 Pro` 介面實拍——左側保留 Google Doc 參考格式，下指令要求「**保留每段『一個問題、一個主題』的對話格式、乖且忠於原文不加主觀判斷**」，輸出結構化對話摘要與條列重點。
- **留言核對**：
  - **文章端（WordPress REST `post=33123`）**：實查為 `0` 則留言。
  - **YouTube 影片端（`TZHu811aViM` 前 5 則真實回饋）**：
    - `@yuiraymond`（置頂）：釋出提示詞文件 `https://raymondhouch.notion.site/ai-subtitle`。
    - **`@RuaSe-j1h`（關鍵實測反證）**：實測 `Google AI Studio` 辨識確比本機 `Subtitle Edit` 內建 `Purfview's Faster-Whisper-XXL (large-v3, 3.1 GB)` 快一倍多，但**將文字丟給剪映「文稿匹配」對齊時間軸會踩大坑——測試第 30 秒內容竟被誤匹配至 40 多分鐘處的重複語句**，最終仍建議直接用離線 `Faster-Whisper-XXL` 一步輸出 SRT。
    - `@TreePolo`：證實**直接讓 Gemini 輸出 SRT 時間碼不準確**（必須事後人工或工具重對齊）；`@boss-Gshop` 指出剪映一次 `5,000` 字上限需靠分段「創建複合片段」拆批匹配；`@flyfly6577` 提醒未公開音訊上傳雲端平台具外流風險。

---

## 1. 兩條工作流拆解與技術精華

```text
[工作流 A：訪談轉長文（IPO 模型）]
Input（Notion AI Meeting Notes 1小時→1分鐘摘要＋原始逐字稿）
  └─▶ Process（Gemini 2.5 Pro 載入 Google Doc 範例＋「忠於原文、不加主觀判斷」提示詞）
        └─▶ Output（人類補實際體驗故事、修正語意與專有名詞、插圖表與 SEO 後發布）

[工作流 B：YouTube 教學「AI 字幕與雙語 SRT」]
影片轉純音訊（MP3）──▶ Google AI Studio（Gemini 2.5 Pro）──▶ 取得高準確逐字稿（去語助詞／中英空格／≤18字斷行）
  │                                  │
  │                                  └─[進階兩階段防錯]：先輸出「列點摘要＋疑惑專有名詞清單」→ 人類校正名詞 → 再出終稿
  ▼
剪映「智能文本 → 文稿匹配」（≤5,000字/次，⚠ 重複語句易錯位）──▶ 匯出 SRT ──▶ 沉浸式翻譯轉雙語 SRT
```

### 可直接復用的工程提示詞與規格要點
1. **避免影片幀 Token 浪費（`MP3` 優先原則）**：在 Gemini / AI Studio 僅需語音轉寫時，絕不直接上傳整支 `.mp4`（影像幀會急劇拉高 Token 與等待時間），應先抽取純音訊（`.mp3`）上傳。
2. **兩階段「疑惑名單先對齊」解決專有名詞幻覺（`TZHu811aViM` 進階段）**：不讓模型盲寫一遍直接定稿，而是先令其理解語意、條列摘要並主動列出不確定的專有名詞（如人名「周加恩」、工具名「Notion 訓練營」、「Custom GPT」、「它/他」人稱指代），由人條列回覆一次後再產出全稿。此模式可直接補全 [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md) 第 4 節的人工校對步驟。
3. **中文字幕可讀性提示詞規格**：每行不超過 `18` 個中文字、語意完整才換行、去除句末標點、單行超過 `10` 字且未斷行時在語氣斷點補半形空格、自動於中英文之間加半形空白，並刪除「然後／那個」等無意義語助詞。
4. **雙軌寫作定位（Cognitive Cost ＋ IPO）**：引用 *Frontiers in Psychology* 討論過度依賴 AI 代筆導致批判性思考下降（cognitive offloading），堅持**人工持有真實故事與驗收閘門（Input & Output），AI 僅負責中間結構化整理（Process）**。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md) 目前紀錄 `yt-dlp`＋本機 RTX 3060 `faster-whisper` SOP 與 Whisper 專有名詞誤聽對照表（`HeyGen`→`黑捲` 等），但尚未記載：
    1. 當處理長音訊／非隱私高專有名詞內容使用多模態模型（如 Gemini AI Studio）時，須**先抽音訊禁傳整支影片**以控管 Token 成本與隱私邊界；
    2. **兩階段「疑惑專有名詞先對齊」提示詞模式**可同樣應用於將本機 Whisper 粗轉寫逐字稿交給 LLM 後校；
    3. 剪映「文稿匹配」雖標榜免費接回時間軸，實測面臨 **`5,000` 字上限、重複語句跨分鐘誤對齊、以及雲端上傳隱私風險**——與本機 `faster-whisper`／`Subtitle Edit (Faster-Whisper-XXL)` 一次產出帶精準時間軸 SRT 形成明確對比，應明寫比較表以免誤踩坑。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261206-11`**｜**[優先級：低]** 將「音訊優先降 Token」、「兩階段疑惑專有名詞先對齊」提示法與剪映文稿匹配錯位／隱私對比補入 `docs/video-transcript-howto.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\video-transcript-howto.md`（收錄於集群 2；僅增補流程實務技巧與比較註記，不更動 `tools/video_transcript.py` 程式邏輯）
  - **具體做法**：
    1. 於 `docs/video-transcript-howto.md` 第 4 節「逐字稿的可信度與校對」補充**兩階段名詞對齊後校法**（先讓 LLM 讀粗逐字稿或音訊標記不確定專有名詞＋它/他指代，人工一行列出更正後再出終稿）以及可選字幕排版規則（≤18 字自然斷行、中英文空格、去語助詞與標點）。
    2. 補充外部「Gemini AI Studio 音訊轉稿＋剪映文稿匹配」之實務邊界對照：提醒僅能送 `.mp3` 等純音訊禁直接上傳 `.mp4` 影片、不適合機密音訊，以及 YouTube 實測揭露的**剪映 `5,000` 字上限、重複句子跨段錯位**與 LLM 直生 SRT 時間碼不準確之限制（確認預設保留本機 `faster-whisper` 直接生時間軸路線）。
  - **驗收標準（DoD）**：`docs/video-transcript-howto.md` 新增上述兩項實務補充與風險對照註記完成，`python tools/verify_inbox.py` 執行通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/video-transcript-howto.md §4.1-4.2
