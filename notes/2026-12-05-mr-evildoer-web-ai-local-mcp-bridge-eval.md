---
id: "2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval"
title: "mr_evildoer_《web-ai-local-mcp 網頁版 AI 操作本地檔案》評估：Antigravity 與網頁版 Gemini 額度互補、Streamable HTTP 橋接架構與 Windows 安全邊界"
source_url: "https://www.threads.com/@mr_evildoer_/post/Dgjshw2D2Bw"
source_platform: "Threads / GitHub"
author: "mr_evildoer_ (729-chazi)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-webaimcp"
status: archived
cluster: 3
cluster_role: "網頁AI本地MCP橋接"
short_title: "web-ai-local-mcp評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 4
source_replies: 3
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@mr_evildoer_/post/Dgjshw2D2Bw，計 28 讚、3,031 瀏覽）、作者 2 則補充回覆與 1 則網友回覆、視覺判讀全部 4 張實拍截圖（GitHub 預覽、Agent 思考與寫檔、Gemini Custom MCP 權限與 127.0.0.1/activity 監控面板、macOS Terminal 即時日誌），並直連 GitHub 一手倉庫 729-chazi/web-ai-local-mcp（README.md、requirements.txt、safety.py、server.py）完成技術與安全實查。"
tags:
  - mcp
  - streamable-http
  - gemini-web
  - antigravity
  - cloudflared
  - quota-routing
  - security-boundary
---

# mr_evildoer_《web-ai-local-mcp 網頁版 AI 操作本地檔案》評估：Antigravity 與網頁版 Gemini 額度互補、Streamable HTTP 橋接架構與 Windows 安全邊界

- **來源連結**：[mr_evildoer_ Threads 貼文（@mr_evildoer_/post/Dgjshw2D2Bw）](https://www.threads.com/@mr_evildoer_/post/Dgjshw2D2Bw)（短網址 `https://www.threads.com/share/BBPiEP7Nqc`）
- **官方一手倉庫實查（`2026-12-05`）**：
  - GitHub 倉庫：[`729-chazi/web-ai-local-mcp`](https://github.com/729-chazi/web-ai-local-mcp)（`14` stars、`1` fork、`MIT` 授權、建立與最近推送於 `2026-12-05`）
  - 依賴：`mcp>=2.3.0`（Python 3.10+、`Starlette`、`cloudflared`）
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚪ 已封存 (Archived)`（衍生任務已併入 `T-20261122-03`）
- **相關交叉參照**：
  - [`notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md`](./2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md)（`T-20261122-03`：Google AI Pro 跨產品額度池與溢出點數邊界）
  - [`notes/2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff.md`](./2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff.md)（Streamable HTTP MCP 橋接架構對照）

---

## 0. 原始資料盤點（貼文、4 張截圖、3 則留言與 GitHub 一手原始碼）

- **貼文與作者補充（`2/2` 則作者回覆 + `1` 則網友留言）**：
  - 作者發想動機：Google AI 訂閱中 **Antigravity IDE 與網頁版 Gemini 額度池是分開的**；當 Antigravity 額度耗盡時，網頁版 Gemini 額度仍滿，因此打造本地 Streamable HTTP MCP 橋接工具。
  - 作者補充 1（附 4 張圖）：展示實際運作畫面；補充 2：說明目前支援 **Gemini 網頁版（`+ Custom`，搭配 Task 模式最佳）** 與 **ChatGPT 網頁版（Developer Mode）**，**Google AI Studio 網頁版暫不支援**（尚未開放自訂遠端 MCP）。
  - 網友回覆（`mocaholicz`）：表達肯定並表示將試用（無勘誤）。
- **圖片逐張盤點（`4/4` 張，皆已視覺判讀）**：
  1. **圖 1（GitHub README 深色頁）**：語言組成 **Python 91.1% / Shell 8.9%**，列出相容性矩陣（Gemini 網頁版已實測通過、ChatGPT 協議兼容、AI Studio 不支援）。
  2. **圖 2（Gemini 網頁端思考與工具呼叫）**：顯示 `@Web Ai Local Mcp` 與 `Files` 工具並發呼叫，正在修改本地安全與活動監控腳本。
  3. **圖 3（左：Gemini Custom MCP 授權；右：`127.0.0.1:8765/activity` 監控面板）**：
     - 左側顯示作者將 5 項唯讀工具與 **3 項寫入／執行工具（`Write file`、`Edit file`、`Run command`）全設為「始終允許」**，避免操作途中頻繁跳出確認彈窗。
     - 右側監控面板每 2 秒輪詢更新，依專案分組（圖中顯示 `OutOfMinds (107)`、`web-ai-local-mcp (44)`、`gemini-local-mcp (17)`），記錄修改行數與命令退出碼（含 `>180s` 逾時警示）。
  4. **圖 4（macOS Terminal 即時日誌）**：以 `tail` 輸出 `[時間] [專案] ✏️ 修改文件 / 💻 執行命令`（例如 `xcrun devicectl`、`xcodebuild`、測試輪詢等 iOS/Swift 開發動作）。
- **GitHub 一手原始碼實查（`server.py`、`safety.py`）**：
  - 透過 `cloudflared`（強制 `--protocol http2` 避免 QUIC `530` 斷流）建立免網域臨時 HTTPS 隧道，將路徑設為 `/mcp/<32位隨機英數字金鑰>`（可存在 `.mcp_secret`），無須自購網域與 OAuth。
  - 提供 10 個工具：`list_files`、`read_file`、`search_files`、`write_file`、`edit_file`、`run_command`、`start_background_command`、`get_background_job`、`list_skills`（掃描 `~/.gemini/antigravity/skills`、`~/.agents/skills` 與 `GEMINI.md`/`AGENTS.md`）、`read_skill`。
  - `/activity` 監控頁面透過 `is_local_only_request` 限制僅本機 `127.0.0.1` 可開啟，經過隧道的請求回傳 `403`。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`mr_evildoer_`（GitHub：`729-chazi`，macOS / iOS Swift 開發者）。
- **What**：開源本地 Streamable HTTP MCP 橋接器 `web-ai-local-mcp`（MIT），讓網頁版 AI 透過 Cloudflare 臨時隧道讀寫本地檔案、讀取 Antigravity skills、非同步執行終端命令，並附帶本機即時 Diff 審計儀表板。
- **Why**：在本地 IDE/CLI（如 Antigravity）額度用盡時，接續利用網頁版 Gemini／ChatGPT 尚未消耗的額度，並省去自建網域與 Cloudflare Access OAuth 的部署門檻。
- **How**：

```text
Gemini / ChatGPT 網頁端 (Custom MCP, 無驗證)
       │  HTTPS Streamable HTTP (強制 HTTP/2，避開 QUIC 530)
       ▼
cloudflared 臨時隧道 (https://xxxx.trycloudflare.com/mcp/<32字元金鑰>)
       │
       ├──▶ /mcp/<secret> ──▶ server.py (讀寫檔案 + Skills 掃描 + 非同步命令 + safety.py)
       └──▶ /activity     ──▶ 本機限定 (經公網隧道訪問直接 403，顯示紅綠 Diff 與命令退出碼)
```

- **When & Where**：macOS 開發環境（特別是 Xcode / Swift 模擬器開發）且需臨時把網頁版 AI 當本地 coding 代理使用時；**目前尚未支援 Windows**。
- **Key Metrics / Numbers**：號稱 `10` 秒啟動、路徑帶 `32` 位隨機金鑰、`10` 個 MCP 工具、`/activity` 每 `2` 秒刷新、上線當日 `14` stars（屬極早期個人工具，無效能 benchmark）。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - **額度路由對照**：本庫 `T-20261122-03` 正待整理 `docs/google-ai-pro-ecosystem-and-credit-routing.md`；本案直接印證實務痛點——Google 生態中 Antigravity 與網頁版 Gemini 額度確實分離，且 Gemini 網頁版已支援直接填入無 OAuth 的 Streamable HTTP MCP 端點。
  - **本機安全與跨平台對照**：維護者主力環境為 **Windows 11**，且已有 Hermes + Claude Code + Codex + Antigravity 多工協作與 `SanHsien/agent-safety-checks` 零信任防入侵規則。
- **落差與風險判斷**：
  1. **OS 不相容（直接阻斷照搬）**：檢視 `safety.py` 與 `start.sh` 可確認該工具深度綁定 macOS（`pbcopy`、`osascript`、`brew`、`os.setsid`/`killpg`），保護路徑也只列 `/Users`、`/Volumes`、`/System`、`/Applications`、`diskutil`，**完全沒有 Windows 系統路徑（`C:\Windows`、`%APPDATA%`）或 PowerShell/CMD 危險指令防護**，不可直接在 Windows 主力機執行。
  2. **「公網臨時隧道 + 網頁 AI 全部始終允許 + `run_command`」的提示詞注入高風險**：
     - 雖然 32 字元路徑金鑰可防外部掃描猜中端點，但真正風險來自**網頁版 AI 端**：當 Gemini 網頁版設定 `Write file`、`Edit file`、`Run command` 為「始終允許」後，只要對話中讀入任何外部網頁、貼文或待修專案裡藏有間接 Prompt Injection，就可能直接對本地電腦下達寫檔或執行命令（`safety.py` 的黑名單 Regex 無法窮舉所有 PowerShell／Python 單行指令）。
     - `list_skills` 還會把本機 `~/.gemini/antigravity/skills` 與 `~/.agents/skills` 暴露給網頁端。
  3. **值得採納的設計模式（不照搬程式，擷取設計）**：
     - **強制 `--protocol http2` 解決 `cloudflared` 隧道 `530` 斷流**；
     - **`start_background_command` + `get_background_job` 非同步輪詢模式**（避免長指令卡死 HTTP 請求或觸發重複迴圈風控）；
     - **本機限定 `/activity` 即時 Diff 與退出碼監控面板**（`is_local_only_request` 阻斷公網存取監控頁）。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261205-02`**｜**[優先級：低]** 評估「網頁版 AI（Gemini/ChatGPT）透過 Streamable HTTP MCP 接棒本地工作區」的 Windows 最小安全邊界與唯讀/沙盒設計，整合入 `docs/google-ai-pro-ecosystem-and-credit-routing.md`（銜接 `T-20261122-03`）
  - **狀態**：⚪ 不做（已併入 `T-20261122-03` 統一更新 `docs/google-ai-pro-ecosystem-and-credit-routing.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\google-ai-pro-ecosystem-and-credit-routing.md`（收錄於集群 3；**不直接安裝或於本機啟動 `729-chazi/web-ai-local-mcp`，亦不對外開放具 `run_command` 權限的公網隧道**）
  - **具體做法**：
    1. 在撰寫或更新 `docs/google-ai-pro-ecosystem-and-credit-routing.md` 時，補充「Antigravity 耗盡後的網頁版 Gemini 額度接棒方案」專節，比較三種安全性分級：(a) 純對話貼上脈絡、(b) 唯讀限定單一專案目錄的 Streamable HTTP MCP（禁用 `run_command` 與全域 skills 掃描）、(c) 完整讀寫＋執行命令橋接（標示高風險與必須置於隔離 VM/Sandbox 的前提）。
    2. 摘錄 `web-ai-local-mcp` 的三個可借鏡工程模式（`cloudflared --protocol http2`、背景任務 `job_id` 輪詢、`/activity` 本機限定 Diff 審計頁）與兩項 Windows 移植必須補齊的硬防線（禁止 `run_command` 預設「始終允許」、嚴格鎖定單一工作目錄且拒絕跨盤與全域 `~/.claude`/`~/.hermes` 讀取）。
  - **驗收標準（DoD）**：`docs/google-ai-pro-ecosystem-and-credit-routing.md` 包含上述網頁版 Gemini MCP 接棒安全性分級對照表與 Windows 移植硬防線說明，無鼓勵對主力機開放無防護 `run_command` 之建議，且 `python tools/verify_inbox.py` 驗證通過。
