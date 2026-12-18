---
id: "2026-12-12-yung13yubabie-line-summary-mcp-eval"
title: "yung13yubabie/line-summary 評估：Windows 本機 LINE wxSQLite3 唯讀 MCP、不可變白名單與 HMAC 分頁防線"
source_url: "https://github.com/yung13yubabie/line-summary"
source_urls:
  - "https://github.com/yung13yubabie/line-summary"
source_platform: "GitHub"
author: "yung13yubabie"
analyzed_at: "2026-12-12"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-12"
source_images: 0
source_replies: 0
source_review_note: "2026-12-12 透過 GitHub API 與唯讀 clone 完整檢閱 yung13yubabie/line-summary（commit 52bbec984b04ab30973d67e16ab0a4615bf736e1，47 stars、9 forks、license: null），讀取 README.md、safety.py、key_extractor.py、line_mcp_server.py 及全倉目錄樹（61 檔），並執行 verify_agent_skill_pack_safety.py --pack 完成靜態安檢（EXIT=0，FAIL 0、REVIEW 3）。"
status: done
cluster: 1
cluster_role: "LINE本機唯讀MCP"
short_title: "LINE本機唯讀摘要MCP"
tags:
  - line
  - mcp
  - windows-11
  - wxsqlite3
  - security-boundary
  - claude-code
  - codex
---

# yung13yubabie/line-summary 評估：Windows 本機 LINE wxSQLite3 唯讀 MCP、不可變白名單與 HMAC 分頁防線

- **開源倉庫**：[`yung13yubabie/line-summary`](https://github.com/yung13yubabie/line-summary)（`47` stars、`9` forks、**`license: null`（無獨立 LICENSE 檔）**、HEAD `52bbec984b04ab30973d67e16ab0a4615bf736e1`、`2026-10-24`）
- **分析日期**：`2026-12-12`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/claude-security-guidance-windows-setup.md`](../docs/claude-security-guidance-windows-setup.md)（Windows 本機安全邊界）
  - [`docs/mcp-skills-tasks-elicitation-governance.md`](../docs/mcp-skills-tasks-elicitation-governance.md)（MCP 工具治理與輸出邊界）

---

## 0. 原始資料盤點（架構、安全掃描與程式碼檢閱）

- **靜態安檢結果（`2026-12-12`，`52bbec98`）**：
  - 工具：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <隔離唯讀目錄>`
  - 結果：**退出碼 `0`（`[PASS]`）**——已掃描 `61` 個檔案、`FAIL 0` 項、`REVIEW 3` 項、`未掃描 0` 個：
    1. `.mcp.json`（`/mcpServers/line`）：`python line_mcp_server.py`（MCP Server 啟動設定）。
    2. `.git/hooks/pre-receive.sample:14`（Git 範例檔）。
    3. `tests/test_live_opt_in.py:25`（測試檔以 `exec(compile(...))` 載入 `test_integration.py`）。
- **核心運行機制（僅限 Windows 11 原生，WSL 與雲端環境不適用）**：
  1. **`key_extractor.py`**：使用絕對路徑 `System32\tasklist.exe` 定位執行中 `LINE.exe`，透過 `ctypes.windll.kernel32` 唯讀掃描其私有記憶體（ASCII + UTF-16LE，單區上限 128 MB）提取 32 字元 hex `wxSQLite3` (`aes128cbc`) 加密金鑰（已測 LINE 電腦版 `26.3`），金鑰僅存於程序記憶體、不落地寫檔、不進 log。
  2. **`db_reader.py` + `line_mcp_server.py`**：以唯讀模式解密指定 `db_path`（**不標記 LINE 已讀，不操作 UI**），並支援 Codex（`.agents/skills/line-summary/` + `tools/setup_codex.py`）與 Claude Code（`.mcp.json` + `.claude/skills/line-summary/SKILL.md`）；依賴採 `--require-hashes --only-binary=:all: -r requirements.txt` 鎖定。

---

## 1. 四項高價值安全設計模式（對本庫 MCP 開發極具參考價值）

1. **預設全鎖＋不可變本機 `settings.json` 白名單**：
   - 預設 `enabled: false`、`allowed_chat_ids: []`（上限 100 個明確 ID、無萬用字元）、`allow_chat_discovery: false`、`allow_contacts: false`、`allow_all_local_context: false`。
   - 首次工具呼叫時鎖定權限與 `db_path`（不自動猜最大 `.edb` 防讀錯帳號），MCP 工具自身無法改設定、擴張聊天室或重設預算。
2. **有界輸出＋不靜默跳過（`safety.py`）**：
   - 單次上限 `500` 則 / `256 KiB`、進程累計上限 `5,000` 則 / `2 MiB`、`max_range_days = 31`；若單則超過 byte 預算，回傳 `content_complete: false` + `blocked_reason: "item_exceeds_byte_budget"`，嚴禁靜默略過。
3. **進程內 HMAC 綁定 Scope 之分頁游標（`CursorCodec`）**：
   - 以隨機 32-byte secret 對 `(sha256(scope), position)` 產生 `HMAC-SHA256` token，防止模型竄改 cursor 或跨聊天室重放分頁。
4. **錯誤邊界隔離（`_SafeCoreMCP` + `_MCPDiagnosticFilter`）**：
   - 攔截 FastMCP / SDK logger 與 exception traceback，統一降級為安全固定訊息，防止未預期例外吐出記憶體金鑰候選值或聊天原文。
- **使用風險提醒**：(1) 資料庫本機唯讀**不代表流程離線**，回傳訊息仍會送往外部 LLM 供應商；(2) `license: null`（無開源授權檔），僅限本機研究評估，不可直接商業再散布；(3) LINE PC 新版本若更動記憶體配置需重驗。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261212-01`**｜**[優先級：低]** 唯讀評估 `yung13yubabie/line-summary`（`52bbec98`）之安全 MCP 邊界模式（不可變白名單、HMAC Scope 分頁、`_SafeCoreMCP` 錯誤遮罩）並驗證離線測試於 Windows 11 / Python 3.14 相容性，產出 `docs/line-summary-mcp-readonly-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\line-summary-mcp-readonly-eval.md`（收錄於集群 1；**僅執行隔離暫存目錄之離線單元測試 `tests/` 與模式萃取，嚴禁讀取本機真實 LINE 行程記憶體／`.edb` 資料庫，亦不寫入全域 Claude/Codex MCP 設定；因上游 `license: null`，僅摘要設計模式不直接搬運原始碼**）
  - **具體做法**：
    1. 於隔離暫存目錄執行完整 `tests/` 離線測試套件，絕不加 `--run-live-line`；真正讀取 LINE 記憶體與 `.edb` 的 `tests/test_integration.py` 帶有 `integration` 標記，未明確 opt-in 時會自動 skip。`tests/test_live_opt_in.py` 是驗證 opt-in 前不載入 live 模組的合成離線防線測試，必須保留並記錄結果；另記錄 Python 3.14 / Windows 11 相容性與覆蓋情況。一手來源：[離線防線測試](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_live_opt_in.py)、[opt-in 閘門](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/conftest.py)、[pytest 設定](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/pytest.ini)。
    2. 萃取其四項安全設計（`settings.json` 不可變白名單、`safety.py` HMAC Scope Cursor、`item_exceeds_byte_budget` 不靜默跳過、`_SafeCoreMCP` 錯誤遮罩）與本庫 [`docs/mcp-skills-tasks-elicitation-governance.md`](../docs/mcp-skills-tasks-elicitation-governance.md) 對照。
    3. 寫入 `docs/line-summary-mcp-readonly-eval.md`（含無 LICENSE 法律邊界與資料出境警語），並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：完成 `docs/line-summary-mcp-readonly-eval.md`，含離線測試結果、四項安全模式對照表與授權／資料隱私邊界聲明，未讀取真實 LINE 資料庫或改動全域 MCP 設定，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-18
  - **實作紀錄 / 證據**：Codex 產出 `docs/line-summary-mcp-readonly-eval.md`（relay 合併 23ecd14）；依安全規則只讀第三方原始碼、未執行；verify_inbox 與單元測試通過
