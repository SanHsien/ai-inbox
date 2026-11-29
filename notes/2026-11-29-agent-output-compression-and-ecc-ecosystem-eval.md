---
id: "2026-11-29-agent-output-compression-and-ecc-ecosystem-eval"
title: "LINE 舊筆記精選：輸出壓縮（caveman / bu-ketao）與高星 Agent 生態系（ECC / agency-agents / AGENTS.md / KohakuTerrarium）評估"
source_url: "https://github.com/JuliusBrussee/caveman"
source_platform: "LINE 歷史筆記 / GitHub"
author: "社群分享（JuliusBrussee / notoriouslab / affaan-m / msitarzewski / agentsmd）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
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
status: pending
cluster: 1
cluster_role: "精簡輸出與生態系"
short_title: "caveman與ECC生態系"
---

# LINE 舊筆記精選：輸出壓縮（caveman / bu-ketao）與高星 Agent 生態系（ECC / agency-agents / AGENTS.md / KohakuTerrarium）評估

- **來源連結**：[`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) ｜ [`notoriouslab/bu-ketao`](https://github.com/notoriouslab/bu-ketao) ｜ [`affaan-m/ECC`](https://github.com/affaan-m/ECC) ｜ [`msitarzewski/agency-agents`](https://github.com/msitarzewski/agency-agents) ｜ [`agentsmd/agents.md`](https://github.com/agentsmd/agents.md) ｜ [`Kohaku-Lab/KohakuTerrarium`](https://github.com/Kohaku-Lab/KohakuTerrarium) ｜ [`TheTom/turboquant_plus`](https://github.com/TheTom/turboquant_plus) ｜ [`Toolsai/auto-skill`](https://github.com/Toolsai/auto-skill)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（整理 `2026-02-20`、`03-07`、`04-01`、`04-03`、`04-06`、`04-19` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`🔴 未做 (Pending)`

---

## 0. 原始資料盤點

- **官方倉庫即時核對（`2026-11-29`）**：
  | 專案 | 倉庫 | 授權 / 星數 | 實查摘要與對本機價值 |
  | :--- | :--- | :--- | :--- |
  | `ECC`（原 `everything-claude-code`） | [`affaan-m/ECC`](https://github.com/affaan-m/ECC) | `MIT` / `312,638` stars | 跨 Claude Code / Codex / Cursor 的效能優化系統；關鍵原則「保持啟用 `< 10` 個 MCP 以保留上下文視窗」 |
  | `agency-agents` | [`msitarzewski/agency-agents`](https://github.com/msitarzewski/agency-agents) | `MIT` / `171,168` stars | 144 個跨 12 部門 AI 員工角色庫（模板參考，不宜全數掛載以免污染上下文） |
  | `caveman` | [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) | `Apache-2.0` / `123,587` stars | Skill + 本機 Proxy：縮短回覆與壓縮工具輸出，且保留原始輸出可還原（`every original recoverable`） |
  | `bu-ketao`（不客套） | [`notoriouslab/bu-ketao`](https://github.com/notoriouslab/bu-ketao) | `MIT` / `57` stars | 繁體中文去客服腔規則集（宣稱 10 組實測省 ~72% tokens） |
  | `agents.md` | [`agentsmd/agents.md`](https://github.com/agentsmd/agents.md) | `MIT` / `25,752` stars | 跨平台 `AGENTS.md` 開放格式規範（本機 `agent-assets` 與 `ai-inbox` 已採用） |
  | `turboquant_plus` | [`TheTom/turboquant_plus`](https://github.com/TheTom/turboquant_plus) | `Apache-2.0` / `7,026` stars | 論文 TurboQuant 開源實作（本機推論 KV Cache／量化研究備查） |
  | `KohakuTerrarium` | [`Kohaku-Lab/KohakuTerrarium`](https://github.com/Kohaku-Lab/KohakuTerrarium) | `Other` / `556` stars | 內建 Web UI / TUI 與 Codex OAuth 協作頻道（Terrarium-SWE）；社群實測 $20 方案很快觸發 429 |
  | `auto-skill` | [`Toolsai/auto-skill`](https://github.com/Toolsai/auto-skill) | `MIT` / `193` stars | 自進化 Skill 工具（低星，備查） |
- **對分析的影響**：`everything-claude-code` 已更名為 `affaan-m/ECC` 且達 312k stars；`caveman`（123.5k stars）已演進為「Skill + 可還原工具輸出壓縮本機 Proxy」，比單純文字去客套（`bu-ketao`）更具工程價值。

---

## 1. 核心內容摘要（5W1H 初篩）

- **What（核心收斂）**：
  1. **輸出與工具回傳壓縮**：本機全域規則已內建「語氣平實冷靜、極簡輸出、禁客套話」（與 `bu-ketao` 目標重合）；但 `JuliusBrussee/caveman` 進一步在 **工具輸出層（tool output）** 透過本機 Proxy 進行可還原壓縮，直擊 Coding Agent 最耗 Token 的長 log／長 diff 回傳痛點。
  2. **MCP 數量紅線（`< 10`）**：`affaan-m/ECC` 強調「不要啟用所有 MCP 工具、保持少於 10 個、用到再開」，避免工具 Schema 在對話開始前就吃掉大量 Context Window。
  3. **多角色與全自動團隊框架警訊**：`agency-agents`（144 角色）與 `KohakuTerrarium`（開網頁直跑 Codex OAuth SWE 團隊）展示開箱即用體驗，但後者實測在 `$20` 方案極易秒撞 `429` 額度上限，呼應本機 `token-optimizer` 節流原則。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `~/.gemini/config/skills/token-optimizer/SKILL.md` 與 `C:\GitHub\agent-assets`：全域規則已覆蓋 `bu-ketao` 與 `agents.md` 概念；真正具增量價值的是 **`caveman` 的「可還原工具輸出壓縮代理」** 與 **`ECC` 的 MCP 上下文治理設計**。
- **不建議直接照搬**：不整包匯入 `agency-agents` 144 角色，也不在 `$20` 額度下導入高併發自動燃燒額度的 `KohakuTerrarium`。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261129-05`**｜**[優先級：低]** 唯讀檢閱 `JuliusBrussee/caveman`（Apache-2.0）可還原工具輸出壓縮代理與 `affaan-m/ECC`（MIT）MCP 上下文治理設計，產出 `docs/caveman-and-ecc-token-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\caveman-and-ecc-token-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `JuliusBrussee/caveman` 的 local proxy 壓縮與原輸出還原機制（確認是否為純本機、無外傳、支援 Windows 11）。
    2. 唯讀檢視 `affaan-m/ECC` 的 MCP 數量上限／按需載入與 `instincts` 設計，對照現有 `token-optimizer` Skill 列出可採納項目。
  - **驗收標準（DoD）**：產出 `docs/caveman-and-ecc-token-eval.md`，附上檔案檢閱清單、安全邊界確認與具體整合建議，且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：
  - **實作紀錄 / 證據**：
