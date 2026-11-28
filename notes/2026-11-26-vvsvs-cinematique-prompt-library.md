---
id: "2026-11-26-vvsvs-cinematique-prompt-library"
title: "Cinematique（VVSVS）150 種免費 AI 電影攝影提示詞資料庫與電腦王阿達報導評估"
source_url: "https://vvsvs.pro/cinematique"
source_platform: "Web / 電腦王阿達"
author: "Ivan Flugelman (VVSVS™) / Rocky (電腦王阿達)"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9"
revised_at: "2026-11-28"
source_review: full
source_images: 0
source_replies: 0
source_reviewed_at: "2026-11-26"
status: archived
cluster: 2
cluster_role: "電影攝影Prompt詞庫"
short_title: "Cinematique電影提示詞庫"
tags:
  - ai-video
  - image-generation
  - cinematography
  - prompt-engineering
  - grok
  - kocpc
---

# Cinematique（VVSVS）150 種免費 AI 電影攝影提示詞資料庫與電腦王阿達報導評估

- **工具主站**：[Cinematique by VVSVS](https://vvsvs.pro/cinematique)（作者：Ivan Flugelman — VVSVS™）
- **來源報導**：[電腦王阿達：Cinematique 免費 AI 電影提示詞資料庫，150+ 種鏡頭、燈光與構圖 Prompt 直接複製使用](https://www.kocpc.com.tw/archives/668865)（作者：Rocky，2026-09-14，頁內無讀者留言）

---

## 核心結論

`Cinematique` 是定位明確的 **AI 影像／影片攝影語言字典**，精確收錄 **150 項** 電影拍攝技巧（7 大分類、3 級難度、8 種情緒標籤），每筆皆含 `.webp` 圖示或循環 `.mp4` 動圖對照、使用時機、AI 導向建議、常見錯誤與預留 `[Subject]` 的英文 Prompt 範本。`2026-11-26` 分析當日瀏覽器觀察紀錄載有 `grokfilm.app` 改編來源與 FAQ 免費商用說明（惟 `2026-11-28` 審查時於可讀頁面未重現該段文字，列為當時觀察、目前待重現）；另在檢視之公開頁面範圍內未見 GitHub Repo、API 或 JSON 匯出入口（離線版為付費 `$29` Ebook）。適合當作 AI 視覺創作的 Prompt 詞庫起點參考，無須為此開啟本機開發任務，歸檔備查。

---

## 一、結構與資料盤點（實機檢視 `vvsvs.pro/cinematique`）

1. **總量與分類統計（共 150 項）**：
   - `Camera Work`（41）、`Lighting`（30）、`Composition`（21）、`Genres & Styles`（21）、`Editing`（17）、`Storytelling`（12）、`Visual Effects & Promptable FX`（8）。
   - **篩選維度**：關鍵字搜尋、3 級難度（`Basic` / `Intermediate` / `Advanced`）、8 種情緒（`Cinematic`、`Dramatic`、`Artistic`、`Horror`、`Action`、`Romantic`、`Documentary`、`Nostalgic`）。
2. **單筆條目內容結構**（以實測 `Aerial Shot`、`Close-Up`、`Three-Point Lighting` 為例）：
   - 條目視窗提供 `When to Use`、`Best Practices`（3 點）、`Prompt Template`（一鍵複製，統一預留 `[Subject]` 佔位符），獨立全頁指南（`/cinematique/<slug>`）另附 `Directing the AI`、`Common mistakes`（01–03）與 StudioBinder 參考連結。
   - **Prompt 寫法特徵**：結合「景別／機位＋時間與光比＋具體攝影機與鏡頭型號＋底片色調科學」，例如：
     - *Aerial Shot*：`...ARRI Alexa 65 with Hasselblad glass, 8K resolution, Kodak Vision3 250D color science, subtle atmospheric haze...`
     - *Close-Up*：`...shallow depth of field with background dissolving into creamy bokeh, warm sidelight from a single source, shot on Cooke S4 75mm at T2, Kodak Vision3 500T color science`
     - *Three-Point Lighting*：`...key light at 45 degrees... soft fill light... warm-toned backlight rimming the edges... shot on medium format with an 80mm portrait lens at f/2.8, Kodak Portra color science...`

---

## 二、報導漏載事實與使用邊界

- **源頭與商業模式（`2026-11-26` 瀏覽觀察紀錄）**：`2026-11-26` 互動檢視時紀錄頁面標註 `All images and videos generated with Grok Imagine — Built on grokfilm.app by Tetsuo Corp — remixed & expanded by VVSVS`（`2026-11-28` 審查時靜態抓取未重現此段標語，未留存當日 HTML 快照，故標明為當時觀察紀錄）；站內同時穿插 `$29` `Cinematique Ebook`（387 頁 PDF + 41 支參考短片）、`$250` `World Building Academy` 與 `Flora` 推廣連結。
- **授權與可程式化取得性邊界**：`2026-11-26` 觀察時 FAQ 曾出現「open source」與允許商業專案免費使用 Prompt 範本之字樣（同屬當時觀察、未附正式開源授權條款網址；注意「免費使用文字範本」不等同具備標準開源授權如 MIT/CC）；在本次檢視的公開頁面範圍內，未見開源授權識別碼、GitHub 倉庫、REST API 或 JSON 批次匯出入口（後端／前端資料完整部署結構未另行剖析原始碼或封包）。

---

## 三、評估與歸檔結論

- **參考價值**：在調校 Midjourney、Runway、Veo、Kling 或 Grok Imagine 時，可取用其 **攝影機型號 + 鏡頭光圈 + 底片色調（Kodak Vision3 / Portra）+ 具體光位角度** 的組合詞彙作為具體描述攝影意圖的參考起點（是否實際改善跨模型生成穩定性尚未經比較實測）。
- **任務評估**：純外部靜態瀏覽型參考詞庫，無須於 `ai-inbox` 建立實作任務，狀態設為 `archived`。
