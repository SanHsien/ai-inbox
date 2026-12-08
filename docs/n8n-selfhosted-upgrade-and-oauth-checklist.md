# 自架 n8n `2.x → 3.4+` 升級避坑與 Google Custom OAuth2 恢復檢核表

> **定位**：收錄於知識圖譜集群 3，彙整未來若維護者決定從 `C:\GitHub\n8n` 凍結備份庫重建自架 n8n 實例時必查的版本差異與 OAuth2 恢復規範。  
> **來源筆記**：[`2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md`](../notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)（`T-20261206-12`）與 [`2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md`](../notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md)。  
> **不越權操作紅線（對齊 `C:\GitHub\n8n\ROADMAP.md`）**：依 `C:\GitHub\n8n\ROADMAP.md` 記載，該備份庫自 `2026-10` 起已停用凍結（最後備份 `2026-10-07`，commit `d5c2953`）。在維護者明確指示恢復前，**嚴禁啟動／重啟任何 n8n 實例、嚴禁手改 `C:\GitHub\n8n\*.json` 工作流匯出檔、亦嚴禁存取任何實際憑證或 Token**。本文件僅作離線工程備忘。

---

## 1. `2.x → 3.4+` 升級關鍵差異矩陣（一手 Release Notes 與官方 Changelog 核對）

截至 2026-12，n8n GitHub Releases 已推至 `n8n@3.4.5` / `3.5.4` / `3.6.0`（`2.x` 最後分支為 `2.50.x`）。從舊版 `2.x` 備份工作流遷移至 `3.4+` 前須逐項檢核以下變更：

| 版本節點 | 核心變更／修復（一手出處） | 遷移／恢復檢查點 |
| --- | --- | --- |
| **`2.33.0`** | **Google 剩餘憑證支援自訂 OAuth Scopes**：[`n8n@2.33.0` Release Notes](https://github.com/n8n-io/n8n/releases/tag/n8n%402.33.0)（PR `#34631` / commit `4a8dd5b`：`Allow custom OAuth scopes for the remaining Google credentials`；同版 PR `#34612` 亦補上部分 Microsoft 憑證自訂 Scope）。 | 補齊先前二手筆記轉引之出處。建立最小權限 Google Custom OAuth2 時可限定所需 Scope，避免一次請求過寬權限導致 GCP 審查卡關。 |
| **`2.38.1`** | **1. Webhook 執行失敗改回 `HTTP 500`**：[`n8n@2.38.1` Release Notes](https://github.com/n8n-io/n8n/releases/tag/n8n%402.38.1)（PR `#37006`：`Respond with an error when a webhook execution ends before the Respond to Webhook node runs`）。舊版 `<=2.37.0` 中途失敗仍誤回 `HTTP 200` 空包。 | 檢查依賴 Webhook 狀態碼的上游服務（如 LINE OA、金流回調）是否假設必定收到 `200`，避免升級後觸發非預期重試風暴。 |
| **`2.38.1`** | **2. `Gmail Trigger >= 1.4` 防單輪 >100 封漏信**：PR `#37261`（`Do not miss emails when more than 100 arrive between polls`）與 `#37263`（中途失敗不丟失佇列）。 | **極易踩坑**：n8n 升級到 `2.38.1+` 並不會自動升級已匯入 JSON 內綁定的舊節點 `typeVersion`！恢復工作流時必須手動檢查 `Gmail Trigger` 節點版本是否 `>= 1.4`。 |
| **`2.38.1`** | **3. Expression `$json` 寫入改 copy-on-write**：PR `#37172` 與 `#37262`（`Support writes on VM expression lazy proxies via evaluation-scoped copy-on-write`），修復 `2.35–2.37.0` 對唯讀 `$json` 陣列呼叫 `.sort()`／`.push()` 靜默失效的問題。 | 仍建議在 Code 節點先淺拷貝後操作，並驗證含陣列排序的舊 Expression。 |
| **`2.38.1`** | **4. 外部 Task Runner 鎖步升級**：`N8N_RUNNERS_MODE=external` 時，Runner Docker image（注意 `#37149` / `#37106` distroless 映象調整）**必須與主實例 tag 嚴格同步**，否則非標準錯誤會被吞成 `Unknown error`。 | `docker-compose.yml` 中 `n8nio/n8n` 與 `n8nio/runners` 必須釘選同一版本號（禁用 `latest` 混搭）。 |
| **`2.45.0+`** | **Durable Scheduler 預設啟用**：[`n8n@2.45.0` Release Notes](https://github.com/n8n-io/n8n/releases/tag/n8n%402.45.0)（PR `#40891`；`#41194` 移除未用之 `N8N_SCHEDULER_MIN_INTERVAL`）。排程事前持久化進 DB，重啟不再漏跑，但 **`every N minutes/seconds` 改從工作流發布／啟用時刻起算固定間隔，不再強制對齊整點時鐘**，停用開關亦標為 Deprecated。 | 若備份工作流（如報表、定時推播）依賴整點觸發（例如每小時 `:00`），須改寫為明確 Cron 表達式（`0 * * * *`），不可只用 `every 1 hour`。 |
| **`3.1`** | **Environments Git Promote（Enterprise Preview）**：透過 Git（HTTPS/SSH）跨環境推版時提供 Canvas Diff 與 Blockers 檢查，強制**憑證密鑰絕不進入 Git 倉庫**。 | 雖屬 Enterprise Preview 功能，其「Git 只存結構化 workflow、不存秘密」原則完全對應本機 `C:\GitHub\n8n\AGENTS.md` 與 `tools/check_workflows.py` 契約。 |
| **`3.3`** | **Agents 非破壞性歸檔（`archive_agent`）**：跨工作流 Agents 新增 Archive/Restore，且 `n8n MCP` 以 `archive_agent` 取代 `delete_agent`（Preview）。 | 未來若使用 `3.3+` Agents 功能，優先採歸檔而非刪除，保留稽核軌跡。 |

---

## 2. Google OAuth2 Single Service 自架配置對照表

依據官方文件 [`docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service`](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service)（及 `.md` 版）：

| 對照維度 | n8n Cloud（Managed OAuth2） | 自架實例（Self-hosted Custom OAuth2） |
| --- | --- | --- |
| **適用範圍** | 僅官方雲端針對 Gmail／Sheets／Drive／Docs／Calendar／YouTube 等 14 項節點免建 GCP OAuth App。 | **所有自架實例一律必須自建 GCP `Custom OAuth2`**（Cloud Managed 選項於自架不可用）。 |
| **GCP 建置步驟** | 單鍵登入。 | 1. 建立 GCP Project<br>2. 啟用對應服務 API（含下方隱性依賴）<br>3. 設定 OAuth Consent Screen（內部／測試或已發布外部 App；注意測試模式 Refresh Token 7 天過期限制）<br>4. 建立 `Web application` OAuth Client ID / Secret 並填入 n8n Redirect URI。 |
| **隱性連動 API（極易漏開）** | 由官方代管。 | - 使用 **Google Docs / Sheets / Slides** 時：**除自身 API 外，必須同時啟用 `Google Drive API`**（否則檔案選擇與建立會失敗）。<br>- 使用 **Google Vertex AI** 時：**必須同時啟用 `Cloud Resource Manager API`**（否則授權成功仍會報錯）。 |
| **Scope 控制** | 預設整包。 | `2.33.0+` 支援剩餘 Google 憑證自訂 Scope（`#34631`），建立新憑證時應僅勾選最小必要 Scope。 |
| **無密鑰遷移原則** | — | 重建實例匯入 `C:\GitHub\n8n\*.json` 時，JSON 內的 `credentials` 僅保留 `{id, name}`（不含密鑰）；新實例須於 UI 手動重建對應名稱憑證並重新授權，**嚴禁把 Client Secret／Refresh Token 寫入 Git**。 |

---

## 3. 恢復操作前檢核清單（須待維護者明確指示才可執行）

1. **前置授權確認**：確認維護者已決定重啟 n8n 並指示執行 `C:\GitHub\n8n\ROADMAP.md` 中期「恢復備份」項目；未獲指示前**零動作**。
2. **文件查詢規範（給後續接手 Agent）**：查詢任何 n8n 節點或 API 規格時，一律優先在 `docs.n8n.io` 網址後加 **`.md`** 取得純 Markdown，或讀取 `https://docs.n8n.io/llms.txt`／`https://n8n.io/llms.txt` 索引，不抓肥大 HTML。
3. **新實例初始化與匯入**：
   - [ ] 部署鎖定版本之 `n8nio/n8n`（`>= 3.4.x`）與同版 Runner image（若啟用 external runners）。
   - [ ] 於 GCP Console 完成 Custom OAuth2（確認 Docs/Sheets/Slides 已啟用 `Google Drive API`、Vertex AI 已啟用 `Cloud Resource Manager API`）。
   - [ ] 從 `C:\GitHub\n8n` 只讀匯入工作流 JSON 至新實例 UI，於 UI 逐一補綁憑證並檢查：`Gmail Trigger >= 1.4`、定時排程轉 Cron（防 Durable Scheduler 漂移）、Webhook 失敗回應碼處理。
   - [ ] **驗證備份契約（依 `C:\GitHub\n8n\ROADMAP.md`）**：新實例自動備份產生新 `backup-` 提交後，確認匯出 JSON 的 `credentials` 僅剩 `id`／`name`，執行 `python tools\check_workflows.py` 確認 exit 0，並同步更新 `C:\GitHub\n8n` 的 `README.md` 與 `AGENTS.md`「已停用」宣告。
