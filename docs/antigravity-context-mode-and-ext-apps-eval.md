# `Domush/antigravity-plugin-context-mode` 靜態安檢與 `ext-apps` 側欄安全邊界評估

- **對應任務**：`T-20261205-08`（來源筆記：`notes/2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval.md`）
- **上游倉庫**：[`Domush/antigravity-plugin-context-mode`](https://github.com/Domush/antigravity-plugin-context-mode)（`MIT`、檢閱 commit `04c3bf625dd03381cfabbee31121c5f671acb36e`）與 [`modelcontextprotocol/ext-apps`](https://github.com/modelcontextprotocol/ext-apps)
- **評估日期**：`2026-12-09`
- **採納邊界聲明**：全程唯讀檢閱與靜態掃描，**未安裝任何插件進 `~/.gemini/config/plugins/`，亦不以 `keli-wen/cospan` 取代既有 `agent-relay`**。

---

## 1. `antigravity-plugin-context-mode` 靜態安全掃描與實碼複核

- **掃描工具**：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <隔離唯讀目錄>`（`2026-12-09`，commit `04c3bf62`）
- **結果**：**退出碼 `0`（`[PASS]`）**——已掃描 `65` 個檔案、`FAIL 0` 項、`REVIEW 5` 項、`未掃描 0` 個：
  1. `[AUTO-HOOK]` `hooks.json`（`PreToolUse`）：匹配 `run_command|read_file|view_file`，自動執行 `node ./hooks/pre-tool-use.js`（timeout `15s`）。
  2. `[AUTO-HOOK]` `hooks.json`（`SessionStart`）：自動執行 `node ./hooks/session-start.js`（timeout `10s`）。
  3. `[AUTO-HOOK]` `hooks.json`（`PreInvocation`）：自動執行 `node ./hooks/pre-invocation.js`（timeout `10s`）。
  4. `[MCP-SERVER]` `mcp_config.json`（`/mcpServers/ctx`）：啟動本機 `node ./server.js`。
  5. `[DYNAMIC-EXEC]` `.git/hooks/pre-receive.sample:14`（Git 範例檔）。
- **人工實碼複核（`hooks/pre-tool-use.js`）**：
  - 僅使用 Node.js 內建模組（`node:crypto`、`node:fs`、`node:os`、`node:path`）與本地 `lib/store.js`，無不明外部網路回傳或憑證竊取邏輯。
  - 核心機制：對超過 `8 KB`（`DEFAULT_MAX_READ_BYTES = 8192`）或 `200` 行（`DEFAULT_MAX_LINE_RANGE = 200`）的讀檔／指令輸出進行自動索引，寫入本機 SQLite 資料庫（預設 `~/.context-mode/context.db`，可由 `CONTEXT_MODE_DB_PATH` 覆寫），再由 MCP server 提供分段檢索。
  - **風險點**：內含 3 支免審批自動執行 Command Hook（攔截所有 `run_command`/`read_file`/`view_file`），會改變原本直接讀檔的行為，且會在全域家目錄寫入 `.context-mode/context.db`（需留意敏感檔案內容可能被寫入本機索引 DB 未加密保存）。

---

## 2. 與本庫既有 Context 壓縮方案對照

| 維度 | `Domush/antigravity-plugin-context-mode` | 本庫既有輸出壓縮與規範（`notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md`、`docs/caveman-and-ecc-token-eval.md`） |
| :--- | :--- | :--- |
| **攔截層級** | Antigravity `PreToolUse` Hook + 本機 SQLite MCP 索引 | Prompt 簡潔模式、工具分頁讀取（`StartLine`/`EndLine`）、子代理摘要回傳 |
| **省額度原理** | 把大段 `read_file`/`run_command` 輸出落盤索引，只回傳摘要與檢索指標 | 減少不必要全檔讀取與冗長過場文字，無額外常駐進程 |
| **主要風險** | 自動攔截可能造成程式碼行號／原文遺漏；敏感檔進 `~/.context-mode/context.db`；新增 3 個 Hook 與 1 個常駐 MCP Server | 依賴 Agent 自律遵守分段讀取與精簡輸出 |
| **本庫結論** | **暫不全域安裝**：本機已有 Antigravity 原生截斷與分段 `read_file` 紀律，新增全域 Hook 與常駐 MCP 會增加除錯與隱私落盤風險；僅列為超大型 log 分析時的備選參考 | 維持現有零常駐進程方案 |

---

## 3. `modelcontextprotocol/ext-apps` 側欄 Panel 最小安全與 ToS 邊界

若未來基於官方 [`modelcontextprotocol/ext-apps`](https://github.com/modelcontextprotocol/ext-apps) 為 Antigravity 開發自製側欄 UI（如待審清單、本機檔案預覽），須嚴守以下四條紅線：

1. **嚴禁抽取或轉傳 OAuth 憑證（ToS 硬底線）**：不得讀取、解密或外傳 Antigravity / Google / Anthropic / OpenAI 之本機 OAuth Token 或 Cookie，亦不得改裝為第三方 raw proxy；額度顯示僅能讀取使用者授權之本機紀錄檔（例如既有排程寫出的脫敏 JSON）。
2. **預設唯讀呈現**：側欄 Panel 預設僅提供狀態檢視與本機唯讀預覽；凡涉及寫檔、送出派工或啟停背景排程，必須採**明確指令白名單＋操作前二次確認**，不可提供任意 Shell 執行框。
3. **跨 Agent 派工分工**：既有跨平台派工持續沿用本機自有 `agent-relay` 與各平台原生頂層會話指令，不另引入 `cospan` 造成雙軌派工狀態漂移。
4. **背景排程可視化防遺忘**：任何由側欄控制的定時任務須同步顯示「目前啟用中／下次觸發時間／來源設定檔」，避免關閉側欄後遺忘背景持續消耗額度。
