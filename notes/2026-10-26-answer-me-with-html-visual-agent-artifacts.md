---
id: 2026-10-26-answer-me-with-html-visual-agent-artifacts
title: "answer-me-with-html 深度評估：AI Agent 視覺化工件輸出與 8x Token 節流工程實踐"
source_url: "https://www.threads.com/@solution.share1025/post/De6wQbAGQl2"
source_platform: "Threads"
author: "solution.share (@solution.share1025)"
written_by: "codex/gpt-6.2-sol@01a281ea-1172-7c23-9f97-9699a6410cff"
revised_at: 2026-12-17
analyzed_at: 2026-10-26
analyzed_by: "Antigravity"
status: done
cluster: "2"
cluster_role: "視覺工件與互動 UI"
short_title: "answer-me-with-html 視覺工件"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 4
source_replies: 1
tags:
  - generative-ui
  - visual-artifacts
  - agent-skills
  - token-optimization
  - asd-ste100
  - cli-toolchain
---

# answer-me-with-html 深度評估：AI Agent 視覺化工件輸出與 8x Token 節流工程實踐

- **來源貼文**：[Threads 貼文原址（solution.share）](https://www.threads.com/@solution.share1025/post/De6wQbAGQl2) ｜ [分享短鏈](https://www.threads.com/share/BAvx9SjLlu/)
- **官方開源專案**：[`QingYunA/answer-me-with-html`](https://github.com/QingYunA/answer-me-with-html)
- **分析主題**：AI Agent 結構化回答視覺化、單頁離線 HTML 工件、確定性版面計算與 8x Token 節省
- **分析日期**：`2026-10-26`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-18-target-story-generative-ui-editor.md`](./2026-10-18-target-story-generative-ui-editor.md)（Generative UI 互動產品設計與狀態管理）
  - [`notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md`](./2026-10-26-llm-burn-rate-cache-routing-benchmark.md)（模型燒額率評估與 Token 消耗節流）

---

## 0. 原始資料盤點

> 2026-11-16 重審：未登入瀏覽器讀 Threads 貼文（文字、1 張作者圖、可見留言 1 則／貼文顯示 2 則），另看上游 README 的 3 張示意圖與 issue／PR 清單。
>
> 2026-11-17 補讀：登入後重開貼文，分別用「熱門」「最新」排序並捲到底，也點進作者那則留言看底下的回覆。

- **作者圖片**：
  - 貼文圖 1：套版產生的專案資訊卡，列出 repo 名稱、語言 JavaScript、4,376 星、建立日 2026-10-02，以及三條通用賣點（開箱即用、免費開源、JavaScript 打造），多行文字被截斷。圖上沒有任何實測畫面或數據。
  - 上游 README 圖 `text-vs-page`：同一題（TCP 三向交握）純文字回答與單頁 HTML 的並排對照。
  - 上游 README 圖 `plain-vs-skill`：直接請模型寫 HTML（9,551 輸出 token、57 秒）對上用 Skill（999 輸出 token、11 秒）的單次對照。
  - 上游 README 圖 `ste100`：一張以 ASD-STE100 為主題的範例頁（文件結構、句子改寫前後、核可動詞表），是成品展示，不是功能說明。
- **作者留言補充**：第 1 則留言放 GitHub 連結、領域、語言與星數，沒有額外技術內容。
- **網友留言重點**：可見留言只有作者自己那 1 則；沒有網友實測或反駁。2026-11-17 登入後確認：兩種排序下都只有這 1 則，作者留言底下的回覆區是空的。貼文計數寫 2，差的 1 則登入後平台也不顯示，能讀的都讀完了。
- **對分析的影響**：
  - 貼文的「阿達實測 3 大亮點」沒有實測依據：圖是套版卡片、文字是 README 的改寫，同帳號其他貼文還留著沒填完的範本字樣，研判是自動產生的推薦帳號。1.1 已改標為「貼文整理」，不再當成實測。
  - 「本機零依賴」不精確：上游 README 寫明需要 Node.js 20 以上（不用 `npm install`、不用伺服器）。1.1 第 3 點已補上。
  - 2.2 第 1 點的數字改用上游 README 的基準：手寫 HTML 平均 4,893 token、草稿平均 612 token（約 1/8），時間 31 秒降到 12 秒；README 同時寫明整體帳單只降約 15%，因為每輪還是要讀系統提示與對話。原筆記寫的「4,000+ 降到 500 以內、省 87%」沒有出處，已更正。
  - 星數：貼文當時 4,376，2026-11-16 查為 6,359。
  - 已完成任務不受影響（`T-20261026-06` 的證據本來就把上游 8x 標為作者宣稱並自行實測）。
  - 2026-11-17 登入補讀沒有讀到新留言，分析不變。

---

## 1. 核心內容摘要與專案背景（Key Insights）

社群作者阿達（solution.share）推薦了 GitHub 熱門開源神器 **`answer-me-with-html`**（由開發者 QingYunA 開源），該專案上線後迅速獲得社群高度關注，直擊現代 AI Coding Agent 與命令列代理工具的普遍痛點：**「終端文字牆難以吸收」** 與 **「模型手刻龐大 HTML/SVG 嚴重浪費 Token 且易破版」**。

### 1.1 社群貼文列的 3 個亮點（貼文整理，非實測；見第 0 節）
1. **單頁網頁直覺排版**：將複雜系統架構、比較表格、時序流程與程式碼整合為單頁立體視覺化 HTML，點開即讀，閱讀體驗大幅優於冗長純文字。
2. **支援主流 Agent 技能（Agent Skill）**：封裝為標準 Agent Skill 結構，支援 Claude Code、Codex CLI、Cursor 等主流 AI 代理工具，支援社群一鍵掛載調用。
3. **本機零依賴秒開**：產出純靜態、自包含（Self-contained）的 HTML 檔案，無需本機啟動前端伺服器或資料庫環境，離線亦可直接使用瀏覽器開啟。但渲染用的 CLI 需要 Node.js 20 以上（上游 README），並非完全零依賴。

---

## 2. 深入技術拆解與架構原理（Deep Dive）

傳統 AI 代理人在回答複雜工程問題時，通常有兩種常見極端：
- **極端 A：輸出純文字 Markdown 牆**。長達數千行的技術評估與表格塞在對話視窗中，人類工程師需耗費大量心力滾動閱讀，容易迷失架構全貌。
- **極端 B：要求 LLM 直接手寫完整 HTML/SVG**。LLM 必須逐字輸出龐大的 CSS 樣式、DOM 節點與 SVG 座標（`path`, `cx`, `cy`）。這會導致三大硬傷：
  1. **Token 消耗極端暴增**：產生一個完整的儀表板需消耗 3,000 ~ 6,000 輸出 Token，極易觸發 Context 截斷與配額耗盡。
  2. **生成速度遲緩**：每秒 Token 生成速度受限，使用者需要等待漫長時間。
  3. **座標幻覺與破圖**：LLM 缺乏真正的空間感知能力，手寫 SVG 座標極易產生文字重疊、箭頭錯位或邊界溢出。

`answer-me-with-html` 提出了一種極為優雅的解法：**「語意草稿與確定性渲染分離架構」（Semantic Draft & Deterministic Rendering Separation）**。

### 2.1 雙層管線架構（Two-Stage Pipeline）

```text
┌────────────────────────────────────────────────────────────────────────┐
│             answer-me-with-html 雙層渲染管線架構                       │
└────────────────────────────────────────────────────────────────────────┘

  [ 使用者提問 ]
       │
       ▼
 ┌─────────────┐
 │  AI Agent   │ (如 Claude Code, Codex, Antigravity)
 └──────┬──────┘
        │ 僅需輸出語意化 Markdown Draft (約 300~600 Tokens，8x 節省)
        ▼
 ┌──────────────────────────────────────────────────┐
 │ Markdown Draft (語意結構草稿)                    │
 │ 包含：架構節點、依賴關係、對比矩陣、受控核心結論 │
 └──────┬───────────────────────────────────────────┘
        │
        ▼ 呼叫本機零依賴 CLI 渲染器 (am render / scripts/am.mjs)
 ┌──────────────────────────────────────────────────┐
 │ 本機確定性編譯器 (Deterministic Renderer)        │
 │ 1. 解析 Markdown 抽象語法樹 (AST)                │
 │ 2. 確定性網格排版計算 (精準計算 Box 與箭頭座標)  │
 │ 3. 注入響應式現代 CSS 樣式系統 (深色/淺色主題)  │
 │ 4. 檢查部分 STE 寫作規則 (預設警告)             │
 │ 5. 綁定互動式反饋迴圈 (Annotation & Options)    │
 └──────┬───────────────────────────────────────────┘
        │ 毫秒級本機編譯完成
        ▼
 ┌──────────────────────────────────────────────────┐
 │ 單頁自包含 HTML 工件 (Visual Artifact .html)     │
 │ 零外部伺服器依賴、點開即讀、可互動反饋至對話     │
 └──────────────────────────────────────────────────┘
```

### 2.2 核心技術特性解析

1. **8x Token 節省效益（Token Efficiency）**：
   LLM 不再編寫冗長的 `<div style="...">` 或 `<svg viewBox="...">`，僅以精簡 Markdown 標註結構資訊。依上游 README 的基準（9 頁、Claude Sonnet 5.5），手寫 HTML 平均 4,893 token，改寫草稿平均 612 token（約 1/8），時間中位數由 31 秒降到 12 秒；但整體帳單只降約 15%，因為每輪仍要讀系統提示與對話。這是作者自己的量測，不是貼文作者的實測。
2. **確定性佈局引擎（Deterministic Layout Engine）**：
   節點座標、對齊網格、折線連接器（Orthogonal Connectors）全部交由確定性的演算法腳本計算，杜絕 LLM 空間推理誤差帶來的破版。
3. **ASD-STE100 受控語言規範整合**：
   草稿處理只檢查部分改編自 ASD-STE100、可機械判定的規則，例如句長、冗詞與被動語態。預設只警告；嚴格模式可拒絕不合格草稿，不會自動刪改文字，也不保證術語一致或語意無歧義。出處：[官方寫作檢查說明](https://github.com/QingYunA/answer-me-with-html#the-ste-writing-check)。
4. **互動式反饋迴圈（Interactive Artifact Feedback Loop）**：
   生成的 HTML 頁面不是死板的圖片，而是具備互動表單、開關切換與標註備忘的輕量 Web 應用。使用者可以在瀏覽器中點選架構決策或勾選選項，點擊「複製反饋」，即可將精確的決策上下文貼回 Agent 對話中。

---

## 3. 本地化評估與採用決策（Adoption Decision）

- **採納評估**：
  1. **工件產出範式升級（Artifacts Generation Protocol）**：
     在 Antigravity、Claude Code 與 Codex 產出複雜架構比較、重構提案或系統規格時，全面採用「輕量 Markdown 草稿 + 本機腳本渲染為 HTML 工件」之模式。既滿足立體視覺化閱讀需求，又徹底防範 Token 浪費與模型截斷。
  2. **結合既有 `token-optimizer` 與 `generative_ui`**：
     將該專案的精神融入本機現有工作流，建立適用於 Windows 11 本地環境的單檔式工件生成工具（如 Python / Node.js 雙引擎實現）。
  3. **互動決策卡（Interactive Decision Cards）**：
     在需要使用者決策的多架構比選場景中，提供可勾選與匯出決策字串的單頁 HTML 範本，提升人機協作效率。

- **不採納評估**：
  - 不強制所有文字回答皆以 HTML 呈現：對於簡短單步解答或命令列即時資訊，依然保持原生終端文字與精簡輸出風格（Concise output style），避免過度工件化（Over-artifacting）增加使用者的認知負擔。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261026-06`**｜**[優先級：高]** 撰寫「AI Agent 視覺化工件輸出規範與 8x Token 節流工程指引」收錄於 `docs/visual-agent-artifacts-engineering-spec.md`
  - **目標範圍**：`docs/visual-agent-artifacts-engineering-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 詳述傳統 LLM 手寫 HTML/SVG 的三大痛點（Token 暴增、生成延遲、座標空間幻覺）。
    2. 定義「語意草稿與確定性渲染分離」協定標準（Markdown Draft 語法格式、元件標記規範）。
    3. 整合 ASD-STE100 受控語言原則，制定簡明、低歧義的技術文本撰寫規則。
    4. 設計可由瀏覽器直接回傳決策字串至 Agent 對話的互動表單模式。
  - **驗收標準（DoD）**：產出 `docs/visual-agent-artifacts-engineering-spec.md`，內含架構原理、Draft 語法規格、8x Token 節流實測數據與互動回饋機制；以 `Test-Path docs/visual-agent-artifacts-engineering-spec.md` 驗證存在。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：docs/visual-agent-artifacts-engineering-spec.md（326 行）：架構原理、Draft 語法規格、互動回饋機制；第 5 節實測草稿比手寫精簡 HTML 小 3.4～3.9 倍、比手寫完整 HTML 小 7.4～8.9 倍（上游 8x 標為作者宣稱）。獨立驗收（fresh-context 審查員，2026-10-26）通過；審查抓到第 5.3 節 MD5 無法重現，已重算更正為 f0781d51bcf3c660dc6ed9cb676ebd47（連跑兩次一致）。

- [x] **`T-20261026-07`**｜**[優先級：中]** 實作 `tools/render_artifact_html.py` 確定性工件渲染工具與單元測試
  - **目標範圍**：`tools/render_artifact_html.py` 與 `tests/test_render_artifact_html.py`
  - **具體做法**：
    1. 實作以純 Python 標準庫為基礎的單檔式 Markdown Draft 編譯工具，無需外部伺服器依賴。
    2. 支援將標準 Markdown 語法（標題、程式碼區塊、對比表格、清單）與結構標記編譯為自包含、現代深色質感的 HTML 頁面。
    3. 內嵌互動式「決策勾選與反饋複製」按鈕，點擊後自動將選取的決策結果複製至剪貼簿。
    4. 撰寫完整的單元測試覆蓋編譯功能、表格處理與自包含 HTML 結構完整性。
  - **驗收標準（DoD）**：產出 `tools/render_artifact_html.py` 與 `tests/test_render_artifact_html.py`，通過 `python -m unittest discover -s tests -p "test_render_artifact_html.py"`。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：tools/render_artifact_html.py＋tests/test_render_artifact_html.py：18 tests OK，含 14 個 XSS 插入點、HTMLParser 結構檢查、輸出確定性。限制：剪貼簿按鈕未在瀏覽器實測，文件已註明。獨立驗收（fresh-context 審查員，2026-10-26）通過。

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **視覺化與 Generative UI 相關**：
  - [靶心人故事編輯器：Generative UI 互動產品設計](./2026-10-18-target-story-generative-ui-editor.md) ｜ 關聯任務：`T-20261018-03`、`T-20261018-04`
- **模型調度與 Token 節流相關**：
  - [LLM 燒額率與快取調度觀察（單一來源）](./2026-10-26-llm-burn-rate-cache-routing-benchmark.md) ｜ 關聯任務：`T-20261026-01`、`T-20261026-02`
- **Agent 原生擴充與生態相關**：
  - [Claude Code Mods 執行期架構與設定](./2026-10-18-claude-code-mods-self-extending-runtime.md) ｜ 關聯任務：`T-20261018-09`
