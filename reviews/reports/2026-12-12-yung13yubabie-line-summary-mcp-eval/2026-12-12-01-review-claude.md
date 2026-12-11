# 獨立審查報告：2026-12-12-yung13yubabie-line-summary-mcp-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 0fda865daf65a871aef6b7de941d159452e24bd573ef646b98f37e50edc54d6b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-12-yung13yubabie-line-summary-mcp-eval

- 審查日期：2026-12-12
- 審查範圍：`facts`、`evidence`、`task_impact`
- 內容雜湊：以 `tools/review_ledger.py --hash` 重算為 `0fda865daf65a871aef6b7de941d159452e24bd573ef646b98f37e50edc54d6b`，與派工一致（筆記未被改動）。
- 查證方式：`gh api` 讀 `yung13yubabie/line-summary` 的 repo 中繼資料、commit 清單、全倉樹，以及 commit `52bbec98` 的 `README.md`、`safety.py`、`key_extractor.py`、`line_mcp_server.py`、`db_reader.py`、`.mcp.json`、`requirements.txt`、`pytest.ini`、`tests/conftest.py`、`tests/test_integration.py`、`tests/test_live_opt_in.py`、`.github/workflows/offline-tests.yml`；PyPI JSON 核對 `apsw-sqlite3mc` wheel。未安裝、未執行任何上游程式。

## 1. 原始資料讀完度（source）

不在本次範圍。`source_review` 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 筆記主張 | 結果 | 一手出處 |
|---|---|---|
| 47 stars、9 forks、license null、HEAD `52bbec98…`、2026-10-24 | 正確（commit 時間 2026-10-24T11:32:33Z，PR #5 merge） | `gh api repos/yung13yubabie/line-summary`、`/commits` |
| 無 LICENSE 檔 | 正確，全倉樹 46 個追蹤檔沒有 LICENSE | `gh api .../git/trees/HEAD?recursive=1` |
| `tasklist.exe` 用 System32 絕對路徑、ctypes 讀 MEM_PRIVATE 區、ASCII＋UTF-16LE、單區 128 MB、32 字元 hex 金鑰 | 正確 | https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/key_extractor.py（第 19、26、55–60、98–110 行） |
| wxSQLite3 `aes128cbc`、唯讀開啟 | 正確（`apsw.SQLITE_OPEN_READONLY`＋`PRAGMA cipher='aes128cbc'`） | `db_reader.py` 第 23、85–88 行 |
| 不標已讀、不操作 UI | 正確（README 明寫；但選用的 `tools/scroll_backfill.py` 例外，筆記沒誤用） | README 第 17、162 行 |
| 預設 `enabled:false`、空白名單、三個 allow 旗標 false、白名單上限 100、無萬用值 | 正確 | `line_mcp_server.py` 第 85–95、151–152 行；README 第 47–53 行 |
| 首次工具呼叫鎖定設定、不再自動挑最大 `.edb`、工具不能改設定／擴張／重設額度 | 正確 | README 第 50、55、67 行 |
| 500 則／256 KiB、5000 則／2 MiB、31 天、`item_exceeds_byte_budget` | 正確 | `line_mcp_server.py` 第 91–95 行；`safety.py` 第 41–56 行 |
| CursorCodec：隨機 32-byte secret、HMAC-SHA256 綁 `sha256(scope)` 與 position | 正確 | `safety.py` 第 14–37 行 |
| `_SafeCoreMCP`＋`_MCPDiagnosticFilter` 把例外與 SDK log 換成固定訊息 | 正確 | `line_mcp_server.py` 第 27–80 行 |
| `--require-hashes --only-binary=:all:` 鎖定依賴 | 正確 | README 安裝段；`requirements.txt` 開頭 |
| Codex（`.agents/skills/…`＋`tools/setup_codex.py`）與 Claude Code（`.mcp.json`＋`.claude/skills/…`） | 正確 | 全倉樹；README「註冊到 Codex／Claude Code」段 |
| 「資料庫唯讀不代表流程離線」 | 正確，是 README 自己的警語 | README 第 16 行 |
| 安檢 REVIEW 第 3 項：`tests/test_live_opt_in.py` 用 `exec(compile(...))` 載入 `test_integration.py` | 寫法正確；但這支測試是什麼性質，筆記在待辦裡認錯了（見 finding 1） | `tests/test_live_opt_in.py` 第 1、12–26 行 |

**Blocking 更正 1 筆**：

- 待辦 `T-20261212-01` 做法第 1 步寫「排除 `test_live_opt_in.py` 真實環境測試」，前提錯了。
  - `tests/test_live_opt_in.py` 的 docstring 寫明它是合成回歸測試，不能接觸真實 LINE 程序。它在 import guard 下只執行 `test_integration.py` 的定義，用來證明 opt-in 之前沒有載入 live 模組。也就是說，它本身就是「離線預設」這條防線的測試。
  - 真正會讀 LINE 記憶體與 `.edb` 的是 `tests/test_integration.py`，標了 `integration` marker。`tests/conftest.py` 與 `pytest.ini` 規定：沒有明確加 `--run-live-line` 就一律 skip。
  - 照筆記做會排除錯的檔案，把最該驗的 opt-in 防線測試拿掉，離線覆蓋率也會報錯。真正的安全保證來自「不加 `--run-live-line`」，不是排除哪一個檔案。
  - 出處：https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_live_opt_in.py 、https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/conftest.py 、https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/pytest.ini

**Minor（不計入 corrections）**：

- 「已測 LINE 電腦版 26.3」：README 原文是說「原專案」曾在 26.3 測過，這次安全修補沒有跑 Windows／真實帳號整合測試。建議寫成「原專案曾於 26.3 測試，現行版本未經真實環境重驗」。
- 「已掃描 61 個檔案」：repo 追蹤檔是 46 個。差額看來是 clone 內 `.git/` 的檔案（REVIEW 第 2 項就是 `.git/hooks` 範例），屬於掃描範圍的描述問題，不影響結論。
- 「`license: null`…不可直接商業再散布」：沒有授權等於保留全部權利，非商業再散布也不行。待辦已寫「僅摘要、不搬原始碼」，實作不受影響，只是警語寫得不夠嚴。
- Python 3.14：上游 CI 只跑 3.11／3.12（`offline-tests.yml`）。PyPI 上 `apsw-sqlite3mc` 3.50.4.0 有 cp314 win_amd64 wheel，`requirements.txt` 也有 pywin32 的 3.14 分支，所以待辦的前提成立。不過 3.14 不在上游驗證矩陣內，產出文件應寫明這一點。

## 3. 證據分級（evidence）

- 一手已確認：第 2 節表格內所有主張，都由 commit `52bbec98` 的原始碼或 README 直接證實。
- 作者自跑的靜態安檢（EXIT 0、FAIL 0、REVIEW 3）：屬作者本機紀錄，我沒有重跑。三項 REVIEW 的內容和上游檔案吻合，可信度屬「作者實測」。筆記也已標明工具與退出碼，語氣適當。
- 筆記沒有把二手或推算的內容寫成事實語氣，evidence 範圍沒有 blocking。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261212-01` 狀態「🔴 未做」，產出檔 `docs/line-summary-mcp-readonly-eval.md` 還不存在，所以沒有已完成產出受影響。
- `README.md` 第 50 行的任務摘要與筆記一致，不含「排除 test_live_opt_in.py」那句。但實作者照筆記做法第 1 步做時會被誤導，修筆記時要一起改。

## 結論

核心事實的查核結果相當準。只有待辦的測試做法把離線防線測試誤認成真實環境測試，會誤導待辦實作，列 1 筆 blocking，結論是 `changes_requested`。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "T-20261212-01 具體做法 1：於隔離暫存目錄執行 pytest 離線測試套件（排除 test_live_opt_in.py 真實環境測試）", "problem": "test_live_opt_in.py 是合成離線回歸測試，專門驗證 opt-in 前不載入 live 模組；真正讀 LINE 記憶體／.edb 的是 tests/test_integration.py（integration marker），沒加 --run-live-line 時 conftest.py 一律 skip。排除它會拿掉最關鍵的離線防線測試，也弄錯安全保證的來源。", "evidence": "https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_live_opt_in.py ; https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/conftest.py ; https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/pytest.ini", "fix": "改為「執行完整 tests/ 離線套件、絕不加 --run-live-line（integration 標記的 test_integration.py 會自動 skip）；test_live_opt_in.py 是離線防線測試，需保留並記錄結果」"}], "task_impact": [{"task": "T-20261212-01", "file": "notes/2026-12-12-yung13yubabie-line-summary-mcp-eval.md", "issue": "具體做法第 1 步「排除 test_live_opt_in.py 真實環境測試」前提錯誤；產出檔 docs/line-summary-mcp-readonly-eval.md 尚未建立，無既有產出受影響"}]}
```
