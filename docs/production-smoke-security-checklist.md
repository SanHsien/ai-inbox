# 全端網站上線前 QA 與資安稽核檢核表 (Production Smoke & Security Checklist)

> 本檢核表提煉自 HanSun Architects 全端商業建置架構、Cloudflare Serverless 全家桶（Workers / Pages / KV / D1 / R2）與真實商業上線規範。  
> 適用技術棧：Next.js App Router (TypeScript)、Supabase (PostgreSQL / RLS)、Vercel、Cloudflare Workers (`npx wrangler deploy`)、Stripe / 外部金流。  
> 交付形式：以 `ai-inbox` 範本（`docs/production-smoke-security-checklist.md`）交付，搭配標準庫稽核腳本 `tools/audit_fullstack_security.py` 進行自動化驗證。

---

## 1. 環境變數與機密隔離 (Secrets & Environment)

- [ ] **`.gitignore` 完整覆蓋**：確認 `.env`, `.env.local`, `.env.production`, `.env.*.local` 皆已列入 `.gitignore`，嚴禁提交至 Git 倉庫。
- [ ] **`.env.example` 乾淨檢查**：確認 `.env.example` 僅包含鍵名與說明佔位符號（如 `NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co`），絕無任何真實 Token、金鑰或密碼。
- [ ] **Client 前綴防禦（NEXT_PUBLIC_ 隔離）**：
  - 只有公開的 URL、公開 Anon Key、公開 Google Analytics ID 允許加上 `NEXT_PUBLIC_`。
  - 後端專用金鑰（`SUPABASE_SERVICE_ROLE_KEY`, `STRIPE_SECRET_KEY`, `LINE_PAY_SECRET`, `RESEND_API_KEY`）**絕對不可加上 `NEXT_PUBLIC_` 前綴**。
  - 原因：`NEXT_PUBLIC_*` 的值在 `next build` 時直接寫進送到瀏覽器的 JavaScript，任何訪客都讀得到；改掉變數後要重新建置才會生效，已經發布過的值應視為公開並輪換。[Next.js 環境變數文件](https://nextjs.org/docs/app/guides/environment-variables)（2026-11-17 查）。HanSun 完整手冊（Word 版）也列了這一條。
- [ ] **Client Component 代碼審查**：搜尋所有包含 `"use client"` 的檔案，確認未直接或間接引用後端專用 Keys。

---

## 2. 資料庫與 Supabase RLS 安全 (Database & RLS)

- [ ] **全表 RLS 啟用**：所有在 `public` schema 建立的資料表，必須強制執行：
  ```sql
  ALTER TABLE public.<table_name> ENABLE ROW LEVEL SECURITY;
  ```
- [ ] **零未授權寫入 (No Wildcard INSERT/UPDATE)**：
  - 公開註冊/報名表：僅允許插入特定白名單欄位，或透過受保護的 Server Action 代理寫入。
  - 嚴禁 `FOR ALL USING (true) WITH CHECK (true)` 這種無限制開放策略出現在核心資料表。
- [ ] **不可變歷史資料表保護**：`registration_events` 等審計日誌表，不可對公開 Role 開放 `UPDATE` 或 `DELETE`，僅允許 `service_role` 插入。
- [ ] **Production Migration 腳本化**：所有資料表結構與 RLS 變更皆需有版控的 `.sql` 遷移腳本，嚴禁在 Production Supabase Dashboard 手動修改。

---

## 3. 商業金流與 Webhook 防竄改 (Payment & Webhook Security)

- [ ] **伺服器重算價格 (Pricing Snapshot)**：
  - 前端傳入的商品金額、折扣額度永遠視為不可信。
  - 伺服器端必須依據 DB 原始價格與有效促銷活動重新計算應付金額，並將快照寫入資料庫。
- [ ] **Webhook 簽名驗證 (Signature Verification)**：
  - 所有來自 Stripe、LINE Pay 等第三方金流的 Webhook 回調端點，必須讀取原始 Raw Body 校驗簽名頭（如 `stripe-signature`）。
  - 簽名失敗立即回傳 HTTP 400 並終止處理。
- [ ] **金額雙重核算 (Amount Reconciliation)**：
  - Webhook 收到付款成功通知時，校驗回傳的支付金額是否與資料庫中對應訂單的 `pricing_snapshot.final_payable_amount` 完全一致。
- [ ] **冪等性處置 (Idempotency)**：
  - 相同交易 ID 或已處於 `paid` 狀態的訂單重複收到通知時，安全回傳 200，不重複觸發發信或贈點等副作用。

---

## 4. 前端防刷與介面安全 (Frontend & Anti-Spam)

- [ ] **人機驗證 (Turnstile / reCAPTCHA)**：公開表單（如諮詢、報名、登入）已接入 Cloudflare Turnstile 或同等無感人機驗證，防止自動化機器人洗單。
- [ ] **API 速率限制 (Rate Limiting)**：敏感 API（如發送驗證碼、忘記密碼、送出訂單）已設定 IP 或帳號維度的 Rate Limit。
- [ ] **CORS 與安全 Headers**：
  - 啟用 `X-Frame-Options: DENY`（防點擊劫持 Clickjacking）。
  - 啟用 `X-Content-Type-Options: nosniff`。
  - 設定嚴格的 `Content-Security-Policy (CSP)`。
- [ ] **匯出 CSV 防公式注入**：後台匯出報名、訂單等 CSV 時，使用者填的欄位（姓名、備註、公司名稱等）若以 `=`、`+`、`-`、`@` 開頭，試算表軟體會把它當公式執行。
  - 匯出前逐格檢查開頭字元；命中就在最前面加一個單引號 `'` 讓它被當成文字，並照 CSV 規則處理引號與逗號（整格用雙引號包住、內部雙引號寫兩次）。
  - [OWASP：CSV Injection](https://owasp.org/www-community/attacks/CSV_Injection)（2026-11-17 查）另把 Tab（`0x09`）與歸位字元（`0x0D`）列為危險開頭，一併處理。
  - 驗收：建一筆姓名為 `=1+1` 的測試報名，匯出後用試算表開啟，儲存格顯示的是原字串而不是 `2`。
  - 出處：HanSun 完整手冊（Word 版）列了 `=`、`+`、`-`、`@` 四種開頭，見[來源筆記](../notes/2026-10-17-hansun-fullstack-agent-deployment-manual.md)第 0 節；官網精簡版文章沒有這一項。

---

## 5. 部署前 Smoke Test 與健康檢查 (Production Smoke Test)

- [ ] **本機嚴格編譯驗證**：在推送到遠端前，於本機終端執行完整建置：
  ```bash
  npm run build
  ```
  確認零 TypeScript 類型錯誤、零 ESLint 嚴重警告。
- [ ] **Vercel Preview 分支煙霧測試**：在 Preview 部署環境手動驗收核心黃金路徑（Golden Path）：
  1. 首頁與各語系切換正常，無版面錯位。
  2. 點選課程/商品並進入報名流程，填寫表單能順利建立 `pending` 訂單。
  3. 模擬或以測試金流（Test Mode）完成結帳，訂單狀態正確躍遷至 `paid`。
  4. 確認 Email 或 LINE 成功收到開課/購買確認通知。
  5. 測試後台管理者（Admin）頁面，確認非管理員帳號無法存取。
- [ ] **零停機發布與即時回滾準備**：確認 Production 環境環境變數已同步配置完畢，並已知曉 Vercel 一鍵 Instant Rollback 的操作入口。
- [ ] **Vercel 排程（Cron Jobs）時區換算**：`vercel.json` 裡 cron 運算式的時區固定是 UTC，不能改（[Vercel Cron Jobs 文件](https://vercel.com/docs/cron-jobs)，2026-11-17 查）。
  - 每一條排程都在設定旁寫明對應的營運時區時間。例：台灣時間（UTC+8）每天 09:00 寄提醒，要寫 `0 1 * * *`。
  - 換算後跨日的排程（台灣時間 00:00～07:59 對應 UTC 前一天）要重新確認「星期幾」「每月幾號」欄位。
  - 驗收：上線後第一次觸發，到 Vercel 的執行紀錄核對實際觸發時間與預期的當地時間一致。
  - 出處同上，HanSun 完整手冊（Word 版）。

---

## 6. Cloudflare Serverless (`npx wrangler deploy`) 邊緣部署與配額防呆

採用 Cloudflare Workers 時，另依以下五項人工檢核；本機靜態工具不驗證部署結果。

- [ ] **`.dev.vars` 機密隔離**：本地機密放入 `.dev.vars` 並忽略 `.dev.vars*`；不要將機密放入 `wrangler.toml` / `wrangler.json` / `wrangler.jsonc` 的 `vars` 或 `env.*.vars`。[Cloudflare Secrets](https://developers.cloudflare.com/workers/configuration/secrets/)、[設定格式](https://developers.cloudflare.com/workers/wrangler/configuration/)。
- [ ] **Production 機密注入**：依本檢核表政策，用 `npx wrangler secret put <KEY>` 管理正式環境機密，不隨原始碼提交；此命令由官方 [Secrets 文件](https://developers.cloudflare.com/workers/configuration/secrets/) 說明。
- [ ] **D1 參數化查詢與遷移版控**：本檢核表要求用 `prepare("... ?1").bind(...)` 綁定使用者輸入，並將結構變更寫入遷移檔；API 與 `wrangler d1 migrations apply` 用法見 [Prepared statements](https://developers.cloudflare.com/d1/worker-api/prepared-statements/)、[Migrations](https://developers.cloudflare.com/d1/reference/migrations/)。
- [ ] **KV 最終一致性邊界**：其他地區可能需 60 秒或更久才看見更新，並非 60 秒上限；提高 `cacheTtl` 也會影響快取期限，寫入所在地立即可見亦無保證。本檢核表禁止用 KV 單獨處理庫存扣減、餘額計算或防重放鎖；需要原子操作或交易時應另行設計，官方建議考慮 Durable Objects。[How KV works](https://developers.cloudflare.com/kv/concepts/how-kv-works/)。方案加註（2026-11-17 查官方定價頁，頁面標示 2026-11-13 更新）：Workers Free 方案可以用 Durable Objects，但只限 SQLite 儲存後端；免費額度為每天 100,000 次請求、13,000 GB-s 運算時間，超過後該類操作會直接報錯，額度於 00:00 UTC 重置。key-value 儲存後端只開放給已有該類 namespace 的付費帳號。額度會調整，採用前請重看 [Durable Objects Pricing](https://developers.cloudflare.com/durable-objects/platform/pricing/)。
- [ ] **R2 公開桶權限**：R2 bucket 預設不公開；本檢核表要求只有公開素材才開啟公開存取，私人檔案另作存取驗證。[Public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/)。

### 本機工具的檢查範圍與結束碼

[`check_wrangler_config`](../tools/audit_fullstack_security.py) 以 Python 3.11+ 標準庫 `tomllib` / `json` 解析目標目錄下遞迴找到的所有 `wrangler.toml` / `wrangler.json` / `wrangler.jsonc`（略過 `node_modules` 與 `.git`；目錄走訪失敗視為未完成稽核）；JSONC 會先移除字串外註解及尾端逗號。遍歷 `vars`、`env.*.vars` 及其巢狀值：鍵名含 TOKEN、KEY、SECRET、PASSWORD、CREDENTIAL（不分大小寫、子字串）者，或依底線／連字號／駝峰切開後有單字等於或結尾為 PASS、PASSWD、PWD、AUTH，或等於 AUTHORIZATION、DSN、CERT、CERTIFICATE、PRIVATE、PASSPHRASE、PASSCODE 者（`DB_PASS`、`dbPass`、`BASIC_AUTH`；`AUTHOR_NAME`、`COMPASS_URL` 不算），所有值型別都報錯（包含空值或佔位符），只報鍵名、不輸出值；所有字串值另掃描 `scheme://user:pass@host` 內嵌帳密與工具列出的金鑰樣式（Stripe `sk_live_`／`rk_live_`／`whsec_`、GitHub `ghp_`／`github_pat_`、`sk-`、`sk-ant-`、`xox[abp]-`、`ya29.`、AWS `AKIA`、PEM 私鑰、Supabase `sbp_`）。`.dev.vars` 與 `.dev.vars.<env>`（`.dev.vars.example` 除外，檔名不分大小寫）不可被 git 提交：工具逐目錄呼叫 `git check-ignore -v -n --no-index`，以 git 的實際判定為準（錨定規則、每一層 `.gitignore`、`!` 否定規則、整個目錄被忽略、內層獨立 repo 都由 git 自己算），探針是 `.dev.vars`、`.dev.vars.production` 加實際存在的檔名。三種情況會報：沒有規則忽略；只被 `.git/info/exclude` 或個人全域忽略檔忽略（規則不跟著 repo 走）；檔案已被 git 追蹤（`git ls-files`，`.gitignore` 對已追蹤檔無效）。目標不在 git 工作樹內、找不到 git 或 git 執行失敗時回報「無法確認，未完成稽核」（exit 1），不默認安全。不執行環境變數替換、不驗證完整 Wrangler schema，也不查雲端權限、D1/KV/R2 或配額。[工具原始碼](../tools/audit_fullstack_security.py)、[回歸測試](../tests/test_audit_fullstack_security.py)、[tomllib](https://docs.python.org/3/library/tomllib.html)。

`python tools/audit_fullstack_security.py --target <目錄>`：exit 0 表示本機規則未命中；exit 1 表示規則命中、路徑無效或設定為空／無法解析／受檢 schema 錯誤；exit 2 是命令列用法錯誤。未使用 Wrangler 的專案不強制提供 Wrangler 檔案；空白專案仍因缺 `.gitignore` 而失敗。這些是本工具契約，不是 Cloudflare 的安全認證。[CLI 實作](../tools/audit_fullstack_security.py)。

---

## 7. PHP 運行期版本與標頭暴露檢查（PHP2Shell 基準）

> 來源筆記：`notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md`（任務 `T-20261125-07`）。以下是**唯讀、非侵入**檢查：只讀回應標頭與本機版本，不送任何攻擊封包。Windows XAMPP 的逐項加固與止血步驟另見 [`xampp-php2shell-hardening-checklist.md`](./xampp-php2shell-hardening-checklist.md)。

- [ ] **版本門檻基準**（`CVE-2026-109618`／`CVE-2026-109619`，依 [PHP 2026-10-21 安全公告](https://www.php.net/archive/2026.php#2026-10-21-5)，來源筆記整理、`source_review: partial`；升級前再到 php.net 確認最新版）：`8.2.35+`、`8.3.36+`、`8.4.27+`、`8.5.12+`。`5.4`–`8.1` 已過主線支援，無官方修補，須升級分支。
- [ ] **隱藏 PHP 標頭**：`php.ini` 設 `expose_php = Off`，使回應不帶 `X-Powered-By: PHP/x.y.z`。改完以 `curl -sI https://<你的網站>/` 確認標頭消失。
- [ ] **減少 Apache 版本與模組資訊暴露**：`ServerTokens Prod`、`ServerSignature Off`。注意 `ServerTokens Prod` 只縮短版本資訊，回應仍會送出 `Server: Apache`，不是完全隱藏。
- [ ] **運行期版本核對（兩種模式）**：[`openai/php2shell-checker`](https://github.com/openai/php2shell-checker)（Apache-2.0）提供 `phpcheck-url`（讀 `X-Powered-By`／`Server` 標頭、不跟隨轉址）與 `phpcheck-server`（本機檢查實際服務網站的 PHP）。使用前先唯讀檢閱其 README 與原始碼；不要用 `curl | bash`／`iwr | iex` 一行安裝。**本檢核表不要求、也未代為執行該工具**。
- [ ] **三態判讀**（依該工具原始碼行為，來源筆記 2026-11-29 更正）：

  | 結果 | exit code | 意義 | 行動 |
  | --- | --- | --- | --- |
  | `OK` | 0 | 只代表**標頭宣告**的上游版本達門檻，未驗證實際載入的二進位檔 | 仍以本機版本核對為準 |
  | `POTENTIALLY VULNERABLE` | 1 | 標頭解析出的版本低於門檻；URL 模式**不辨識**發行版 backport 修補 | 改用 `phpcheck-server`／套件版本與廠商公告確認，未修補就升級 |
  | `UNKNOWN` | 3 | 標頭被隱藏或解析不出版本 | **不等於安全**；改查本機服務實際使用的 PHP |

  `expose_php = Off` 與 `ServerTokens Prod` 可減少版本資訊外露。只有工具讀到的回應標頭都無法解析出 PHP 版本時，才按 `UNKNOWN` 處理。隱藏標頭不能取代修補。
- [ ] **主機模式以網站工作程序為準**。確認流量實際交由哪個 Apache 模組或 PHP-FPM 集區處理，再核對重啟後的服務版本、套件與廠商修補紀錄。CLI 的 `php -v` 或 `httpd -M` 無法單獨證實網站版本。臨時診斷須符合 [XAMPP 第 2.3 節](xampp-php2shell-hardening-checklist.md) 的隔離與移除條件。參見 [phpcheck-server 說明](https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-server/SKILL.md)。

---

## 8. 後量子密碼（PQC）四層唯讀健檢

> 來源筆記：`notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`（併入原 `T-20261205-16`）；本機 SSH 三方案評估見該筆記的 `T-20261204-01`（產出 `docs/windows-ssh-pqc-assessment.md`）。

> [!CAUTION]
> **紅線：只讀不改。** 本節只做版本、設定與握手結果的查看。不得升級本機或遠端主機的 OpenSSL／OpenSSH、不得變更雲端 LB／CDN 設定、不得輸出或貼出任何金鑰、私鑰或憑證私有內容。需要變更時另開變更單並由維護者授權。

**版本門檻（一手來源）**

- **OpenSSH `>= 10.0`**：依 [OpenSSH 10.0 發行說明](https://www.openssh.org/txt/release-10.0)，ssh(1) 預設改用混合式後量子金鑰協商 `mlkem768x25519-sha256`。
- **OpenSSL `>= 3.5`**：依 [OpenSSL 3.5 NEWS](https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md)，3.5.0 新增 ML-KEM、ML-DSA、SLH-DSA，TLS 預設 keyshare 同時送 `X25519MLKEM768` 與 `X25519`。
- 門檻只代表「函式庫／程式有能力」；實際是否協商成功仍要看握手結果與對端支援。

**檢查順序：先混合式金鑰交換（KEX），再身分憑證**

```text
第 1 層 門口（CDN／LB／隧道／IaC）
   │  客戶端 → 邊緣 → 回源，各段是否支援混合式 KEX
   ▼
第 2 層 主機系統（OpenSSH ≥ 10.0、OpenSSL ≥ 3.5）
   │  Web 伺服器、PHP、Python 等是否沿用系統函式庫
   ▼
第 3 層 對外 API 用戶端握手（X25519MLKEM768）
   │  自家程式呼叫金流／外部 API 的 TLS 協商結果
   ▼
第 4 層 憑證盤點（RSA／ECDSA 身分簽章）
      KEX 升級不會換掉憑證與簽章金鑰；列清單與到期日，只盤點不更換
```

- [ ] **第 1 層：門口**。盤點 Cloudflare 或其他 CDN 的客戶端到邊緣、邊緣到回源兩段設定；使用 `cloudflared` 的記下版本；檢視 AWS／GCP 的 IaC 範本（CloudFormation、CDK、Terraform）所選的 TLS／SSL 政策是否寫死舊版。各供應商目前的選項名稱與預設值**未查證**，以其官方文件為準；本節只要求「唯讀盤點範本與現況並記錄」。
- [ ] **第 2 層：主機**。

  ```powershell
  ssh -V
  openssl version
  ssh -Q kex
  ```

  `ssh -Q kex` 列的是**支援清單**，不是實際協商結果；`ssh -G <host>` 看設定首選。Windows 上內建 `ssh.exe` 與 Git for Windows 內附版本可能並存，用 `where.exe ssh` 確認命中的是哪一支。Nginx、PHP、Python 等可能分別使用不同函式庫，須核對實際載入版本及應用程式政策。
- [ ] **第 3 層：對外 API 握手**。對自家程式實際會連的 API 端點查看協商結果（例如以支援的 `openssl s_client` 或用戶端除錯輸出看協商群組，是否為 `X25519MLKEM768`）。只讀連線資訊，不要把金鑰或會話內容貼出。
- [ ] **第 4 層：憑證盤點**。列出網站與內部服務使用的憑證金鑰類型（RSA／ECDSA）、到期日與簽發者；僅記錄中繼資料，**不匯出、不顯示私鑰**。混合式 KEX 不會改變這些金鑰的類型。
- [ ] **防靜默降級**：畫面或設定顯示「已啟用」不算數，必須**從外部實測協商結果**，確認實際用到的是混合式演算法，而不是退回 `curve25519-sha256`、`X25519` 等傳統演算法。若雙方政策允許其他共同演算法，可能用傳統演算法連線。若無共同選項或政策要求混合式協商，握手可能失敗。分開記錄實際群組、握手失敗或尚未驗證，不能從連線成功推定保護等級。
- [ ] **風險分級**：

  | 等級 | 條件 | 行動 |
  | --- | --- | --- |
  | 高 | 長期機密資料（可被「現在收集、未來解密」）走不支援混合式 KEX 的路徑 | 排入升級計畫，先處理 KEX |
  | 中 | 版本達標但實測退回傳統演算法 | 查對端與中介（LB／代理）支援 |
  | 低 | 短效資料、版本與實測皆達標 | 定期複查 |

- [ ] **互鏈**：Windows 本機 SSH 三方案評估見 `T-20261204-01`（`notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md` 第 2 節）。
