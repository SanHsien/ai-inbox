# 跨 Agent（Claude Code / Codex / Antigravity）MCP Server 唯讀對等檢查規格

> **定位**：收錄於知識圖譜集群 1，補足 `C:\GitHub\agent-assets`（私有）在「規則／技能／腳本／記憶」四層漂移檢查之外，尚未覆蓋的 **MCP Server 設定對等性（Parity）唯讀稽核規格**。  
> **來源筆記**：[`2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](../notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)（`T-20261204-02`）。  
> **安全紅線**：**嚴禁讀取、印出或寫入任何 API Key、Token、Header 憑證內容，且本規格僅作唯讀盤點，不得未經核准同步安裝或啟用任何新 MCP Server。**

---

## 1. 背景與範圍（對齊 `agent-assets` 現況）

維護者本地以 `C:\GitHub\agent-assets`（私有）作為四端（`Claude Code`、`Codex`、`Antigravity`、`Hermes`）SSOT 倉庫，並配合 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks) 執行安全稽核：
- **現行架構對照**：本機不採外部文章建議的 `symlink` 共享入口檔（依 `C:\GitHub\agent-assets\docs\DECISIONS.md` 第 8、10、16 行，Windows junction/symlink 不提供唯讀隔離且曾導致 `Hermes` 的 `uv` 環境失效，故改以 `ssot_reference.py` 注入受標記引用，且原生入口檔如 `~/.claude/AGENTS.md` 採維護者自訂 `5,000` 字元防膨脹上限〔註：非 Claude Code 硬限制，Claude Code 本身為 40,000 字元才警告〕）。
- **既有覆蓋缺口**：`agent-assets` 已涵蓋規則（`ssot_reference.py`）、技能（`check_deployments.py`）、腳本（`check_agent_scripts.py`）與知識索引（QMD），但各端 MCP 設定檔尚未納入唯讀 parity 盤點。

---

## 2. 三端本機 MCP Server 實測唯讀盤點（已完全脫敏，2026-12-08）

以下以唯讀腳本解析三端設定檔之 **Server 名稱、傳輸類型（`stdio` / `http`）與脫敏後目標指令／網域**；所有 `env` 實值、`headers` 實值、query 參數與本機帳號名稱皆已過濾移除（路徑統一寫為 `%USERPROFILE%`）：

| Agent Runtime | 設定檔路徑 | MCP Server 名稱 | 傳輸類型 | 啟用狀態 | 脫敏目標（Command / URL 主體） | 含 `env` / `headers` 鍵名（僅列鍵名，不讀值） |
| --- | --- | --- | :---: | :---: | --- | --- |
| **Claude Code** | `~/.claude.json`（`mcpServers`） | `github` | `stdio` | 啟用 | `node`（`@modelcontextprotocol/server-github`） | 無 |
| **Claude Code** | `~/.claude.json`（`mcpServers`） | `qmd` | `stdio` | 啟用 | `%USERPROFILE%\...\bun.exe`（`@tobilu/qmd` `mcp`） | 無 |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `etoro` | `http` | 啟用 | `https://mcp.public-api.etoro.com` | 無 |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `markitdown` | `stdio` | 啟用 | `%USERPROFILE%\...\markitdown-mcp.exe` | 無 |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `node_repl` | `stdio` | 啟用 | `%USERPROFILE%\...\node_repl.exe` | `BROWSER_USE_*`, `CODEX_*`, `NODE_REPL_*`, `SKY_CUA_*`（僅列類別前綴，不印值） |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `openaiDeveloperDocs` | `http` | 啟用 | `https://developers.openai.com/mcp` | 無 |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `playwright` | `stdio` | 啟用 | `C:\Program Files\nodejs\node.exe`（`@playwright/mcp`） | 無 |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `qmd` | `stdio` | 啟用 | `%USERPROFILE%\...\bun.exe`（`@tobilu/qmd` `mcp`） | 無 |
| **Codex** | `~/.codex/config.toml`（`[mcp_servers.*]`） | `voxavatar` | `http` | 啟用 | `http://127.0.0.1:47831/mcp` | 無 |
| **Antigravity** | `~/.gemini/config/mcp_config.json`（`mcpServers`） | *（目前檔案長度 0 bytes，未設定全域 MCP）* | — | — | 註：Antigravity 插件內建 MCP 由 plugin 系統管理（非寫入全域 `mcp_config.json`） | — |

---

## 3. 四類對等狀態分類與 `agent-assets` 排除邊界

將上述盤點與 `C:\GitHub\agent-assets` 現有決策交叉對照，區分為四類狀態：

| 狀態分類 | 涵蓋 MCP Server | 處置建議與依據 |
| --- | --- | --- |
| **1. 多端對等（已共用）** | `qmd`（Claude Code ＋ Codex 已對等） | 本機核心知識檢索 MCP，兩端均以 `stdio`（`bun` + `@tobilu/qmd`）一致配置。 |
| **2. 特定 Runtime 原生專屬（不需強制同步）** | `node_repl`（Codex 內建執行期）、`openaiDeveloperDocs`（Codex 官方文件）、Antigravity 插件內建 MCP（如 science/structure viewers） | 屬於各 runtime 原生或插件生態功能，不強制跨端複製，避免污染其他環境。 |
| **3. 真實遷移／設定落差（待維護者評估，不擅自啟用）** | `qmd`（Antigravity `~/.gemini/config/mcp_config.json` 尚未設定）；`github`（僅 Claude Code）；`playwright`、`markitdown`、`etoro`、`voxavatar`（僅 Codex） | `qmd` 屬應納入評估是否補進 Antigravity 全域設定的共用基礎設施；其餘工具應先依實際需求與安全風險再決定是否雙棲／三棲同步。 |
| **4. 明確排除（嚴禁接入）** | `filesystem` MCP、`Khoj`、`Codebase Memory`、`LINE MCP`、`AgentDeck`、`Ollama` | **出處核對**：`filesystem` MCP（給 agent 寫入 repo 權限且 Roots 會擴大範圍）與 `Khoj`（與 QMD 功能重疊且需常駐）明確列於 `C:\GitHub\agent-assets\docs\DECISIONS.md`（第 12–13 行）；`Codebase Memory`、`LINE MCP`、`AgentDeck`、`Ollama` 明確列於 `C:\GitHub\agent-assets\README.md`（第 65 行）與 `docs/SSOT_EXECUTION_PLAN.md`（第 52 行）。若巡檢在任何設定檔發現此類排除項出現，應立即報警。 |

---

## 4. 最小唯讀 Parity 檢查欄位與脫敏規則（供 `agent-assets` 後續巡檢與 `agent-safety-checks` 邊界對接）

未來在 `C:\GitHub\agent-assets`（私有）實作唯讀 MCP parity 巡檢腳本時，必須遵守以下與 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks) `tools/audit_oauth_credentials.py` 一致的邊界：

### 4.1 最小唯讀輸出 Schema（JSON / 表格）
每個受檢項目只允許輸出以下 6 個結構化欄位，禁止包含任何原始字串段落：
1. `runtime`：`claude` | `codex` | `antigravity`
2. `server_name`：設定檔鍵名（字串）
3. `transport`：`stdio` | `http` | `sse` | `unknown`
4. `enabled`：`true` | `false`（對應 `disabled` 欄位反轉）
5. `parity_class`：`shared_ok` | `runtime_native` | `parity_gap` | `forbidden_excluded`
6. `has_sensitive_fields`：僅布林值或固定類別標籤（如 `has_env: bool`、`has_headers: bool`、`non_loopback_http: bool`）

### 4.2 強制脫敏與安全邊界（對接 `audit_oauth_credentials.py`）
1. **值讀取完即丟棄（Zero Value Echo）**：比照 `audit_oauth_credentials.py` 原則，解析 `env`、`headers`、`http_headers` 或 URL query string 時，**僅判斷是否存在非空明文鍵值或非 loopback 監聽／連線**，絕不將實際 Token、API Key、Bearer 字串、或密碼寫入巡檢報告、stdout 或 stderr。
2. **家目錄與帳號隱私遮蔽**：所有可執行檔或腳本路徑中的真實使用者家目錄必須正規化為 `%USERPROFILE%` 或 `~` 後才可進入報告。
3. **黑名單即時告警**：巡檢清單內建 `FORBIDDEN_SERVERS = {"filesystem", "khoj", "codebase-memory", "line-mcp", ...}`（依 `DECISIONS.md` 與 `SSOT_EXECUTION_PLAN.md` 同步更新），一旦在任一 runtime 偵測到排除項目即回傳非 0 警告。
4. **OAuth／憑證檔權限與明文巡檢交由 `audit_oauth_credentials.py` 專責**：MCP parity 檢查只看「啟用了誰、傳輸為何、是否違規」，檔案 ACL（Windows `icacls`）、git 追蹤狀態與 `~/.codex/`／`~/.claude/` 明文 Token 稽核仍維持由 `agent-safety-checks` 的 `tools/audit_oauth_credentials.py` 單一權威執行，避免雙重造輪子。
