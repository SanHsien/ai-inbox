# 獨立審查報告：2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 279a3af6a6c9a64a3db0167626537d5c991c4978b1f4132b60e6e91b48902b25
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval

- 審查日：2026-12-08；範圍：facts、evidence、task_impact
- 內容雜湊（review_ledger.analysis_text）：`279a3af6…2b25`，與派工一致

## 1. 原始資料讀完度（source）

不在本次範圍。Threads 留言未讀，沿用作者聲明 `full`。已讀作者長文 ensky.tw 作為事實查核對照。

## 2. 事實查核（facts）

| 筆記主張 | 結果 | 出處 |
|---|---|---|
| Lemon Squeezy 2026-11-16 停收新店、2027-03-31 停止處理付款、官方建議搬 Stripe Managed Payments | 確認 | https://www.lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy |
| Stripe Managed Payments 亞太僅 AU/HK/JP/SG，不含台灣 | 確認 | https://docs.stripe.com/payments/managed-payments/eligibility |
| Creem `3.9% + US$0.40`、無月費、每月 1/15 日出金、銀行或 USDC | 確認（電匯 US$7 或 1%、USDC 2% 費率來自作者長文引 Creem 文件，官方定價頁未列，屬二手轉述） | https://www.creem.io/pricing ；https://ensky.tw/creem-payment-for-solo-devs/ |
| Paddle `5% + US$0.50` | 確認 | https://www.paddle.com/pricing |
| Paddle 33 幣別含台幣、月結門檻 US$100、繁中結帳 | 與作者長文所引官方腳註一致（未逐頁重開，二手） | ensky.tw 長文腳註（developer.paddle.com supported-currencies、changelog 2024 traditional-chinese-locale） |
| 台灣在地金流個人戶 30 日 NT$20 萬上限、國內 2.75–2.8%、國外 3.5%、7–10 日撥款 | 與作者長文一致（官方頁未逐一重開，二手） | ensky.tw 長文 |
| 實測 10.09%／14.9%／7.97%／9.8%，2% 換匯價差未驗證 | 與作者長文一致；筆記已標「未驗證估算」 | ensky.tw 長文 |
| 三產品 Kokodot、LessonTwo、Note Bridge；長文 2026-12-05 發表 | 確認 | ensky.tw 長文 |
| Creem 送審四件事 | 與長文一致 | ensky.tw 長文 |
| **對照表 Stripe（美司）「僅簡中」** | **錯誤**：Stripe Checkout 的 `locale` 參數支援 `zh-TW` 與 `zh-HK`。此說法來自作者長文附註 11，但與 Stripe 官方 API 文件不符 | https://docs.stripe.com/api/checkout/sessions/create （locale enum） |

其他 minor：

- 作者長文對 Lemon Squeezy 出金同時寫「每兩週」與「每月 1／15 日」，筆記取「每兩週」，實質相近，不計。
- 長文本身沒有提到 Polar，Polar 只出現在留言；筆記標為「留言補充、待核」，處理正確。

## 3. 證據分級（evidence）

- 一手已確認：Lemon Squeezy 停服時程、Stripe MP 支援地、Creem 與 Paddle 基本費率。
- 二手（作者長文轉述）：出金費、台灣金流上限與費率、實測成本。筆記第 0 段已寫明出自長文的 24 條腳註，歸屬清楚。
- 推算：2% 換匯價差，筆記已標未驗證。
- 問題：Stripe「僅簡中」是長文的錯誤，筆記把它當成事實放進對照表，沒有標來源。這條列為 finding。

## 4. 已完成任務產出（task_impact）

- T-20261205-10 未完成（`[ ]`）。`docs/ai-monetization-playbook-and-index.md` 和 `docs/saas-subscription-and-api-defense-spec.md` 都還沒有 Creem、Paddle、Polar 或 Lemon Squeezy 的內容，所以沒有既有產出受影響。不過這個待辦要把對照表「補全」寫進 docs，Stripe 那一欄要先改正。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "對照表 Stripe（美司）列：135+ 幣別 / 僅簡中", "problem": "Stripe Checkout 官方 locale 支援 zh-TW 與 zh-HK（繁體中文），『僅簡中』為作者長文附註 11 的錯誤，筆記未標出處即照錄為事實；待辦 T-20261205-10 要把此表寫進 docs", "evidence": "https://docs.stripe.com/api/checkout/sessions/create （locale 參數 enum 含 zh-TW、zh-HK）", "fix": "改為『135+ 幣別 / ✅ 繁中（Checkout 支援 zh-TW）』，或註明原文寫僅簡中但官方文件顯示支援繁中"}], "task_impact": []}
```
