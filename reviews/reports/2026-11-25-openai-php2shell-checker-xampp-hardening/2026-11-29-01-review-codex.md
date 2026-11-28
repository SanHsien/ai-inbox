# 獨立審查報告：2026-11-25-openai-php2shell-checker-xampp-hardening

- reviewer: codex/gpt-6.1-sol@01a222f0-9f79-7181-9c58-a8afba1431d7
- content_sha256: 4ceda9ad070281e8abbb75e1c3370758f1b3e3d1c2330dfb07b2871a905cce5b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 5；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a222f0-9f79-7181-9c58-a8afba1431d7

---
結論：**`changes_requested`，5 處更正**。未修改任何檔案、未執行外部程式或漏洞測試。審查前後的管線內容雜湊均符合指定值。

1. **原始資料讀完度（source）**

   已重新讀取官方 repo、README、檢查程式、伺服器檢查 skill，以及 PHP／XAMPP 官方文件。

   瘋先生文章文字可讀，但未逐張檢視圖片；SOCRadar 僅顯示載入頁，留言計數與完整內容也未確認。因此本次**不將 `source` 納入完成範圍**，保留作者的 `partial`，不把存取限制列為更正。實際檢視作者圖片 0 張；留言數填 `-1`。

2. **事實查核（facts）**

   已確認工具授權為 Apache-2.0、URL 模式不發送漏洞探測、僅在 HEAD 回應 405／501 時改用 GET，且不跟隨轉址。四個 PHP 修補版本與兩項 CVE 的 CVSS v4.0 9.2 分也符合官方資料。[工具說明](https://github.com/openai/php2shell-checker)、[PHP 公告](https://www.php.net/archive/2026.php#2026-10-21-5)

   需要更正：

   - **F1：`109619` 的機制與緩解範圍寫得過窄。** 根因是跨請求殘留的全域狀態，上傳進度只是其中一條路徑；帶特定表單欄位不代表必然觸發漏洞。關閉上傳進度也不能涵蓋全部變體。[官方公告](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp)
   - **F2：OOM 權宜措施漏寫殘餘風險。** 取消 PHP 記憶體上限只移除可控制的限額失敗；底層配置記憶體失敗仍可能進入有問題的路徑。應明寫「不能完整阻止此漏洞」，而非只提醒主機耗盡記憶體。[官方公告](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)
   - **F3：回補修正與 `UNKNOWN` 的關係錯誤。** URL 工具不辨識發行版回補；辨識到低於上游門檻的版本時，仍回傳 `POTENTIALLY VULNERABLE`。伺服器檢查則須核對實際服務套件與廠商公告。[判定原始碼](https://github.com/openai/php2shell-checker/blob/main/skills/phpcheck-url/scripts/phpcheck.js)、[伺服器檢查規範](https://github.com/openai/php2shell-checker/blob/main/skills/phpcheck-server/SKILL.md)
   - **F4：phpMyAdmin 路徑與預設暴露描述錯誤。** 官方列出的路徑是 `C:\xampp\phpMyAdmin`，透過 Alias 掛載；基本設定僅允許本機存取。應區分資料庫網路暴露與 phpMyAdmin 存取限制。[XAMPP 官方 FAQ](https://www.apachefriends.org/faq_windows.html)
   - **F5：`allow_url_fopen` 的作用寫錯。** 它允許檔案函式使用 URL 包裝器，本身不是版本或路徑資訊洩漏開關。應依應用需求評估遠端資源存取風險。[PHP 官方說明](https://www.php.net/manual/en/filesystem.configuration.php)

3. **證據分級（evidence）**

   - **一手確認**：上述工具行為、授權、修補門檻、漏洞與緩解邊界，以及 XAMPP 的開發用途定位。
   - **二手來源**：瘋先生報導只能作背景，不能取代安全公告。
   - **未查證**：分析當日的精確星數 `1,476`、未指定 XAMPP 版本的匿名帳號／測試資料庫及各項預設設定。應標明快照日期、適用版本或改寫為待檢查項目；本次未因無法重建歷史快照而判定數字錯誤。

4. **任務影響（task_impact）**

   筆記兩項任務均未勾選，不能視為已完成。

   - **`T-20261125-06`**：已存在 `docs/xampp-php2shell-hardening-checklist.md`。第 2.1 節沿用 F1 的過窄描述；第 2.2 節漏寫 F2 的殘餘漏洞風險。第 1.2 節另將 URL 的 `OK` 直接導向一般加固，須補上「僅代表宣告版本，未驗證服務安裝」。
   - **`T-20261125-07`**：已讀 `docs/production-smoke-security-checklist.md`，未找到此次規劃的 PHP 版本與三態判讀補充；目前沒有可確認受上述錯誤影響的新增段落。

下一步由整合者修正筆記與既有檢核表，再送聚焦複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 5,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節將 CVE-2026-109619 歸為上傳進度 UAF，並將關閉該功能描述為對此 CVE 有效。",
      "problem": "根因涵蓋跨請求殘留的多種全域狀態；上傳進度只是其中一條路徑。特定表單欄位不足以單獨成立漏洞觸發條件，關閉該功能也不是完整緩解。",
      "evidence": "https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp",
      "fix": "改為全域狀態生命週期問題，保留必要條件與防禦邊界；明寫設定僅降低特定路徑暴露，完整修補仍須更新。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節將取消記憶體上限描述為繞開 OOM longjmp 路徑的權宜措施。",
      "problem": "未交代底層記憶體配置失敗仍可能到達漏洞路徑，容易只把剩餘風險理解為服務中斷。",
      "evidence": "https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w",
      "fix": "明寫此措施不完整，仍有漏洞與可用性風險；以官方更新為根本處置，設定調整僅作有限度過渡措施。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節把 Linux 發行版回補修正列為 UNKNOWN 的例子。",
      "problem": "URL 工具只比對解析出的上游版本，低於門檻仍回傳 POTENTIALLY VULNERABLE，並不偵測是否有回補修正。",
      "evidence": "https://github.com/openai/php2shell-checker/blob/main/skills/phpcheck-url/scripts/phpcheck.js ; https://github.com/openai/php2shell-checker/blob/main/skills/phpcheck-server/SKILL.md",
      "fix": "分開說明 URL 三態結果與套件修補狀態；回補修正須用完整套件版本及相應廠商公告核對。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節第 2 點將資料庫與 phpMyAdmin 合稱預設門戶大開，並把 phpMyAdmin 放在 htdocs 下。",
      "problem": "官方基本設定將 phpMyAdmin 限於本機，實際目錄為 C:\\xampp\\phpMyAdmin，由 Apache Alias 掛載。",
      "evidence": "https://www.apachefriends.org/faq_windows.html",
      "fix": "更正目錄，分別描述資料庫監聽與管理介面限制；將公網暴露改為必須檢查的部署條件。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節第 4 點把 allow_url_fopen 開啟列為版本與路徑資訊洩漏原因。",
      "problem": "此設定控制檔案函式能否使用 URL 包裝器，本身不會輸出伺服器版本或本機路徑。",
      "evidence": "https://www.php.net/manual/en/filesystem.configuration.php",
      "fix": "與錯誤顯示及版本標頭分開說明，改為依應用需求評估遠端資源存取風險。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261125-06",
      "file": "docs/xampp-php2shell-hardening-checklist.md",
      "issue": "任務尚未勾選，但產物已存在。第 2.1 節須修正 CVE-2026-109619 的機制與緩解邊界；第 2.2 節須補上底層配置記憶體失敗仍可能觸及漏洞；第 1.2 節須說明 URL 的 OK 未驗證實際服務安裝。"
    }
  ]
}
```
