# 全端部署後授權黑箱防禦驗證與自有環境隔離覆蓋矩陣規格

> **定位**：補充 [`production-smoke-security-checklist.md`](production-smoke-security-checklist.md) 與 [`../tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py) 覆蓋不到的**部署後運行期盲區**，收錄於知識圖譜集群 4。  
> **來源依據**：[`2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval.md`](../notes/2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval.md)（涵蓋 `T-20261204-03` 與已併入之 `T-20261205-12` 範圍）及對 [`sresarehumantoo/ARTEX-CC`](https://github.com/sresarehumantoo/ARTEX-CC) 之唯讀原始碼審查。  
> **授權邊界**：本規格僅定義針對**維護者自有 `localhost`／Preview／Staging 授權測試環境**之防禦性驗收流程。**嚴禁產出針對任何第三方未授權網站之攻擊腳本或 payload**。

---

## 1. 授權與 OpSec 硬性護欄

在對任何自有部署環境執行黑箱防禦驗收前，必須先滿足以下五條不可妥協之紅線：

1. **開測範圍與測試帳號登記**：開測前以書面紀錄目標 URL（僅限 `localhost`、Preview URL 或自有 Staging 網域）、測試起訖時間窗、與允許使用的專屬測試帳號（禁止使用真實使用者資料或生產管理員帳號）。
2. **寫入與金流動作人工逐步確認**：任何建立／修改資料、發信觸發、或 Test Mode 金流（如 Stripe Test Mode、LINE Pay Sandbox）操作，一律採人工逐筆放行，不允許無人監督的自動化迴圈狂刷寫入端點。
3. **強制留存 HTTP 請求與時間戳證據**：所有異常發現必須附上原始 HTTP method、path、status code、脫敏後回應片段與 UTC/UTC+8 時間戳。來源案例顯示無護欄 LLM 曾將 2 小時測試錯估為 8.5 小時並產出早於動作時間的報告時間線，因此**禁止以模型記憶或口頭摘要充當驗收時間線**。
4. **敏感日誌本機隔離（禁止外傳雲端模型）**：驗收過程中擷取的架構拓樸、錯誤堆疊、組態細節與異常日誌，**嚴禁貼入任何外部雲端 LLM API**；僅可保存於本機加密／存取受限目錄，或由本機離線推論模型（如維護者已校驗 SHA-256 之本機 GGUF 模型）協助整理。
5. **禁止全域掛載與系統級 Proxy CA**：即使未來於隔離環境參考自動化記錄 Proxy，**嚴禁將 `ARTEX-CC` 掛入全域 `~/.claude.json`（或跨 Agent 全域 MCP 設定）**，亦**嚴禁在宿主作業系統安裝任何系統級 Proxy Root CA 憑證**。

---

## 2. 白箱 Repo 稽核 vs 部署後授權黑箱驗收分工對照

為避免與 [`production-smoke-security-checklist.md`](production-smoke-security-checklist.md) 重複，下表明確區分「白箱自動化腳本」、「白箱人工檢核清單」與「部署後授權黑箱防禦驗收」的職責邊界：

| 檢查面相 | 白箱自動化（`tools/audit_fullstack_security.py`） | 白箱人工檢核（`production-smoke-security-checklist.md`） | 部署後授權黑箱驗收（本規格） |
| --- | --- | --- | --- |
| **環境機密與前端暴露** | 掃描 `.gitignore`（`.env` / `.env.local`）、`.env.example` 金鑰樣式、`"use client"` 誤引後端變數、`wrangler.*` `vars` 機密鍵與 `.dev.vars` 忽略狀態 | 核對 `NEXT_PUBLIC_*` 僅放公開值、Production 機密透過平台 Secret 設定 | 實測已部署 JS bundle 與公開端點是否洩漏非預期環境變數或內部設定 |
| **資料庫權限與隔離** | 掃描 SQL Migration 是否遺漏 `ENABLE ROW LEVEL SECURITY` | 核對無寬鬆 `FOR ALL USING (true)` 策略、審計表僅限 `service_role` | 以低權限測試帳號 A/B 交叉請求資源 ID，實證跨帳號 IDOR 被伺服器拒絕 |
| **標頭與版本暴露** | 無（僅檢靜態源碼） | 第 4 節列舉應設 Headers；第 7 節涵蓋 PHP `X-Powered-By` / `Server` 唯讀標頭檢查（對接 `T-20261125-07`） | 實測全站所有路線（含 404/500 錯誤頁與 API）之 CORS、安全 Headers 與堆疊隱藏是否生效 |
| **業務門檻與防濫發** | 無 | 第 4 節列舉應接入 Turnstile 與 Rate Limit | 連續觸發公開寄信／OTP 端點，實測 Rate Limit 門檻與人機驗證是否真正阻擋 |
| **輸入編碼與金流邊界** | 無 | 第 3 節檢視價格快照與 Webhook 簽名／冪等性代碼；第 4 節 CSV 公式注入 | 跨頁輸入無害標記字串測試 Stored XSS 輸出編碼；Test Mode 測試竄改金額／負數量之伺服器拒收行為 |

---

## 3. 五大部署後盲區授權防禦驗收步驟

每項驗收僅在自有授權環境執行，且以「驗證防禦機制有效（Fail-Closed）」為合格標準：

### 盲區 (a)：HTTP 回應標頭、CORS 與詳細錯誤堆疊暴露
- **目標**：確認伺服器對正常回應與異常輸入皆不洩漏實作細節（對接 `T-20261125-07` 與 `production-smoke-security-checklist.md` 第 4、7 節）。
- **檢查步驟**：
  1. 以 `curl -sI` 或唯讀 HTTP 探針檢查首頁、登入頁與核心 API 回應，核對 `X-Frame-Options: DENY`（或等價 CSP `frame-ancestors`）、`X-Content-Type-Options: nosniff`、`Content-Security-Policy`，並確認無 `X-Powered-By` 等版本指紋洩漏。
  2. 送出帶第三方 `Origin: https://untrusted.example` 的預檢與正式請求，確認 `Access-Control-Allow-Origin` 不回傳 `*`（於含憑證端點）且不反射任意未授權 Origin。
  3. 刻意送出格式異常的 JSON、不存在的 UUID 或型別錯誤參數至公開 API，確認回傳標準化錯誤碼（400/404）與泛用訊息，**無 Stack Trace、SQL 語句、ORM 欄位名或檔案路徑**。
- **通過標準**：所有敏感標頭已收斂，非授權 Origin 被拒，異常回應不含內部路徑或堆疊。

### 盲區 (b)：未授權端點與 UI 門檻繞過檢查
- **目標**：確認年齡限制、會員分級、付費牆與管理者角色鎖是在**伺服器端（API / Server Action / RLS）強制執行**，而非僅靠前端元件隱藏或 `disabled`。
- **檢查步驟**：
  1. 盤點前端存在分級門檻或角色限制的操作端點（例如 R18／成人分級、付費功能、Admin 查詢／異動端點）。
  2. 脫離瀏覽器 UI，分別以「未登入狀態（無 Cookie/Bearer Token）」與「低權限普通測試帳號」直接重放該 API 請求。
  3. 檢查受保護資源列表端點是否有分頁／過濾參數可繞過前端預設遮罩。
- **通過標準**：未授權與低權限請求一律被伺服器回傳 `401 Unauthorized` 或 `403 Forbidden`，不得回傳受限資料或完成狀態變更。

### 盲區 (c)：寄信／OTP／通知端點濫發防禦
- **目標**：驗證發信、驗證碼（OTP）、密碼重設與表單通知端點具備有效的速率限制與人機驗證防線（防範來源案例中之「email 轟炸」與額度耗盡）。
- **檢查步驟**：
  1. 目標收件箱僅限維護者自有測試信箱（禁止填入他人信箱）。
  2. 略過前端人機驗證元件（不送或重放舊 Turnstile token）直接呼叫發信端點，確認伺服器拒絕處理（400/403）。
  3. 在測試環境限定的合理小次數（例如連送 5–10 次，嚴禁高併發洪泛）內連續呼叫同一端點，觀察是否於預期門檻觸發 `429 Too Many Requests`（並帶 `Retry-After`）。
- **通過標準**：缺人機驗證 Token 立即失敗，且連續請求在預設次數內被 Rate Limit 確實攔截，測試信箱僅收到限額內信件。

### 盲區 (d)：跨頁面輸入與寄信渲染之 Stored XSS 輸出編碼檢查
- **目標**：確認使用者可寫入欄位（商品名稱、個人簡介、訂單備註、客服表單）跨頁面呈現於前台、後台或系統通知 Email 時，已正確執行 HTML 跳脫／編碼（防範來源案例中之「email XSS」）。
- **檢查步驟**：
  1. 於授權測試環境輸入**純無害的邊界標記字串**（例如含角括號與引號之純文字標記 `CANARY_<id>"'><b>test</b>`，禁止注入實際竊取憑證或外連腳本）。
  2. 依序檢視前台詳情頁、後台管理列表、與觸發寄出的通知 Email 原始 HTML 原始碼。
- **通過標準**：標記字元在網頁 DOM 與 Email HTML 原始碼中皆被正確轉義為實體（如 `&lt;b&gt;`）或經安全淨化器移除，**無未編碼標籤進入可執行上下文**。

### 盲區 (e)：Test Mode 金流與多步驟業務邏輯邊界檢查
- **目標**：驗證價格計算、數量邊界與多步驟結帳／跨帳號存取控制皆受伺服器端與資料庫狀態機保護。
- **檢查步驟**：
  1. **價格／數量邊界**：在 Test Mode 下攔截送往建立訂單／結帳端點的請求，測試傳入負數數量、小數數量、竄改前端金額欄位或過期／無效折扣碼。
  2. **狀態機跳步**：嘗試跳過付款步驟直接呼叫訂單確認或權限發放端點；另測試重複提交同一筆 Test Mode 交易回調（驗證冪等性）。
  3. **跨帳號 IDOR**：以測試帳號 B 嘗試讀取、修改或取消測試帳號 A 所建立的訂單／資源 ID。
- **通過標準**：伺服器一律依據 DB 價格重算或直接拒絕異常數值（400/422）；未付款訂單無法躍遷狀態；重複回調不重複加值／發信；跨帳號存取回傳 403/404。

---

## 4. `sresarehumantoo/ARTEX-CC` 唯讀原始碼審查結論

> **審查基準**：唯讀檢閱 [`sresarehumantoo/ARTEX-CC`](https://github.com/sresarehumantoo/ARTEX-CC)（`448` stars／`184` forks，2026-12-06 查詢；授權：`AGPL-3.0-only`；`71` 個 MCP 工具；PostgreSQL 持久化 `Exploration Graph` 與 `Coverage Matrix`、`127.0.0.1:8788` `Recording Proxy`、`localhost:9400` Web UI）。**本審查未執行該工具，亦不採信第三方 `SkillsLLM` 頁面上標示之 `PASSED` 標籤。**

### 4.1 核心元件職責釐清（一手原始碼查核）

| 元件 / 檔案 | 實際職責（一手原始碼） | 工程評價與安全注意 |
| --- | --- | --- |
| **`egress governor`**（`egress/egress.go`） | **對目標之流量節流器**（並非網域白名單）：提供 per-host token bucket、隨機 jitter（上限 `250ms`）、per-host 與全域並發上限、`429/503` 退避重試，及單任務內 GET 合併與短時快取。由 `ARTEX_NOISE_PROFILE` 控制（`off` 預設直通、`quiet`、`balanced`、`aggressive`）。 | 設計乾淨，可防止測試過程對自有 Staging 環境造成突發過載；但預設值為 `off`（直通），若未顯式設定為 `quiet`/`balanced` 則不節流。 |
| **`ARTEX_EXEC_EGRESS` 防火牆**（`api/chat_egress.go` `ExecFirewall`） | **出站白名單隔離閘**：支援 `off`／`proxy`／`scope` 三模式。以 `iptables` / `ip6tables` 在 `OUTPUT` 鏈頂端掛入獨立 `ARTEX-EXEC-<suffix>` 鏈，對 executor UID 範圍放行 loopback、DNS resolver、recording proxy 與 `allowed prefixes`（並可用 `CloseLocalPorts` 封鎖本機特定埠），其餘出站一律擋下。 | **真正負責防止未授權外連的元件**。依賴 Linux root 權限降權至 executor UID 與開啟 `--proxy`，僅適合在 Linux / Docker 容器內隔離運行，原生 Windows 無法直接使用 `iptables`。 |
| **`scope` 管理**（`api/scope.go`、`store/scope.go`） | 管理 `task` 與 `company` 兩張表之 Scope 白名單條目（`GET/POST/DELETE /api/scope` 與 `/approve` 核准流），決定目標範圍並供應允許清單。 | 將「目標範圍核准」顯式結構化，有助於防止範圍飄移；仍須人工先行審核核准項目。 |
| **憑證加密**（`store/crypto.go`） | 提供 `SealSecret` / `OpenSecret`：使用 32-byte `ARTEX_CREDENTIAL_KEY` 進行 AES-256-GCM 加密，儲存格式為 `enc:<hex>`。 | **風險注意**：`OpenSecret` 若偵測到值不帶 `enc:` 前綴（未設定 key 時明文儲存）會直接原樣回傳明文，部署時必須強制驗證 `ARTEX_CREDENTIAL_KEY` 存在且拒絕未加密憑證。 |
| **`Coverage Matrix`**（`store/coverage.go`、`record_coverage`） | 以 `(task_id, surface, risk_area)` 為主鍵記錄覆蓋帳本與歷史，規定 `outcome` 五態（`reported` / `no_issue_found` / `ruled_out` / `not_applicable` / `needs_follow_up`）並強制填寫 `evidence` 與 `reason`，由 `CoverageStats` 計算 4 類缺口（`needs_follow_up`、`unrecorded_risk_class`、`missing_evidence`、`missing_reason`）。 | **最高借鏡價值**：強制把「無問題（`no_issue_found`）」與「未測／待追蹤（`needs_follow_up`）」及對應證據綁定，解決 LLM 漏測卻報全過的盲點。 |

### 4.2 `AGPL-3.0-only` 授權邊界與導入紅線

- **授權限制**：`ARTEX-CC` 採 `AGPL-3.0-only`（`LICENSE` 一手核對），任何經修改後透過網路對使用者提供服務的衍生版本皆須公開對應原始碼；不可併入閉源或商業 SaaS 產品，僅適合作為內部隔離工具參考或獨立運行之檢視對象。
- **嚴禁動作**：
  1. 嚴禁將 `artex-cc`（含其 71 個 MCP 工具）掛入全域 `~/.claude.json` 或跨專案常駐 MCP。
  2. 嚴禁於宿主機安裝 `Recording Proxy`（`127.0.0.1:8788`）的系統級 Proxy CA。
  3. 僅借鏡其架構思想（Docker 網路隔離＋白名單出站閘＋Coverage Matrix）於維護者自有授權測試工作流。

---

## 5. 可複用範本：隔離架構＋端點覆蓋矩陣與證據綁定回報

### 5.1 自有環境 Docker 網路隔離＋白名單出站閘範本

```text
[隔離測試容器 (非特權 executor UID)]
   │  僅掛載專屬測試設定檔（禁掛宿主 ~/.ssh、~/.claude.json、憑證庫）
   ▼
[出站隔離閘 (對應 ARTEX_EXEC_EGRESS=scope + scope 白名單)]
   ├─ 放行：loopback / 目標 Staging IP 前綴（經 scope 核准清單）/ 受控測試代理
   ├─ 封鎖：本機其他管理埠、內網橫向 IP、未登記外網域名
   └─ 節流：RPS <= 2、MaxPerHost = 1、遇 429/503 立即退避（對應 ARTEX_NOISE_PROFILE=quiet）
   ▼
[自有受測環境 (localhost / Preview / Staging)] ──▶ 測試日誌僅寫入本機隔離目錄（禁送雲端 LLM）
```

### 5.2 端點覆蓋矩陣與證據綁定回報範本

借鏡 `ARTEX-CC` `store/coverage.go` 的 `CoverageEntry` 模型，每次部署後授權黑箱驗收皆須填滿以下矩陣；凡 `outcome` 缺 `evidence` 或為 `needs_follow_up` 者，該次驗收一律視為**未結案（Incomplete）**：

| Surface（端點／頁面） | Risk Area（對應盲區） | Outcome（五態擇一） | Evidence（HTTP 狀態／請求摘要／UTC+8 時間戳） | Reason（判讀依據） |
| --- | --- | --- | --- | --- |
| `GET /api/health`、`GET /` | `(a) headers_cors_errors` | `no_issue_found` / `reported` / `needs_follow_up` | 例：`2026-12-08T14:10+08:00` `curl -sI` 無 `X-Powered-By`，`Origin: untrusted.example` 未回傳 ACAO | 核對標頭清單與 400/500 錯誤頁無堆疊 |
| `POST /api/admin/*`、`GET /api/restricted/*` | `(b) authz_ui_gate` | `no_issue_found` / `reported` / `needs_follow_up` | 例：未登入與一般測試帳號直連回傳 `403 Forbidden` | 伺服器端權限檢查獨立於前端隱藏邏輯 |
| `POST /api/auth/send-otp`、`POST /api/notify` | `(c) rate_limit_turnstile` | `no_issue_found` / `reported` / `needs_follow_up` | 例：缺 Turnstile token 回 `400`；第 4 次連發觸發 `429 Retry-After: 60` | 確認防護門檻於伺服器端生效 |
| `/products/[id]` ＋ 通知信模板 | `(d) stored_xss_encoding` | `no_issue_found` / `reported` / `needs_follow_up` | 例：輸入無害標記 `CANARY_01<b>x</b>`，頁面與信件原始碼呈現 `&lt;b&gt;x&lt;/b&gt;` | 前後台與 Mail 模板皆完成輸出編碼 |
| `POST /api/checkout`、`POST /api/webhooks/*` | `(e) payment_idor_logic` | `no_issue_found` / `reported` / `needs_follow_up` | 例：Test Mode 改價被伺服器重算覆蓋；帳號 B 查帳號 A 訂單回 `404` | 價格快照、簽名驗證、冪等與 RLS/所有權檢查通過 |
