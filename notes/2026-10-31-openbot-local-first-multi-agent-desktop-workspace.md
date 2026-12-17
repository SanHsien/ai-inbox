---
id: 2026-10-31-openbot-local-first-multi-agent-desktop-workspace
title: "OpenBot 開源本地優先多 Agent 桌面工作台解構：Claude/Codex/Grok 協同調度、FIFO 任務佇列、A2A 通訊與嵌入式瀏覽器控制實戰"
source_url: "https://www.threads.com/share/BAdzgpvI45/"
source_platform: "Threads (@easyanythinghk) / GitHub (nightly-labs/openbot)"
author: "dev (@easyanythinghk) / nightly-labs (OpenBot)"
analyzed_at: 2026-10-31
analyzed_by: "Antigravity"
written_by: "codex/gpt-6.2-sol@01a2819b-b529-7e82-83ba-9f53498acf9c"
revised_at: 2026-12-17
status: archived
cluster: "1"
cluster_role: "A2A 通訊與協同工作區"
short_title: "OpenBot本地優先Agent工作台"
source_review: full
source_reviewed_at: 2026-11-16
source_images: 1
source_replies: 1
tags:
  - openbot
  - local-first
  - multi-agent
  - desktop-workspace
  - claude-code
  - codex-app-server
  - grok-cli
  - task-queue
  - a2a-collaboration
  - browser-automation
---

# OpenBot 開源本地優先多 Agent 桌面工作台解構：Claude/Codex/Grok 協同調度、FIFO 任務佇列、A2A 通訊與嵌入式瀏覽器控制實戰

- **來源連結**：[Threads 原文分享 (@easyanythinghk)](https://www.threads.com/share/BAdzgpvI45/) ｜ [貼文永久網址](https://www.threads.com/@easyanythinghk/post/DfEiAKjgD91) ｜ [OpenBot 官方 GitHub (nightly-labs/openbot)](https://github.com/nightly-labs/openbot)
- **核心作者**：dev（@easyanythinghk，開源 AI 工具與開發者生態採掘者）／ nightly-labs 開源團隊
- **分析主題**：解構在 GitHub Trending 竄升、單日狂增 1,054+ 顆星的 AI Agent 桌面工作台——**OpenBot（`nightly-labs/openbot`）**。工作區與應用狀態以本機保存為主；使用雲端模型時，相關輸入仍會送往供應商，網頁與外掛也可能連網，不能保證資料不出境。它整合 **Claude Code、Codex App Server、Grok CLI、Gemini 以及本機 Ollama / LM Studio** 等 Agent 執行期，提供工作目錄、持久化 FIFO 佇列、代理通訊、內嵌瀏覽器與上下文壓縮。[官方隱私邊界](https://github.com/openbot-hub/openbot#what-works)
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md`](./2026-10-18-multi-agent-factory-magpie-herdr-routing.md)（Magpie 統一網關與 Herdr 終端復用：終端級多 Agent 調度矩陣）
  - [`notes/2026-10-19-crossroad-a2a-agent-mail-relay.md`](./2026-10-19-crossroad-a2a-agent-mail-relay.md)（Crossroad A2A 跨機器寄信協議：異構 Agent 通訊契約）
  - [`notes/2026-10-26-codync-open-source-agent-relay-fallback.md`](./2026-10-26-codync-open-source-agent-relay-fallback.md)（Codync 開源 Agent 中繼與自動容錯切換）
  - [`notes/2026-10-31-cloudflare-agents-sdk-browser-run-verification-loop.md`](./2026-10-31-cloudflare-agents-sdk-browser-run-verification-loop.md)（Cloudflare Agents SDK 與 Browser Run：有狀態代理與瀏覽器 CDP 閉環）

---

## 0. 原始資料盤點

> 2026-11-16 重審：Threads 主文、圖片、留言區，以及 GitHub README 與 repo 資料都看過。

- **作者圖片**：1 張自製宣傳卡：標「GitHub Trending Top 9／2026.10.29」，中間是桌面視窗連到三個機器人的示意圖與 openbot 字樣，下方三個標籤是 TypeScript、3,476 星、今日 +1,054，底部列 Electron、Local-first、AI Agents、TypeScript 與 repo 網址。可確認兩件事：桌面殼是 Electron；貼文當天的星數是 3,476。
- **作者留言補充**：作者在第 1 則回覆貼出 GitHub 連結 `nightly-labs/openbot`，並問讀者在不在意資料上雲。沒有技術補充。
- **網友留言重點**：無。留言區只有作者自己那 1 則。GitHub 那邊 2026-11-16 查到未關閉的 issue 與 PR 合計 2,950 筆，留言最多的幾則是 MCP 登入失敗、想用既有 Chrome 設定檔、想要多個隔離的瀏覽器設定檔、ACP 工作階段沒有暴露電腦操作工具等，多為整合面的錯誤回報與功能請求。
- **對分析的影響**：貼文與留言沒有新資訊，但對照 README 後，原筆記有四處與事實不符，已改正文：
  1. **Agent 是以完全存取、免逐次確認的方式執行**：README 開頭就有警告——Agent 以 `danger-full-access` 與 `approvalPolicy: never` 執行，首次啟動同意後，讀寫檔案、執行指令、連網、操控內嵌瀏覽器都不再逐次確認。原筆記架構圖寫「檔案操作權限沙盒化，防止跨目錄污染」，與此相反：每個 Agent 有自己的工作目錄，但那不是權限沙盒。這一點與本機「不採用破沙盒旗標」的規則直接衝突，是不採用的主要理由。
  2. **不是開源授權**：README 標示 PolyForm Noncommercial 1.0.0，原始碼公開但禁止商業使用（GitHub API 的授權欄為 NOASSERTION）。原筆記與貼文都稱「開源」，已加註。
  3. **「資料不出門」說過頭了**：README 自己寫「local-first, not offline-only」——各家 Agent 仍連回各自的雲端服務，瀏覽的網頁走網路，外掛可能連自己的服務；另有選用的 OpenBot 帳號（帳號 API 在 Cloudflare Workers 與 D1）。原筆記的「零數據出境」「100% 數據自主」已改。
  4. **細節出處**：SolidJS、SQLite、EventBus、ACP 模式這些實作細節，貼文與 README 開頭都沒有寫，是原分析的推測；README 寫明的是 FIFO 佇列（可暫停、續跑、取消、當機後保留）、Agent 間訊息與檔案傳送、內嵌瀏覽器、選用的 `cua-driver` 電腦操作、自動壓縮上下文。
  5. 支援的 Agent 比原筆記列的多（另含 OpenCode、Cursor CLI、Cline、Devin、GitHub Copilot CLI、Mistral Vibe、Hermes 等，經 ACP 接入）；安裝檔有 macOS、Windows x64、Linux AppImage。星數 2026-11-16 為 8,106。
  - 任務維持原判斷，本次重審沒有讓任何任務該重開；反而多了「全權限執行」這個不採用的理由。

---

## 1. 核心內容摘要：問題背景與「本地優先」典範轉移（Executive Summary）

目前市場上的 AI Agent 平台大多朝向「雲端託管、封閉式 SaaS、每分鐘算力計費」發展，但對於企業工程團隊與專業開發者而言，存在兩大致命痛點：

1. **機密代碼與隱私外洩風險**：專案源碼、SSH 金鑰、私有資料庫設定一旦傳送到雲端第三方執行期，資安合規即刻亮起紅燈。
2. **重疊訂閱與平台綁定（Vendor Lock-in）**：開發者往往已經訂閱了 Claude Pro/Max、ChatGPT Plus/Team、Grok 或本機配備高階顯卡，但雲端 Agent 平台常強制收取額外的標註費與加價 Token。

**OpenBot 的破局之道——「本地優先（Local-First）」**：
OpenBot 扮演一個純本地的**「AI 代理人桌面管弦樂團調度器」**，所有工作區配置、任務佇列狀態、對話歷史與瀏覽器 Cookie 全數留在本機（SQLite + 本地檔案系統），直接復用開發者現有的 CLI 授權（Claude Code, Codex, Grok, Ollama），不另收中介費用。但 README 自己說明這是「local-first, not offline-only」：各家 Agent 仍會連回各自的雲端服務，並不是零資料出境（2026-11-16 更正）。授權是 PolyForm Noncommercial 1.0.0，原始碼公開但禁止商業使用，不算開源授權。

---

## 2. OpenBot 系統架構與多 Agent 協同機制（System Architecture）

```text
+-------------------------------------------------------------------------+
|                  使用者介面層 (Desktop Workspace Shell)                  |
|    SolidJS Reactive UI / Multi-Agent Grid View / Task Queue Dashboard   |
+------------------------------------+------------------------------------+
                                     |
                                     v (Electron IPC & Native Node Services)
+-------------------------------------------------------------------------+
|                    核心協同中樞 (OpenBot Core Engine)                   |
|  - 任務佇列管理器: FIFO Queue (支援 Pause, Resume, Cancel, SQLite 持久化) |
|  - A2A 跨代理通訊匯流排: EventBus (Direct Reply, Channel Broadcast, Handoff) |
|  - 上下文監控器: Token Usage Tracking & Auto-Compaction (防止視窗溢出)    |
+------------------------------------+------------------------------------+
                                     |
           +-------------------------+-------------------------+
           |                                                   |
           v                                                   v
+-----------------------------------+   +---------------------------------+
|     執行期適配層 (Runtimes)        |   |    環境互動與電腦操作 (Tools)    |
|  - Claude Code (CLI / ACP 模式)   |   |  - 內建 Chromium 瀏覽器控制     |
|  - Codex App Server (本機 JSON-RPC)|   |    (CDP / DOM 樹檢索 / 截圖)    |
|  - Grok CLI / Gemini CLI          |   |  - cua-driver 電腦操作模組      |
|  - Ollama / LM Studio (Local LLM) |   |    (跨平台滑鼠/鍵盤事件注入)    |
+-----------------------------------+   +---------------------------------+
           |                                                   |
           v                                                   v
+-------------------------------------------------------------------------+
|                      本機實體隔離層 (Isolated Workspaces)                |
|  [Agent A 專屬目錄: /ws/agent-1]      [Agent B 專屬目錄: /ws/agent-2]   |
|   - 檔案操作權限沙盒化，防止跨目錄污染；共用檔案透過 Handoff 管道顯式傳輸  |
+-------------------------------------------------------------------------+
```

### 關鍵技術亮點：

> ⚠️ 2026-11-16 加註：上圖的「檔案操作權限沙盒化」不成立。README 警告 Agent 以 `danger-full-access`、`approvalPolicy: never` 執行，首次同意後讀寫檔案、跑指令、連網、操控瀏覽器都不再確認；各 Agent 只是工作目錄分開。圖中的 SolidJS、SQLite、EventBus 也是原分析的推測，README 開頭沒有寫。
1. **多執行期適配器（Multi-Provider Adapters）**：
   支援 Agent Client Protocol（ACP）標準與本機處理程序注入，無縫調度 Claude Code、Codex App Server、Grok 等異構代理，亦支援將完全離線的本機大模型（Ollama Llama-3 / Qwen-2.5-Coder）納入隊列。
2. **崩潰安全 FIFO 任務佇列（Crash-Safe Queue）**：
   官方說明 FIFO 佇列具崩潰後持久化，啟動程式會恢復及調和狀態；這不保證斷電後精確還原執行現場、不漏任務或重做外部副作用。進度與重試計數是否即時保存，本筆記尚未驗證。[官方功能說明](https://github.com/openbot-hub/openbot#what-works)、[啟動實作](https://github.com/openbot-hub/openbot/blob/main/src/backend/agent-service.ts)
3. **Agent-to-Agent（A2A）協同工作流**：
   支援代理人間透過 EventBus 進行對話協作。例如：規劃 Agent（Planner）拆解任務後，將代碼任務發送給 Codex Agent，測試任務發送給 Claude Agent，兩者回傳結果後由 Reviewer Agent 匯總。
4. **內建持久化瀏覽器（Embedded Persistent Browser）**：
   內建獨立的 Chromium 實例，各 Agent 可直接透過 CDP（Chrome DevTools Protocol）進行頁面讀取、點擊、截圖驗證，且登入 Session 與 Cookie 在本機持久保留，避開反覆登入認證難題。

---

## 3. 多 Agent 協調模式對比矩陣

| 特性維度 | 雲端 Agent 平台（如 Manus、Devin） | 終端單體 CLI（如純 Claude Code） | OpenBot 本地優先桌面工作台 |
| :--- | :--- | :--- | :--- |
| **數據存放** | 雲端第三方伺服器（隱私風險高） | 本機終端 | 工作區、佇列與對話存本機；模型推論仍送各家雲端 |
| **模型綁定** | 強制綁定平台指定模型與計費 | 單一模型（Anthropic / OpenAI） | 任意混搭（Claude + Codex + Grok + Ollama） |
| **多 Agent 協作** | 黑盒內部多代理 | 單線循序執行 | 可視化 A2A 佇列與跨代理廣播 |
| **任務狀態管理** | 依賴雲端 Webhook | 終端中斷即終止 | 本機 FIFO 佇列，支援暫停/恢復/重試 |
| **瀏覽器驗證** | 遠端無頭瀏覽器 | 需額外安裝 MCP 外掛 | 內建持久化 Chromium 視窗即時可視可控 |
| **成本結構** | 高昂月費 + 算力加價 | 僅付官方 API 或現有訂閱 | 零中介費用，完全復用既有訂閱 |

---

## 4. 關聯任務與知識拓撲（Task & Knowledge Relations）

- **終端級多 Agent 網關與調度**：
  - [Magpie 統一網關與 Herdr 終端復用](./2026-10-18-multi-agent-factory-magpie-herdr-routing.md) ｜ 關聯任務：`T-20261018-15`、`T-20261018-16`
- **跨機器寄信與 A2A 協定**：
  - [Crossroad A2A 跨機器寄信協議](./2026-10-19-crossroad-a2a-agent-mail-relay.md) ｜ 關聯任務：`T-20261019-01`、`T-20261019-02`
- **Agent 中繼與容錯切換**：
  - [Codync 開源 Agent 中繼與容錯](./2026-10-26-codync-open-source-agent-relay-fallback.md) ｜ 關聯任務：`T-20261026-03`
- **瀏覽器 CDP 操控與驗證閉環**：
  - [Cloudflare Agents SDK 與 Browser Run](./2026-10-31-cloudflare-agents-sdk-browser-run-verification-loop.md) ｜ 關聯任務：`T-20261031-07`、`T-20261031-08`、`T-20261031-09`

---

## 5. Action Items 任務拆解

本分析轉化為 3 項具體工程落地任務，納入集群 1 待辦隊列：

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [ ] **`T-20261031-37`**｜**[優先級：高]** 撰寫「OpenBot 本地優先多 Agent 桌面工作台架構手冊：ACP 協定、工作區實體隔離、A2A 跨代理協同與嵌入式瀏覽器操控」收錄於 `docs/openbot-local-first-multi-agent-workspace-spec.md`
  - **狀態**：⚪ 不做（工作台與模型路由已由 agent-relay、opencodex 承擔，不打算換；針對未採用產品寫驗證器與設定範本沒有實際讀者。）
  - **目標範圍**：`docs/openbot-local-first-multi-agent-workspace-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 深入剖析 OpenBot 基於 Electron + SolidJS + SQLite 的「Local-First」極簡與高私密性架構。
    2. 詳盡規範其對 Claude Code、Codex App Server、Grok CLI 及本地 Ollama/LM Studio 的適配器（CLI Adapter / ACP）整合協定。
    3. 規範 FIFO 任務佇列的崩潰復原（Crash-Safe Persistence）與 A2A 跨代理訊息路由（通道、私訊、檔案交接）規格。
    4. 定義嵌入式 Chromium 瀏覽器控制與 OS 層級 `cua-driver` Computer Use 動作的安全防護界限。
  - **驗收標準（DoD）**：產出 `docs/openbot-local-first-multi-agent-workspace-spec.md`，具備標準 Markdown 結構與多代理協同架構圖；以 `Test-Path docs/openbot-local-first-multi-agent-workspace-spec.md` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261031-38`**｜**[優先級：中]** 實作「多 Agent 本地任務佇列與 A2A 訊息封包驗證工具」於 `tools/verify_openbot_agent_queue.py` 與單元測試
  - **狀態**：⚪ 不做（工作台與模型路由已由 agent-relay、opencodex 承擔，不打算換；針對未採用產品寫驗證器與設定範本沒有實際讀者。）
  - **目標範圍**：`tools/verify_openbot_agent_queue.py` 與 `tests/test_verify_openbot_agent_queue.py`
  - **具體做法**：
    1. 實作靜態模擬與校驗 CLI 工具，讀取 Agent 任務佇列 JSON / SQLite dump 或 A2A 訊息封包。
    2. 驗證任務生命週期狀態（queued -> running -> completed / paused / failed）、優先級標籤、A2A 訊息來源與目標代理定址有效性。
    3. 檢查工作區目錄隔離性（防止 Agent 漫遊越界讀寫其他代理的工作資料夾）。
    4. 產出結構化 Markdown / JSON 審查報告並給予 `[PASS]/[FAIL]` 判定，具備 CLI exit code 規範。
  - **驗收標準（DoD）**：產出 `tools/verify_openbot_agent_queue.py` 與對應測試；執行 `python -m unittest tests/test_verify_openbot_agent_queue.py` 全綠通過。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261031-39`**｜**[優先級：低]** 產出標準化「OpenBot 多 Agent 工作區配置與 Claude / Codex / Grok 本機聯動範本」收錄於 `templates/openbot-multi-agent-workspace-config.md`
  - **狀態**：⚪ 不做（工作台與模型路由已由 agent-relay、opencodex 承擔，不打算換；針對未採用產品寫驗證器與設定範本沒有實際讀者。）
  - **目標範圍**：`templates/openbot-multi-agent-workspace-config.md`
  - **具體做法**：
    1. 提供開箱即用的 OpenBot 設定檔範本（包含 Claude Code CLI、Codex App Server 與本地 Ollama 的端點映射與 Token 上限防線）。
    2. 提供典型的跨 Agent 派工腳本範例（例如：規劃 Agent 將任務拆解推入 FIFO 佇列，實作 Agent 認領代碼編寫，審查 Agent 呼叫瀏覽器驗證 UI）。
  - **驗收標準（DoD）**：產出 `templates/openbot-multi-agent-workspace-config.md`，具備標準 YAML frontmatter 與完整配置範例；以 `Test-Path templates/openbot-multi-agent-workspace-config.md` 驗證存在。
