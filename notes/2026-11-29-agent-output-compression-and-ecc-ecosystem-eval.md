---
id: "2026-11-29-agent-output-compression-and-ecc-ecosystem-eval"
title: "LINE 舊筆記精選：輸出壓縮（caveman / bu-ketao）與高星 Agent 生態系（ECC / agency-agents / AGENTS.md / KohakuTerrarium）評估"
source_url: "https://github.com/JuliusBrussee/caveman"
source_platform: "LINE 歷史筆記 / GitHub"
author: "社群分享（JuliusBrussee / notoriouslab / affaan-m / msitarzewski / agentsmd）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-04"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "來源為使用者 2026-02 至 2026-04 LINE 歷史筆記彙整；已透過 GitHub API 核對全數 8 個開源專案之即時名稱、星數與授權。"
tags:
  - token-optimization
  - caveman
  - ecc
  - agents-md
  - multi-agent
status: done
cluster: 1
cluster_role: "精簡輸出與生態系"
short_title: "caveman與ECC生態系"
---

# LINE 舊筆記精選：輸出壓縮（caveman / bu-ketao）與高星 Agent 生態系（ECC / agency-agents / AGENTS.md / KohakuTerrarium）評估

- **來源連結**：[`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) ｜ [`notoriouslab/bu-ketao`](https://github.com/notoriouslab/bu-ketao) ｜ [`affaan-m/ECC`](https://github.com/affaan-m/ECC) ｜ [`msitarzewski/agency-agents`](https://github.com/msitarzewski/agency-agents) ｜ [`agentsmd/agents.md`](https://github.com/agentsmd/agents.md) ｜ [`Kohaku-Lab/KohakuTerrarium`](https://github.com/Kohaku-Lab/KohakuTerrarium) ｜ [`TheTom/turboquant_plus`](https://github.com/TheTom/turboquant_plus) ｜ [`Toolsai/auto-skill`](https://github.com/Toolsai/auto-skill)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（整理 `2026-02-20`、`03-07`、`04-01`、`04-03`、`04-06`、`04-19` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點

- **官方倉庫即時核對（`2026-11-29`）**：
  | 專案 | 倉庫 | 授權 / 星數 | 實查摘要與對本機價值 |
  | :--- | :--- | :--- | :--- |
  | `ECC`（原 `everything-claude-code`） | [`affaan-m/ECC`](https://github.com/affaan-m/ECC) | `MIT` / `312,638` stars | 跨 Claude Code / Codex / Cursor 的效能優化系統；支持選擇性載入 MCP（[官方 README `#context-window-management`](https://github.com/affaan-m/ECC#context-window-management) 提出每專案 `< 10` 個啟用 MCP、`< 80` 個啟用工具的操作建議，屬官方建議而非平台硬性上限，2026-12-03 查核；該段加入版本與日期未另考證） |
  | `agency-agents` | [`msitarzewski/agency-agents`](https://github.com/msitarzewski/agency-agents) | `MIT` / `171,168` stars | 144 個跨 12 部門 AI 員工角色庫（模板參考，不宜全數掛載以免污染上下文） |
  | `caveman` | [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) | `Apache-2.0` / `123,587` stars | Skill + CLI/Proxy/Auto/Cloud：壓縮回覆與工具輸出；官方節錄僅明確提到記憶檔壓縮會備份，工具輸出是否普遍可還原標為未查證（CLI 預設傳送使用統計，Auto/Cloud 另有傳輸） |
  | `bu-ketao`（不客套） | [`notoriouslab/bu-ketao`](https://github.com/notoriouslab/bu-ketao) | `MIT` / `57` stars | 繁體中文去客服腔規則集（現行官方 [`#實測結果`](https://github.com/notoriouslab/bu-ketao#實測結果) 公布 14 組範例合計由 8,853 降至 2,459 tokens，約省 72%，2026-12-03 查核；尚未取得早先筆記所寫 10 組說法之歷史版本快照） |
  | `agents.md` | [`agentsmd/agents.md`](https://github.com/agentsmd/agents.md) | `MIT` / `25,752` stars | 跨平台 `AGENTS.md` 開放格式規範（本機 `agent-assets` 與 `ai-inbox` 已採用） |
  | `turboquant_plus` | [`TheTom/turboquant_plus`](https://github.com/TheTom/turboquant_plus) | `Apache-2.0` / `7,026` stars | 論文 TurboQuant 開源實作（本機推論 KV Cache／量化研究備查） |
  | `KohakuTerrarium` | [`Kohaku-Lab/KohakuTerrarium`](https://github.com/Kohaku-Lab/KohakuTerrarium) | `Other` / `556` stars | 內建 Web UI / TUI 與 Codex OAuth 協作頻道（Terrarium-SWE）；社群轉述低額度方案易觸發限流（未附測試條件，列為未查證） |
  | `auto-skill` | [`Toolsai/auto-skill`](https://github.com/Toolsai/auto-skill) | `MIT` / `193` stars | 自進化 Skill 工具（低星，備查） |
- **對分析的影響**：`everything-claude-code` 已更名為 `affaan-m/ECC` 且達 312k stars；`caveman`（123.5k stars）具備工具輸出壓縮機制，但其工具輸出還原實作細節與 CLI/Auto/Cloud 資料外傳邊界尚待唯讀檢閱核實。

---

## 1. 核心內容摘要（5W1H 初篩）

- **What（核心收斂）**：
  1. **輸出與工具回傳壓縮**：本機全域規則已內建「語氣平實冷靜、極簡輸出、禁客套話」（與 `bu-ketao` 目標重合）；`JuliusBrussee/caveman` 進一步在 **工具輸出層（tool output）** 進行壓縮，直擊 Coding Agent 最耗 Token 的長 log／長 diff 回傳痛點（工具輸出還原機制、保存期限與失效條件尚待查證）。
  2. **MCP 選擇性載入與數量控制**：`affaan-m/ECC` [官方 README](https://github.com/affaan-m/ECC#context-window-management)（2026-12-03 查核版本）建議每專案保持少於 `10` 個啟用 MCP、少於 `80` 個啟用工具，並支持按需選擇性載入 MCP，避免工具 Schema 在對話開始前吃掉大量 Context Window；該條目屬**官方 README 的操作建議而非平台硬性上限**，評估時應分開考量 MCP 伺服器數、啟用工具數與實際上下文成本（該段加入版本未考證）。
  3. **多角色與全自動團隊框架警訊**：`agency-agents`（144 角色）與 `KohakuTerrarium`（開網頁直跑 Codex OAuth SWE 團隊）展示開箱即用體驗；基於本機成本與額度節流偏好（呼應 `token-optimizer` 原則），暫不導入高併發自動消耗額度的外部團隊編排框架（先前轉述之 `$20` 方案限流說法因缺實測來源已不作為普遍結論）。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `~/.gemini/config/skills/token-optimizer/SKILL.md` 與 `C:\GitHub\agent-assets`：全域規則已覆蓋 `bu-ketao` 與 `agents.md` 概念；真正具增量價值待檢閱的是 **`caveman` 的工具輸出壓縮與資料流邊界** 與 **`ECC` 的 MCP 上下文治理設計**。
- **不建議直接照搬**：不整包匯入 `agency-agents` 144 角色，亦依本機成本偏好不導入 `KohakuTerrarium`。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261129-05`**｜**[優先級：低]** 唯讀檢閱 `JuliusBrussee/caveman`（Apache-2.0）工具輸出壓縮實作與 `affaan-m/ECC`（MIT）MCP 上下文治理設計，產出 `docs/caveman-and-ecc-token-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\caveman-and-ecc-token-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `JuliusBrussee/caveman` 指定版本／commit 的原始碼，確認工具輸出保存／還原機制（保存期限、還原介面、失效條件），並分開評估 Skill、CLI、Proxy、Auto、Cloud 的資料流與外傳行為，以及 Windows 11 原生與 WSL 支援差異。
    2. 唯讀檢視 `affaan-m/ECC` 指定版本的 MCP 按需載入（補官方段落，區分經驗建議與硬性限制、伺服器數／工具數／上下文成本）與 `instincts` 設計，以及 Windows 原生環境限制，對照現有 `token-optimizer` Skill 列出可採納項目。
  - **驗收標準（DoD）**：產出 `docs/caveman-and-ecc-token-eval.md`，附上檢閱版本與檔案清單、各模式資料流安全評估、Windows 原生 vs WSL 支援紀錄與具體整合建議，並執行 `python tools/verify_inbox.py` 驗證倉庫契約（註：`verify_inbox.py` 僅驗證倉庫契約，不證明無外傳或還原正確）。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：產出 docs/caveman-and-ecc-token-eval.md（含 caveman c1b12c17 與 ECC 4adeee67 唯讀檢閱、資料流分級、Windows 支援與整合建議）；verify_inbox.py 通過
