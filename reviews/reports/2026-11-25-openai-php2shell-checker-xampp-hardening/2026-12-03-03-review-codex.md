# 獨立審查報告：2026-11-25-openai-php2shell-checker-xampp-hardening

- reviewer: codex/gpt-6.1-sol@01a23c0b-4f41-72a2-854f-352b407e4b6e
- content_sha256: b1a3e6a6535b016d7ea860141d80e3cf7e6f853858abb6431ffaeea67d9df056
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a23c0b-4f41-72a2-854f-352b407e4b6e

---
結論：**changes_requested，共 3 處更正**。已完成 `facts`、`evidence` 審查；`source` 未完成，不納入結論。未修改任何檔案。

已用 repo 的雜湊函式確認內容符合指定值：
`b1a3e6a6535b016d7ea860141d80e3cf7e6f853858abb6431ffaeea67d9df056`

### 1. 原始資料讀完度

已重新讀取官方 repo README、URL 檢查程式與伺服器檢查指引，也開啟瘋先生及 SOCRadar 頁面。

但未逐張檢視補充報導圖片，也未完成相關留言盤點，因此移除 `source` 範圍。維持作者的 `partial`，不因審查者讀取限制列更正。實際看過作者圖片 0 張、留言 0 則；留言總數未確認。

### 2. 事實查核

已確認兩個 CVE、CVSS 9.2、四個上游修補版本，以及兩項設定只能部分緩解的限制。依據：[PHP 官方公告](https://www.php.net/archive/2026.php#2026-10-21-5)。

檢查器的授權、HEAD／GET 切換、禁止跟隨轉址、三態與結束碼、URL 模式不能辨識回補修正，也符合 [官方 README](https://github.com/openai/php2shell-checker) 與 [程式碼](https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-url/scripts/phpcheck.js)。

需更正：

1. **第 1 節第 1 點：PHP 替換流程缺少必要條件。**  
   TS 套件不能作為通用的直接替換保證。官方要求依執行方式配置 Apache handler，並核對 `LoadModule`；PHP 7 與 PHP 8 的模組檔名不同，Windows 套件另有架構與 Visual C runtime 要求。應補上相容條件、模組設定與網站實際執行版本驗證，將流程標為待逐機驗證。出處：[Apache 整合指引](https://www.php.net/manual/en/install.windows.apache2.php)、[Windows 安裝條件](https://www.php.net/manual/en/install.windows.manual.php)。

2. **第 1 節第 3 點：混淆高權限執行與本機提權。**  
   PHP2Shell 成功利用後，程式碼以網站工作程序帳號執行。若 Apache 已用 LocalSystem，取得的是既有 SYSTEM 權限，不必再靠一般使用者可寫的 ACL 提權。目錄可寫是另一條須確認載入／執行條件的本機攻擊風險，應拆開描述。出處：[漏洞影響](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)、[LocalSystem 權限](https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account)。

3. **任務 T-20261125-07：`ServerTokens Prod` 不會隱藏整個標頭。**  
   設定後仍會送出 `Server: Apache`。應改稱減少版本資訊；`expose_php = Off` 與 Apache 的標頭行為分開寫。出處：[Apache ServerTokens 文件](https://httpd.apache.org/docs/2.4/mod/core.html#servertokens)。

### 3. 證據分級

- **一手來源已確認**：CVE、修補版本、部分緩解限制、檢查器行為、XAMPP 不適用正式環境的官方定位。後者見 [XAMPP FAQ](https://www.apachefriends.org/faq_windows.html)。
- **二手來源**：瘋先生的報導；未用它取代官方安全公告。
- **推算／未查證**：實際 XAMPP 安裝版本、服務帳號、ACL、網路暴露與替換相容性。筆記沒有本機實測證據，不能當成已確認的部署狀態。
- `1,476` stars 的歷史快照無法由目前頁面回溯確認；目前數字不同本身不構成筆記錯誤。

### 4. 已完成任務產出

**不在本次範圍。** 筆記中的 `T-20261125-06`、`T-20261125-07` 均未勾選；未審查其產出檔。下一步由整合者修正上述 3 處後再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 3,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節第 1 點將下載 TS ZIP、替換 PHP 目錄、重設 php.ini 與重啟 Apache 列為升級流程。",
      "problem": "流程未交代 Apache handler 模組設定及 Windows 架構、runtime 等必要條件，不能作為各版本 XAMPP 通用的直接替換流程。",
      "evidence": "https://www.php.net/manual/en/install.windows.apache2.php ; https://www.php.net/manual/en/install.windows.manual.php",
      "fix": "補上相容條件、LoadModule 核對與網站實際執行版本驗證；標明須逐機驗證。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節第 3 點把 Apache 高權限執行、一般使用者可寫 ACL 與 PHP2Shell 後直接提權串為同一條件。",
      "problem": "PHP2Shell 以網站工作程序帳號執行；若該帳號已是 LocalSystem，取得 SYSTEM 權限不需要可寫 ACL。可寫目錄造成的本機提權是另一條需確認載入或執行條件的風險。",
      "evidence": "https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w ; https://learn.microsoft.com/en-us/windows/win32/services/localsystem-account",
      "fix": "分開描述高權限服務遭遠端程式碼執行的影響，以及可寫服務目錄的本機提權風險。"
    },
    {
      "kind": "fact",
      "claim": "任務 T-20261125-07 將 ServerTokens Prod 列入伺服器標頭隱藏。",
      "problem": "ServerTokens Prod 仍送出 Server: Apache，只減少版本與模組資訊。",
      "evidence": "https://httpd.apache.org/docs/2.4/mod/core.html#servertokens",
      "fix": "改稱減少版本資訊，並與 expose_php = Off 的效果分開說明。"
    }
  ],
  "task_impact": []
}
```
