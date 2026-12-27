---
id: "2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog"
title: "社群原創盤點：Jev by TypeSafe AI 上線六天 1,528 專案生態——Agent 守門員、模型路由、瀏覽器自動化與分類判斷全景分析"
source_url: "https://www.facebook.com/ayue.liu/posts/pfbid0WvaxqhdYNyUP6oaqp7am2zthZAFoysMAxnYob12uniGxhLGC9i8NmTYf3V6K9cayl"
source_replies: 10
source_images: 0
source_platform: "Facebook"
author: "Liu A-Yue"
analyzed_at: "2026-11-22"
analyzed_by: "antigravity"
written_by: "antigravity/claude-opus-4.6@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-argon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini@88a0bc60-2711-4499-b5fd-829fab9292d8; codex/gpt-6.1-sol@01a20b8d-8bc2-7191-a7cc-7a104940ed47; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-neon@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a23d0d-dad4-7192-8417-b7a76261c29a; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-27"
revised_by: "codex/gpt-6@01a24595-db69-7382-b4ee-ea8e4308054a"
source_review: partial
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 10 則／平台顯示 20，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-23 以已登入瀏覽器找到原貼文（2026-09-21）：開頭與前 4 個專案已核對，其餘正文與留言區的專案清單沿用使用者提供的全文，未逐一比對。"
status: done
cluster: 3
cluster_role: "Jev六天開源生態"
short_title: "Jev六天開源生態盤點"
tags:
  - jev
  - typesafe-ai
  - agent-guardrails
  - model-routing
  - browser-automation
  - classification
  - mcp
  - open-source
---

# 社群原創盤點：Jev by TypeSafe AI 上線六天 1,528 專案生態——Agent 守門員、模型路由、瀏覽器自動化與分類判斷全景分析

- **來源**：[Liu A-Yue 原貼文](https://www.facebook.com/ayue.liu/posts/pfbid0WvaxqhdYNyUP6oaqp7am2zthZAFoysMAxnYob12uniGxhLGC9i8NmTYf3V6K9cayl)；建檔時由維護者提供全文（統計截止日為 `2026-09-21` 快照）
- **官方參考源**：[TypeSafe AI 官方更新紀錄 (`Changelog`)](https://docs.typesafe.ai/changelog)、[Choice 原語文件](https://docs.typesafe.ai/primitives/choice)、[圖片輸入文件 (`Images`)](https://docs.typesafe.ai/images)（2026-11-22 查核）
- **分析日期**：`2026-11-22`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-17-github-open-source-ai-toolkit-matrix.md`](./2026-10-17-github-open-source-ai-toolkit-matrix.md)（GitHub 開源 AI 工具矩陣：Jev 亞秒路由）
  - [`notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md`](./2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)（Claude Code 四級模型分工：Jev 快速決策角色）
  - [`notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md`](./2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)（Jev 作為「是/否、選哪個」決策 API 的執行期觸發機制）
  - [`notes/2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md`](./2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md)（Jev API 相容的零生成 System One 端點）
  - [`notes/2026-11-20-gemini-decision-1-decisions-api-eval.md`](./2026-11-20-gemini-decision-1-decisions-api-eval.md)（Google Decisions API 與 JevBench 基準）

> 2026-12-23 補來源：已找到[原貼文](https://www.facebook.com/ayue.liu/posts/pfbid0WvaxqhdYNyUP6oaqp7am2zthZAFoysMAxnYob12uniGxhLGC9i8NmTYf3V6K9cayl)（Liu A-Yue，2026-09-21，標題「上線六天，大家拿 Jev 做了什麼」）。1,528 為貼文的 2026-09-21 快照統計，未獨立重算。頁首 `source_review_note` 記載初次對照開頭與前 4 個專案。文末「補讀紀錄」記載後續讀完主文，未列第 5 個專案的逐項比對結果。先前把作者記成提供文字的維護者是錯的，已更正。

---

## 1. Jev 模型定位摘要（區分 2026-09 貼文快照與 2026-10+ 現行官方規格）

TypeSafe AI 於 `2026-09-15` 發布 Jev。以下將貼文所描述的 **2026-09 初版快照**與 **2026-11-22 查核之官方現行規格**明確分列：

- **非生成式判斷定位**：不生成自由文字，接收狀態與有界選項集，回傳選擇結果與校準後的信心機率。
- **判斷原語與輸入模態演進（歷史快照 vs. 現行規格）**：
  - **2026-09-21 貼文快照**：當時僅支援**純文字 / JSON 輸入**，並提供三種原語——[`Choice`](https://docs.typesafe.ai/primitives/choice)（單選分類，每題只選出一個選項並回傳各選項的機率，**每一道 `Choice` 題目最多 255 個選項**，同一請求可包含多道題目）、`Noul`（布林機率）、`Score`（量尺評分）。
  - **2026-10-14 官方更新後現行規格**：依 [官方更新紀錄 (`Changelog`)](https://docs.typesafe.ai/changelog) 與 [圖片文件](https://docs.typesafe.ai/images)，Jev 自 `2026-10-14` 起**已新增圖片輸入支援（目前仍標為實驗性 Experimental）以及第四種原語 `Box`（邊界框定位）**。因此「Jev 無法讀圖、只能純文字輸入」僅適用於 2026-09 貼文快照，不代表現行 Jev 規格。
- **延遲與計費**：原筆記所載延遲 70～500 ms 改列**來源未查證**，不視為已確認的官方宣稱；2026-11-24 核對[官方使用案例](https://docs.typesafe.ai/concepts/use-case-map)與[模型文件](https://docs.typesafe.ai/models)未找到此區間，使用案例頁目前描述約 150 ms（官方概述，未附此處量測條件、未獨立重測），兩者均不能當作端到端操作延遲。不逐字生成自由文字，計費上僅對 Input Token 收費、**Output Token 免費**（見[官方模型文件](https://docs.typesafe.ai/models)；OpenRouter 報價於 `@3three_AI` 長文引述 Jev 1.13 為輸入 `\$0.042 / 1M tokens`、輸出 `\$0`，未獨立重測；API 回應的 `usage.output_tokens` 欄位仍會回傳非零數值，如 [Choice 官方範例](https://docs.typesafe.ai/primitives/choice)為 `34`，不可宣稱回應用量欄位必為零）。
- **多語言與繁體中文能力狀態（歷史轉述 vs. 現行待測）**：
  - 貼文轉述 2026-09 初版說明稱「英文最準；中文、日文、韓文可用但精準度較低」（本次查核未在現行官方文件找到中、日、韓精準度排序頁）。
  - 依 [官方更新紀錄](https://docs.typesafe.ai/changelog)，官方僅確認 **`Jev 1.14` 改善了多語言支援（Improved multilingual support）**。這既不能證明中文限制已完全消失，也不足以將 9 月舊說法直接當作已確認的現行官方規格；**現行版本在繁體中文環境的實際準確率應列為【待實測】**。

---

## 2. 六日生態概觀：1,528 專案的結構化拆解（補齊 GitHub `owner/repo` 查核出處）

依貼文統計（截至 `2026-09-21` 快照，生態總數 1,528、清單收錄約 260、附數字約 40 屬貼文統計數字，未獨立重算），以下按貼文分類整理，並於 2026-11-22 透過 GitHub API 補齊可追溯之 `owner/repo` 網址與一手 README 方法核對（未在 GitHub 唯一確認對應 repo 者標為「貼文僅列名稱，未查證具體 repo」）：

### 2.1 內容過濾與雜訊清除

| 專案名稱與可追溯出處（2026-11-22 GitHub 查核） | 功能描述 | 實測數據與來源限制 |
| :--- | :--- | :--- |
| **[`valentynkit/jev-skip`](https://github.com/valentynkit/jev-skip)** | 讀 YouTube 字幕判斷業配並自動跳過 | 專案自述（23 支影片）：抓出 SponsorBlock 標註秒數之 77%，每支成本 ~\$0.0008，每小時誤跳 ~34 秒；作者註明為透過轉接服務測試，未以官方介面重測 |
| **[`kitze/unclutter`](https://github.com/kitze/unclutter)** | 判斷網頁區塊為雜訊並移除 | 無量化數據（專案 README 展示功能） |
| **Marcel Pociot X 資訊流過濾外掛**（2026-11-25 補充；[`marcelpociot/2100520134481735729`](https://x.com/marcelpociot/status/2100520134481735729)） | 接入 Jev 以自然語言規則過濾 X 平台不想看的貼文 | 開發者公開展示自述每則貼文平均判斷耗時約 **380 ms**（未唯一確認公開 GitHub 倉庫，未獨立重測） |
| **內容評分／AI 味檢測／few-shot 篩選**（2026-11-26 自 [`@3three_AI`](https://x.com/3three_AI/status/2102234751591653484) 併入） | Rob Hallam 貼文診斷（[`2100722975645598191`](https://x.com/robj3d3/status/2100722975645598191)）、Dan Willoughby「Sniff Test」AI 味 10 題逐段檢查（[`2100990605308441076`](https://x.com/DanRWilloughby/status/2100990605308441076)）、Paolo Rosson 16 則收藏 few-shot 分 `HIDE/SKIM/SAVE`（[`2100915304062710263`](https://x.com/redp314/status/2100915304062710263)） | 作者自述 Rob Hallam 1 秒可跑 61 題判斷、成本約 `\$0.0004`（基於 207 創作者 9,481 篇貼文，約 2/3 機率挑出較佳貼文；屬二手轉述，未獨立重測） |
| `sift`、`typesafe-adblock`、`jev_antispam_bot`、`youtube-sponsor-detection` | X 貼文六分類隱藏、網頁廣告判斷（作者自述好玩專案）、Telegram 防灌水、YouTube 業配偵測 | 貼文僅列名稱與用途描述，未附量化數據（同名通用詞或未唯一確認 repo，列為貼文二手轉述，【待實測】） |

### 2.2 信箱與文件分類

| 專案名稱與可追溯出處 | 功能描述 | 實測數據與架構細節核實 |
| :--- | :--- | :--- |
| **[`fazlerocks/jevmail`](https://github.com/fazlerocks/jevmail)** | Gmail 五分類（需回覆/通知/促銷/推銷/垃圾），只讀不刪、本機執行 | 無量化準確率數據 |
| **[`kyotofin/tax-doc-classifier`](https://github.com/kyotofin/tax-doc-classifier)** | 美國報稅文件逐頁辨識 261 種表單 | 專案自述：753 頁空白官方表單測試零分錯（~5% 把握偏低）；每頁 ~\$0.001（未獨立重測）。**架構核實（[`#how-it-works`](https://github.com/kyotofin/tax-doc-classifier#how-it-works)）**：採兩階段分層請求——第一層先區分 7 種頁面類型與 230 個表單選項加 `not_in_this_list`，僅在命中 5 組企業／外國母表（`5471`、`8865`、`8933`、`1118`、`5713`）時才觸發第二次請求細分其 35 張附表；作者說明採用分層是因為這些頁面上母表名稱比附表本身更明確（非因每道 `Choice` 題目 255 個選項上限所致） |
| `jev-mail-classifier` | 信件分類並自動貼標籤、搬資料夾（近親專案如 [`ilyamk/jev-gmail-ai-spam-filter-and-labeling`](https://github.com/ilyamk/jev-gmail-ai-spam-filter-and-labeling)） | 無量化數據（貼文二手轉述，【待實測】） |

### 2.3 語音/電腦/家電操作

| 專案名稱與可追溯出處 | 功能描述 | 實測數據與來源限制 |
| :--- | :--- | :--- |
| **[`moritzkremb/jev-voice-browser`](https://github.com/moritzkremb/jev-voice-browser)** | 語音操作瀏覽器 | 作者自述每次 Jev 判斷請求約 **250～350 ms**；部分逐字稿更新觸發請求，另有 200 ms 防抖、並行請求與完整指令判斷，**不是逐字延遲或語音操作端到端延遲**（[README](https://github.com/moritzkremb/jev-voice-browser#readme)，2026-11-24 核對；未獨立重測） |
| **[`AboveColin/HA-Jev`](https://github.com/AboveColin/HA-Jev)** | Home Assistant 居家自動化問答與觸發 | repo 有 measurements 文件，自述延遲 250–580 ms（作者小樣本自測，2026-12-23 更正） |
| `jev-use`、`mobile-jev` | 一句話操作 Mac（讀系統輔助功能資訊，2026-09 快照時點）、手機畫面操作（相關清單見 [`walidboulanouar/awesome-jev-use-cases`](https://github.com/walidboulanouar/awesome-jev-use-cases)） | 無量化數據（貼文二手轉述，【待實測】） |

### 2.4 AI Agent 守門員（核心類別）

| 專案名稱與可追溯出處 | 功能描述 | 實測數據與來源限制 |
| :--- | :--- | :--- |
| **[`anpicasso/hermes-jev-approvals`](https://github.com/anpicasso/hermes-jev-approvals)** | Hermes Agent 指令語意審核：安全直接放行、可疑才跳出問人 | 依[專案 Metrics](https://github.com/anpicasso/hermes-jev-approvals/blob/main/docs/METRICS.md) 修正數據（**156 個跨三個設定檔分層抽樣真實指令**）：審核速度**快 9.8×**（405 ms vs. 3,968 ms）、需人工中斷次數**少 4.2×**（10 次 vs. 42 次）。原版 153 筆／8.7×／4.4× 實僅含單一設定檔，作者已承認誤報並撤回；該基準仍受限於單機（Linux 2 vCPU、7 GB）、對比單一預設輔助聊天模型，且為未在真實線上會話運行的專案自述（未獨立重測） |
| **[`valentynkit/jev-belay`](https://github.com/valentynkit/jev-belay)** | Claude Code 說「做完了」時先查對話紀錄找證據 | 專案自述（100 筆單一作者真實會話之模型代理標註停止案例，含 12 筆假完成正例；小樣本且未獨立重測）：區分假完成與誠實停止之 **AUROC 0.976**（對照僅看結案文字 0.777），中位延遲 **346 ms** |
| **[`noplan-inc/limpet`](https://github.com/noplan-inc/limpet)** | 不讓 AI 寫程式助理提早收工 | 專案 README 自述（[`#readme`](https://github.com/noplan-inc/limpet#readme)）：每次停止檢查延遲約 **0.7 秒**、成本約 **US\$0.0001**；惟上游 [`#thresholds`](https://github.com/noplan-inc/limpet#thresholds) 另公布弱效能評測——未驗證完工規則之 **AUROC 為 0.50**、留在 **影子模式（shadow mode）**，且含模型標註雜訊（屬作者自測，未獨立重測，尚不能作為可靠完工證據閘） |
| **[`y0usaf/pi-jev`](https://github.com/y0usaf/pi-jev)** | Pi 工具風險閘 | README 有門檻與校準表（樣本很少）；預設只記錄、錯誤時放行（2026-12-23 更正） |
| **[`leepokai/jev-guard`](https://github.com/leepokai/jev-guard)** | 提示注入與危險動作守門 | 專案 README 自述（[`#why-jev-price-and-speed-with-sources`](https://github.com/leepokai/jev-guard#why-jev-price-and-speed-with-sources)，2026-09 測試）：台灣直連延遲約 **0.75 秒**，經 Gateway 21 次校準呼叫之 p50 約 **580 ms**（作者自測小樣本，未獨立重現） |
| **`jev-harness`（同名多專案）** | 判斷閘與影子模式；GitHub 上至少存在 [`nickylin/jev-harness`](https://github.com/nickylin/jev-harness)、[`AntonioCoppe/jev-harness`](https://github.com/AntonioCoppe/jev-harness) 與 [`TianyuCodings/JevHarness`](https://github.com/TianyuCodings/JevHarness) | 貼文未指定單一 owner，各倉庫皆無標準化第三方基準數據 |
| **[`lgy1027/jevshield`](https://github.com/lgy1027/jevshield)** | LangChain 安全閘（另有同名 [`rajatrao/jevshield`](https://github.com/rajatrao/jevshield)） | 無量化數據 |
| **[`AshutoshVJTI/progressgate`](https://github.com/AshutoshVJTI/progressgate)** | 偵測 AI 是否原地打轉 | 依 2026-12-23 更正紀錄轉述，作者自測 53 例。紀錄未列 64.2% 的指標定義及「浪費減少 30.4%」的比較基準，暫無法據此判定成效（[專案來源](https://github.com/AshutoshVJTI/progressgate)，未獨立重測）。 |
| **[`Sraavan/tripwire`](https://github.com/Sraavan/tripwire)**（同名的另一專案，不在貼文清單；貼文列的是 [`noelzappy/tripwire`](https://github.com/noelzappy/tripwire)，檢查 AI 回應而非工具呼叫） | Claude Code 工具執行前（`PreToolUse`）風險審核安全閘，以 7 個是非題評估風險並回傳**允許（allow）、詢問（ask）或拒絕（deny）**三種決策 | 專案自述實驗評測（66 情境×5 次重複，限 macOS、案例與標籤由 Claude Code 產生未經人工覆核、實際僅跑過 shadow mode，未獨立重測）：危險呼叫 0/140 放行、安全呼叫誤擋 8.9%、p50 延遲 215 ms |
| `jev-git`、`jev-secret-detection` | commit 前擋密鑰與危險指令、程式變更是否洩密 | 貼文僅列名稱，未附量化數據（未查證具體單一 repo，列為貼文二手轉述，【待實測】） |
| **[`thruwire/foreman`](https://github.com/thruwire/foreman)**、[`devagrawal09/jev-review`](https://github.com/devagrawal09/jev-review)、[`blakestone-x/jev-mcp`](https://github.com/blakestone-x/jev-mcp)、[`awlevin/typesafe-computer-use`](https://github.com/awlevin/typesafe-computer-use)（2026-11-26 自 `@3three_AI` 併入） | Agent 監工（判斷完成／測試足夠／死迴圈）、Git diff 風險排序、Jev MCP 判斷工具、桌面動作決策；另 Vercel `fx`（[`rauchg/2100307962262872105`](https://x.com/rauchg/status/2100307962262872105)）接 Jev 作指令安全閘門 | 本專案建議明訂何時委派給 Jev（`itsmostafa/typesafe-mcp` README 自述其工具不需額外提示）；Vercel `fx` 自述測試條件下 p95 延遲最高約 18× 提升（二手轉述，未獨立重測） |
| **[`qkal/Canny`](https://github.com/qkal/Canny)**（2026-11-26 補充，136 stars） | 比對工具輸出、Diff 與測試結果防止 Coding Agent 假完工 | **確定性為主、Jev 為輔**：`Deterministic hooks decide, TypeSafe's Jev advises`，採 append-only ledger、零執行期依賴（未獨立重測） |
| **[`itsmostafa/typesafe-mcp`](https://github.com/itsmostafa/typesafe-mcp)**（366 stars）、[`jkudish/jev-mcp`](https://github.com/jkudish/jev-mcp)（593 stars）、[`sharziki/semdecide`](https://github.com/sharziki/semdecide)（87 stars） | 通用 System One MCP（支援 Jev / D1 / CLM / Laya）、型別化 Jev MCP 工具箱、Unix/CI 管線語意 CLI | 2026-11-26 GitHub API 核實存在與星數；無第三方統一基準（未獨立重測） |

### 2.5 模型路由與 Token 節省

| 專案名稱與可追溯出處 | 功能描述 | 實測數據與重要模擬限制（一手 README 核對） |
| :--- | :--- | :--- |
| **[`0xNatoshi/jev-codex-router`](https://github.com/0xNatoshi/jev-codex-router#jev-codex-router)** | Codex 每輪用 Jev 決定模型與思考深度 | 專案自述：237 個歷史回合回測較全用最貴模型少 ~60%。**重要限制**：作者於 README 明示此數字為**舊版路由政策（Legacy Policy）的歷史模擬回測，並非實際量測的 Codex 配額或帳單節省，也不證明現行版本政策的實際成效** |
| **`jev-router`（同名多專案）** | Claude Code 模型路由，對應 [`gargpratyush/jev-router`](https://github.com/gargpratyush/jev-router) 與 [`BillionsBobby/JevRouter`](https://github.com/BillionsBobby/JevRouter) | 無統一第三方實測數據 |
| **[`tamaratran/jev-pruner`](https://github.com/tamaratran/jev-pruner)** | 修剪過長 Bash 輸出 | 無成效數據；逐段問 `Noul`，超過 1 萬 token 才處理並先存檔（2026-12-23 補） |
| **[`tamaratran/fast-jev-compaction`](https://github.com/tamaratran/fast-jev-compaction)**（2026-11-25 補充，8,023 stars） | Claude Code 外掛＋npm 套件：以 Jev `noul` 選擇性剪枝取代 LLM 改寫式摘要 | **不改寫文字之選擇性剪枝（非整體資訊無損；[`#limitations`](https://github.com/tamaratran/fast-jev-compaction#limitations)、[`src/compact.ts`](https://github.com/tamaratran/fast-jev-compaction/blob/main/src/compact.ts#L127-L132) 核實）**：保留首則與最近 `preserveRecentMessages`（預設 6）則訊息，使用者／助手文字不改寫；其餘每個 `tool_use`/`tool_result` 配對問兩題 `noul`（`keepCall` 與 `keepResult`，門檻 `0.5`）：`keepResult≥0.5` 保留完整工具結果、`keepCall≥0.5` 但 `keepResult<0.5` 時，若文字長度不超過 `headChars + 120`（`headChars` 預設 `300`、參數可調，預設即 `<= 420` 字元）則**原樣保留**，超過才**將工具結果（`tool_result`）截短至前 `headChars`（預設 `300`）字元＋截斷註記**、否則**整對刪除工具呼叫與結果**——若模型誤判相關性，仍會流失或截斷後續所需的工具輸出。分階段壓入 `maxStateTokens=25k`、批次 `maxRequestTokens=30k` 並行送出 |
| **[`GhalebDweikat/winnow`](https://github.com/GhalebDweikat/winnow)**（2026-11-26 補充，115 stars） | Claude Code 上下文入口過濾（Context Sieve）：`Read`/`Bash`/`Grep` 結果進入上下文前先由 System One 篩選 | 與 `fast-jev-compaction`（事後剪枝）互補之**事前入口過濾（pre-entry sieve）**（未獨立重測） |
| **[`ellipsis-dev/blink`](https://github.com/ellipsis-dev/blink)**（106 stars）、[`jexp/neo4jev`](https://github.com/jexp/neo4jev)（190 stars） | 逐層資料夾相關性導航 Codebase、Neo4j 知識圖譜鄰邊分類探勘 | 2026-11-26 GitHub API 核實存在；無標準化基準數據（未獨立重測） |
| **[`win4r/jev-skill-suggester`](https://github.com/win4r/jev-skill-suggester)** | 推薦該用哪個 skill（中英雙語） | 無量化數據 |
| **[`kunchenguid/compact-adviser`](https://github.com/kunchenguid/compact-adviser)** | 判斷何時適合壓縮對話 | 只有 96 檢查點、40 session 的曲線圖；只問是否完成與工作型態，不偵測打轉（2026-12-23 更正） |
| **[`EliaAlberti/jev-rules`](https://github.com/EliaAlberti/jev-rules)** | 挑出適用規則減少 Claude 讀取量 | 無量化數據 |
| **[`Dicklesworthstone/skillranker`](https://github.com/Dicklesworthstone/skillranker)** | 依當下狀況排序 skill | 無量化數據 |

### 2.6 瀏覽器自動化

| 專案名稱與可追溯出處 | 功能描述 | 實測數據與快照差異 |
| :--- | :--- | :--- |
| **[`browser-use/jev-ultrafast`](https://github.com/browser-use/jev-ultrafast)** | AI 瀏覽器自動操作：每步點哪裡交 Jev 決定、需要打字才請小模型 | 貼文 2026-09-21 快照記錄為 **13,061 顆星**（2026-11-22 查 GitHub API 已增長至 24,708 顆星）；README 示範 Google 航班搜尋蘇黎世→倫敦 7.1 秒（專案自述示範） |

### 2.7 程式開發工具、遊戲與交易（貼文概覽）

- **程式開發與 UI / 資料流**（2026-11-26/28 GitHub 核實）：[`vercel-labs/json-render`](https://github.com/vercel-labs/json-render)（`19,851` stars，生成式 UI 實驗以 Jev 挑選元件屬性）、[`lahfir/agent-desktop`](https://github.com/lahfir/agent-desktop)（`26,798` stars，無障礙樹桌面操作 CLI）、[`AkashPriyadarshii/jev-curate`](https://github.com/AkashPriyadarshii/jev-curate#readme)（`116` stars，Rust 串流 Parquet/JSONL 訓練資料過濾；官方 README 列 `23.9 rows/sec`，屬**本機單節點模擬測試**數據，真實 Jev API 吞吐量未確認）、[`monteduro/killmyidea`](https://github.com/monteduro/killmyidea)（`280` stars，點子 `KILL/FIX/SHIP` 評分）；另有貼文僅列名稱之 `jev-semgrep`、`jev-shell-history`、`jevcache`（【待測】）。
- **遊戲展示（輸入來源依專案區分，2026-11-28 依審查更正）**：[`fhshaik/typesafe-mario`](https://github.com/fhshaik/typesafe-mario) 讀取模擬器 RAM 狀態轉結構化文字；[`RomanSlack/jev-drone`](https://github.com/RomanSlack/jev-drone#the-idea) 使用相機深度與影像分割資料建立符號場景；[`emrickgarrett/OneVOneJev`](https://github.com/emrickgarrett/OneVOneJev#jev)（44 stars，Three.js 1v1 FPS）讀取伺服器端原生遊戲狀態 JSON；其餘貼文提及之寶可夢、俄羅斯方塊、五子棋、星海爭霸、文明帝國二代等案例未逐一確認輸入實作（【未查證】；文明帝國作者明載未驗證能完整贏一場）。
- **交易（高風險，僅供知悉，2026-11-28 依原始碼更正）**：[`jarrodwatts/jev-trader`](https://github.com/jarrodwatts/jev-trader)（`3,156` stars：[`src/config.ts`](https://github.com/jarrodwatts/jev-trader/blob/main/src/config.ts) 與 [`.env.example`](https://github.com/jarrodwatts/jev-trader/blob/main/.env.example) 預設指向 Monad `chainId 143`、`rpc.monad.xyz`；內建 mock 模型、`dryRun` 模擬成交模式〔不等同測試網〕，配置私鑰與關閉 `dryRun` 時才會執行實際交易；轉述模型延遲 ~81 ms 未重測）、[`irfndi/prism-liquidity-agent`](https://github.com/irfndi/prism-liquidity-agent)（`136` stars，Meteora DLMM 流動性代理：依 [`ARCHITECTURE.md`](https://github.com/irfndi/prism-liquidity-agent/blob/main/ARCHITECTURE.md) 與 [`engine/program.ts`](https://github.com/irfndi/prism-liquidity-agent/blob/main/engine/program.ts)，Jev 負責風控訊號判斷層，而下游交易執行層支援預設 `paper` 模擬與可啟用的 `live` 實際鏈上部位操作）與 `QuantDinger`（未獨立重測，【待測】）。

### 2.8 兩項評測基準專案之一手方法與結果核實（重要校準）

貼文簡述了兩項「測出不理想」的案例，經查核兩專案之 GitHub 原始 README，必須補齊其真實樣本組成、實驗配置與裁判偏差：

| 評測專案與一手出處 | 貼文簡述 | 原始 README 一手核實結果（關鍵細節與修正） |
| :--- | :--- | :--- |
| **[`anisselbd/jev-phishing-bench`](https://github.com/anisselbd/jev-phishing-bench)** | 2,000 封釣魚郵件：Jev 準確率 62.6%，Claude Haiku 4.5 為 81.3% | 1. **樣本組成**：2,000 封測試集實為 **1,000 封釣魚郵件 + 1,000 封正常郵件**（非全為釣魚信）。<br>2. **版本與訓練配置差異（[`#controls-added-after-review-17-september-2026`](https://github.com/anisselbd/jev-phishing-bench#controls-added-after-review-17-september-2026)）**：`62.6%`（對照 Haiku 4.5 的 `81.3%`）僅限於 **Jev 1.13 直接單次判斷（Direct Classification）**；而 `95.0%` 並非只靠拆題即可直接得出，而是將 **5 項 Jev 訊號先在 A 組（1,000 封）選取門檻並訓練邏輯迴歸（Logistic Regression），再於 B 組保留集（1,000 封）評估**後的成績（AUROC 0.982）。B 組對照中，Jev 單一最佳訊號（`sig_free_hosting >= 0.70`）僅達 `89.4%`，低於非 AI 確定性正則規則的 `91.8%`（McNemar p = 0.0032），且 Jev 5 訊號迴歸（`95.0%`）與 Haiku 4.5 同一 5 訊號迴歸（`93.2%`、AUROC 0.991）統計無顯著差異（p = 0.063）。 |
| **[`zhuyansen/jev-search-rerank-eval`](https://github.com/zhuyansen/jev-search-rerank-eval)** | 164 中英文查詢、9,831 組人工評分：Jev 單獨排序不如一般語意搜尋，合併使用最佳 | 1. **非人工評分（模型標註與裁判偏差）**：依 [`#method`](https://github.com/zhuyansen/jev-search-rerank-eval#method)，**9,831 組相關性標註主要由 Jev 與 Claude Haiku 產生，少量分歧裁決亦由 Claude 執行**，並非人工標註資料集，存在循環評分偏差。<br>2. **統計顯著性與範圍（[`#results`](https://github.com/zhuyansen/jev-search-rerank-eval#results)）**：在合併標籤下，Jev 重排序相對 `bge-m3` 的差值為正但**信賴區間跨零（未證明顯著優於 `bge-m3`）**；**排除 Jev 自身參與裁判的標籤後，Jev 單獨排序才顯著較差**。將兩者融合（Hybrid）取得最佳表現的結論，亦**僅限於該資料集與比較系統配置**。 |

---

## 3. 原文附帶的四項注意事項與時效校準

1. **大多數專案沒有附數字**：貼文指出約 260 個收錄專案中僅約 40 個附測試數據，其餘僅一句話描述。
2. **星星多不等於效果好**：收藏數反映關注度而非品質；多數專案為上線一週內建立，未經長期驗證。
3. **非文字處理能力的時效校準**：貼文於 2026-09 提醒「Jev 只讀文字，看畫面專案皆先轉文字」；惟官方已於 **2026-10-14 新增實驗性圖片輸入與 `Box` 原語**（[官方圖片文件](https://docs.typesafe.ai/images)），閱讀時須區分 9 月快照專案與現行 API 規格。
4. **中文能力的時效校準**：貼文引述 9 月初版「英文最準、中/日/韓精準度較低」；官方於 **`Jev 1.14` 更新紀錄已標示改善多語言支援**（未公布中英分項數據），故現行繁中精準度應視為**【待實測】**。

---

## 4. 對既有專案與架構之結構性啟發

### 4.1 Jev 生態與 Gemini Decisions API / Colibri 的戰略對位

```text
[決策模型光譜：System One 分類判斷]
  ├── TypeSafe Jev（先行者，2026-09-15；2026-10-14 新增實驗性圖片與 Box 原語）
  │     ├── 優勢：生態先發、When2Call (82.0%) 與 7 項基準總成本 ($0.68) 領先
  │     └── 邊界：直接單次判斷複雜釣魚信較弱 (Jev 1.13 為 62.6%；五項訊號經 A 組訓練邏輯迴歸於 B 組保留集達 95.0%，單一最佳訊號 89.4% 低於正則規則 91.8%)；繁中表現待實測
  │
  ├── Google Decisions API / Decision 1（後發者，2026-11-11）
  │     ├── Google 官方自述 JevBench 92.2%、Top-1 ECE 0.0250、原生多模態輸入
  │     └── 邊界：When2Call (79.9%) 與 7 項基準總成本 ($0.88) 略遜於 Jev 1.14
  │
  └── 本機替代方案
        └── JustVugg/colibri（三層式 MoE、本地零 API 成本之 Jev 相容 /v1/systemone 端點）
```

### 4.2 與本專案的直接交集與證據邊界

1. **Agent 守門員模式**：[`anpicasso/hermes-jev-approvals`](https://github.com/anpicasso/hermes-jev-approvals)（修正後 156 筆跨三個設定檔分層樣本自述快 9.8×、人工中斷少 4.2×；受限單機與單一輔助比較模型）、[`valentynkit/jev-belay`](https://github.com/valentynkit/jev-belay)（100 筆作者會話模型代理標註停止案例自述 AUROC 0.976、中位延遲 346 ms）與 [`noplan-inc/limpet`](https://github.com/noplan-inc/limpet#thresholds)（防提早收工設計參考；惟上游公布作者自測之未驗證完工規則 AUROC 僅 0.50、含模型標註雜訊且留在影子模式，尚不可當作可靠完工證據閘）提供了以 `Noul` 二元判斷輔助執行期把關的架構參考，[`Sraavan/tripwire`](https://github.com/Sraavan/tripwire) 則示範工具執行前（`PreToolUse`）風險審核（允許／詢問／拒絕），可與本專案確定性檢查腳本互補（以上專案量化數據皆未獨立重測）。
2. **模型路由模擬與實測的區分**：[`0xNatoshi/jev-codex-router`](https://github.com/0xNatoshi/jev-codex-router#jev-codex-router) 的 237 回合省 ~60% **僅為舊版路由政策的歷史模擬回測，非實測 Codex 配額節省，亦不證明現行政策成效**；在與本專案 [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md) 對照時，僅能視為路由模擬概念，不能當作已驗證的實際帳單節省證據。
3. **訊號拆解、下游訓練與繁中防禦部署建議**：從 [`anisselbd/jev-phishing-bench`](https://github.com/anisselbd/jev-phishing-bench)（Jev 1.13 直接判斷 62.6%；單一最佳訊號 89.4% 低於確定性正則規則 91.8%；5 項訊號經 A 組訓練邏輯迴歸後於 B 組保留集才達 95.0%）可知，使用 System One 模型處理安全判斷時，**不僅應將複雜問題拆解為結構化子訊號，還須視任務搭配下游統計訓練或確定性規則組合**；且在 `Jev 1.14` 繁體中文表現完成本地實測前，本機防禦上建議優先搭配確定性規則與置信度門檻（此為本專案部署建議，非官方硬性限制規格）。
4. **不改寫文字之選擇性剪枝與入口過濾（2026-11-25/28/30 補充更正）**：[`tamaratran/fast-jev-compaction`](https://github.com/tamaratran/fast-jev-compaction)（事後選擇性剪枝：不改寫保留文字，但會整對刪除低分工具呼叫／結果，或將超過 `headChars + 120`〔`headChars` 預設 `300`、參數可調，預設即超過 `420` 字元〕的工具結果截短至前 `300` 字元〔短結果原樣保留〕，仍有誤刪或截斷風險）與 [`GhalebDweikat/winnow`](https://github.com/GhalebDweikat/winnow)（`Read`/`Bash`/`Grep` 事前入口過濾）構成雙層防膨脹機制，可與本庫 `idleCompaction` 及 `cc-session-reader` 策略對照評估。
5. **MCP 委派（本專案使用建議）與「確定性裁決＋Jev 建議」原則（2026-11-26/30 補充更正）**：針對 [`blakestone-x/jev-mcp`](https://github.com/blakestone-x/jev-mcp) 與 [`itsmostafa/typesafe-mcp`](https://github.com/itsmostafa/typesafe-mcp) / [`jkudish/jev-mcp`](https://github.com/jkudish/jev-mcp)，本專案採用「明文規定何時委派給 Jev」作為防禦性使用建議（註明現有 README 未支持此為上游共同規律，`itsmostafa` 文件亦自述不需額外提示）；同時 [`qkal/Canny`](https://github.com/qkal/Canny) 示範了更安全的邊界：**「確定性 Hook 裁決、Jev 僅作顧問建議（Deterministic hooks decide, Jev advises）」**，與本庫不放任機率模型單獨放行高風險閘門的紀律一致。

---

## 5. 行動清單（Action Items）

- [x] **`T-20261122-05`**｜**[優先級：中]** 將 Jev by TypeSafe AI 生態中與 Agent 安全閘門（`anpicasso/hermes-jev-approvals`、`valentynkit/jev-belay`、`noplan-inc/limpet`、`AshutoshVJTI/progressgate`、`Sraavan/tripwire`）與模型路由（`0xNatoshi/jev-codex-router`、`gargpratyush/jev-router`）相關的專案架構與數據限制，對照 Google Decisions API / Colibri 整理至 `docs/system-one-decision-model-landscape.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\system-one-decision-model-landscape.md`（收錄於集群 3）
  - **執行步驟**：
    1. 彙整 Jev 生態代表性專案（附確切 `owner/repo` 網址與 2026-09-21 快照日期），區分 2026-09 純文字快照與 2026-10-14 新增實驗性圖片／`Box` 原語之現行規格，釐清僅對 Input Token 收費／Output Token 免費（且回應 `usage.output_tokens` 非零），並註明每道 `Choice` 題目最多 255 個選項（同一請求可含多道題目）與 `kyotofin/tax-doc-classifier` 兩階段分層請求（第一層 230 類加 `not_in_this_list`，5 組母表因頁面母表名稱較明確而觸發第二層拆分 35 附表）架構。
    2. 完整記錄 `0xNatoshi/jev-codex-router`（舊政策歷史模擬、非實測配額節省、不代表現行成效）、`anisselbd/jev-phishing-bench`（1,000 釣魚 + 1,000 正常樣本；Jev 1.13 直接判斷 62.6%；5 項訊號經 A 組訓練邏輯迴歸於 B 組保留集達 95.0%、單一訊號 89.4%、確定性正則規則 91.8%）、`anpicasso/hermes-jev-approvals`（修正後 156 筆跨三設定檔 9.8× 速度／4.2× 較少人工中斷，註明舊 153 筆撤回與單機／單一輔助模型限制）、`valentynkit/jev-belay`（100 筆作者會話代理標註停止案例自測 AUROC 0.976、346 ms）與 `zhuyansen/jev-search-rerank-eval`（9,831 組為 Jev/Haiku 模型標註與 Claude 裁決、合併標籤下相對 `bge-m3` 信賴區間跨零、排除 Jev 裁判後顯著較差）之一手方法與限制。
    3. 標明 `Jev 1.14` 已改善多語支援、現行繁中表現為【待實測】，並將本專案的防禦性部署建議（結構化訊號拆解＋下游訓練／確定性規則、置信度門檻）與已確認官方規格分開。
    4. 整合 Agent 守門員模式（指令審核、工具執行前 `PreToolUse` 風險閘 `Sraavan/tripwire`〔允許／詢問／拒絕〕、防提早收工、原地打轉偵測）的通用架構模板。
    5. 同步修正既有產出第 2 節的延遲比較與第 3.1 節「即時語音操控」：70～500 ms 保留為來源未查證，不作已確認官方數據；語音案例改為作者自述每次 Jev 請求 250～350 ms，註明非逐字或端到端延遲，附來源與核對日期，保留未獨立重測限制。
    6. （2026-11-25/28/30 增補更正）收錄 `tamaratran/fast-jev-compaction`（`8,023` stars）之不改寫文字選擇性 `noul` 剪枝架構（`keepCall` / `keepResult` 雙門檻＋`preserveRecentMessages` 錨定，註明 `headChars` 預設 `300` 可調、超過 `headChars + 120`〔預設 `420`〕字元才截短至前 `300` 字元，短結果原樣保留，並保留整對刪除與截斷之潛在流失風險，不稱整體無損）與 Marcel Pociot X 資訊流過濾（自述平均 380 ms/則）案例。
    7. （2026-11-26/30 自 `@3three_AI` 增補更正）補齊 `thruwire/foreman`、`devagrawal09/jev-review`、`blakestone-x/jev-mcp`（將「明文規定何時委派給 Jev」列為本專案防禦性使用建議，註明非上游專案共同證實之規律，`itsmostafa/typesafe-mcp` 另自述不需額外提示）與 Dan Willoughby「Sniff Test」AI 味 10 題檢查參考。
    8. （2026-11-26 續補）納入 `qkal/Canny`（「確定性 Hook 裁決、Jev 僅作顧問建議」防假完工）、`GhalebDweikat/winnow`（事前入口過濾 vs `fast-jev-compaction` 事後剪枝）、`itsmostafa/typesafe-mcp`、`jkudish/jev-mcp`、`sharziki/semdecide`、`ellipsis-dev/blink` 與 `jexp/neo4jev` 圖譜導航模式。
    9. （2026-11-29 併入原 `T-20261124-02`）萃取 CubeLV「交件卡三級漸進放手（交給我核准／看條件／直接做）」與存量追認模式，整理為多 Agent 人機協作審批閘門設計參考一併補入。
    10. （2026-12-06 併入）收錄 n8n 更新日誌於 `2026-09-30` 刊載的 `TypeSafe AI (Jev)` 節點。由 TypeSafe AI 建置與維護，經 n8n 驗證，屬須另行安裝的社群夥伴節點。整合頁列出 `Evaluate` 與 `Route`，可用於工作流分流。信心門檻與人工接手屬工作流設計。參見 [n8n 更新日誌](https://docs.n8n.io/changelog)、[n8n 整合頁](https://n8n.io/integrations/typesafe-ai/)與[本庫整合筆記](./2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)。
    11. （2026-12-06 併入原 `T-20261201-03`，見 `notes/2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval.md`）補充「無障礙文字抽出（不可讀時 OCR 兜底）→ Jev 門檻判斷 → 回覆生成」三段式對話輔助建議架構（明註 App 實作與本機 SQLite 行為尚待原始碼核對），並記錄 `https://ai-gateway.vercel.sh/typesafe` Free Tier `HTTP 400` 診斷、不可將外部閘道判斷預設為免費（分開標註 Vercel credits / TypeSafe 直連 / OpenRouter / 本機 `Colibri` 成本），以及本機 OCR 送雲前須過 `screen_privacy.py` 檢查之護欄。
  - **驗收標準（DoD）**：產出 `docs/system-one-decision-model-landscape.md`，含 Jev（區分 9 月快照與 10 月圖片/`Box` 更新、僅對輸入收費／輸出免費且區分 `usage.output_tokens` 非零欄位）/ Decision 1 / Colibri 三方對照表、各專案 `owner/repo` 出處與實驗限制（釣魚信 5 訊號經 A 組訓練邏輯迴歸於保留集達 95.0% 與正則 91.8% 對照、指令審核修正後 156 筆 9.8×/4.2×、`Tripwire` 為 `PreToolUse` 風險閘、`jev-belay` 100 筆自測 AUROC 0.976、搜尋排序模型標註偏差、路由舊政策模擬聲明），並納入 n8n `TypeSafe AI` 官方節點、三段式對話 OCR/Vercel 限制與 `screen_privacy.py` 護欄，既有第 2 節與第 3.1 節亦須按上述延遲單位與證據分級修正、附來源與核對日期，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/system-one-decision-model-landscape.md 增補 3.3 剪枝/入口過濾/MCP/Canny、第4.2第4項、第6節 n8n TypeSafe AI 驗證夥伴節點（docs.n8n.io/changelog 與 n8n.io/integrations/typesafe-ai 唯讀核對）、第7節三段式對話+Vercel HTTP400+screen_privacy.py、第8節 CubeLV；筆記第2/3.1節延遲與語音修正已就位；未實測：全部第三方 repo 與 n8n 節點僅唯讀檢閱，未安裝執行

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 10 則／平台顯示 20，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：與原文說法牴觸，正文已依此修正。
- 作者在 9 則留言中貼出分類清單，共 123 個 GitHub repo。2026-12-23 重新比對：筆記原本有完整 repo 名稱的 39 個、只記名稱的 12 個、完全沒記的 72 個（先前寫的 55／68 是比對過寬，已更正）。**123 個已全部逐一細評**，見 [`docs/jev-ecosystem-project-evaluations.md`](../docs/jev-ecosystem-project-evaluations.md)；其中 3 個 repo 已回 404。舊列與該文件不同時，以該文件的「舊記載更正」為準。
- 作者清單的 tripwire 是 noelzappy/tripwire（AI 回應七項語意檢查），不是筆記所連的 Sraavan/tripwire
- 主文 2,391 字已全文讀完，前半與筆記引用相符；清單內 jev-ultrafast 13,061 星、釣魚信 Jev 62.6% 對 Haiku 81.3% 等為主文所述
- 以上留言內容為個人說法，未另行查證。
