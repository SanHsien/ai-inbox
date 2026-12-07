# 獨立審查報告：2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: c22397b288bf11444da2f948271d691af36410e1dd576ce2c2b5a15aabe1fada
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval

- 審查範圍：facts、evidence、task_impact
- 結論：**pass**（無 blocking 錯誤；下列 minor 寫在正文，不計入 corrections）

## 1. 原始資料讀完度（source）

不在本次範圍。另外，TechOrange 原文用 WebFetch 讀取時回 HTTP 403，我讀不到，所以文章本身和首圖都沒有親自核對。因此不下修作者聲明的 `full`，也不列為 findings。

## 2. 事實查核（facts）

用一手來源核對的核心主張：

| 筆記主張 | 結果 | 出處 |
|---|---|---|
| PAP 由 Meta 與 Sierra 共同開發，2026-10-06 發布，作者 Bret Taylor、Clay Bavor | 符合 | https://sierra.ai/uk/blog/introducing-personal-agent-protocol |
| 2026-10-09 發布 Poppy 草案，新增 35 家設計夥伴 | 符合 | https://sierra.ai/blog/poppy |
| 五個組件：Discovery（`/.well-known/poppy.json`）、Sessions（可先用訪客身分，並宣告自己的身分）、Sign-in（OAuth，token 只有使用者核准的權限）、One session across every channel、Getting the job done（Website／APIs 用 OpenAPI 與 MCP／Company Agent） | 符合 | https://sierra.ai/blog/poppy |
| 底層標準：OAuth、JWT、HTTPS、OpenAPI、MCP；與 UCP 互補（UCP 管購物流程，PAP 管身分、授權與任何任務） | 符合 | https://sierra.ai/blog/poppy |
| 狀態是 draft，之後辦設計工作坊、發布參考實作 | 符合 | https://sierra.ai/blog/poppy |
| Amazon 封鎖 Meta Muse | 有第三方報導佐證（2026-09，理由包括 agent 不表明身分、可能保存使用者憑證） | https://www.axios.com/2026/09/21/amazon-meta-muse-ai-agentic-shopping |
| TAP 屬 Visa、ACP 屬 OpenAI＋Stripe、AP2 屬 Google、UCP 由 Google＋Shopify 主導、MCP 屬 Anthropic、A2A 屬 Google | 符合業界公開資訊；這些是旁支主張，這次沒有逐一抓官方頁面 | — |

Minor（不計入 corrections）：

1. **35 家設計夥伴名單裡多列了 Stripe**：Poppy 公告的 35 家名單沒有 Stripe。Stripe 是 10/6 公告裡的合作夥伴，不在新增的 35 家之內。建議從第 0 段第 1 點的 35 家列表刪掉 Stripe。出處：https://sierra.ai/blog/poppy
2. **創始夥伴名單有一處出入**：Poppy 公告回顧 10/6 公告時，夥伴名單多了 NiCE（Meta、Genesys、Instinct、NiCE、Rocket、Shopify、Stripe、Walmart）。但 10/6 公告本文只列出 Genesys、Instinct、Rocket、Shopify、Stripe、Walmart。筆記寫的 8 家是 Meta、Sierra 加上這 6 家，跟 10/6 公告本文一致。建議補一句「10/9 公告另列 NiCE」。
3. **「代號 Poppy」**：官方原文的說法是 "known as Poppy"（即「又稱 Poppy」），並沒有說是代號。建議改成「又稱 Poppy」。
4. **配圖層數前後不一致**：第 0 段寫「四層漏斗」，接著卻列出 5 項；`source_review_note` 又寫「5 層結構」。這是格式上的小瑕疵。

## 3. 證據分級（evidence）

- PAP／Poppy 的組件、標準、夥伴和狀態：一手來源已確認（Sierra 兩篇官方公告）。
- Amazon 封鎖 Muse：二手來源（媒體報導），筆記標成「文中提及」，語氣恰當。
- 「Walmart 部分用戶仍卡在點擊驗證」：只出自 TechOrange 轉述，我無法查證。筆記已標成「文中提及」，不算事實語氣錯誤。
- 七大協議的分層圖是筆記自己整理的分類，不是官方定義。圖的標題寫「文章重點＋一手邊界校正」，已大致標明出處。這屬於 minor：建議在圖下方補一句「分層為本筆記整理」。

沒有發現把二手或推算寫成一手事實的 blocking 問題。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261206-07`：狀態是未完成。`docs/agent-protocol-stack-comparison.md` 還不存在（用 Glob 查過 repo 的 docs/，沒有這個檔），所以沒有產出檔受錯誤前提影響。之後實作時請套用上面 minor 1～3 的修正，也就是 35 家名單不含 Stripe、創始夥伴註記 NiCE、Poppy 是「又稱」不是代號。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
