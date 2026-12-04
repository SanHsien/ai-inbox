# 獨立審查報告：2026-11-25-openai-php2shell-checker-xampp-hardening

- reviewer: codex/gpt-6.1-sol@01a24173-fc46-7c13-bf29-16a030ec428a
- content_sha256: 0ee0015e1857178bb4ad886d35f6a546c5d1fb062fecf46b300b2db1dd44d195
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a24173-fc46-7c13-bf29-16a030ec428a

---
結論：**`pass`，筆記更正 0 處**。完成 `facts`、`evidence`、`task_impact`；`source` 未完成，不納入放行範圍。任務產出仍有驗收缺口，不能據此結案。

內容雜湊符合指定值，審查期間未變：
`0ee0015e1857178bb4ad886d35f6a546c5d1fb062fecf46b300b2db1dd44d195`

1. **原始資料讀完度（source）**

   已讀官方 repo、README、URL 檢查程式、伺服器檢查指引、PHP 安全公告，以及兩個補充網站的可讀文字。

   未實際檢視補充報導圖片，也未確認完整留言及計數；圖片實看 0 張、留言實讀 0 則，留言總數未知。因此移除 `source` 範圍，保留作者的 `partial`，不將讀取限制列為更正。

2. **事實查核（facts）**

   最近退修的三項均已修正：

   - PHP 替換流程已補上架構、TS、Visual C runtime、Apache 模組及網站實際版本驗證。[PHP Apache 指引](https://www.php.net/manual/en/install.windows.apache2.php)、[Windows 安裝條件](https://www.php.net/manual/en/install.windows.manual.php)
   - 已分開說明高權限服務遭突破與可寫目錄的本機提權風險。[PHP 漏洞公告](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)、[Microsoft LocalSystem 文件](https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account)
   - 已正確說明 `ServerTokens Prod` 仍保留 `Server: Apache`。[Apache 文件](https://httpd.apache.org/docs/2.4/mod/core.html#servertokens)

   前輪五項更正亦已反映：跨請求狀態問題、取消記憶體上限的殘餘風險、URL 模式不能識別回補、phpMyAdmin 本機存取限制，以及 `allow_url_fopen` 的用途。未發現需重開的筆記事實問題。[狀態生命週期公告](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp)、[檢查程式](https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-url/scripts/phpcheck.js)、[XAMPP FAQ](https://www.apachefriends.org/faq_windows.html)、[PHP 設定文件](https://www.php.net/manual/en/filesystem.configuration.php)

3. **證據分級（evidence）**

   - **一手已確認**：兩個 CVE、9.2 分、四個修補版本、緩解限制、工具授權與檢查行為。[PHP 公告](https://www.php.net/archive/2026.php#2026-10-21-5)、[工具 README](https://github.com/openai/php2shell-checker)
   - **二手來源**：瘋先生報導只作背景，未取代官方安全公告。
   - **未查證**：歷史星數 `1,476`，以及實際主機版本、服務帳號、ACL、網路暴露與升級相容性。未將這些列為本機已驗證結果；目前星數不同也不能證明歷史數字錯誤。

4. **任務影響與驗收（task_impact）**

   `T-20261125-06`、`T-20261125-07` 都未勾選，沒有已完成任務可放行。

   - **06**：已讀 `docs/xampp-php2shell-hardening-checklist.md`。先前要求補上的漏洞緩解邊界與 URL `OK` 限制已修正，但另有三項缺口：
     - 第 2.2 節把註解接在 `LimitRequestBody` 同一行；Apache 不接受這種設定語法，應改成獨立註解行。[Apache 語法規則](https://httpd.apache.org/docs/2.4/configuring.html)
     - 第 2.3 節以 CLI 輸出確認 Apache 設定生效，證據不足；CLI 不代表網站工作程序的有效設定。[官方伺服器檢查指引](https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-server/SKILL.md)
     - 第 3 節仍指定 x64，且未同步筆記新增的 Visual C runtime 核對條件。[Windows 安裝條件](https://www.php.net/manual/en/install.windows.manual.php)
   - **07**：已讀 `docs/production-smoke-security-checklist.md`，尚無規劃中的 PHP 版本與三態判讀補充，維持未完成合理。

未修改檔案、未執行上游程式、掃描或漏洞測試。下一步由整合者處理上述產出缺口，另派補完 `source` 審查。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": [
    {
      "task": "T-20261125-06",
      "file": "docs/xampp-php2shell-hardening-checklist.md",
      "issue": "第 2.2 節 LimitRequestBody 設定附有同一行註解，不符合 Apache 設定語法；應將註解獨立成行。依據：https://httpd.apache.org/docs/2.4/configuring.html"
    },
    {
      "task": "T-20261125-06",
      "file": "docs/xampp-php2shell-hardening-checklist.md",
      "issue": "第 2.3 節僅以 CLI 載入指定 php.ini，不能證明 Apache 網站工作程序的有效設定；須補實際服務環境的驗證方法。依據：https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-server/SKILL.md"
    },
    {
      "task": "T-20261125-06",
      "file": "docs/xampp-php2shell-hardening-checklist.md",
      "issue": "第 3 節替換方案仍指定 x64，且缺少 Visual C runtime 相容條件，未完整同步本次筆記修正；須依實際 Apache/PHP 架構及 runtime 核對。依據：https://www.php.net/manual/en/install.windows.manual.php"
    }
  ]
}
```
