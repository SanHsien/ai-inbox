# `ninedter/llm-usage-tracker` 四家採集器資安審查與 Windows 11 相容性評估

> **定位**：收錄於知識圖譜集群 1，唯讀審查 [`ninedter/llm-usage-tracker`](https://github.com/ninedter/llm-usage-tracker)（`v0.3.0`，`21` stars／`1` fork，最近更新 `2026-11-30`）之四家供應商採集實作、授權狀態與 Windows 11 相容性。  
> **來源筆記**：[`2026-12-05-ninedter-llm-usage-tracker-v030-eval.md`](../notes/2026-12-05-ninedter-llm-usage-tracker-v030-eval.md)（`T-20261205-13`）。  
> **安全邊界**：**僅作唯讀原始碼審查，未執行 Docker Compose build、未安裝 VS Code／Antigravity 擴充套件、亦未更動本機既有額度排程腳本。**

---

## 1. 四家採集器安全審查總表（一手原始碼查核）

貼文雖強調「不讀 OAuth 憑證與對話內文」，但逐檔核對原始碼後發現**僅 Antigravity 採集器真正做到零憑證接觸；Claude 與 Codex 採集器實際上均會讀取本機 OAuth Token／Session Cookie 與對話紀錄**：

| 供應商 | 對應原始碼路徑（一手核對） | 實際讀取的敏感資料 / 憑證 | 網路外傳與寫入行為 | 安全風險判定 |
| --- | --- | --- | --- | --- |
| **Antigravity** | `integrations/antigravity/collector.py`、`hooks/antigravity-invocation.py` | **零憑證、零內文**：僅讀取 `conversation_summaries.db` 的對話 ID（以隨機鹽值做 `HMAC-SHA256` 雜湊）、步數與 `mtime`，以及 `statusLine`／`/quota`；hook 僅讀 `conversationId`、`invocationNum`、`initialNumSteps`、`modelName`。 | **純本機**：私密帳本存於 `0700` 目錄（禁止掛進容器），僅將脫敏快照透過 `mkstemp` + `fsync` + `os.replace` 原子寫入 `0644` JSON（`live.json` / `invocations.json`）。 | **低風險（設計優良，可直接借鏡）** |
| **Claude** | `src/lib/providers/claude-client.ts`、`claude-watcher.ts`、`hooks/agent-monitor-hook.py`、`hooks/claude-hooks-config.json` | **會讀取 OAuth Token 與 Session Key**：`readClaudeCodeOAuthState()` 呼叫 macOS `security` CLI 讀取 Keychain 中的 Claude Code OAuth access token；`fetchOrganizations(sessionKey)` 直接使用 `Cookie: sessionKey=...`；`claude-watcher.ts` 掃描 `~/.claude/projects/**/*.jsonl` 完整逐字稿。 | `claude-client.ts` 以憑證打 `https://claude.ai/api/organizations` 等官方端點；`agent-monitor-hook.py` 將 `PreToolUse`/`PostToolUse` 事件以 HTTP POST 送往本機 `:3789` / `:3000`（或設定的 `MONITOR_URL` / `edge`）。 | **中高風險（接觸 OAuth／Cookie／完整對話 JSONL，不建議直接掛載部署）** |
| **OpenAI / Codex** | `src/lib/providers/openai-client.ts`、`codex-watcher.ts`、`codex-rollout.ts` | **會讀取 OAuth `auth.json`**：`OpenAIClient.readCodexAuth()` 讀取 `$CODEX_HOME/auth.json`（預設 `~/.codex/auth.json`）內的 `tokens.access_token` 與 `tokens.account_id`；`codex-watcher.ts` 讀取 `~/.codex/sessions/**/rollout-*.jsonl`。 | `OpenAIClient` 以 `Authorization: Bearer` 呼叫 `https://chatgpt.com/backend-api/wham/usage` 與 `rate-limit-reset-credits`（Docker 中依賴宿主 `~/.codex` 唯讀 bind-mount）。 | **中高風險（接觸 `auth.json` 明文 token 與 session rollout）** |
| **Grok** | `src/lib/providers/grok-client.ts`、`src/lib/monitor/grok-live.ts` | 讀取 `GROK_BOT_CACHE_DIR` 或 macOS 路徑 `~/Library/Application Support/Grok Bot/sand-client-persistence` 下之 `*.weekly-usage.cache`（僅取 `percentUsed`、`nextResetMs`、方案名稱與 `onDemand` 金額）。 | 純本機檔案讀取，無額外憑證請求。 | **低風險（但為 macOS 專屬且本地 Grok Bot 已退役）** |

**補充發現（手動憑證儲存與跨機傳輸）**：
- `src/lib/credentials.ts` 將使用者於 UI 輸入的憑證加密存於 `credentials.enc.json`，並於首次執行時自動產生 `ENCRYPTION_KEY` 寫入 `.env.local`。
- `edge/src/shipper.js` 支援多機匯總，透過 `Authorization: Bearer <INGEST_TOKEN>` 將事件批次 POST 至 `${TRACKER_URL}/api/ingest/v1`。

---

## 2. 授權缺口與 Windows 11 相容性結論

### 2.1 授權風險（嚴重缺口）
- **根目錄完全沒有 `LICENSE` 檔**：GitHub API 回傳 `license: null`，且 `package.json` 並無 `license` 欄位並標示 `"private": true`，與外界貼文宣稱的「MIT 授權」不符。依著作權預設原則，未附授權檔之倉庫**不具合法重散佈或商業衍生授權**。

### 2.2 Windows 11 原生相容性（多處 POSIX／macOS 假設）
1. **檔案權限與系統呼叫**：`integrations/antigravity/collector.py` 與 `hooks/antigravity-invocation.py` 依賴 POSIX `0o700`／`0o644` 權限位元、`chmod` 與 Hub 端 `O_NONBLOCK | O_NOFOLLOW`；Windows NTFS 不適用 POSIX mode 語意，且 Python/Node 在 Windows 上的符號連結與權限檢查行為不同。
2. **macOS 硬編碼與 Shell 腳本**：
   - `hooks/agent-monitor-hook.py` 硬編碼 `~/Library/Application Support/llm-usage-tracker/server-port`；
   - `hooks/claude-hooks-config.json` 呼叫 `.sh`（`agent-monitor-hook.sh` / `edge-hook.sh`），Windows 原生環境無法直接執行；
   - `claude-client.ts` 依賴 macOS `security` Keychain CLI，`grok-client.ts` 預設只檢查 `process.platform === "darwin"`。
3. **跨平台部分**：`antigravity/collector.py` 使用純 Python 3.9+ 標準函式庫、`sqlite3` 與 `pathlib`，若移除 POSIX mode/flag 假設，核心概念可跨平台移植。

---

## 3. 導入建議：借鏡 `collector.py` 脫敏架構，不部署整套系統

**結論：不導入整套 `llm-usage-tracker` Docker Dashboard 與 IDE 擴充套件**（理由：欠缺 `LICENSE`、Claude/Codex 採集器直接接觸 OAuth 憑證與完整 JSONL、且多處綁死 macOS/POSIX）。

**高價值可借鏡的 4 項設計（可融入維護者既有本機額度紀錄腳本）**：
1. **ID 不可逆雜湊**：不將真實對話 UUID 或專案路徑寫入共用統計檔，改以本機隨機鹽值做 `HMAC-SHA256` 截斷識別碼（對應 `antigravity-invocation.py` 與 `collector.py`）。
2. **「只讀計數／時間、不讀內文／憑證」最小欄位原則**：僅記錄模型名稱、步數／呼叫耗時與配額剩餘百分比，徹底排除 prompt、transcript 與 auth token。
3. **私密狀態與公開快照物理分離**：原始計數帳本留在受保護本地目錄，統計輸出只產生單一小巧脫敏 JSON（`version`、`updatedAt`、彙總陣列），避免檢視儀表板時誤暴露原始檔。
4. **原子替換寫入（`mkstemp` + `fsync` + `os.replace`）**：讀取端不會讀到寫一半的半殘 JSON 檔。
