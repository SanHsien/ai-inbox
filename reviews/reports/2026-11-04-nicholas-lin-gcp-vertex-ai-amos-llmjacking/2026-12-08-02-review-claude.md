# 獨立審查報告：2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: f99cf3d27ad38094150fcd469d35a2083cf375264a70eb4fde07fef393d0c05c
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立複審報告：2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking

- 審查範圍：facts, evidence, task_impact（不含 source）
- 審查日期：2026-12-08
- 類型：修訂後複審。只核對前次報告 `reviews/reports/2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking/2026-12-07-01-review-claude.md` 的 F1、F2 兩項，以及修訂 commit `acec469` 改到的地方。

## 1. 原始資料讀完度（source）

不在本次範圍。

## 2. 事實查核（facts）

### F1：第 3 節把 Google 報告沒寫的內容說成報告結論

**已修正。** 我重新讀了 Google 原文，逐項比對新版第 3 節：

| 新版寫法 | 比對結果 | 出處 |
|---|---|---|
| GTIG 和 Mandiant 的報告，2026-11-03 發布 | 一手確認 | https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models |
| GTIG 預期攻擊者會越來越偏好 LLMJacking，取代 cryptojacking | 一手確認，原文是 "increasingly prioritize LLMJacking over traditional resource theft like cryptojacking" | 同上 |
| 費用「in a matter of hours」內累積；單日超過 10 萬美元；有組織累計到 100 萬美元 | 一手確認，三項都和原文相符 | 同上 |
| 轉售路徑是反向代理 | 一手確認：原文提到公開的 reverse proxies，以及 `newapi[.]pro` 轉售生態 | 同上 |
| 目標是 Bedrock、`Microsoft.CognitiveServices` | 一手確認 | 同上 |

- 「暴增最快」和「2024～2026」都已刪除。
- 表格裡沒有出處的數字（挖礦每小時幾美分、VM 每小時數十美元、潛伏數週至數月）已刪除，或改標成「本庫推算」。
- 「Azure OpenAI」已改成原文寫的 `Microsoft.CognitiveServices`。

Minor（不列入更正）：
- 表格「目標資源」那格把 Vertex AI 也標成「GTIG 原文」。但原文沒有寫「Vertex AI」這個詞，寫的是 `aiplatform.googleapis.com` 端點。那個端點就是 Vertex AI 的 API，所以實質上沒錯，只是標註不精確。
- 「潛伏期」那格的 LLMJacking 欄標成「本庫推算」。其實原文有寫攻擊者建立偽裝的後門 service account 來維持存取，那格可以改成「GTIG 原文」。
- 「偵測難度」那格的 LLMJacking 欄沒有標等級。原文有提到攻擊者躲過 EDR 和 SIEM 的流量異常警報，可以補上出處。

### F2：頁首的 Huntress 參照標題和內容都對不上本案

**已修正。**
- 標題已改成原文的 "AMOS Stealer Exploits AI Trust: Malware Delivered Through ChatGPT and Grok"（2025-12-09），並註明這是另一宗手法、只供 IOC 參考。
  - 出處：https://www.huntress.com/blog/amos-stealer-chatgpt-grok-ai-trust
- 假 Claude Code 廣告的參照改用 Bitdefender 的研究，並寫明這只是「公開紀錄」，沒有說它證明了本案。
  - 出處：https://www.bitdefender.com/en-us/blog/labs/fake-claude-code-google-ads-malware
- Google 報告的參照標題也改成原文標題。

### 修訂改動處的其他項目

前次報告列出的 minor 也一併處理了，沒有發現新錯誤：
- 第 1.1 節原本寫「幾小時內達到數萬美元」，現在標成本庫推算。
- 攻擊鏈圖原本寫「每小時數百至數千美元」，現在標成本庫推算。
- 第 2.1 節第 2 點改成條件句，並加上「作者推論」。
- 第 2.1 節第 3 點原本寫「延遲 3～5 小時」，現在改成官方說的「可能延遲數小時」。

## 3. 證據分級（evidence）

- 修訂後，一手、二手、推算三種等級都有明確標註。前次指出的事實語氣問題已經改掉。
- 只剩上面那三個標註不精確的 minor：Vertex AI 字面、潛伏期、偵測難度。

## 4. 已完成任務的產出檔（task_impact）

- T-20261104-01 `docs/llmjacking-cloud-defense-spec.md`：前次回報的兩處都已同步（見 `acec469` 的 diff）。
  - 第 11 行補上了 Trend Micro 的 IOC，並寫明「`~/.mainhelper` 已是公開 AMOS IOC，本案是否命中仍未查證」。
    - 出處：https://www.trendmicro.com/en_gb/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html
  - 第 36 行 GCP 那一列補上了官方 spend cap budget，也寫明只涵蓋官方列出的服務。這和官方文件相符：https://docs.cloud.google.com/billing/docs/how-to/budgets
- T-20261104-02、T-20261104-03：前次就判定不受影響，這次也沒有改到。

## 結論

F1、F2 都已正確修正，修訂處沒有新的 blocking 錯誤。給 `pass`。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
