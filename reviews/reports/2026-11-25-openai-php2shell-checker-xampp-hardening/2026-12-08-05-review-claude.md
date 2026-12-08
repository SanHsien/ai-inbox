# 獨立審查報告：2026-11-25-openai-php2shell-checker-xampp-hardening

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: cc2720b3e3b711796048205759151b46af5959d449439cb581845edd2a42bf9a
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-11-25-openai-php2shell-checker-xampp-hardening

- role: review；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- 內容雜湊：以 `tools/review_ledger.py` 的 `content_hash()` 計算為 `cc2720b3e3b711796048205759151b46af5959d449439cb581845edd2a42bf9a`，與指定值相符，審查期間未變。
- 結論：**`pass`，更正 0 處**。

## 複審範圍說明

前次報告（`reviews/reports/2026-11-25-openai-php2shell-checker-xampp-hardening/2026-12-04-04-review-codex.md`）為 `pass`、0 更正，未列退修項目。依複審節省原則，本次只核對前次審查後的修改處：`git diff 58929c1~1 HEAD` 顯示唯一實質改動是 `T-20261125-07` 併入原 `T-20261205-16`（PQC 四層唯讀健檢）的範圍、步驟 3 與 DoD，以及 `revised_at` 改為 `2026-12-06`。

## 1. 原始資料讀完度（source）

不在本次範圍。照抄作者聲明 `partial`。

## 2. 事實查核（facts）

針對新增的步驟 3 核對：

- **OpenSSH `>=10.0` 為門檻**：OpenSSH 10.0 發行說明寫明 ssh(1) 已預設使用混合式後量子 `mlkem768x25519-sha256` 做金鑰協商，門檻合理。出處：https://www.openssh.org/txt/release-10.0
- **OpenSSL `>=3.5`、`X25519MLKEM768`**：OpenSSL 3.5.0 NEWS 列出新增 ML-KEM／ML-DSA／SLH-DSA，且 TLS 預設 keyshare 改為 X25519MLKEM768 與 X25519。出處：https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md
- **合併關係**：`notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md` 第 107–108 行已把 `T-20261205-16` 標為「⚪ 不做（已併入 `T-20261125-07`）」，兩邊範圍描述與紅線（只讀不改、不升級 OpenSSL/OpenSSH、不輸出金鑰）一致；互鏈的 `T-20261204-01` 確實存在於該筆記第 98 行。

未發現新的事實錯誤。其餘段落未改動，沿用前次審查結論。

## 3. 證據分級（evidence）

- **一手已確認**：OpenSSH 10.0 預設 KEX、OpenSSL 3.5 ML-KEM 與預設 keyshare（上列官方發行說明）。
- **二手／未查證（minor，不計更正）**：步驟 3 引用的「Cloudflare 回源」「AWS/GCP IaC 範本」檢查項本身是待辦規劃而非事實主張；Cloudflare 回源啟用比例等數據出現在 appinn 筆記，不在本筆記內，不在本次審查範圍。
- 歷史星數 `1,476` 仍屬未查證（前次已註明），屬 minor。

## 4. 任務影響（task_impact）

`T-20261125-06`、`T-20261125-07` 均未勾選。

- **T-20261125-07**：`docs/production-smoke-security-checklist.md` 以 grep 查無 `php2shell`、`POTENTIALLY`、`PQC`、`MLKEM` 等內容，確認尚未實作，維持未完成合理；併入的 PQC 範圍未建立在錯誤前提上。
- **T-20261125-06**：產出檔 `docs/xampp-php2shell-hardening-checklist.md` 自前次審查後未再修改（最後 commit `627268d`），前次回報的三項缺口仍在：
  - 第 119 行 `LimitRequestBody 10485760     # 10 MB…` 仍為行尾註解；Apache 設定指令不接受同行註解。出處：https://httpd.apache.org/docs/2.4/configuring.html
  - 第 133–137 行仍以 `php.exe -c … -r` CLI 輸出驗證 Apache 生效設定，無法代表網站工作程序的有效值。出處：https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-server/SKILL.md
  - 第 147 行仍寫死 `TS x64 Zip`，未同步筆記第 1 節「對應位元架構＋Visual C runtime」條件。出處：https://www.php.net/manual/en/install.windows.manual.php

以上只回報，不計入 corrections，由整合者處理。未修改任何檔案。

```json
{"verdict": "pass", "source_review": "partial", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": [{"task": "T-20261125-06", "file": "docs/xampp-php2shell-hardening-checklist.md", "issue": "第 119 行 LimitRequestBody 仍帶同行註解，Apache 不接受；應改獨立註解行（https://httpd.apache.org/docs/2.4/configuring.html）"}, {"task": "T-20261125-06", "file": "docs/xampp-php2shell-hardening-checklist.md", "issue": "第 2.3 節（133–137 行）仍以 CLI 驗證 Apache 生效設定，須改用網站實際執行環境驗證（https://raw.githubusercontent.com/openai/php2shell-checker/main/skills/phpcheck-server/SKILL.md）"}, {"task": "T-20261125-06", "file": "docs/xampp-php2shell-hardening-checklist.md", "issue": "第 147 行仍寫死 TS x64 Zip，未同步位元架構與 Visual C runtime 核對條件（https://www.php.net/manual/en/install.windows.manual.php）"}]}
```
