# 獨立審查報告：2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 448fd04e77cc7fb016226c6016b1f9c63dffec7ba8e79269e6e2e3b12f014b5f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking

- 審查範圍：`facts`、`evidence`、`task_impact`（`source` 不在本次範圍）
- 審查對象：`notes/2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking.md`（內容雜湊 448fd04e…14b5f）
- 審查日期：2026-12-07
- 結論：**changes_requested**，blocking 更正 2 處

## 1. 原始資料讀完度（範圍 `source`）

不在本次範圍。沒有重開 Facebook 原文，`source_review` 照抄作者聲明 `full`。

## 2. 事實查核（範圍 `facts`）

### 已用一手來源確認的主張

| 筆記主張 | 結果 | 出處 |
| :--- | :--- | :--- |
| Google 威脅研究連結存在，主題是 LLMJacking | 正確。實際標題是 "The Rise of LLMJacking: How Threat Actors Monetize Compromised Cloud and Model Resources"，GTIG 與 Mandiant 2026-11-03 發布。筆記寫的連結標題不一樣，屬於小瑕疵 | https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models |
| AMOS 持久化特徵：`/Library/LaunchDaemons/com.finder.helper.plist`、`/bin/bash ~/.agent`、`~/.mainhelper` | 正確，和 AMOS 後門變種的公開 IOC 一致（Moonlock 2025-07 揭露；Trend Micro 的 IOC 列了 `~/.agent`、`~/.mainhelper` 和 plist；Sophos 也列了這個 plist） | https://www.trendmicro.com/en_gb/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html ；https://www.sophos.com/en-us/blog/why-amos-matters-the-macos-malware-stealing-data-at-scale |
| 用假 Claude Code 安裝頁和 Google 搜尋廣告散布 macOS 竊密程式 | 這類攻擊有公開紀錄（Bitdefender 等），但不能證明本案就是這種攻擊。本案仍然只是作者的自述 | https://www.bitdefender.com/en-us/blog/labs/fake-claude-code-google-ads-malware |
| GCP Budget Alert 預設不會停服務 | 正確。官方原文："doesn't automatically cap … usage or spending" | https://docs.cloud.google.com/billing/docs/how-to/budgets |
| Google 近期推出 Hard cap，只涵蓋部分服務 | 正確。官方有 spend cap budget，原文寫 "if supported for your service"；支援的服務另列清單 | 同上 |

### Blocking 更正

**F1（fact／evidence）第 3 節：把 Google 報告沒寫的內容說成報告的結論**

- 筆記寫：「依據 Google Cloud Threat Intelligence 官方報告，LLMJacking 是 2024～2026 年威脅暴增最快的雲端攻擊手法」，後面接一張對照表：挖礦收益每小時幾美分、VM 每小時數十美元、潛伏數週至數月、Azure OpenAI。
- 問題：Google 原文沒有「暴增最快」，也沒有 2024～2026 的成長數據。原文只提到 Mandiant 2026 年處理的事件，以及 GTIG 預期攻擊者會越來越偏好 LLMJacking、不再偏好 cryptojacking。表格裡挖礦每小時幾美分、VM 每小時數十美元、潛伏數週至數月這幾項，原文都沒寫；原文也沒有點名 Azure OpenAI，只寫 `Microsoft.CognitiveServices`。原文寫的數字是：單日詐欺費用超過 10 萬美元、有組織累計達 100 萬美元，以及費用「in a matter of hours」就會累積起來。
- 出處：https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models
- 建議改法：「依據」那句改成原文的說法（GTIG 預期 LLMJacking 會取代傳統資源竊取，費用幾小時內就會累積，單日可超過 10 萬美元）。表格裡沒有出處的數字刪掉，或標成「本庫推算，未查證」。

**F2（fact）頁首的 Huntress 參照：標題和內容都對不上本案**

- 筆記寫：「Huntress Threat Report: AMOS Stealer Targeting macOS Developers via AI Lures」，放在本案的官方報告參照裡。
- 問題：那篇實際標題是 "AMOS Stealer Exploits AI Trust: Malware Delivered Through ChatGPT and Grok"（2025-12-09）。內容是攻擊者讓分享出去的 ChatGPT／Grok 對話在「清 macOS 磁碟空間」這類搜尋結果裡排到前面，誘導使用者貼上終端機指令。這篇講的不是針對開發者，也不是假 Claude Code 下載站。照筆記的寫法，讀者會以為本案的入侵方式已經有 Huntress 的研究背書。
- 出處：https://www.huntress.com/blog/amos-stealer-chatgpt-grok-ai-trust
- 建議改法：標題改回原文，並註明「另一宗 AMOS 誘導手法，僅供 IOC 參考」。假 Claude Code 廣告的參照改用 https://www.bitdefender.com/en-us/blog/labs/fake-claude-code-google-ads-malware 這類一手研究。

### Minor（不計入 corrections）

- 2.1 第 3 點「常延遲 3～5 小時」查不到出處。官方只說第一封通知「may take several hours」，成本資料也有延遲，但沒給具體時數。建議改成「官方說明可能延遲數小時」。
- 第 1 節說帳單「恐於幾小時內達到數萬美元破產級別」，攻擊鏈圖說「每小時消耗數百至數千美元」，這兩個數字都是推算，建議標成推算。

## 3. 證據分級（範圍 `evidence`）

| 主張 | 等級 |
| :--- | :--- |
| 損失將近新台幣 3 萬、Google 減免大部分、凌晨 4 點起、巴拿馬 IP、4 秒開 17 個 API、建 SA 並下載金鑰 | 二手（作者自述；圖只是標題卡，沒有帳單或 Log 截圖） |
| 假 Claude Code 網站是感染源，AMOS 偷走 Cookie／OAuth Token | 推算（作者用排除法得出；筆記在攻擊鏈圖下已經加註） |
| AMOS IOC 檔名、Budget 不會停服務、spend cap 只涵蓋部分服務 | 一手已確認（見第 2 節） |
| 留言區的受害與退款案例 | 二手（網友自述） |

Minor：2.1 第 2 點用事實語氣寫「AMOS 木馬竊取的是已認證的瀏覽器 Session Cookie」「完全不會觸發新裝置登入通知」，但筆記自己在第 2 節的註裡已經說這是推論。建議 2.1 也加「作者推論」字樣。這是語氣標註問題，不列入 findings。

## 4. 已完成任務的產出檔（範圍 `task_impact`）

- **T-20261104-01**（`docs/llmjacking-cloud-defense-spec.md`）：沒有建立在 F1／F2 的錯誤前提上。這份文件引用 Google 研究時只用到「憑證濫用有研究紀錄」；引用 Huntress 時明寫是「另一宗 AMOS 入侵」和「惡意指令誘導」，用法正確。只需要回報兩處補充，不算錯誤：
  - 第 11 行寫「`~/.mainhelper` 作為本案特徵仍未查證」。Trend Micro 的 IOC 已經把 `~/.mainhelper` 列為 AMOS 指標（https://www.trendmicro.com/en_gb/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html），可以改成「已是公開 AMOS IOC，本案是否命中仍未查證」。
  - 第 36 行 GCP 那一列只寫了 Pub/Sub 解綁計費帳戶，沒提官方的 spend cap budget。這個功能可以在支援的服務上暫停服務（https://docs.cloud.google.com/billing/docs/how-to/budgets），可以補進去。
- **T-20261104-02**（工具已搬到 agent-safety-checks repo）：用到的 IOC 檔名已經確認正確，不受影響。
- **T-20261104-03**（`templates/llmjacking-defense-checklist-prompt.md`）：第 15 行引用 Huntress 時寫的是「惡意指令誘導風險」，用法正確，不受影響。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 2, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "依據 Google Cloud Threat Intelligence 官方報告，LLMJacking 是 2024～2026 年威脅暴增最快的雲端攻擊手法（及其後對照表）", "problem": "Google 原文沒有「暴增最快」，也沒有 2024～2026 成長數據；表中挖礦每小時幾美分、VM 每小時數十美元、潛伏數週至數月、Azure OpenAI 等原文都沒寫，卻被說成報告的結論", "evidence": "https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models", "fix": "改成原文說法（GTIG 預期 LLMJacking 會取代 cryptojacking；費用數小時內累積、單日可超過 10 萬美元）；表格中沒有出處的數字刪除或標成本庫推算"}, {"kind": "fact", "claim": "Huntress Threat Report: AMOS Stealer Targeting macOS Developers via AI Lures", "problem": "實際標題是「AMOS Stealer Exploits AI Trust: Malware Delivered Through ChatGPT and Grok」（2025-12-09），內容是用 ChatGPT／Grok 分享對話做搜尋誘導、貼上清磁碟的指令，不是針對開發者的假 Claude Code 下載站，不能當本案入侵方式的佐證", "evidence": "https://www.huntress.com/blog/amos-stealer-chatgpt-grok-ai-trust", "fix": "標題改回原文並註明是另一宗手法、僅供 IOC 參考；假 Claude Code 廣告改引 Bitdefender 等一手研究 https://www.bitdefender.com/en-us/blog/labs/fake-claude-code-google-ads-malware"}], "task_impact": [{"task": "T-20261104-01", "file": "docs/llmjacking-cloud-defense-spec.md", "issue": "第 11 行「~/.mainhelper 作為本案特徵仍未查證」：Trend Micro 已將它列為 AMOS IOC，可改成「已是公開 IOC，本案命中未查證」；第 36 行 GCP 列沒提官方 spend cap budget（支援的服務可暫停），可補。兩者都不是錯誤前提"}]}
```
