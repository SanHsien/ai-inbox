---
id: 2026-11-08-otto-scope-openmausbot-local-vm-agent-fleet
title: "評析 Threads 推薦「OpenMausBot」：開源 Grok Bot 替代方案、雙行程 Harness 架構與 Local VM / Bot Box 沙盒安全邊界深挖"
source_url: "https://www.threads.com/share/_p8KCq3Fp"
source_platform: "Threads (@otto.scope) / GitHub (milind-soni/OpenMausBot)"
author: "Otto Scope (@otto.scope) / Milind Soni (@milind-soni)"
analyzed_at: 2026-11-08
written_by: "codex/gpt-6.2-sol@01a281ea-2d5b-7e90-84a6-2fefb1fd89f5"
revised_at: "2026-12-17"
analyzed_by: "Antigravity"
status: archived
cluster: "1"
cluster_role: "Agent安全與沙盒隔離"
short_title: "OpenMausBot沙盒與架構深挖"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 8
source_replies: 20
tags:
  - openmausbot
  - grok-bot-alternative
  - agent-sandbox
  - bubblewrap
  - local-vm
  - multi-agent
  - egress-gate
  - security-boundary
---

# 評析 Threads 推薦「OpenMausBot」：開源 Grok Bot 替代方案、雙行程 Harness 架構與 Local VM / Bot Box 沙盒安全邊界深挖

- **來源貼文**：[Threads 貼文 `@otto.scope`（初次分析時 7K 觀看、62 讚；2026-11-16 重看為 104 讚、15 則回覆）](https://www.threads.com/share/_p8KCq3Fp)（短網址 `_p8KCq3Fp`，真實 URL `https://www.threads.com/@otto.scope/post/DfeO74yIJFT`）
- **官方開源 GitHub 倉庫（主動深挖查證）**：
  - [`milind-soni/OpenMausBot`](https://github.com/milind-soni/OpenMausBot)（前身為 `OpenGrokBot` / 簡稱 `MausBot`，17,737 Stars，2,478 Forks（2026-11-16 複查：23,982 Stars、3,327 Forks），Apache-2.0 授權，由 Milind Soni 主導維護）
  - 社群衍生：[`milind-soni/openmausbot-teams`](https://github.com/milind-soni/openmausbot-teams)（團隊模板與 Skill Playbooks）
- **分析日期**：`2026-11-08`
- **分析者**：`Antigravity`
- **當前狀態**：`📁 歸檔備查 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend.md`](./2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend.md)（事件溯源與無感凍結）
  - [`notes/2026-11-08-google-research-harness2-recursive-agent-harnessing.md`](./2026-11-08-google-research-harness2-recursive-agent-harnessing.md)（Google Research Harness² 評測沙盒）

---

## 0. 原始資料盤點

> 2026-11-16 以未登入的內建瀏覽器重看 Threads 貼文：貼文文字、作者圖片 1 張（開原圖看過）。Threads 留言 12 則（含作者 1 則；貼文標示 15 則回覆；留言是捲到才載入，逐段捲動收集）。另看 GitHub README 的 3 張產品截圖（共 7 張，另 4 張是模型選單、應用市集、右鍵選單、設定頁，未看），並以 GitHub API 讀留言數最多的 8 則 issue／PR 的標題與摘要。

- **作者圖片**：
  - 圖 1（貼文附圖）：一張「GitHub Trending 今日精選」樣式的資訊卡，列出 repo 名稱、17,297 Stars、今日 +1,955、TypeScript、Apache-2.0，以及三個賣點（自訂 Agent 團隊、內建虛擬機、本地優先架構）。卡片底部標示來源是一個自動整理 GitHub Trending 的網站。**貼文的三個賣點與這張卡片逐字對應**，可見貼文是照 Trending 卡片的摘要寫的，不是作者自己的使用心得。
  - 圖 2（README 主畫面截圖）：Telegram 式介面，左欄是四個各有名字的 bot，右邊是對話，右上角可選模型。
  - 圖 3（README 電腦面板截圖）：右側面板顯示 bot 的桌面即時預覽，「Runs on」有三個選項：**Cloud box、This Mac、Off**，截圖中選的是 Cloud box。
  - 圖 4（README 詢問卡截圖）：bot 的提問以卡片形式出現在對話裡，使用者點選項回答。
- **作者留言補充**：只有一則，貼出 repo 連結（附 GitHub 預覽卡，卡片文字是 repo 的一句話簡介）。
- **網友留言重點**：
  - **唯一的實際使用回報是負面的**：`141319mns` 說用過了，能力跟 Grok Bot 還是差很多。另有兩則只說「好棒」「超好用」，沒有細節。
  - 有人點名 `meta.ai`（Meta 的 AI 帳號，非一手資料）問它與 Hermes、與 Grok Bot 的差別。回覆的重點是：差別在架構而不是模型強度，它吃使用者本機已登入的 CLI，每個 bot 的電腦是雲端桌面、Local VM、本機三選一。這與 README 的說法一致，也再次說明「Local VM」只是選項之一。
  - GitHub 上留言最多的 8 則全是功能 PR（連接器 OAuth、群組討論流程、同主機 Docker socket、即時語音、決策模型挑選等），沒有針對沙盒隔離失效的回報；未關閉的 issue／PR 共 1,115 則，專案變動很快。
- **2026-11-17 登入補讀**：
  - **Threads 留言**：登入後以「熱門」「最新」兩種排序各捲到底、子回覆全部點開，看到的仍是同樣 12 則；貼文標示 15 則，頁面底部註明「部分新增回覆無法顯示」，其餘 3 則平台不顯示。沒有新的留言內容。
  - **README 另外 4 張截圖**（開原圖看過）：
    - 圖 5（模型選單）：右上角下拉選單左側是一排供應商圖示，展開的那一組標題是 Antigravity（附版本號），底下列出 Gemini 3.1 Pro、Gemini 3.6 Flash 各種推理強度，以及 Claude Sonnet 4.6、Claude Opus 4.6、GPT-OSS 120B。可見它除了 README 徽章寫的 Claude、Codex 之外，也能把本機的 Antigravity 當成模型來源，一個來源底下再選模型。
    - 圖 6（已連接的應用程式）：標題寫「Apps your bots can use through Composio」，上方黃色提示要**先在設定裡填自己的 Composio 專案金鑰**才能連；清單有 Slack、GitHub、Gmail、Google 日曆／試算表／文件／雲端硬碟、Notion、Linear、Sentry，每列一個 Connect 按鈕。
    - 圖 7（右鍵選單）：對左欄的 bot 按右鍵，有釘選、設為 Chief of Staff、標為未讀、編輯個人檔案、複製、複製對話 ID、從側欄隱藏、刪除。
    - 圖 8（設定頁的 Connections）：金鑰區說明「所有 bot 共用，存在本機、不會再顯示」，有三把選填金鑰：Composio 專案金鑰、Box API 金鑰（截圖中顯示已連線）、OpenCode Go API 金鑰。左側分頁另有 General、Local VM、Voice。
- **對分析的影響**：
  1. **「資料不用擔心傳到外面」說得太滿**：README 寫的是 harness 伺服器跑在 `127.0.0.1`、對話紀錄與金鑰存在本機。但圖 3 顯示 bot 的電腦可以是雲端 Linux 桌面（Cloud box），README 也寫可經 Composio 連 500 多個外部服務，而模型本身是呼叫 Claude、Grok 等雲端供應商。所以「本地優先」指的是控制面與資料存放，不是整條資料路徑都不出機器。已在第 1 節引文下方加註。
  2. **「Local VM」只是執行位置選項之一**：另有雲端桌面與本機桌面。先前僅依 README 簡介判斷 Windows 不支援宿主機控制並不完整；v0.1.155 專門文件已列 Windows x64 本機控制，詳見第 2.3、4 節。
  3. **補一則使用者負評**：留言有人用過後認為能力與 Grok Bot 差很多。原筆記第 4 節稱它「生產級」，那是依 README 與原始碼結構下的判斷，沒有使用實證；已在第 4 節加註。
  4. 貼文沒有任何實測內容（圖 1 是自動產生的 Trending 卡片），本筆記的技術細節全部來自 README 與原筆記的原始碼調研，與貼文無關。
  5. 維持歸檔、不開任務。
  6. **2026-11-17 補讀**：新看的 4 張截圖替第 1 點補了具體證據——外部服務是經 Composio 連出去（要另填金鑰），雲端桌面要 Box 的 API 金鑰，這兩條都是離開本機的資料路徑；Local VM 在設定頁是獨立分頁，是選用項目。留言沒有新內容。結論不變。

---

## 1. 核心內容摘要與貼文主張（Executive Summary）

Threads 作者 `@otto.scope` 介紹：
> 「這專案一天狂漲快兩千顆星，它是一個開源的 Grok Bot 替代方案，可以讓你用現有的 Claude 或 Grok 帳號，在自己的環境跑出一群 AI 機器人團隊。🚀 可以串接你現有的訂閱帳號，不用為了用 Agent 又去訂新服務。🛡️ 最強的是它內建了 Local VM，讓 AI 可以直接在隔離的虛擬機裡跑指令。🏠 採用本地優先架構，所有程序都跑在 127.0.0.1，資料不用擔心傳到外面。最聰明的地方在於那個虛擬機設計，讓 AI 能在受控環境幫你寫程式、跑測試。」

> 註（2026-11-16）：貼文的三個賣點照抄自附圖的 GitHub Trending 資訊卡。其中「資料不用擔心傳到外面」過度簡化：README 的「本地優先」是指 harness 伺服器與對話紀錄、金鑰在本機；bot 的電腦可選雲端桌面，也可經 Composio 連外部服務，模型呼叫本來就會送到雲端供應商。

經調研官方原始碼，該專案正是社群高度關注的 **OpenMausBot（MausBot）**，定位為 **Grok Bot、Meta Muse、OpenAI dots、Cue by Manus 的開源本地化替代品**。它採用 Telegram 式的通訊軟體介面，側邊欄中的每個機器人都是一個具備自身記憶、模型與電腦環境的獨立 Agent。

---

## 2. 底層技術架構深挖（Technical Deep Dive）

### 2.1 雙行程解耦架構（Two-Process Architecture）

OpenMausBot 徹底分離了「使用者介面」與「Agent 執行載體」：

```
+-----------------------------------------------------------------------------------+
|                        OpenMausBot 雙行程執行架構                                 |
+-----------------------------------------------------------------------------------+
|  [App 前端] React 19 + Tailwind + Electron (127.0.0.1:5199)                       |
|    - 聊天介面、模型選擇器、電腦操作畫面檢視器 (WebContentsView CDP 驅動)         |
|    - 零本機傳輸層 (Zero client-side transports)，僅接收單一 SSE 事件流摺疊為 State|
|                                       │                                           |
|              HTTP Commands            │  Single Canonical SSE Event Stream        |
|                                       ▼                                           |
|  [Harness Server 後端] Node.js 服務 (127.0.0.1:8799)                              |
|    - Driver Registry: 驅動本地 claude / codex / grok 等 CLI (stream-JSON / ACP)   |
|    - Permission Broker: 攔截權限請求，管理審批模式 (Full / Ask / Approve for me)  |
|    - Event Bus: 將各 Provider 的原生事件正規化為規範化 NDJSON 稽核日誌            |
|                                       │                                           |
|             +-------------------------+-------------------------+                 |
|             ▼                                                   ▼                 |
|  [執行環境：分別配置]                                 [外部整合]                  |
|    - Local VM：容器桌面                               - Boat API (雲端 Linux)   |
|    - Bot Box：bubblewrap 行程沙盒                     - Composio (500+ SaaS 連接)|
|    - Bot Box 網路：Egress Gate + Harness Gate；與 Local VM 互斥                    |
+-----------------------------------------------------------------------------------+
```

### 2.2 Local VM 與 Bot Box 沙盒隔離細節（`server/bot-box/`）

以 v0.1.155 為範圍：**Local VM 是容器桌面，Bot Box 是另加的 bubblewrap 行程沙盒**。Bot Box 主要預設用於 Cloud home，並非所有桌面環境都預設啟用；該版在 Bot Box 啟用時拒絕 Local VM，不能把兩者當成同一機制。來源：[Local VM](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/local-vm-box.ts)（容器與互斥行為依審查報告修正，本次來源頁未能重新取得）、[Bot Box 啟用條件](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/detect.ts)（本次已核對）。以下描述 Bot Box，不代表 Local VM 的安全邊界。

1. **檔案系統邊界**：
   - `/usr`、`/etc`、`/opt` 以及伺服器自身的程式碼目錄皆以**唯讀（Read-Only）**方式掛載。
   - 應用資料目錄 `~/.openmausbot` 以私有空白目錄遮蔽，這不等於隔離宿主機所有憑證。
   - 除工作目錄外，仍保留可讀寫的引擎 HOME 與引擎登入資料，也可掛回額外指定路徑；不能宣稱只有當次工作目錄可寫。來源：[v0.1.155 掛載規劃](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/plan.ts)（本次依審查報告修正；來源頁未能重新取得）。
2. **行程與命名空間隔離**：
   - 啟用獨立的 PID Namespace，沙盒內部的 Agent 無法看見或干擾宿主機與其他 Agent 的運作行程。
   - 獨立的私有 `/tmp`、`/var/tmp`、`/run`、`/dev`、`/proc`。
3. **兩道網路閘門與獨立審批機制**：
   - **Egress Gate**：出站代理限制私有、loopback 與 link-local 等目的位址，以降低 SSRF 風險；不作全面防止憑證外洩的保證。
   - **Harness Gate**：限制沙盒可存取的內部路由，是第二道網路閘門；不是 Permission Broker。來源：[Harness Gate](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/harness-gate.ts)。
   - **Permission Broker**：審批取決於模式與既有授權。私有檔案的簡單讀取只是自動放行條件之一；Full access 可自動批准，不能宣稱寫入、刪除或複合指令一律須人工批准。來源：[審批程式碼](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/auto-approve.ts#L94-L121)。此兩份程式本次未能重新取得，依審查報告更正，未做執行驗證。

### 2.3 電腦使用（Computer Use）整合方案

> 本節依版本內整合文件核對平台支援，未實裝驅動或驗證桌面控制。

在桌面端操作上，OpenMausBot 採取了嚴格的收斂策略：
- **拒絕脆弱方案**：完全摒棄 `cliclick`、`robotjs`、`nut.js` 或 Python 臨時腳本。
- **本機控制驅動**：v0.1.155 文件明列 macOS、Windows x64 與封裝 Ubuntu x64 的 `cua-driver`；Windows 隨附 `cua-driver.exe`、背景 helper 與配對 SDK，以私有 named pipe 連線。桌面預覽截圖與滑鼠／鍵盤控制是不同能力，不能由舊截圖只有「This Mac」就判定 Windows 不支援控制。來源：[版本內整合文件](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/docs/computer-use-integration.md)（2026-12-17 核對文件，未實裝）。
- **瀏覽器操作**：直接利用 Electron 內建的 Chromium，透過 `WebContentsView` 搭配 `webContents.debugger`（CDP 協議）驅動，免安裝外部 Chrome 或 280MB 的 Playwright 套件。

---

## 3. 與本機資安架構之對照與借鏡價值

OpenMausBot 的設計與我們在四大 Agent（Antigravity / Claude / Codex / Hermes）推進的資安標準高度共鳴：

| 評估維度 | OpenMausBot 的設計 | 本機資安防線（`harness-guard` / `GLOBAL_RULES`）對照 |
| :--- | :--- | :--- |
| **金鑰與資料夾保護** | Bot Box 遮蔽應用資料目錄，但保留引擎 HOME、登入資料及可選掛載，並非全面憑證隔離。 | 本機授權邊界須獨立核對，不能由應用目錄隱藏推定所有金鑰皆受保護。 |
| **網路出站與 SSRF 防禦** | Egress Gate 強制攔截 Link-Local（169.254.169.254）與本機端口。 | 外部來源零信任：嚴禁讀取本地未授權服務、攔截危險下載命令。 |
| **指令審批防弊** | 私有檔案簡單讀取僅是一種放行條件；Full access 可自動批准，行為依模式與授權而定。 | 本機危險指令規則須另行執行，不能把 Permission Broker 視為無條件阻擋寫入的機制。 |
| **MCP 控制面隔離** | 匯出的 MCP Server 僅開放任務下發與查詢，**嚴格關閉審批授予與金鑰導出**。 | 第三方 MCP 零信任防線：唯讀審核，嚴防惡意指令外溢。 |

---

## 4. 評估結論與處置

1. **專案價值判定**：
   - OpenMausBot 提供多 Agent 本地編排架構（依文件判斷，未實際使用；Threads 有使用者回報能力與 Grok Bot 差很多）。Egress／Harness Gate 與掛載規劃可供參考，但須連同模式、保留憑證及額外掛載評估，不能當作全面隔離保證。
2. **處置決策**：
   - 目前已有既有 Agent 調度與攔截層，因此不安裝。v0.1.155 提供 `OpenMausBot-0.1.155-setup.exe`，且版本內文件已支援 Windows x64 本機桌面控制；雲端桌面、Local VM 與本機控制是不同選項，不能宣稱 Windows 只剩前兩種。此為文件能力核對，非本機驗收。
   - 將其架構與沙盒設計精華納入本庫知識庫，標記為 **`status: archived` 歸檔備查**，不衍生額外代碼任務。
