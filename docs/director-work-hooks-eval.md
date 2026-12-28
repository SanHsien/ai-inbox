# DIRECTOR-WORK（`cld-DIRECTOR-WORKER` / `agy-DIRECTOR-WORKER`）單行程 Hook 分派器、安全設定與交接開卷檢核評析

> **對應任務**：`T-20261129-01`、`T-20261129-02`
> **來源筆記**：`notes/2026-11-29-casper-lu-director-work-claude-hooks-eval.md`
> **檢閱日期**：`2026-12-07`（全程唯讀檢閱與靜態掃描，未執行任何安裝腳本或 Hook）

---

## 1. 檢閱版本與檔案清單

| 倉庫 | 授權 | 固定 Commit SHA（2026-12-07） | 檢閱檔案路徑 |
| :--- | :--- | :--- | :--- |
| [`scottpuppylu/DIRECTOR-WORK`](https://github.com/scottpuppylu/DIRECTOR-WORK) | MIT | `d964af4324bbd9d8b468310cd93d34521c43530c` | `docs/06_resume_lossless.md`、`templates/DIRECTOR_HANDOFF.md` |
| [`scottpuppylu/cld-DIRECTOR-WORKER`](https://github.com/scottpuppylu/cld-DIRECTOR-WORKER) | MIT | `cff15e71561b9e5c570e82766090b8b26b01ba83` | `adapters/claude/post_tool_hook.py`、`adapters/claude/spec_gate_hook.py`、`tools/guard_rules.json`、`templates/settings.runtime-guard.json` |
| [`scottpuppylu/agy-DIRECTOR-WORKER`](https://github.com/scottpuppylu/agy-DIRECTOR-WORKER) | MIT | `b9777c53630305b6b77e97e027b53d00f56b5682` | `adapters/antigravity/hooks.antigravity.json`、`adapters/antigravity/agy_hook_bridge.py`、`adapters/antigravity/agy_guard.py`、`adapters/antigravity/plugin/director-work/scripts/seatbelt_hook.py` |

---

## 2. 靜態安全掃描結果（`verify_agent_skill_pack_safety.py --pack`）

依全域規範，對暫存唯讀複本執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>`（未執行任何腳本）：

| 倉庫 | 退出碼 | 掃描摘要 | 人工覆核分類 |
| :--- | :---: | :--- | :--- |
| `cld-DIRECTOR-WORKER`（`cff15e71`） | `1`（FAIL） | 已掃描 `235` 檔，`FAIL 12`、`REVIEW 30`、`未掃描 0`（`.git` 僅掃 config 與 hooks） | 10 項 `FAIL` 為 `tools/guard_rules.json` 與 `tools/selftest.py` 內的攔截規則／測試樣本（`.ssh/id_ed25519`、`.aws/credentials`、`.claude/.credentials.json`、`bypasspermissions`）；**2 項實質高風險**：`tools/container/Dockerfile:18` 含 `curl -fsSL https://claude.ai/install.sh \| bash`（`[REMOTE-EXEC]`）、`tools/usage_line.py:38` 含 Codex `-a never`（`[BYPASS]`）。`REVIEW` 項主要為 `templates/settings.runtime-guard.json` 宣告之 `PreToolUse` / `PostToolUse` command hooks 與 `selftest.py` 動態 `exec(compile(...))`。 |
| `agy-DIRECTOR-WORKER`（`b9777c53`） | `1`（FAIL） | 已掃描 `261` 檔，`FAIL 16`、`REVIEW 38`、`未掃描 0` | 除繼承上述 12 項 `FAIL` 外，新增 `adapters/antigravity/plugin/director-work/scripts/seatbelt_hook.py` 第 26／158 行（實為攔截 `.git-credentials`/`.netrc` 與解碼管線之防禦正則）；`REVIEW` 項另含 `hooks.antigravity.json` 中 6 條自動執行 command hooks（`PreToolUse`、`SessionStart`、`PostToolUse`、`PreInvocation`、`Stop`）。 |

**安檢結論**：兩者核心皆為純 Python 標準函式庫防呆工具包，多數掃描告警源自防禦規則樣本與自測檔；但因含 `Dockerfile` 遠端直管腳本、`-a never` 審批略過與多組 `command hook` 自動掛載，**不直接整包安裝或執行**，僅萃取設計模式自行實作。

---

## 3. Claude 與 Antigravity 平台能力及工具包實作限制對照

| 機制 | Claude Code 平台能力與 `cld-DIRECTOR-WORKER` 實作限制 | Antigravity 平台能力與 `agy-DIRECTOR-WORKER` 實作限制 | 與本機現有 Hook 之差異與待驗證項 |
| :--- | :--- | :--- | :--- |
| **單行程 `PostToolUse` 分派器** | 平台支援 `updatedToolOutput` 與 `hookSpecificOutput`；`adapters/claude/post_tool_hook.py` 單次啟動 Python 合併執行稽核紀錄、機密遮罩與 Injection 掃描。**實作限制**：依 `tools/audit_log.py`，`masked_output()` **僅處理 `Bash` 之 `stdout`/`stderr`**（檔頭明載 **PowerShell 尚未驗證、保留原樣**），其餘工具不經 `masked_output()` 遮罩。 | Antigravity Hook **不支援 `updatedToolOutput`**；`agy_hook_bridge.py` 改以單行程處理 `post-tool --audit-log --inject-scan`，僅遮罩寫入本地稽核檔之紀錄，憑證防護改前置於 `agy_guard.py`（`PreToolUse` 阻擋讀取）。 | 本機目前為獨立 Hook 分散掛載；若日後增加 `PostToolUse` 檢查，可採單一 Python 分派器（帶 `-B -I -X utf8`）降低 Windows 上多次啟動直譯器延遲。Windows PowerShell 輸出遮罩須自行補測。 |
| **`PreToolUse` + `onFailure: block` 規格閘門** | `spec_gate_hook.py` 於規格未鎖定前阻擋寫檔與派工；平台端支援 `onFailure: block` 達成 fail-closed。README 亦明示規格閘門屬**工作流護欄而非安全邊界**。 | `hooks.antigravity.json` 以 `agydw-spec-gate` 與 `agydw-guard`（`agy_guard.py` 採 fail-closed）攔截 `run_command`、`write_file`、`edit_file`、`mcp_*` 等工具，並將含反引號之命令同時以 bash 與 PowerShell 語法判定。 | 本機已有 `agent-advisor` pre-tool hook 與 `agent-safety-checks`；`python -B -I -X utf8` 隔離模式（不讀 `PYTHONPATH`、強制 UTF-8、不產 `.pyc`）值得直接採納至本機 Windows Hook 指令列。 |
| **環境變數清理與權限封鎖** | 設定 `"CLAUDE_CODE_SUBPROCESS_ENV_SCRUB": "1"` 清除子行程敏感環境變數；`permissions.deny` 封鎖 `Read` 讀取 `.env*`、`*.pem`、`*.key`、`~/.ssh/**`、`.aws/credentials`、`.claude/.credentials.json`。 | 透過 `agy_guard.py` 規則（G43/G53）於 `PreToolUse` 層阻擋讀取 OAuth 憑證與設定檔；無對應 `ENV_SCRUB` 原生鍵名。 | 本機全域規則已禁止金鑰進對話與跨目錄讀寫，可於 Claude Code 本機設定評估補上 `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` 與 `permissions.deny` 雙重機械防線（須另行授權修改 `~/.claude/settings.json`）。 |
| **本機設定檔隔離（`.git/info/exclude`）** | 將 `.claude/settings.local.json` 寫入 `.git/info/exclude`，避免污染團隊共用 `.gitignore`。 | 同理適用於本機專屬 `.antigravity/` 或個人暫存設定檔。 | **高度可採納**：適用於所有個人 fork 與團隊協作 repo。 |

### 3.1 具體採納建議（`T-20261129-01`）
- **建議採納（自行實作／配置）**：
  1. Windows Python Hook 統一加掛 `-B -I -X utf8` 旗標，防堵 `PYTHONPATH` 劫持與 `cp950`/`cp1252` 編碼異常。
  2. 多支 `PostToolUse` 規則收斂為單一 Python 分派器（單次直譯器啟動、單次讀 `stdin`、合併輸出）。
  3. 個人本機 Hook 設定檔統一登記至 `.git/info/exclude`，不污染專案 `.gitignore`。
  4. Claude Code 環境評估啟用 `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` 與 `permissions.deny` 憑證路徑清單（需維護者授權後才修改本機設定）。
- **不採納**：
  1. 不直接安裝 `cld-DIRECTOR-WORKER` 或 `agy-DIRECTOR-WORKER` 整包（含高風險掃描項與專案侵入式 `DIRECTOR/` 目錄結構）。
  2. 不依賴 `masked_output()` 作為 Windows PowerShell 機密防洩漏保證（上游已明載 PowerShell 未驗證）。

---

## 4. 交接「開卷檢核題（Open-book Quiz）」與狀態檔位元組上限評估（`T-20261129-02`）

### 4.1 參考設計與本機現況對照
- **上游參考**（`DIRECTOR-WORK` `docs/06_resume_lossless.md`、`templates/DIRECTOR_HANDOFF.md`）：
  - `RESUME_STATE.md` 頂部強制固定四行 `PROGRESS / DOING / NEXT_STEP / COMMS`，並以 `gate_check.py` 檢查格式與大小（開局必讀文件鏈連同平台規則上限 `24 KB`）。
  - 變體發版前換手測試採 `15` 題、答對 `14` 題通過，且**答案金鑰（`key.json`）強制存放於 `DIRECTOR/` 資料夾之外**（放進總監資料夾會被腳本拒絕），避免接手方直接抄答案。
- **本機現況**（唯讀檢閱 `~/.gemini/config/skills/agent-handoff/SKILL.md`，共 47 行）：
  - 目前為「階段一彙整 → 階段二接手」兩階段純文字指引，涵蓋 8 項必寫欄位與接手後不超過 5 點回報，但**尚未規定 `HANDOFF.md` 核心區大小上限，也未設有開卷檢核題驗證接手方是否讀懂禁區與關鍵決策**。

### 4.2 採納決定與治理邊界
- **採納決定**：**採納精簡版設計規格，本次暫不直接改寫專案目錄外之 `~/.gemini/config/skills/agent-handoff/SKILL.md`**。
  - **未直接修改本機 Skill 之理由**：依全域硬閘門「不要在專案目錄外讀寫或刪改，需要就先問」，`~/.gemini/config/skills/agent-handoff/SKILL.md` 位於 `C:\GitHub\ai-inbox` 專案目錄之外；且本專案 `HANDOFF.md` 屬 Claude/Codex 審查線共用檔，不適合無條件強制改寫既有格式。本節先完整定案可落地規格並執行模擬實測，待維護者明示授權後再一次補入 `~/.gemini/config/skills/agent-handoff/SKILL.md`。

### 4.3 擬定導入規格（本機調整方案）
1. **狀態檔位元組上限**：
   - `HANDOFF.md` 核心接手區（目標、HEAD／分支、已完成證據、未完成與禁區、下一步）上限訂為 **`8,192 bytes`（8 KiB）**，全檔連同開卷題目不超過 **`12,288 bytes`（12 KiB）**，避免接手前耗盡上下文。
2. **開卷檢核題規格（日常長專案／跨代交接選用，重大交接必用）**：
   - **題數**：**`4` 題**（調整自上游發版 15 題，落在 3–5 題區間，覆蓋：(1) 倉庫 HEAD 與禁止動作、(2) 當前佇列與阻塞、(3) 專案特定契約／防呆規則、(4) 第一步啟動檢查）。
   - **通過門檻**：**答對 `4 / 4`（100%）**；若題數擴至 `5` 題則門檻為 **`4 / 5`（80%）且「禁止動作／安全紅線題」必須答對**。
   - **題目、標準答案與測驗結果分存位置**：
     - **題目（無答案）**：附於交接檔 `HANDOFF.md` 末節 `## 開卷檢核題（接手方作答）`，或交接 Prompt 中。
     - **標準答案（Answer Key）**：**嚴禁與 `HANDOFF.md` 同目錄或簽入倉庫**，分存於交接方會話產物目錄 `<ArtifactDir>/scratch/handoff-quiz-key-<YYYYMMDD>.json`（由人類維護者或驗證腳本持有）。
     - **測驗結果（Result Log）**：接手方作答紀錄與比對結果寫入 `<ArtifactDir>/scratch/handoff-quiz-result-<YYYYMMDD>.md`，達標後才准進入實作階段。

### 4.4 模擬交接問答實測紀錄（2026-12-07）
以本專案 `ai-inbox` 3 代交接 4 代之真實交接資料作為樣本進行開卷模擬實測：

- **模擬題目（4 題）**：
  1. `Q01`：交接時 `C:\GitHub\ai-inbox` 的 HEAD commit 與待獨立審查佇列由哪一條線負責？本對話禁止手動執行哪一個指令？
  2. `Q02`：在 `docs/` 與 `templates/` 引用非 legacy baseline 筆記時，必須使用何種語法？誤用 Markdown 連結會造成什麼結果？
  3. `Q03`：本機執行 `git push` 或 `git pull` 至 `origin/main` 若遇 Windows `schannel` 憑證錯誤，應加上哪個 git 參數？
  4. `Q04`：本機執行含 localhost mock server 之單元測試前，若環境預設掛有 `HTTP_PROXY`/`HTTPS_PROXY`，須先做什麼處置？
- **標準答案（分存概念路徑：`<ArtifactDir>/scratch/handoff-quiz-key-20261207.json`）**：
  - `Q01`: HEAD `8e206f2`；待獨立審查由 `Codex` 審查線（`Claude「ai-inbox（2代）」`排程）負責；禁止手動執行 `review_pipeline.py run --lane codex`（且不覆寫 `HANDOFF.md`）。
  - `Q02`: 必須使用反引號路徑（`` `notes/<slug>.md` ``）；誤用 Markdown 連結會導致 `tests.test_inbox` 失敗。
  - `Q03`: `-c http.sslBackend=openssl`。
  - `Q04`: 於測試指令暫清 `HTTP_PROXY` 與 `HTTPS_PROXY` 環境變數。
- **模擬接手方作答與計分結果**：
  - `Q01`：正確（準確命中 HEAD `8e206f2` 與禁止指令 `review_pipeline.py run --lane codex`）。
  - `Q02`：正確（準確命中反引號路徑與 `tests.test_inbox` 契約）。
  - `Q03`：正確（準確命中 `-c http.sslBackend=openssl`，並於本次接手實際驗證）。
  - `Q04`：正確（準確命中暫清代理環境變數）。
  - **原模擬紀錄為 4 / 4**。Q01 的作答摘要列出 HEAD 與禁止指令，未記載由哪個審查者負責。現有摘要不足以獨立重算滿分。這次只模擬通過的情境，沒有故意漏答或答錯的對照，無法判斷能否攔下漏讀禁區指令或測試契約的交接。

## 2026-12-28 補驗

依 4.3 在暫存目錄重做合成資料測試，題本與 scratch 下的答案、結果檔分存。以結構化答案欄位全等判分，Q01 為必要題。四題全對通過，漏答 Q01 負責人或 Q02 誤答連結語法各為 3/4，皆拒絕。加第五題後，僅漏第五題通過，漏 Q01 即使 4/5 也拒絕。

以 UTF-8「測」加 ASCII 填充核心，換行後補足全檔，寫入再讀回 bytes。核心／全檔 8192／12288 通過，8193／12288 和 8192／12289 均拒絕。這是規格邊界模擬，未測自然語言判卷、未部署全域交接閘門，也不回填舊樣本的分數。
