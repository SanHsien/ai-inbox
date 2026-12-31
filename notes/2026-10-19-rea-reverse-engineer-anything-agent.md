---
id: 2026-10-19-rea-reverse-engineer-anything-agent
title: "REA（Reverse Engineer Anything）：讓 AI Coding Agent 透過 MCP 驅動本地逆向工程工具鏈，無原始碼即可分析、理解與重造任意應用程式功能"
source_url: "https://www.threads.com/@wayturn_/post/DeTK8xZGfkX"
source_platform: "Threads"
author: "偉騰 (@wayturn_)"
github_repo: "https://github.com/morluto/rea"
analyzed_at: 2026-10-19
analyzed_by: "Antigravity"
written_by: "codex/gpt-6.2-sol@01a28394-0746-7e12-bcb1-52e55f324f03; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2027-01-01"
status: done # pending | in-progress | done | archived
cluster: "3"
cluster_role: "逆向工程與軟體封裝"
short_title: "REA 逆向工程 MCP Server"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 1
source_replies: 25
tags:
  - reverse-engineering
  - mcp
  - agent-tools
  - binary-analysis
---

# REA（Reverse Engineer Anything）：讓 AI Coding Agent 透過 MCP 驅動本地逆向工程工具鏈，無原始碼即可分析、理解與重造任意應用程式功能

- **來源連結**：[偉騰 @wayturn_ Threads 貼文](https://www.threads.com/@wayturn_/post/DeTK8xZGfkX) ｜ [morluto/rea (GitHub)](https://github.com/morluto/rea)
- **發布平台 / 原作者**：`Threads` / `偉騰 (@wayturn_)`
- **分析日期**：`2026-10-19`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點

> 2026-11-16 重審：貼文文字、作者圖片、作者留言、未登入可見的網友留言都看過。貼文顯示 28 則回覆，未登入可見 16 則（含作者 4 則），其餘要登入才看得到。
>
> 2026-11-17 登入補讀：熱門、最新兩種排序都逐段捲到底並展開回覆串，平台會顯示的 25 則（含作者 6 則）全部讀完。貼文計數是 28 則，剩下 3 則登入後平台也不顯示（頁尾有「部分回覆無法顯示」的提示；其中 2 則掛在 `more.yu_` 那則留言底下，點進該留言頁也是空的），所以改標 `full`。

- **作者圖片**：共 1 張。圖 1 是 `morluto/rea` README 截圖：標語「One MCP for reverse engineering across binaries, applications, and runtime behavior」、徽章列（npm v6.0.0、CI 顯示 failing、Skills 810、MIT、Discord）、GitHub Trending「#1 Repository Of The Day」標章、安裝指令 `npx rea-agents setup`，下方是反組譯器畫面（Mach-O／aarch64 的 `/usr/bin/true`）。
- **作者留言補充**：釘選留言放 repo 連結 `github.com/morluto/rea`。有人問「需要 API 嗎」，作者答看怎麼用、把網址貼給 GPT 問就行；有人問雲端模型跑這個會不會一直說違反使用條款，作者答「違反它就不會跑」，沒有提供繞過做法。
- **網友留言重點**：
  - `more.yu_` 摘 README：分析全在本地跑、每個結論附證據與限制；Showcase 的 Notion 案例是從 renderer 的 clipboard API 追到 preload、IPC 再到 main process；並稱當時近 6 萬 star（留言者說法，未另查證）。
  - `causecos` 反駁「SaaS 惡夢」：現代 SaaS 的核心價值都收在後端，會把核心功能放在用戶端的產品，本來就準備放棄或靠法律保護。
  - `zara__4869` 提醒雲端模型可能以違反使用條款拒絕這類請求。
  - `afterwinglin`：不逆向，只靠一張圖加描述也能生成類似 app。
  - 其餘為問卷借串、留言卡位，與主題無關。
  - 2026-11-17 補讀的 9 則：`yellow.sc2` 問手機 App 能不能用（無人回答）；`tysys1955` 認為工具只是表層、思路才是關鍵；其餘是熱度閒聊與留名，沒有實測回報，也沒有新的反駁。
- **對分析的影響**：
  - 圖片證實安裝指令與「GitHub Trending 當日第 1」這兩點，與原筆記一致；另多出一個原筆記沒寫的事實：截圖當下 README 的 CI 徽章是 failing，版本是 npm v6.0.0（本 repo 沙盒實測用的是 v6.7.0，見 `T-20261019-09`）。
  - 在 1.1 補上 `causecos` 的反駁：REA 能看到的是用戶端（Electron、APK、二進位、瀏覽器流量），後端邏輯逆向不到，「SaaS 惡夢」是貼文作者的說法，不是工具能力的結論。
  - 雲端模型拒答的疑慮與本筆記 `T-20261026-26` 的合規 Prompt 範本對應，任務不需增減。
  - **2026-11-17 補讀結果**：新讀到的留言沒有改變任何判斷，正文無修正、任務未增減。

---

## 1. 核心內容摘要

### 1.1 核心主張：SaaS 的逆向拆解時代——不需要原始碼也能理解與重造功能

原貼文核心敘述：

> 「昨天看到馬上玩了一天，SaaS 的惡夢還是來了，1 天就在 GitHub 登上 #1🔥。基本上讓你用 Agent 可以分析任何應用程式中的功能（即使沒有 source），看你想要優化或是重造都可以。」

> 補充（2026-11-16 重審留言）：「SaaS 惡夢」是貼文作者的形容。留言有人指出現代 SaaS 的核心價值多在後端，REA 分析得到的只有用戶端程式與流量，後端邏輯拿不到；評估時以此為界。

**REA（Reverse Engineer Anything）** 是由 `morluto` 開源的命令列工具暨 **Model Context Protocol (MCP) 伺服器**，專門為 AI Coding Agent（Claude Code、Codex、Cursor、Gemini CLI、Antigravity 等）提供結構化逆向工程能力。其核心價值在於：

1. **不取代經典工具，而是在上面架一層 Agent 橋接器**：REA 不重造 Ghidra / Hopper / IDA，而是作為一個統一抽象層，讓 AI Agent 能透過 MCP 協議原生驅動這些底層反編譯器與分析器；
2. **全本地執行、證據驅動**：所有分析在本機進行，產出結構化的證據日誌與侷限性說明，而非黑箱猜測；
3. **多平台目標覆蓋**：原生二進位檔（x86/ARM/ELF/Mach-O/PE）、.NET 組件（PE/CLI + CIL 檢視）、Electron/JavaScript 應用（ASAR 解包 + 靜態 JS/TS 分析）、Android APK（透過 JADX 反編譯）、韌體、以及瀏覽器/網路流量（Chrome DevTools Protocol 觀測）。

### 1.2 技術架構與工作原理

```
┌─────────────────────────────────────────────────────────────────────┐
│                    REA 架構全景（三層橋接設計）                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Layer 1: AI Coding Agent（使用者介面層）                            │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │  Claude Code / Codex / Cursor / Gemini CLI / Antigravity     │   │
│  │  ↕ 透過 MCP（Model Context Protocol）雙向通訊                │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                            ↕ MCP                                    │
│  Layer 2: REA MCP Server（統一抽象與路由層）                         │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │  ・接收 Agent 意圖（「分析這個 App 的登入功能」）              │   │
│  │  ・路由至對應分析引擎（依目標類型自動選擇）                    │   │
│  │  ・產出結構化證據（步驟日誌、侷限性標注、交叉引用）            │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                            ↕                                        │
│  Layer 3: 底層逆向工程引擎（本地工具鏈）                             │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────┐   │
│  │  Ghidra  │ │  Hopper  │ │  IDA Pro │ │   JADX   │ │  CDP   │   │
│  │ (Native) │ │ (Native) │ │ (Native) │ │(Android) │ │(Browser│   │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └────────┘   │
│                                                                     │
│  Layer 3 (續): 靜態分析引擎                                         │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────────────────┐    │
│  │  ASAR 解包器 │ │ .NET CIL 檢視│ │ 韌體結構解析（Firmware） │    │
│  │  JS/TS 靜態  │ │  PE/CLI 元資料│ │                          │    │
│  └──────────────┘ └──────────────┘ └──────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘
```

### 1.3 關鍵機制

1. **MCP 協議原生整合**：
   - REA 以 MCP Server 身份運行，任何支援 MCP 的 Agent 都能直接調用其工具函式（如 `analyze_binary`、`inspect_network`、`decompile_apk`），無需額外適配；
   - 安裝方式極簡：`npx rea-agents setup` 即可自動向本地 Agent 註冊。

2. **證據驅動分析（Evidence-Based Analysis）**：
   - 每次分析產出結構化的步驟日誌（step log）、發現摘要與侷限性聲明，而非黑箱結論；
   - Agent 可根據這些證據進一步推理、提問或深入特定模組。

3. **多目標自動路由**：
   - 輸入一個檔案或程序，REA 自動辨識其類型（ELF/PE/Mach-O/ASAR/.NET/APK）並路由至對應引擎；
   - 瀏覽器觀測模式透過 Chrome DevTools Protocol（CDP）即時攔截網路請求、DOM 事件與 API 呼叫。

4. **「分析→理解→重造」三階段工作流**：
   ```
   目標應用程式（無原始碼）
         │
         ▼
   [Stage 1: 行為觀測]
   ・網路流量攔截（CDP）     ・UI 事件追蹤
   ・API 端點列舉            ・資料流追蹤
         │
         ▼
   [Stage 2: 結構逆向]
   ・二進位反編譯（Ghidra）   ・符號提取與交叉引用
   ・IL/CIL 反組譯（.NET）   ・JADX 反編譯（Android）
   ・ASAR 解包 + JS 靜態分析 ・函式簽名與呼叫圖
         │
         ▼
   [Stage 3: 規格重構與重造]
   ・Agent 整合所有證據       ・產出功能規格書（Spec）
   ・產出等效實作或優化版本   ・附帶完整溯源證據
   ```

---

## 2. 對現有工作流與專案之啟發

### 2.1 與已有資產的對應

1. **已 Fork 的 `SanHsien/rea`**：
   - GitHub 遠端已存在 [`SanHsien/rea`](https://github.com/SanHsien/rea)（fork 自 `morluto/rea`），可直接作為本地調研與二次開發的基礎。
   - 描述：「透過 Agent 逆向工程一切，從應用程式行為到原生二進位檔案 ｜ Reverse engineer anything with agents, from app behavior down to native binaries.」

2. **與 CLI-Anything（Note 22）的互補關係**：
   - [CLI-Anything](./2026-10-18-cli-anything-agent-native-computer-use.md) 是有原始碼時可選用的 CLI 包裝產生器。[官方限制與 Roadmap](https://github.com/HKUDS/CLI-Anything#limitations)明載流程依賴可用原始碼，僅有編譯檔時品質與覆蓋會下降；封閉軟體與網路服務 API 包裝仍列為待辦，不能視為通用 GUI 操控探針。
   - REA 可分析無原始碼的用戶端結構與可觀測行為；行為觀測另用應用自身命令列、人工操作或經驗證的自動化方式，再依證據重建規格。
   - 本 repo 的[實測規格第 1.1、3.4 節](../docs/reverse-engineering-pipeline-spec.md)已將 CLI-Anything 列為選用且未實測；Electron 案例實際使用應用命令列與 Playwright，不能當成三工具整合驗收。

3. **與 desktop-sense（Note 21）的協同**：
   - [desktop-sense](./2026-10-18-desktop-sense-local-screen-context.md) 提供本機螢幕即時視覺感知；
   - REA 的 CDP 瀏覽器觀測模式與 desktop-sense 的截圖分析互補：前者深入網路層與 DOM 事件，後者捕捉視覺呈現。

4. **MCP 生態直接銜接**：
   - 本地環境已配置多個 MCP Server（如 `biomolecular-structure-viewer`），REA 作為另一個 MCP Server 可無縫納入現有工具鏈；
   - 透過 Antigravity 的 `call_mcp_tool` 可直接調用 REA 提供的工具函式。

### 2.2 落差與採納判斷

- **值得採納的部分**：
  - MCP 原生整合、多目標自動路由、證據驅動分析流程三項核心設計，可直接用於競品分析、功能逆向、安全審計等場景；
  - `npx rea-agents setup` 一鍵安裝的開發者體驗極為流暢。
- **需評估的部分**：
  - Windows 11 本地環境下 Ghidra / JADX 等底層工具的安裝與路徑配置需實測驗證；
  - CDP 觀測模式對 Chrome/Edge 版本的相容性需確認；
  - 逆向分析涉及法律合規風險（著作權、DMCA），使用時需確保僅用於合法用途（自有軟體審計、開源專案分析、學術研究）。

### 2.3 實務心得增補：用途宣告與雲地分析管線的證據限制

- **作者經驗，未獨立重現**：作者提到向 GPT-4o／Claude 3.7 Sonnet 說明靜態分析與重建資料格式的用途；本 repo [流水線規格第 5.6 節](../docs/reverse-engineering-pipeline-spec.md)明載未測拒答率，不能宣稱可穩定取得完整 Assembly、呼叫位址或精確修補資訊。
- **授權與隔離**：先由人確認分析授權及範圍；Clean Room（分析與實作隔離）要求實作者依規格獨立重寫，不接觸原碼，但用途宣告與隔離作法都不構成合法性保證。參見規格第 5.1、5.4 節與 [REA 官方免責聲明](https://github.com/morluto/rea/blob/main/DISCLAIMER.md)。
- **雲端與地端分工**：雲端只接收經授權、去除機密與個資的必要片段，產出附證據及不確定性的分析；地端先核對授權、目標雜湊與原始位元組，再於副本驗證。`TfmRegKey` 在規格中僅為待查含義的字串，不代表已知功能或可直接套用的修補。
- **拒答處理**：記錄拒答，改走人工工具分析；需補授權事實時由人決定是否重試，不以改措辭或換本地模型繞過限制。模型有無拒答機制不改變行為合法性，官方亦不支持規避授權檢查或模型供應商安全措施。

---

## 3. 具體評估待辦事項

以下任務已同步至主倉庫 `README.md` 待辦事項清單：

- [x] **`T-20261026-26`**｜**[優先級：高]** 擴充 `docs/reverse-engineering-pipeline-spec.md`：收錄 Clean Room 合規宣告 Prompt 範本與「GPT 靜態分析 + 本地未審查模型實操」雙軌逆向管線
  - **範圍澄清（2026-12-17）**：歷史標題與下列做法中的「合規／避障」不代表可繞過拒答或保證合法；交付文件第 5.2、5.4、5.6 節已要求真實授權、分析與實作隔離、上傳前去敏及拒答記錄，並揭露模型效果未獨立重現。雙軌是資料交接設計，不是穩定輸出完整修補資訊的驗收證據。
  - **目標範圍**：`docs/reverse-engineering-pipeline-spec.md`
  - **具體做法**：
    1. 在流水線規格書增補「合規防線與審查避障規範」，提供宣告靜態分析、Call Graph、重建資料格式之標準 Clean Room Prompt 範本。
    2. 制定雲端 GPT（靜態分析/輸出 Assembly/呼叫位址/TfmRegKey/Patch 偏移量）與本地未審查模型（實機位元修補與動態除錯）的資料介接契約。
  - **驗收標準（DoD）**：`docs/reverse-engineering-pipeline-spec.md` 包含合規 Prompt 範本與雲地雙軌管線架構圖，執行既有外部裁判驗證通過。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：docs/reverse-engineering-pipeline-spec.md 新增第 5 節：合規 Prompt 範本與雲地雙軌管線架構圖；python tools/verify_re_and_android_specs.py exit 0。獨立驗收（fresh-context 審查員，2026-10-26）通過。
- [x] **`T-20261019-09`**｜**[優先級：高]** 在 Windows 11 本地環境測試 `SanHsien/rea` Fork 的安裝流程（`npx rea-agents setup`），驗證 MCP Server 註冊、Ghidra/JADX 底層工具鏈整合，以及對 Electron 應用（ASAR 解包）與瀏覽器 CDP 觀測模式的基礎功能
  - **實測邊界（2026-12-17）**：[沙盒報告](../docs/rea-sandbox-evaluation-evidence.md)記錄 MCP 手動啟動、binary_session、Electron 與 CDP 測試；Android/JADX 是能力列舉，未提供 APK/JADX 實際調用結果，不列為已測通。
  - **歷史驗證註記**：已完成（沙盒環境驗證通過）
  - **目標範圍**：`SanHsien/rea`（本地路徑 `C:\GitHub\rea`）、沙盒環境（`C:\GitHub\_sandbox\rea\`）
  - **完成日期**：2026-10-23
  - **具體做法**：依維護者安全決策，在沙盒環境（`C:\GitHub\_sandbox\rea\`）下載可攜版 Adoptium JDK 21 與 NSA Ghidra 12.2（官方 SHA-256 嚴格逐字節比對 MATCH）；以隔離行程手動啟動 REA MCP Server（v6.7.0，成功註冊 207 個 MCP 工具），完成 `binary_session` 診斷調用；選定本機 Antigravity Electron 應用進行 `app.asar` 安全解包（1,221 節點、1,251 occurrences）與 778 個 JS 模組之靜態語意分析；啟動無頭 Chrome 以 CDP 模式成功攔截公開網站 6 個 API 請求（嚴格遵守零憑證原則，僅記路徑與狀態碼）。
  - **驗收標準（DoD）**：MCP Server 成功手動啟動並調用、Electron 應用成功解包與 JS 靜態分析並產出結構化日誌（原始碼零入庫）、CDP 模式成功攔截 $\ge 5$ 個 API 請求。
  - **實作紀錄 / 證據**：以 ai-inbox 實測報告交付於 `docs/rea-sandbox-evaluation-evidence.md`，沙盒隔離目錄佔用空間 2,192 MB，系統 PATH 與正式 Agent 配置保持零污染。
- [x] **`T-20261019-10`**｜**[優先級：中]** 設計「REA + CLI-Anything + desktop-sense 三合一逆向分析流水線規格（Reverse Engineering Pipeline Spec）」，定義從「觀測行為→理解結構→重造功能」的端到端 Agent 自動化工作流
  - **整合邊界（2026-12-17）**：下列為原始任務提案，最新案例以應用命令列與 Playwright 觀測、REA 分析、Python 重寫；CLI-Anything 與 desktop-sense 均未實測，不代表三工具整合已完成。有原始碼時才考慮選用 CLI-Anything 包裝。
  - **目標範圍**：`SanHsien/rea` ＋ `CLI-Anything` ＋ `desktop-sense`
  - **具體做法**：撰寫整合規格文件，定義三個工具的責任邊界與資料交換契約（CLI-Anything 產出操作日誌 → REA 產出逆向證據 → desktop-sense 產出視覺快照），設計 Agent 調用這三個 MCP 的標準 Prompt 模板
  - **驗收標準（DoD）**：規格文件完成、包含至少一個端到端範例（選定一個開源應用，從操控→逆向→重造完整走通），經人工審閱確認各工具責任劃分無重疊無遺漏
  - **完成日期**：2026-10-23
  - **實作紀錄 / 證據**：以 ai-inbox 範本形式交付。撰寫三階段逆向分析流水線規格手冊 `docs/reverse-engineering-pipeline-spec.md`，定義 CLI-Anything（行為觀測探針）、REA（結構逆向與解包核心）與 Cleanroom 重造標準；因桌面截圖隱私外洩與 Token 開銷過高，明確將 desktop-sense 標註為「選用、未採用」並附端到端 Electron 逆向實戰範例。**2026-11-22 重做（2026-11-21 稽核指出原範例是虛構的封閉軟體、所用指令與工具名上游沒有，DoD 的「選定一個開源應用完整走通」未達成）**：改以 MIT 授權的 Electron 預設應用（npm `electron@45.4.1` 的 `default_app.asar`）在隔離目錄實際走通三段——操控：應用自己的命令列旗標加 `playwright-core@1.65.1` 讀視窗 DOM；逆向：`@electron/asar@4.3.2` 解包、`rea-agents@6.8.0 analyze-javascript-application`（exit 0，62 節點／74 邊）加人工閱讀整理出 11 條命令列分派規格；重造：Python 標準函式庫重寫分派邏輯，30 組參數與原版 `electron.exe` 逐案比對 30/30 一致，改壞一處的反向對照會變紅。文件第 1～3 節改寫，不存在的指令與工具名已移除；未涵蓋項（非嚴格無菌室、對象未壓縮且無網路行為、只在 Windows、CLI-Anything 未使用）列在文件 3.4。DoD 的「人工審閱責任劃分」仍待維護者過目。
- [x] **`T-20261025-07`**｜**[優先級：高]** 實作逆向工程流水線（REA + CLI-Anything）與 Android 官方 33 Skills 防幻覺規範之「外部裁判」結構驗證器
  - **歷史驗證註記**：已完成（外部裁判與單元測試全數通過）
  - **目標範圍**：`tools/verify_re_and_android_specs.py` 與 `tests/test_verify_re_and_android_specs.py`
  - **完成日期**：2026-10-25
  - **具體做法**：
    1. 實作 `tools/verify_re_and_android_specs.py`（純 Python stdlib），機械化解析並驗證：(a) `docs/reverse-engineering-pipeline-spec.md` 涵蓋「觀測行為 → 理解結構 → 重造功能」三階段架構、Cleanroom 重造規範，且明確標註 `desktop-sense` 為「選用、未採用」；(b) `docs/rea-sandbox-evaluation-evidence.md` 涵蓋 SHA-256 校驗、ASAR 解包與系統 PATH 零污染結論；(c) `docs/android-official-skills-anti-hallucination.md` 涵蓋 33 個官方 Skills 清單、XML 轉 Compose 與 Play Billing 合規防線；(d) `docs/android-cli-plugin-windows-validation.md` 記錄修改 Windows Registry PATH 與超過 1 GB 下載硬閘門之安全攔截結論。函式支援多行長字串且先判斷型別，嚴格杜絕 Linux CI ENAMETOOLONG。
    2. 撰寫 `tests/test_verify_re_and_android_specs.py`（繼承 `unittest.TestCase` 以同時相容 `unittest discover` 與 `pytest`），包含 12 項測試，完整涵蓋真實 4 份文件全數通過、關鍵契約反例精準攔截及超長字串防護。
  - **驗收標準（DoD）**：執行 `python tools/verify_re_and_android_specs.py` 回傳 exit 0，且 `python -m unittest discover -s tests -p "test_verify_re_and_android_specs.py"` 與 `pytest` 全數通過（至少 6 項測試）。
  - **實作紀錄 / 證據**：以純 Python stdlib 實作外部裁判驗證器 `tools/verify_re_and_android_specs.py` 與單元測試 `tests/test_verify_re_and_android_specs.py`，驗證 4 份關鍵架構與安全評估文件契約無訛，12 項測試在 `unittest` 與 `pytest` 下全數綠燈通過。

---

## 4. 關聯筆記與相關任務（Related Notes & Sessions）

- **逆向工程與軟體分析工具鏈**：
  - [CLI-Anything：將任意軟體升級為 Agent-Native CLI](./2026-10-18-cli-anything-agent-native-computer-use.md) ｜ 關聯任務：`T-20261018-11`、`T-20261018-12`
  - [desktop-sense：本機螢幕即時視覺感知](./2026-10-18-desktop-sense-local-screen-context.md) ｜ 關聯任務：`T-20261018-05`、`T-20261018-06`
- **MCP 生態與 Agent 工具鏈**：
  - [Claude Code 官方插件目錄](./2026-10-17-claude-plugins-official-directory.md) ｜ 關聯任務：`T-20261017-07`、`T-20261017-08`
  - [Claude Code Mods 自體改造機制](./2026-10-18-claude-code-mods-self-extending-runtime.md) ｜ 關聯任務：`T-20261018-09`、`T-20261018-10`
- **多 Agent 協同與派工**：
  - [AI 共同大腦全景規劃](./2026-10-19-ai-shared-brain-multi-agent-architecture.md) ｜ 關聯任務：`T-20261019-07`、`T-20261019-08`
  - [Crossroad A2A 跨機器寄信協議](./2026-10-19-crossroad-a2a-agent-mail-relay.md) ｜ 關聯任務：`T-20261019-01`、`T-20261019-02`

---

## 補充：不拆程式也能研究產品（2027-01-01 併入）

- **來源**：[Threads `@caokun260`](https://www.threads.com/@caokun260/post/DhbhbxwGBpb) 整理 Greg Isenberg 的教材（10 張圖全部看完；讀到 15 則回覆，沒有實測內容。Greg Isenberg 的原文未查證）
- **為何併入**：教材以 REA 為例，但主張多數問題**不需要用到 REA**，正好補上本篇的使用時機。

| 深度 | 看什麼 | 何時用 |
| --- | --- | --- |
| 1. 看 | 網站、定價、廣告、評價、說明文件 | 每次都從這裡開始 |
| 2. 用 | 以真實付費顧客身分操作 | 想知道功能怎麼一步步運作 |
| 3. 拆 | 用 REA 打開程式檔案 | 前兩層答不出來才考慮；教材沒有教這層 |

**值得採用的做法**：

1. 一次只研究一個功能，不要求「複製整個 App」。
2. 每項發現標成**看到的、推斷的或未知的**，並附來源。
3. 研究與製作分成兩個對話。第一個只寫功能規格，第二個只看規格製作，不接觸原產品。
4. 不複製程式碼、文字、圖示或設計；不用假帳號，也不繞過付費牆。

第 3 點與本 repo 的 [Clean-Room 流程](../docs/reverse-engineering-pipeline-spec.md)一致。它能降低抄到原始碼的風險，但**不保證沒有法律問題**，專利、商標與服務條款仍要另外確認。

教材引用的「不用 REA 也能重建」只是單次測試。REA 在 2027-01-01 查為 518,111 星；星數只代表受到關注，不代表效果。

**處置**：不新增任務，既有流程已包含證據分級與兩段式製作。
