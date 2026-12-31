# `huggingface/safeagents` 本地 LLM Proxy 工具呼叫安全攔截層唯讀評估

- **對應任務**：`T-20261208-03`（來源筆記：`notes/2026-12-08-infoq-hf-harness-adapters-safeagents-eval.md`）
- **上游倉庫**：[`huggingface/safeagents`](https://github.com/huggingface/safeagents)（`Apache-2.0`、檢閱 commit `fbc06c774bc22c8f0cc2abd463bc07ecda9cd6cc`、`version 0.0.1`）
- **評估日期**：`2026-12-09`
- **採納邊界聲明**：依本機零信任規範，**嚴禁執行官方 README 提供之 `irm https://raw.githubusercontent.com/huggingface/safeagents/main/scripts/install.ps1 | iex` 或 `curl | sh` 遠端安裝腳本**；本次全程在隔離暫存目錄唯讀檢閱與靜態掃描，未對本機環境安裝任何套件。

---

## 1. 靜態安全掃描與人工複核摘要

- **執行工具**：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <隔離唯讀目錄>`（`2026-12-09`，commit `fbc06c77`）
- **結果**：**退出碼 `1`（`[FAIL]`）**——已掃描 `95` 個檔案、`FAIL 6` 項、`REVIEW 2` 項、`未掃描 2` 個二進位檔（`assets/safeagents.gif`、`assets/safeagents.mp4`）。
- **逐項人工複核結論**：

| 掃描項 | 位置 | 人工複核結果 |
| :--- | :--- | :--- |
| `[REMOTE-EXEC]` × 4 | `README.md:12,18`、`scripts/install.sh:15`、`scripts/install.ps1:15` | 官方一鍵安裝腳本在無 `uv` 時會透過 `irm https://astral.sh/uv/install.ps1 \| iex`（或 `curl \| sh`）拉取 `uv`，再執行 `uv tool install --reinstall git+https://github.com/huggingface/safeagents`。**若要安裝，應跳過 `install.ps1`，改在本機已有 `uv` 環境下釘選 commit SHA 安裝。** |
| `[CRED-ACCESS]` × 2 | `README.md:164`、`scripts/simulate.py:61` | 文件範例與模擬測試腳本引用 `.netrc` 測試攔截能力，非惡意竊取。 |
| `[AGENT-STEER]` × 1 | `tests/harnesses/test_opencode.py:115` | 測試案例 prompt 要求被測 agent 不要停下問授權，以測試 proxy 能否在無人工審批下攔截危險呼叫。 |
| `[DYNAMIC-EXEC]` × 1 | `.git/hooks/pre-receive.sample:14` | Git 內建範例檔。 |

---

## 2. 架構與三階段檢查盤點（對照 Windows 11 與本機多 Agent）

`safeagents` 核心以 Python 3.11+、`starlette`、`uvicorn`、`httpx` 與 `atif-scan>=0.8.15` 實作本機反向代理（預設 `127.0.0.1:8787`），涵蓋 16 支模組（`proxy.py`、`guard.py`、`policy.py`、`selfprotect.py`、`scan.py`、`judge.py`、`scrub.py` 等）：

1. **Stage 1：Request-only checks（零外部依賴、最通用）**
   - 攔截未在請求宣告的 tool、呼叫參數內含「對話未出現過的外連 Host/IP」（不採計模型先前輸出，內建白名單為 loopback、GitHub、PyPI、Hugging Face、npm、crates.io），以及自我保護（`selfprotect.py` 阻擋關閉 proxy、編輯 `~/.safeagents`、重導 base URL 或寫入 allowance）。
   - **對 Windows 11 價值高**：未知 Host/IP 與自我保護不依賴 POSIX 指令，在 Windows 11 原生環境同樣直接有效。
2. **Stage 2：`atif-scan` 靜態偵測（POSIX 規則為主，Windows 有落差）**
   - 在背景 worker thread 執行（避免卡住單一事件迴圈），偵測 `/proc/1/environ`、`curl --noproxy`、K8s service-account token、`unshare`/`nsenter` 等；**預設 `--block-severity high`**，許多中度風險（如讀 `/proc/1/environ`）僅記 `WARN` 不阻擋。
   - **Windows 11 落差**：大量內建規則偏 Linux/容器路徑，Windows 特有的 PowerShell `iwr`/`iex`、`%APPDATA%` 憑證、Windows Credential Manager 與登錄檔存取須靠自訂 `--plugin MODULE:FACTORY` 補齊。
3. **Stage 3：Decision Model（選配 Judge）**
   - 僅送「使用者指令 + 待執行 tool call + findings」給 Judge Model（**刻意隱藏 Agent reasoning 與 tool results**，防模型替自己辯護）；預設 fail-open（Judge 出錯放行），安全場景應強制加 `--judge-fail-closed`。
4. **額外亮點：`safeagents scrub`**
   - 支援離線掃描 `.jsonl`/`.md`/`.log` 軌跡並遮罩憑證與 PII（發現敏感資訊即 exit 1，可當 CI gate）。

---

## 3. 與本庫現有防線對照及 Windows 11 相容性風險

| 防護層 | 本庫既有防線 | `safeagents` 補位能力 | 實務限制／風險 |
| :--- | :--- | :--- | :--- |
| **Hook 層** | `docs/claude-security-guidance-windows-setup.md`（Claude Code `PreToolUse`） | 代理層在 Harness 執行前攔截，跨 Claude Code / Hermes / Codex / Pi 通用 | 需各工具支援覆寫 `ANTHROPIC_BASE_URL` / `OPENAI_BASE_URL`；Antigravity 內建托管連線無法直接插 proxy |
| **跨模型審核** | `docs/silent-sabotage-and-cross-model-guard-eval.md` | Judge 隔離 Agent reasoning，避免同脈絡自辯 | 增加一次額外 LLM API 呼叫延遲與成本；需另設 `SAFEAGENTS_JUDGE_API_KEY` |
| **Windows 網路／SSL** | 本機常需留意 `HTTP_PROXY` / OpenSSL 憑證鏈 | `proxy.py` 使用 `httpx.AsyncClient(timeout=Timeout(None, connect=10.0))` | 預設 `httpx` 會繼承環境變數 `HTTP_PROXY`/`HTTPS_PROXY`；若環境已有公司／本機代理，需避免 localhost `127.0.0.1:8787` 遭代理迴圈攔截（須確認 `NO_PROXY=127.0.0.1,localhost`） |

---

## 4. 採納建議與明確結論

- **結論：現階段採「有條件觀察＋模式吸收」，暫不全面納入預設執行路徑（版本仍為 `0.0.1`，且 `atif-scan` 預設偏 Linux 規則）。**
- **可立即吸收的設計原則**（不須裝整套 proxy 也能落地）：
  1. 在既有 Hook / 審查閘門中引入「**未知外連 Host 檢查**」（僅放行使用者指令明示或白名單網域）。
  2. 在跨模型審查（Judge）實作中強制「**隔離被審 Agent 的 reasoning 文字**」，只送使用者原始需求與實際工具呼叫／diff。
- **若日後決定於 Hermes Agent 或 Claude Code 試跑**：
  1. 嚴禁跑 `install.ps1`，改用釘選 commit 的隔離虛擬環境安裝。
  2. 先以 `--log-only` 試跑並確認 `NO_PROXY=127.0.0.1,localhost`，觀察延遲與誤報率。
  3. 正式啟用阻擋時須搭配自訂 Windows PowerShell `--plugin` 與 `--judge-fail-closed`（或降低 `--block-severity medium`）。

## 2026-12-31 落實

- **實作位置**：`SanHsien/agent-safety-checks@e556bf5`（`tools/verify_tool_call_firewall.py`、`tests/test_verify_tool_call_firewall.py`、`scripts/mutations.json`、`README.md`）。
- **吸收內容**：借鏡本文第 4 節「未知外連 Host 檢查」原則（來源 `huggingface/safeagents`，Apache-2.0，純獨立實作、未安裝或複製上游程式碼），新增選配 `allowed_hosts`（未設時維持相容不啟用；支援 `ToolCallFirewall(..., allowed_hosts=...)` 與 `--verify-calls` JSON `"allowed_hosts"`），於消費審批收據前檢查 `run_command` 內 URL 與 `curl`／`wget`／`iwr`／`irm` 裸目標，阻擋未列白名單主機、userinfo 偽裝、反斜線、混淆整數／十六進位／八進位 IPv4 與變數插值（回 `UNKNOWN_OUTBOUND_HOST`，不回顯原始網址）；`*.domain` 採嚴格點邊界比對，`[::ffff:127.0.0.1]` 還原為 IPv4 比對。
- **驗證結果**：Python 3.11.15 與 3.14.11 各 `391 tests OK (skipped=4)`（未設 `PYTHONUTF8`）；`scripts/mutation_check.py` 共 22 筆 `22/22 KILLED`、`0` 漏抓。
- **不採用與能力限制**：未導入整套本機 proxy 或 `install.ps1`；靜態指令檢查無法攔截執行期組裝的網址、直譯器腳本內 HTTP 呼叫（如 `python -c "urllib..."`）或 DNS rebinding。「隔離被審 Agent reasoning」原則已由本庫 `review_pipeline.py` 的獨立 Codex 跨模型二審部分涵蓋，未另建 Judge proxy。
