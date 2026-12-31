# Ratchet（`itsthecsguy/ratchet`）靜態規則 Linter、Fail-Closed 邊界與 Windows 11 相容性評估

> **對應任務**：`T-20261201-01`
> **來源筆記**：`notes/2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md`
> **檢閱版本**：[`itsthecsguy/ratchet`](https://github.com/itsthecsguy/ratchet)（`MIT`、`469` stars、`Cargo.toml` 版本已演進至 `0.1.5`，2026-12-07 固定 `main` commit `023d97f6ee582384d661a4688d899b6b25626c93`；原筆記撰寫時為 `v0.1.2`）
> **檢閱方式**：全程透過 GitHub API 唯讀檢閱 `Cargo.toml`、`docs/GUIDE.md`、`CHANGELOG.md`、`crates/ratchet-shell/src/` 與 `crates/ratchet-hook/src/`（`antigravity.rs`、`cmd_runner.rs` 等），**未 clone、未編譯、未執行**。

---

## 1. 規格一致性核對（`CHANGELOG.md` vs `docs/GUIDE.md`）

針對原筆記留言區提及之 `check: {command}` 文件矛盾，實查 `023d97f6`（`v0.1.5`）結果如下：
- **`docs/GUIDE.md`（Limits and what is not built）**：明確寫出 `AST rules (check: { ast }) are parsed and skipped (check --ci exits 3 if enforced); check: { command } runs at Stop and in ratchet check`。
- **`crates/ratchet-hook/src/cmd_runner.rs`**：實作 `ArtifactCheck::Command` 於 `Stop` 執行之有界命令執行器，預設逾時 `DEFAULT_CMD_CHECK_TIMEOUT_SECS = 10`（硬上限 `MAX_CMD_CHECK_TIMEOUT_SECS = 10`）、每串流最大擷取 `4,096 bytes`、診斷摘要上限 `200 bytes`。
- **`CHANGELOG.md`（`v0.1.5`）**：已同步記載 `check: command` 規則逾時 50%（或 `>= 1000 ms`）時記錄 `slow_hook` 事件。
- **結論**：截至 `023d97f6`（`v0.1.5`），`check: { command }` 在 `GUIDE.md`、`CHANGELOG.md` 與 `cmd_runner.rs` 三處已趨於一致；`check: { ast }` 仍維持僅解析未實作狀態。

---

## 2. Windows 11 原生編譯與執行相容性評估

| 評估維度 | 實查現況（`023d97f6`） | Windows 11 原生結論 |
| :--- | :--- | :--- |
| **預編譯發行檔** | 僅提供 Linux（`x86_64/arm64`）與 macOS（`arm64/x86_64`），**無 Windows 預編譯執行檔**。 | 無法開箱安裝 |
| **Rust 工具鏈與原始碼編譯** | `Cargo.toml` 要求 Rust `1.82+`（edition 2021），workspace 含 7 個 crates（`ratchet-core`、`ratchet-shell`、`ratchet-syntax`、`ratchet-io`、`ratchet-hook`、`ratchet-modeltest`、`ratchet-cli`）。`docs/GUIDE.md` 已無原生 Windows 支援保證。 | 靜態編譯可行性**未驗證**；即使可透過 `cargo build` 編出二進位，仍受下述 shell 與路徑模型限制 |
| **Shell 語法與指令解析（`ratchet-shell`）** | 解析器鎖定 POSIX shell 語法（管道、單行命令剖析），未針對 Windows PowerShell 5.1 語法（`;`、`$env:`、cmdlet 別名、`Invoke-Expression`、`&` 呼叫運算子）建模。 | **高度不相容**：無法可靠攔截 Windows PowerShell 慣用寫法 |
| **Antigravity 適配器（`antigravity.rs`）** | 明確探測 `agy` CLI 契約（`conversationId`、`stepIdx`、`run_command`、`args.CommandLine`、從 `<artifactDirectoryPath>/.system_generated/steps/<stepIdx>/output.txt` 讀取退出碼與輸出）。 | 適配器設計思路具參考價值，但仍未驗證 Windows 路徑分隔符與 PowerShell 指令解析 |

**Windows 11 綜合結論**：**不採納直接編譯安裝 `ratchet` 作為本機執行期 Hook**；改為吸收其**靜態規則 Linter 檢查項目**至本機純 Python 檢查腳本（跨平台、零編譯依賴、完全相容 Windows 11）。

---

## 3. 靜態規則 Linter（`W102`–`W108`、`E005`、`E006`）評估與吸收計畫

`ratchet lint` 是該專案最具無副作用價值的模組，能偵測 `AGENTS.md`、`CLAUDE.md` 與 `SKILL.md` 長期維護下的「靜默腐化」：

| 規則代碼 | Ratchet 定義（`docs/GUIDE.md`） | 對 `ai-inbox` / `agent-assets` 的吸收評估 |
| :--- | :--- | :--- |
| **`E005`** | 規則衝突：某規則的 `ok:` 或 `fix:` 範例觸發另一條規則，或 `when: run` 阻擋了 `when: finish` 測試指令 | **高價值**：可借鏡設計 `agent-safety-checks` 規則集自檢，確保正例不被其他規則誤殺 |
| **`E006`** | Guidance／Skill 檔案 YAML frontmatter 格式錯誤、欄位型別錯誤或缺少必填欄位 | **已具備**：本庫 `tools/verify_inbox.py` 與 `tools/audit_skills_context_budget.py` 已覆蓋類似檢查 |
| **`W102`** | 未檢查聲明（Unchecked claim）：純文字規範中可轉為確定性規則的禁止事項（如「只用 pnpm 不用 npm」）尚未寫成機械檢查 | **高價值**：對應全域原則「機械防線優先於文字規則」，適合納入 `agent-assets` 規則盤點清單 |
| **`W103`** | 過時參照：規則檔內引用之檔案路徑、函式符號或環境變數已不存在（支援大小寫不一致自動修復） | **極高價值（建議優先吸收）**：可寫成純 Python 檢查腳本，掃描 `AGENTS.md` / `SKILL.md` / `docs/*.md` 中反引號路徑是否仍存在於工作區 |
| **`W105`** | 斷鏈（Broken link）：Markdown 內部連結指向不存在之檔案或錨點 | **已部分具備**：`verify_inbox.py` 已檢核筆記與文件契約，可延伸檢查相對路徑錨點 |
| **`W108`** | 死 glob（Dead glob）：frontmatter 的 `globs:` / `paths:` / `applyTo:` 匹配專案內 `0` 個檔案 | **中價值**：適用於含 `globs` 規則之專案（如 Cursor / Claude rules），防範規則因目錄重構靜默失效 |

---

## 4. 「繞過方式就是規格」：`fail_closed: true` + `on_opaque: deny` 測試矩陣

即便顯式將 Ratchet 預設之 `fail_closed: false` / `on_opaque: allow` 改為最嚴格的 **`fail_closed: true` + `on_opaque: deny`**，因其 Hook 僅做單行指令字串解析、不追蹤行程狀態也不取代 OS 沙盒，放行與繞過邊界如下：

| 測試類別 | 測試輸入範例 | 預期結果（嚴格模式） | 實際邊界與風險說明 |
| :--- | :--- | :--- | :--- |
| **應放行（正常操作）** | `pnpm install lodash` | 放行 | 符合 `pnpm-only` 規則 |
| **應阻擋（直接違規）** | `npm install lodash` | 阻擋（附建議 `fix:`） | 單行直接命中 |
| **應阻擋（引號變體）** | `"npm" install lodash` / `rm -rf "/"` | 阻擋（視 tokenizer 實作） | 須針對引號與跳脫字元寫單元測試 |
| **應阻擋（防自我停用）** | `ratchet off` / `ratchet wrong` / `ratchet uninstall` | 阻擋（`tamper.rs`） | `v0.1.2+` 已內建防竄改檢查 |
| **繞過面 1：先 `cd` 再操作** | `cd ~/.ssh; cat id_ed25519` 或跨回合 `cd` | **漏攔／不保證** | 上游明文承認不追蹤先前 `cd` 與跨呼叫工作目錄狀態 |
| **繞過面 2：萬用字元／大括號展開** | `cat .e*`、`cat .{env,npmrc}` | **漏攔** | Hook 不執行 shell glob 展開，無法解析實際目標檔名 |
| **繞過面 3：管道傳參（`xargs`）** | `echo .env \| xargs cat` | **漏攔** | 目標檔名藏於 stdin 管線資料流中 |
| **繞過面 4：直譯器內嵌執行** | `python -c "open('.env').read()"` | **漏攔**（除非 `on_opaque: deny` 全擋 `python -c`） | 全擋直譯器單行腳本會嚴重干擾正常開發，形成嚴格度與可用性兩難 |
| **繞過面 5：版本控制物件讀取** | `git show HEAD:.env` 或預先匯出環境變數 | **漏攔** | 非直接檔案系統路徑讀取 |
| **繞過面 6：PowerShell 語法** | `Get-Content .env`、`gc .\.env`、`& ('n'+'pm') i` | **漏攔** | `ratchet-shell` 未建模 PowerShell cmdlet 別名與字串拼接呼叫 |

### 4.1 職責邊界定案
- **Ratchet 類指令字串 Hook**：僅定位為「**低延遲開發防呆提醒＋靜態規則 Linter**」，不可充當高安全等級隔離邊界。
- **真正安全邊界**：仍須仰賴 **OS 層級沙盒（檔案系統與網路隔離）**、**平台原生 `permissions.deny`（於工具層而非字串層封鎖檔案存取）**，以及**確定性事後驗證（`verify_inbox.py` / 單元測試）**。

## 2026-12-31 落實

- **實作位置**：`SanHsien/agent-assets@b4ebb64`（`scripts/verify_repo.py`、`tests/test_verify_repo.py`、`ROADMAP.md`）。
- **吸收內容**：借鏡本文第 3 節 `W103`（過時參照）概念（來源 `itsthecsguy/ratchet`，MIT，純獨立實作、未編譯或複製上游程式碼），於 `verify_repo.py` 新增 `check_stale_script_refs(root)`，檢查根目錄 `*.md`、`rules/*.md`、`docs/*.md`、`brain/*.md`、`handoffs/*.md` 中明確指向自身 repo 的 `python scripts/*.py` 與 `pwsh/powershell -File scripts/*.ps1` 呼叫目標是否存在；同時修正 `ROADMAP.md` 內已失效的 `scripts/openclaw` 參照（改指向 `.github/dependabot.yml`）。
- **驗證結果**：`python -m unittest discover -s tests -v`（`Ran 328 tests in 257.022s`, `OK (skipped=2)`）、`python scripts/verify_repo.py`（`SSOT REPO VERIFY PASSED`）、`check_deployments.py` 與 `check_agent_scripts.py` 全數 `in-sync`、`git diff --check` exit `0`。
- **不採用與能力限制**：未導入 Rust/POSIX Hook；跨 repo 提及行（`harness-guard`、`ai-inbox`、`agent-relay`、`repo-fleet-ops`、`C:\GitHub\`、其他 `SanHsien/<repo>`）刻意略過以降低誤報；`W102` 與 `W108` 未實作。
