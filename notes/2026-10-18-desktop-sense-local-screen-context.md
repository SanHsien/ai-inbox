---
id: 2026-10-18-desktop-sense-local-screen-context
title: "desktop-sense：為 Coding Agent 賦予本機螢幕即時視覺感知（Local-First Screen Context）與嚴格隱私防護架構解構"
source_url: "https://github.com/angletech2026-arch/desktop-sense"
source_platform: "GitHub"
author: "angletech2026-arch"
analyzed_at: 2026-10-18
analyzed_by: "Antigravity"
status: done
cluster: "3"
cluster_role: "螢幕感知與瀏覽器代理"
short_title: "desktop-sense 本機螢幕上下文"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 1
source_replies: 0
tags:
  - desktop-sense
  - local-first
  - screen-context
  - claude-code
  - codex-cli
  - gemini-cli
  - ocr-vision
  - privacy-security
  - prompt-injection-defense
revised_at: "2026-12-19"
revised_by: "codex/gpt-6.1-sol@01a28ce6-7e7b-7f53-adfd-f281e8e0082f"
---

# desktop-sense：為 Coding Agent 賦予本機螢幕即時視覺感知（Local-First Screen Context）與嚴格隱私防護架構解構

- **來源連結**：[angletech2026-arch/desktop-sense (GitHub)](https://github.com/angletech2026-arch/desktop-sense)
- **開源授權**：MIT License
- **分析日期**：`2026-10-18`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-17-claude-mem-autocompact-context.md`](./2026-10-17-claude-mem-autocompact-context.md)（上下文與記憶管理）
  - [`notes/2026-10-17-claude-plugins-official-directory.md`](./2026-10-17-claude-plugins-official-directory.md)（Claude Code Hook 機制）
  - [`notes/2026-10-17-cross-cli-subagent-orchestration-space-bunny.md`](./2026-10-17-cross-cli-subagent-orchestration-space-bunny.md)（跨 CLI 工具鏈編排）

---

## 0. 原始資料盤點

> 2026-11-16 重審：來源是 GitHub repo，重讀了 README 全文（含「安全模型與限制」「費用」兩段）、README 唯一一張圖，並查了 issue。本篇沒有對應的社群貼文。
> 2026-11-17 補讀：示範動圖直接打開，分 4 個時間點看完三個步驟；重查 GitHub API，issue 仍是 0 則。

- **作者圖片**（1 張動圖）：
  - 圖 1（示範動圖）：分步驟展示流程。第一步是終端裡 `tsc` 建置失敗、出現一個 TypeScript 型別錯誤；圖說寫的後續是 desktop-sense 從畫面認出錯誤，使用者直接問 Claude Code「為什麼失敗」就得到回答，不用截圖或貼上。2026-11-16 只看了第一個畫面與圖說。2026-11-17 補看完：第二步標題是「desktop-sense 在你的畫面上認出錯誤」，終端機停在那個型別錯誤，隨後右下角跳出一則桌面通知；第三步標題是「問 Claude Code，不用截圖、不用貼上」，畫面分成左右兩半，右邊的 Claude Code 被問「為什麼失敗」後先讀了一個檔案，再回答錯誤原因（程式讀了型別上不存在的欄位）、指出正確欄位在哪、給出要改的那一行，最後問要不要動手修改。整支動圖是作者自製的示範，流程與圖說、README 的描述一致。
- **作者留言補充**：無（repo 沒有 Discussions，issue 數為 0）。
- **網友留言重點**：無。2026-11-16 查 GitHub API：18 顆星、2 個 fork、0 則 issue，最後推送 2026-10-12。**這是很小、幾乎沒有外部使用回報的個人專案**，本筆記的功能描述全部來自作者自己的 README，沒有第三方驗證。
- **對分析的影響**：
  - **修正 1.3 第 1 點「完全不與第三方遠端連線」**：**預設的背景分析會把最新一張截圖與去識別化的 OCR 文字，透過使用者自己的 `claude` CLI 送到雲端模型**；自動研究會把錯誤訊息那一行送去網路搜尋。改用本機分析後端會自動停用研究；關閉 `analyzer.enabled`、`research.enabled` 則只停掉這兩條路徑，Hook 上下文仍會進入代理對話。若代理使用雲端後端，上下文及其讀取的截圖仍可能外送，不能據此保證畫面完全不離開本機。依據：[官方隱私說明](https://github.com/angletech2026-arch/desktop-sense#privacy-local-first)、[全本機模式的代理資料流界線](https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio)。
  - **修正 1.2 B 的模型與費用**：README 只寫 Haiku（沒寫版本號），每次約 0.002 美元、每小時上限 12 次；自動研究用的是 **Sonnet 加網路搜尋**，每天上限 8 次、每次上限 0.50 美元。原稿寫「Claude 3.5 Haiku」且沒提 Sonnet 與費用上限，已改寫。
  - **補上作者自己列的四項安全限制**（原稿只寫優點）：提示詞注入只能降低、不能消除；`data/` 沒有加密，同帳號下的惡意程式讀得到，而且 agent 自己的對話紀錄也會留下注入過的畫面內容；敏感視窗與金鑰偵測都是盡力而為（靠標題關鍵字與 OCR 辨識正確）；它不會執行指令也不改權限。已加在 1.3 末尾。
  - 2026-11-17 補看動圖沒有新事實，只多確認一點：示範裡有桌面通知，代表背景分析真的在跑（也就是預設會把畫面內容送去雲端模型分析的那條路徑）。正文不用改。
  - 這些更正讓 `T-20261018-05`「不做」的理由更充分（預設會把截圖送上雲端、專案幾乎沒有外部驗證）。`T-20261018-06` 蒸餾出的規範仍須區分本機分析與代理外送，且不可把條件式隔離措施寫成絕對保證。

---

## 1. 核心內容摘要與技術深挖

### 1.1 核心痛點：終結「截圖 → 複製報錯 → 貼給 AI → 解釋上下文」的摩擦力
在當前 CLI Coding Agent（Claude Code、Codex CLI、Gemini CLI 等）的開發工作流中，當前端網頁報錯、後端編譯失敗、瀏覽器 DevTools 出現 Warning 或本機 Docker/DB 崩潰時，開發者被迫手動截圖、選取錯誤文字、切換終端、貼入對話並附帶文字說明「我現在正在看 Chrome 的 Deploy Log」。

`desktop-sense` 是一個常駐於本機系統（Windows 10/11 原生支援，macOS 測試版）的輕量級守護程序（Daemon），透過 **CLI Hook（如 `UserPromptSubmit` / `BeforeAgent`）**，在使用者發送每則對話時，**自動附帶結構化螢幕即時上下文（Active Window、20 分鐘時間軸、報錯 OCR 文字、最新截圖路徑）**，讓 AI Agent 自然感知開發者眼前的畫面。

```text
┌────────────────────────────────────────────────────────────────────────┐
│             desktop-sense 本機多模態螢幕感知與隱私架構                 │
└────────────────────────────────────────────────────────────────────────┘

 [ 開發者螢幕活動 (VS Code, Chrome DevTools, Terminal, Docker Desktop) ]
                                 │
                                 ▼ (前景輪詢 1 秒；擷取檢查 3 秒，依停留與畫面變化篩選)
 ┌───────────────────────────────────────────────────────────────────────┐
 │ 本地守護進程 (desktop-sense daemon / ds.py)                           │
 │ ├─ 1. 隱私前置攔截 (Sensitive Window Filter)                         │
 │ │     • 密碼管理器、網銀、無痕視窗、.env、憑證 → 僅記錄 App 名，零截圖  │
 │ ├─ 2. 本地 OCR 與金鑰掃描 (Local OCR & Secret Dropper)                │
 │ │     • 偵測到 API Key / 密碼 / 身分證字號 → 徹底丟棄整張截圖 (Drop)  │
 │ ├─ 3. 錯誤雷達 (Error Radar)                                          │
 │ │     • 偵測 Traceback, npm ERR!, TS Error → 觸發背景除錯分析與通知   │
 │ ├─ 4. 自動研究 (Auto-Research)                                        │
 │ │     • 連續兩次遭遇相同錯誤 → 自動搜尋 GitHub Issues / Stack Overflow│
 │ └─ 5. 增量上下文壓縮 (Delta Context Engine)                           │
 │       • 首則訊息 300~1,500 Tokens，後續僅發送 Diff (< 200 Tokens)     │
 └──────────────────────────────────┬────────────────────────────────────┘
                                    │
           ┌────────────────────────┴────────────────────────┐
           ▼ (Prompt Hook 注入)                              ▼ (CLI / Skill 查詢)
 ┌──────────────────────────────────────┐          ┌───────────────────────────┐
 │ CLI Coding Agent (跨工具鏈整合)      │          │ 本機控制與監控            │
 │ ├─ Claude Code (UserPromptSubmit)    │          │ ├─ ds now / ds recent     │
 │ ├─ Codex CLI (UserPromptSubmit)      │          │ ├─ ds stream (即時事件流)  │
 │ ├─ Gemini CLI (BeforeAgent)          │          │ ├─ ds pause 30 (暫停錄製) │
 │ └─ Muse Code / Grok Bot (/desk)      │          │ └─ /desk Skill (隨選調閱) │
 └──────────────────────────────────────┘          └───────────────────────────┘
```

擷取與分析是兩個階段：預設每秒輪詢前景視窗、每 3 秒檢查擷取，須停留至少 1.5 秒，並依首次擷取、畫面變化與間隔條件決定是否保留畫面；不是每次檢查都儲存截圖。背景分析才是在使用者活躍時預設每 20 分鐘觸發，另可由 OCR 偵測到的錯誤觸發，仍受防抖與用量上限限制，不保證即時。依據：[預設設定](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/config.py)、[擷取與分析排程](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/daemon.py)。

---

### 1.2 關鍵功能與工程架構深度拆解

#### A. 增量上下文壓縮（Token-thrifty Delta Context）
- 傳統將截圖或長螢幕日誌塞入 Context 會迅速消耗數千 Token 並擠佔上下文。
- `desktop-sense` 採用**增量演算法（Delta State）**：
  - 首次對話：注入完整的前 20 分鐘時間軸與當前視窗 OCR，消耗約 300～1,500 Tokens。
  - 後續對話：僅注入自上次 Prompt 以來的**視窗切換、新增的指令輸出或新增錯誤**，通常壓在 **200 Tokens 以下**。

#### B. 錯誤雷達與主動調查（Error Radar & Auto-Research）
1. **錯誤雷達（Error Radar）**：
   - 透過本機 OCR 即時掃描畫面中的常見錯誤特徵（`Traceback`、`npm ERR!`、`error TS...`、編譯崩潰等）。
   - 背景調用輕量模型（預設 Haiku，README 未寫版本號，每次約 0.002 美元、每小時上限 12 次；或本機 Ollama），產生修復建議並彈出 Windows 系統原生通知。
   - 防抖機制：相同錯誤 30 分鐘內最多分析 1 次，瀏覽器/影片中的錯誤每 30 分鐘最多 1 次。
2. **自動調研（Auto-Research）**：
   - 當終端或編輯器中**同一個錯誤連續出現兩次**，守護進程自動使用 Web 搜尋檢索 **GitHub Issues、Stack Overflow 與 Reddit**，在開發者提出問題前便已備妥最佳解答與參考連結。這一段用的是 Sonnet 加網路搜尋，每天上限 8 次、每次上限 0.50 美元。
   - 新開專案時，主動搜尋既有開源替代專案，避免重複造輪子。

#### C. 「觀看除錯」串流模式（Watch Me Mode）
- 提供 `ds stream` 命令，輸出單行結構化事件流。
- 可與 Claude Code 的 `Monitor` 工具或背景任務掛接，形成 AI 邊看畫面邊主動提供反饋的即時結對除錯（Pair Debugging）體驗。

---

### 1.3 隱私防護與安全防線（Local-First Privacy Architecture）

本工具在安全性與隱私架構上展現了極高的工程成熟度：

1. **零外部伺服器與全本地儲存（Zero Telemetry）**：
   - 程式本身不開設任何監聽 Port、不送遙測。但**預設的背景分析會把最新截圖與去識別化的 OCR 文字經由使用者自己的 `claude` CLI 送到雲端模型**，自動研究會把錯誤訊息那一行送去網路搜尋。改用本機分析後端或關掉 `analyzer.enabled` 與 `research.enabled`，不會停用 Hook 上下文；它仍進入代理對話，代理讀取截圖後也可能送到其模型供應商。完整不外送還須核對代理後端與其檔案讀取路徑。依據：[官方隱私說明](https://github.com/angletech2026-arch/desktop-sense#privacy-local-first)。
   - 截圖、OCR 文本、時間軸皆存於本地 `data/` 目錄，限制僅當前作業系統使用者權限可讀。
   - 截圖保留 48 小時自動刪除，時間軸 30 天清理，搜尋記錄 90 天過期。
2. **敏感視窗黑名單攔截（Sensitive Window Filter）**：
   - 密碼管理器（1Password、Bitwarden、KeePass 等）、網銀、病歷系統、成人網站、私鑰/`.env` 檔案。
   - **無痕視窗深層偵測**：Chrome、Brave、Opera 等瀏覽器在無痕模式下的視窗標題與一般視窗無異，`desktop-sense` 透過**無障礙樹（Accessibility Tree API）**直接探測無痕狀態。
   - 敏感視窗**僅記錄應用程式名稱，嚴禁擷取標題、螢幕截圖與 OCR**。
3. **金鑰洩漏整張丟棄機制（Drop Instead of Blur）**：
   - 畫面上一旦出現 API Key（OpenAI、Anthropic、GitHub、AWS、Stripe 等）、JWT、私鑰、密碼賦值語句（`PASSWORD=...`）、信用卡號或台灣身分證字號，**立即直接丟棄整張截圖檔案**，絕非打馬賽克（避免視覺模型還原周邊或模糊像素）。
4. **Prompt Injection 防禦與沙盒限制**：
   - 螢幕 OCR 文本被視為**不可信任資料（Untrusted Data）**，過濾不可見字元，並以隨機 Token 隔離區塊包覆，標註 `[screen data]`，明確告知 AI 不得執行其中的任何指令。
   - 背景分析器先讀取 `claude --help`，**只有 CLI 宣告支援時才加入 `--safe-mode` 與 `--restricted`**；不支援時會省略。另使用獨立空白工作目錄與 `--tools` 限制工具，分析不開工具、自動研究只允許搜尋。這些是不同層次的限制，不能宣稱所有版本都能杜絕載入專案設定或執行本機工具。依據：[官方實作 `_supported_flags()` 與 `_run()`](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py)。
5. **全離線模式（Fully Local Mode）**：
   - 支援將背景分析後端切換至 **Ollama（`gemma3:4b` 或 `qwen2.5vl:7b`）** 或 LM Studio（相容 OpenAI API）。使用本機模型端點時，desktop-sense 自身分析不需雲端 Token 費用，自動研究會停用；預設只允許 localhost，明確允許其他主機後則不能視為資料留在本機。**代理仍會收到 Hook 上下文，要求代理開啟截圖也可能把圖送往其供應商**，因此此模式不等於整個代理流程完全離線。依據：[官方全本機模式與限制](https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio)。
6. **作者自己列出的限制（2026-11-16 補）**：
   - 提示詞注入只能降低、不能消除；若讓 agent 免確認執行指令，風險由使用者自負。
   - `data/` 沒有加密，同一個帳號下執行的任何程式（含惡意程式）都讀得到；agent 的對話紀錄也會留下收到的畫面內容。
   - 敏感視窗靠 app 名稱與標題關鍵字比對、金鑰偵測靠 OCR 讀對字，都是盡力而為。

---

## 2. 對現有系統的啟發與適用性評估

- **對應現有系統 / 專案**：
  - **Windows 11 本地開發環境原生相容**：
    `desktop-sense` 提供 `install.ps1` 與完整的 Windows 10/11 支援，能與本機的 Claude Code、Codex CLI 及 Gemini CLI 無縫整合。
  - **解決多代理 / CLI 盲區**：
    本專案在 `notes/2026-10-17-cross-cli-subagent-orchestration-space-bunny.md` 規劃了跨 CLI 外包協同。然而 CLI 代理最大的盲點是看不見 GUI（瀏覽器 Console、Figma、編譯錯誤視窗）。`desktop-sense` 是串聯終端與視窗環境的最後一哩路。
  - **全域安全與防護規範**：
    其「發現金鑰整張截圖直接 Drop」與「無障礙樹檢查無痕視窗」的防護思維，極具借鑑價值，可直接吸納入全域安全性驗證規範。

- **落差與採納判斷**：
  - **高度推薦採納**：
    1. 在本機環境測試安裝與 Hook 掛接，評估其對日常 CLI Coding 的輔助效果。
    2. 吸收其本機 OCR 敏感資訊防護邏輯，確保截圖資料不外洩。

---

## 3. 詳盡待辦事項拆解（Action Items）

> ⚠️ 狀態變更時，請同步更新根目錄 [`README.md`](../README.md) 的總表。

- [ ] **`T-20261018-05`**｜**[優先級：低]** 在 Windows 11 本地測試 `desktop-sense` 守護程序與 Claude Code / Codex CLI / Gemini CLI Hook 整合
  - **目標範圍**：本地開發環境與 Coding Agent 工具鏈基礎設施
  - **狀態**：⚪ 不做（常駐截圖守護程式並掛進所有 CLI hook，隱私風險高；看畫面需求已由 computer-use 與瀏覽器工具滿足）
  - **具體實作步驟**：
    1. 研讀 `angletech2026-arch/desktop-sense` 原始碼架構（`ds.py`、`install.ps1`、`dsense/`）。
    2. 在 Windows 11 本地評估安裝 `desktop-sense` 守護進程，檢驗其 `ds status` 與 `install.ps1` 對本地環境變數和 Hook 的修改範圍。
    3. 實測 Claude Code（`UserPromptSubmit`）與 Codex CLI 下的 Context 自動附加效果，記錄首則與增量訊息的 Token 消耗及端到端延遲。
    4. 驗證背景分析器（Haiku / Ollama Qwen2.5-VL）在終端編譯報錯時的自動修復建議通知表現。
  - **驗收標準（DoD）**：在 Windows 11 本地成功跑通 `desktop-sense`，確認終端報錯時能自動抓取螢幕內容給 Claude Code，且 `ds status` 顯示守護程序健康運作。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [x] **`T-20261018-06`**｜**[優先級：低]** 評估將 `desktop-sense` 隱私防線（敏感視窗黑名單、API Key 丟棄、截圖生命週期）蒸餾為本地多模態 Agent 視覺安全規範
  - **目標範圍**：全域安全規範與視覺/截圖防護協定
  - **覆核退回（2026-10-26）**：規範文件已完成，但 DoD 的「確保任何牽涉本機畫面擷取的 Agent 流程均遵循」原本完全沒有落地（沒有任何規則引用），所謂「單元驗證測試套件」只是呼叫了未定義函式的範例碼，正則也有錯（漏抓 `github_pat_`、`sk-ant-` 被 `sk-` 吃掉、連線字串少抓含 s 的帳號、`clinic` 與 `.pem` 誤擋一般網頁）。覆核已補：可執行的參考實作 `tools/screen_privacy.py` 與 50 項測試 `tests/test_screen_privacy.py`、修正正則並把身分證與卡號改為丟棄整張圖、在本 repo `AGENTS.md` 第 4 節與 Claude 全域路由表加入引用。**剩下要做**：在 `SanHsien/agent-assets`（私有） 的跨 AI 共用規則加入同樣的引用，讓 Antigravity、Codex 等在其他專案也會遵循（待維護者同意後執行）。
  - **重新評估（2026-10-25）**：原關閉理由「沿用現有 computer-use 遮罩機制」不成立——computer-use 只有逐 app 分級授權，沒有遮罩或金鑰偵測；repo 內也沒有截圖隱私規範。各 Agent 已大量用截圖與錄影當驗收證據（瀏覽器截圖、Playwright 錄影、`docs/evidence/`），這份規範不需安裝 desktop-sense，只蒸餾規則成文件，改為要做。不做常駐守護程式（T-20261018-05 維持不做）。
  - **具體實作步驟**：
    1. 分析 `desktop-sense` 的敏感視窗正則庫（涵蓋中英法德西日韓等語系之金融、密碼、無痕關鍵字）與無障礙樹（Accessibility Tree）偵測邏輯。
    2. 萃取其 API Key 與機密憑證正則過濾規則（OpenAI, GitHub, AWS, Stripe, JWT 等），建立「偵測到金鑰立即 Drop 截圖」的通用防護模組。
    3. 整理為可複用的「多模態 Coding Agent 螢幕截圖與 OCR 隱私安全檢驗手冊」。
  - **驗收標準（DoD）**：產出結構化隱私檢驗規範文件（docs/multimodal-screen-privacy-spec.md），並確保任何牽涉本機畫面擷取的 Agent 流程均遵循「敏感跳過、洩鑰即丟、嚴格時限」的資料保護標準。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：規範 docs/multimodal-screen-privacy-spec.md 加上可執行參考實作 tools/screen_privacy.py（56 項測試 tests/test_screen_privacy.py，含覆核兩輪找到的漏抓與誤判回歸測試，CI 於 Ubuntu 與 Windows 通過）。落地於三處：本 repo AGENTS.md 第 4 節第 4 點；Claude 全域 ~/.claude/AGENTS.md 路由表；跨 AI 共用規則 `SanHsien/agent-assets`（私有） rules/GLOBAL_RULES.md 第 12 條（commit 6327397，CI 通過；Codex 與 Gemini/Antigravity 的全域指令檔經 agent-assets-ssot 引用段讀取該規則）。 **搬移註記（2026-11-14）**：工具與測試已移至 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks)（保留 git 歷史）。

---
