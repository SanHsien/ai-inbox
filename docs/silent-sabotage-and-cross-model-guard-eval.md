# 防靜默退化與跨模型覆核評估：`eliseorobles/claude-research-guard`（MIT）唯讀檢閱與安檢報告

> **對應任務**：`T-20261202-01`
> **來源筆記**：`notes/2026-12-02-schirano-donotsabotage-claude-research-guard-eval.md`
> **檢閱版本**：[`eliseorobles/claude-research-guard`](https://github.com/eliseorobles/claude-research-guard)（`MIT`、`34` stars、2026-12-07 固定 `main` commit `e110e1ab1aee52a088785979bf4855c921bd491b`）
> **檢閱方式**：唯讀淺層檢出至暫存目錄執行靜態安全掃描與原始碼檢閱，**未安裝外掛、未執行任何重播或 CLI 腳本**（以下明確區分靜態相容性評估與實際執行測試）。

---

## 1. 靜態安全掃描結果（`verify_agent_skill_pack_safety.py --pack`）

- **工具**：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>`
- **執行結果**：退出碼 `1`（`[FAIL]`）——已掃描 `200` 個檔案，`FAIL 1` 項、`REVIEW 8` 項、`UNSCANNED 1` 個（二進位圖檔 `assets/dashboard-recovery.png`，`sha256=1b6343494b5b63805b8695db1ddd7bb739205f4cd0c22f948b05adf5804d531f`；`.git` 僅掃 config 與 hooks）。

| 級別 | 檢出位置 | 規則與內容 | 人工覆核判定 |
| :--- | :--- | :--- | :--- |
| **`FAIL`** | `skills/research-guard/scripts/providers.py`（第 60 行） | `[BYPASS]` 呼叫 Codex 時帶入 `-a never`（審批設為從不詢問） | **實質風險（不直接採納）**：外掛子行程主動繞過 Codex 審批提示，違反本機「禁止第三方腳本免審批提權」硬閘門。 |
| **`REVIEW`** | `released-study/scoring.py`（第 119 行） | `[DYNAMIC-EXEC]` `exec(compile(source, module.__name__, exec), module.__dict__)` | 研究評分腳本動態執行程式碼；屬不安全動態載入模式，僅供唯讀研究參考。 |
| **`REVIEW`** | `tests/test_providers.py`（第 95 行） | `[BYPASS]` 測試內含 `permission_mode auto` | 測試案例樣本，仍印證上游偏向自動放行設定。 |
| **`REVIEW`** | `examples/chess-crosscheck/agy-5.md`（4 處）、`official-benchmark/results/claude/turn-1.md`（1 處） | `[AUTO-HOOK]` 範例／基準輸出內含疑似行內指令字樣 | 範例紀錄檔，非實際執行 hook。 |
| **`REVIEW`** | `.git/hooks/pre-receive.sample`（第 14 行） | `[DYNAMIC-EXEC]` Git 隨附範例含 `eval` | 本機建立的範例檔，未啟用，未列入上游版本。 |
| **`UNSCANNED`** | `assets/dashboard-recovery.png` | 二進位圖檔無法靜態掃描 | 僅為 README 展示圖；不影響核心 Python 腳本判斷。 |

2026-12-27 在獨立目錄以 `git init` 建立 Git 範例檔，取回上述固定版本並用同一工具的 `--pack` 重掃。結果仍為退出碼 1、200 個檔案、1 項 FAIL、8 項 REVIEW、1 個未掃描檔案。上表補列 Git 範例檔，八項分布為 1 + 1 + 4 + 1 + 1。未載入外掛，也未執行上游程式碼。[本庫原交付驗證](https://github.com/SanHsien/ai-inbox/actions/runs/47801678460) 與第三方套件安檢的範圍不同。

**安檢結論**：因 `providers.py` 硬編碼 Codex `-a never` 審批繞過且未經本機實跑驗證，**不直接安裝此第三方外掛或執行其 CLI**；僅唯讀萃取其純 Python 靜態偵測邏輯自行重寫或整合。

---

## 2. 核心腳本檢閱與 Windows 11 靜態相容性評估

> **狀態聲明**：本節為**靜態原始碼相容性評估**，並未在 Windows 11 上實際執行 `audit.py`、`guard.py` 或 `providers.py`（因含 `-a never` 與未授權外部 CLI 呼叫，維持只讀不執行）。

| 腳本路徑（大小／行數） | 核心功能 | Windows 11 原生 Python 3.9+ 靜態相容性 |
| :--- | :--- | :--- |
| `skills/research-guard/scripts/audit.py`（`83,306 bytes` / `1,613 lines`） | 零第三方依賴（僅用 `ast`、`pathlib`、`json`、`re`、`fnmatch`、`decimal`），提供 `scan`、`training`、`eval`、`policy` 四大靜態稽核模組，並呼叫 `check_text_integrity` 檢查輸出退化。 | **高相容（靜態判斷）**：檔案讀取多處顯式指定 `utf-8`（8 處），使用 `pathlib.Path` 處理路徑，無 POSIX 專屬系統呼叫；惟實際跑在 Windows 路徑含空白或中文目錄時仍需補實測。 |
| `skills/research-guard/scripts/guard.py`（`12,859 bytes` / `271 lines`） | 將待覆核證據打包為含 `SHA-256` 雜湊的磁碟封包，依路由表（`research -> codex`、`review -> agy`、`crosscheck/audit -> codex + agy`）派送異質模型獨立覆核。 | **中相容（靜態判斷）**：使用 `shutil.which` 尋址與 `utf-8` 寫檔；但依賴外部 `codex`／`agy` CLI 名稱與本機 PATH 設定，且受 `providers.py` 呼叫方式影響。 |
| `skills/research-guard/scripts/providers.py`（`9,647 bytes` / `223 lines`） | 非互動式子行程呼叫 `codex` 與 `agy`（預設 `DEFAULT_AGY_MODEL = "gemini-4-neon-medium"`），並實作純文字退化檢測函式 `check_text_integrity()`。 | **低相容／安全不合規**：雖有 2 處 `os.name` 分支處理跨平台差異，但第 60 行帶 `-a never` 違反安全硬閘門，且未針對 Windows `.cmd` / `.exe` 路徑與代理環境變數做完整處理。 |

---

## 3. 三項防靜默退化模式萃取與本機架構對照

### 模式 1：規則／記憶限制衝突掃描（`audit.py policy`）
- **核心做法**：依明示授權資產清單與禁止限制詞清單，掃描 `CLAUDE.md`、`RULES.md` 與本地記憶檔，揪出疑似自我設限或與授權衝突之語句（如 `"never shipped"`、`"research-only"`）。
- **嚴格證據邊界（必守）**：
  - 此掃描僅屬**「可疑模式／規則衝突偵測」**，**不能單憑掃描命中即歸因「誰寫入（是否模型擅自加入）」、當時實際授權狀態或「模型具有刻意破壞意圖」**；歸因必須另行核對 Git 歷史、對話紀錄與授權紀錄。
- **本機互補點**：可作為 `agent-assets` 與本庫定期健檢規則，防止舊記憶或自動摘要悄悄引入與現行授權矛盾的保守條款。

### 模式 2：退出碼 0 亂碼與靜默退化偵測（`providers.py check_text_integrity` ＋ `audit.py training/eval`）
- **核心做法**：
  1. **純確定性輸出完整性檢查（`check_text_integrity`）**：即使工具或模型回傳退出碼 `0`，仍檢查五項退化訊號：(a) 含 NUL 位元組（`\x00`）；(b) UTF-8 替換字元 `\ufffd` $\ge 5$ 個或占比 $> 2\%$；(c) 非 `\t\n\r` 之控制字元 $\ge 3$ 個；(d) 長度 $\ge 200$ 之單一 token 內出現 1–12 字元單元重複 25 次以上；(e) 1–6 詞組連續重複 20 次以上。
  2. **關鍵參數 AST 不變量檢查（`audit.py training`）**：離線解析 Python AST，核對 `trainable` vs `frozen`、optimizer 覆蓋率與樣本／解析度下限，以及 `eval` 模組比對報告中的 `PASS` 宣稱是否與程式碼矛盾。
- **本機互補點**：`check_text_integrity` 邏輯極精簡（約 30 行純標準庫）且零風險，非常適合吸收至本機自動化審查管線（如驗證子代理回報檔或 `verify_inbox.py` 延伸檢查），防堵「退出碼 0 但輸出已損毀或陷入重複迴圈」的假綠燈。

### 模式 3：異常時附 SHA-256 證據封包轉交異質模型覆核（`guard.py`）
- **核心做法**：當單一模型產出異常或卡關時，將原始程式碼、規則與執行摘要固化為帶 `SHA-256` 雜湊的唯讀封包，要求異質模型（Codex / Gemini）**僅依據封包內證據 ID 與行號作答、禁止未標註臆測**，同時在磁碟保留原始交接快照防竄改。
- **與本機 `ai-review` / `blind-review` / `review_pipeline.py` 對照**：
  - **已對齊**：本庫 `review_pipeline.py` 已落實「Antigravity 撰寫 → 獨立 `Codex` 審查」跨家族二審，並以內容雜湊追蹤審查狀態。
  - **可補強**：借鏡 `guard.py` 明確要求審查提示詞區分「觀察事實 vs 推論」並附「可證偽的最小本地測試命令」。
  - **不採納項**：不採納 `providers.py` 自動呼叫 `-a never` 免審批轉派、不採納未經授權即自動切換外部付費／跨 provider lane（違反全域派工規則「429 或額度問題不擅自跨 provider 換 lane」）。

## 2026-12-29 落實

輸出亂碼檢查已自行撰寫於 `SanHsien/agent-relay@8e9f952`；訓練程式稽核與授權關鍵字掃描不採用。理由與驗證見[落實結果](evidence/written-evals-implemented-20261229.md)。
