---
id: "2026-11-25-openai-php2shell-checker-xampp-hardening"
title: "PHP2Shell（CVE-2026-109618 / 109619）、OpenAI `php2shell-checker` 與 Windows XAMPP 架站安全加固評估"
source_url: "https://github.com/openai/php2shell-checker"
source_platform: "GitHub (openai/php2shell-checker) / 資安公告與 XAMPP 維運評估"
author: "OpenAI / Wiz / Calif（PHP2Shell 揭露）"
analyzed_at: "2026-11-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-27"
source_review: partial
revised_by: "codex/gpt-6.2-sol@01a2b806-055b-7b32-b1ec-350413f8ba01"
source_images: 0
source_replies: 0
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 補讀後共看過 0 張畫面或圖片、0 則留言。先前紀錄：已透過 gh api 唯讀檢閱 openai/php2shell-checker（metadata、檔案樹、README.md 與 phpcheck.js），並以 search_web 查證 PHP2Shell（CVE-2026-109618 / CVE-2026-109619）、mrmad.com.tw 報導摘要與 Windows XAMPP 安全加固規範；未以瀏覽器開啟 mrmad.com.tw 與 socradar.io 原頁面，亦未執行本地掃描。"
status: done
cluster: 2
cluster_role: "XAMPP架站安全"
short_title: "PHP2Shell與XAMPP加固"
tags:
  - php2shell
  - cve-2026-109618
  - cve-2026-109619
  - xampp
  - windows-server
  - security-hardening
  - openai
---

# PHP2Shell（CVE-2026-109618 / 109619）、OpenAI `php2shell-checker` 與 Windows XAMPP 架站安全加固評估

- **開源檢查工具**：[`openai/php2shell-checker`](https://github.com/openai/php2shell-checker)（`Apache-2.0`，`1,476` stars）
- **相關報導與線上檢測**：[瘋先生 `mrmad.com.tw/openai-php2shell-checker-tool`](https://mrmad.com.tw/openai-php2shell-checker-tool) ｜ [SOCRadar Free PHP2Shell Checker](https://socradar.io/free-tools/php2shell-checker)
- **分析日期**：`2026-11-25`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md)（本庫全端網站上線前 QA 與資安稽核檢核表）
  - [`tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py)（本庫自動化安全稽核腳本）

---

## 0. 原始資料盤點（`openai/php2shell-checker` 與 PHP2Shell CVE 脈絡）

- **漏洞本質（PHP2Shell，CVSS v4.0 9.2）**：
  - 2026 年 10 月由 Wiz、OpenAI 與 Calif 聯合揭露的 **PHP 核心執行期記憶體安全漏洞（免驗證 RCE／記憶體洩漏）**，影響自 PHP 5.4 起的多個分支：
    - **`CVE-2026-109618`（[`GHSA-w8hw-w9fx-j79w`](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)）**：請求初始化階段觸發記憶體耗盡（OOM）時，C 層 `longjmp()` 緊急跳出中斷未初始化完成的資料結構，導致後續清理流程誤讀殘留指標造成 Heap Corruption。
    - **`CVE-2026-109619`（[`GHSA-6wmf-4rv5-p3rp`](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp)）**：根因為**跨請求殘留的全域狀態生命週期問題（Use-After-Free / 狀態污染）**，涵蓋多種執行期全域狀態殘留路徑；內建 `session.upload_progress` 子系統（在應用層 PHP 程式碼執行前處理帶 `PHP_SESSION_UPLOAD_PROGRESS` 的 `multipart/form-data` 請求）只是其中一條可達路徑（單獨送出該表單欄位亦不必然直接觸發漏洞，仍需滿足底層狀態條件）。
  - **官方安全修補版本**（低於以下版本皆具潛在風險，5.4–8.1 已過主線支援）：
    - PHP `8.2.35+`、`8.3.36+`、`8.4.27+`、`8.5.12+`（對應 [PHP 2026-10-21 安全公告](https://www.php.net/archive/2026.php#2026-10-21-5)）。
- **OpenAI `php2shell-checker` 機制與邊界**：
  - 純版本比對預警工具（**不發送漏洞利用封包**），提供 `phpcheck-url`（以 `HEAD`／僅於回應 `405`/`501` 時退回 `GET` 讀取 `X-Powered-By` 與 `Server` 標頭，不跟隨轉址）與 `phpcheck-server`（本地執行版本與套件檢查）。
  - **`phpcheck-url` 回傳三態與發行版回補邊界（2026-11-29 依原始碼更正）**：`OK`（exit 0，標頭宣告之上游版本達門檻）、`POTENTIALLY VULNERABLE`（exit 1，標頭解析出之上游版本低於門檻——**注意 URL 模式不辨識 Linux 發行版 backport 修補，只要標頭上游版本低於門檻仍回傳 `POTENTIALLY VULNERABLE`**）、`UNKNOWN`（exit 3，隱藏標頭或無法從回應解析出 PHP 版本）。若要確認發行版回補修正或實際運行的服務模組，必須改用 `phpcheck-server` 核對完整安裝套件版本與對應廠商安全公告。
- **使用者提及的「暫時性止血措施」技術核對（均屬不完整緩解，根本修補仍須升級 PHP）**：
  1. **`session.upload_progress.enabled = 0`（僅縮減單一路徑暴露，非完整修補 `CVE-2026-109619`）**：寫在伺服器主 `php.ini`（或 `php_admin_flag`；寫在 `.user.ini` 或執行期 `ini_set()` 因時機過晚無效）可關閉上傳進度這條觸發路徑，但**無法涵蓋 `CVE-2026-109619` 其他跨請求全域狀態變體**。
  2. **「移除 memory limit」（即 `memory_limit = -1`；不完整緩解且具雙重殘餘風險）**：取消 PHP 軟性記憶體上限只能避開受控限額觸發的 OOM，**若底層作業系統／配置器發生實際記憶體配置失敗，執行流仍可能進入 `CVE-2026-109618` 的問題 `longjmp()` 路徑（無法完整阻止該漏洞）**，同時還會把記憶體耗盡轉嫁給作業系統造成主機 OOM / DoS；若在升級前極短暫啟用，必須同步壓低 `post_max_size` 與 Apache `LimitRequestBody`。

---

## 1. Windows XAMPP 架站常見風險與加固評估

XAMPP 專為本機開發便利設計，官方（Apache Friends）明確不建議直接用於生產環境。若目前仍以 XAMPP 承載對外或內網服務，除 PHP2Shell 外還須同步處理以下常見架站風險：

1. **套件綑綁導致修補滯後（針對 PHP2Shell，須逐機驗證相容條件）**：
   - 舊版 XAMPP 內建舊版 PHP；若新版 XAMPP 尚未跟進 `8.2.35+ / 8.3.36+ / 8.4.27+ / 8.5.12+`，可評估從 PHP Windows 官方下載對應位元架構與 **Thread Safe (TS) Zip**，並依 [PHP Apache Windows 指引](https://www.php.net/manual/en/install.windows.apache2.php) 與 [Windows 安裝條件](https://www.php.net/manual/en/install.windows.manual.php) 同步核對對應之 **Visual C runtime 版本、Apache handler 配置與 `LoadModule` 模組檔名**（PHP 7 與 PHP 8 模組檔名不同），替換後必須驗證網站實際執行的 PHP 版本（不可視為各版本 XAMPP 通用的直接替換保證；暫時止血建議在 `php.ini` 設 `session.upload_progress.enabled = 0` 與 `expose_php = Off`）。
2. **資料庫網路／帳號檢查與 `phpMyAdmin` 存取限制（分開檢核）**：
   - **MariaDB**：需逐機檢查 `root` 是否仍無密碼、是否存在匿名帳號與 `test` 庫（依安裝之 XAMPP 版本而異），並確認 `my.ini` 已設定 `bind-address = 127.0.0.1` 避免對外監聽。
   - **`phpMyAdmin`**：依 [XAMPP Windows 官方 FAQ](https://www.apachefriends.org/faq_windows.html)，實際安裝目錄為 `C:\xampp\phpMyAdmin`（由 Apache `httpd-xampp.conf` 的 `Alias` 掛載，基本設定預設僅允許本機存取）；對外架站時須檢查該設定是否曾被放寬暴露於公網，不需要時應移除或維持嚴格本機／白名單 IP 限制。
3. **Windows 權限暴露面與多餘常駐服務（拆開高權限執行與本機提權風險）**：
   - **高權限服務遭遠端執行（RCE）之影響**：PHP2Shell 成功利用後，程式碼會以網站工作程序帳號權限執行；若 Apache 服務本身已採 `LocalSystem` 運行，攻擊者遭突破後即直接具備 SYSTEM 權限，無須再仰賴可寫 ACL 提權。應改為獨立低權限服務帳號。
   - **可寫服務目錄之本機提權（LPE）風險**：若 `C:\xampp` 對一般使用者保留可寫 ACL，本機低權限使用者亦可能透過服務載入或執行的目錄元件進行本機提權（兩者為不同風險路徑，應分開稽核）；未使用的 FileZilla FTP／Mercury Mail 亦應停用。
4. **Apache / PHP 資訊洩漏、目錄暴露與遠端檔案包裝器風險**：
   - **資訊洩漏與目錄暴露**：檢查 `httpd.conf`／`httpd-default.conf` 是否開啟 `Options Indexes`（目錄列表）、`ServerSignature On` / `ServerTokens Full`，以及 `php.ini` 的 `expose_php = On`、`display_errors = On`（會向外部洩漏伺服器版本或本機路徑細節）。
   - **遠端資源存取表面積（獨立評估）**：`php.ini` 的 `allow_url_fopen` 控制檔案函式能否使用 URL 包裝器存取遠端資源（見 [PHP 官方說明](https://www.php.net/manual/en/filesystem.configuration.php)，本身非版本／路徑洩漏開關）；應保持 `allow_url_include = Off`，並依應用程式是否確實需要透過檔案函式讀遠端網址來決定是否一併關閉 `allow_url_fopen`。
5. **傳輸加密與前緣防護**：
   - 直接裸露 `:80` / `:3306` 而無 TLS（HTTPS）、無 Windows 防火牆白名單或反向代理／WAF（如 Cloudflare Tunnel / WAF、Caddy / Nginx 前置）會直接承受自動化掃描流量。

---

## 2. 拆解出的待辦任務 (Action Items)

- [x] **`T-20261125-06`**｜**[優先級：高]** 建立 Windows XAMPP 架站安全加固與 PHP2Shell（`CVE-2026-109618` / `109619`）應變檢核表 `docs/xampp-php2shell-hardening-checklist.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\xampp-php2shell-hardening-checklist.md`（收錄於集群 2）
  - **執行步驟**：
    1. 整理「先診斷（`php -v` / `php2shell-checker`）→ 暫時止血（`php.ini` 設 `session.upload_progress.enabled = 0` 與 `memory_limit = -1` 之 DoS 權衡＋`post_max_size`/`LimitRequestBody` 限制）→ 根本修補（升級 XAMPP 或依 Apache `LoadModule`、位元架構與 VC runtime 條件替換 Thread Safe PHP 8.2.35+ / 8.3.36+ / 8.4.27+ / 8.5.12+ 並逐機實測版本）」標準作業流程。
    2. 納入 Windows XAMPP 生產加固五項清單：MariaDB（`root` 強密碼、刪匿名與 `test`、`bind-address = 127.0.0.1`）、移除或 IP 鎖定 `phpMyAdmin`、Apache（關 `Indexes` 與設 `ServerTokens Prod` 減少版本資訊暴露；與 PHP `expose_php = Off` 隱藏 `X-Powered-By` 分開檢查）、Windows 服務低權限帳號與 `C:\xampp` ACL 最小權限（分開防護）並停用 FileZilla/Mercury、防火牆封鎖 `3306` 與前置 HTTPS／WAF。
  - **驗收標準（DoD）**：產出 `docs/xampp-php2shell-hardening-checklist.md`，指令與 `php.ini` / `httpd.conf` / `my.ini` 區段清晰可直接對照檢查，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/xampp-php2shell-hardening-checklist.md 已修三缺口(LimitRequestBody 註解獨立行；2.3 改 httpd -M/-S 與本機限定 phpinfo；方案B 核對位元架構與 VC runtime)；verify_inbox exit 0；未在實機 XAMPP 實測，僅書面規格

- [x] **`T-20261125-07`**｜**[優先級：中]** 將「運行期版本／標頭暴露檢查（`php2shell-checker`）」與「四層 PQC 唯讀健檢清單」一併納入 `docs/production-smoke-security-checklist.md`（承接原 `T-20261205-16` 合併範圍）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\production-smoke-security-checklist.md`（收錄於集群 2；**PQC 檢查僅限唯讀健檢清單與風險分級規範，嚴禁擅自升級本機或遠端主機之 OpenSSL/OpenSSH、變更雲端 LB 設定或輸出任何金鑰內容**）
  - **執行步驟**：
    1. 參考 `openai/php2shell-checker` 的非侵入式雙模態檢查（URL 標頭 `X-Powered-By` / `Server` 與本地執行期版本比對），在 `docs/production-smoke-security-checklist.md` 補充「隱藏 PHP 標頭（`expose_php = Off`）、減少 Apache 版本與模組資訊暴露（`ServerTokens Prod`，仍會送出 `Server: Apache`）與執行期 CVE 基準版本門檻檢核」條目。
    2. 明確區分 `OK` / `POTENTIALLY VULNERABLE` / `UNKNOWN` 三態判讀，避免隱藏標頭時誤判為安全。
    3. （2026-12-06 併入原 `T-20261205-16`，見 `notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`）新增「後量子密碼（PQC）四層唯讀健檢」專節，涵蓋門口（Cloudflare 回源、`cloudflared`、AWS/GCP IaC 範本）、主機（OpenSSL `>=3.5`、OpenSSH `>=10.0`）、用戶端對外 API 握手（`X25519MLKEM768`）與憑證盤點（RSA/ECDSA），明列「先混合式金鑰交換、再身分憑證」檢查順序與外部實測防靜默降級規定，並互鏈 `T-20261204-01`。
  - **驗收標準（DoD）**：`docs/production-smoke-security-checklist.md` 完成上述兩項安全健檢增補（含版本標頭三態判讀與 PQC 四層唯讀紅線），維持原有結構完整且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/production-smoke-security-checklist.md 新增第7節(PHP版本/標頭三態)與第8節(PQC四層唯讀健檢,OpenSSH 10.0/OpenSSL 3.5 門檻附一手出處)；verify_inbox exit 0；未安裝或執行 php2shell-checker，僅唯讀檢閱

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 0 張畫面或圖片、0 則留言。
- 影響：補強原結論，未推翻。
- mrmad.com.tw 原頁：CVE、CVSS 9.2、修補版本 8.2.35／8.3.36／8.4.27／8.5.12、三態結束碼與筆記一致
- mrmad.com.tw：Cloudflare 已觀察到相關攻擊流量並部署 WAF 規則（不能取代主機修補）；官方原定 10/22 公開，因細節外流提前到 10/21
- mrmad.com.tw：主機模式讀到的可能是 CLI 版本，未必是網站實際執行版本，需確認 Apache／PHP-FPM 綁定版本
- socradar.io 原頁：免註冊、輸入網域即比對版本；預設不嘗試利用，另有勾選才會啟用的「live session check」（每主機多送一個聲稱無害的請求）
- SOCRadar 轉述 Sansec，將 PHP 5.4 起列為受影響範圍，並稱其中 PHP 5.4–8.1 無官方修補。判讀時須核對網站實際執行版本與各分支修補狀態。PHP 官方變更紀錄於 2026-10-22 列出 8.2.35、8.3.36、8.4.27、8.5.12 已納入兩項修補。[SOCRadar 檢查頁](https://socradar.io/free-tools/php2shell-checker)、[PHP 官方變更紀錄](https://www.php.net/ChangeLog-8.php)
