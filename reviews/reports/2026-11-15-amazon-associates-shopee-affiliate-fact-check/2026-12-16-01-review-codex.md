# 獨立審查報告：2026-11-15-amazon-associates-shopee-affiliate-fact-check

- reviewer: codex/gpt-6.1-sol@01a27f85-69d3-7ce3-87bb-14463eb5be4b
- content_sha256: 468c7d3a95f2e1afa24d08c6a90b01b2bbcb14d3ee6c4457ec42e198479ad980
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 2；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a27f85-69d3-7ce3-87bb-14463eb5be4b

---
結論：**changes_requested**，共 2 項 blocking 問題。已完成 `facts`、`evidence`、`task_impact` 審查，未修改檔案。

依 repo 的內容雜湊算法核對，結果與派工值一致：`468c7d3a95f2e1afa24d08c6a90b01b2bbcb14d3ee6c4457ec42e198479ad980`。

1. **原始資料讀完度**

   不在本次範圍。沿用作者聲明 `unavailable`；作者圖片看過 0 張，留言數填 -1。

2. **事實查核**

   已確認：

   - Amazon 所列主要品類費率、24 小時認列及購物車例外、180 天內至少 3 筆合格成交，均有官方依據。但達到成交數是進入審核，並非保證通過。[費率表](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)、[認列視窗](https://affiliate-program.amazon.com/help/node/topic/G9SMD8TQHFJ7728F)、[申請審核](https://affiliate-program.amazon.com/help/node/topic/G8TW5AE9XL2VX9VM)
   - 以 3% 佣金、40 美元客單價及 2%–5% 轉換率計算，月成交額與每日點擊數的算術正確；只能視為假設情境。
   - 蝦皮發布前須開啟 AI 標記，發布後無法切換；標記本身不影響曝光，筆記這部分正確。[AI 使用規範](https://help.shopee.tw/portal/4/article/201316)
   - 酷澎指南支持 24 小時內其他商品亦可計入，以及 500 元附近的結算門檻；未確認筆記所列 1%–10% 費率範圍。[官方指南，第 20–22 頁](https://partners.coupangcdn.com/partners-guide/partners-guide-20260924154437.pdf#page=21)

   **更正 1：蝦皮上限未區分平台與賣家加碼。**

   第 70 行將兩種分潤相加後，直接列出各渠道單筆上限，容易被理解為總佣金上限。官方將這些金額稱為蝦皮回饋上限；賣家加碼另有規則，部分賣家可能設預算限制。這會影響收益估算，須明確拆開。[分潤金介紹](https://help.shopee.tw/portal/10/article/123916)、[賣家加碼說明](https://help.shopee.tw/portal/10/article/123921)

3. **證據分級**

   - **一手來源已確認**：上述平台規則。筆記原標未查證的蝦皮個人戶 500 元、公司戶 2,000 元門檻，本次亦找到官方佐證。[請款流程](https://help.shopee.tw/portal/10/article/202269)
   - **二手來源**：匿名網友收益與社群自動化流程，無原貼可核對，不能判定個別收益真假。
   - **推算／未查證**：流量情境、對應網站瀏覽量、實際轉換瓶頸、觸發偵測機率、酷澎費率，以及聯盟網／momo 的彙整數字。聯盟網網站本次未能開啟，不因此認定筆記錯誤。

   **更正 2：把未實測因果寫成工程決策依據。**

   第 83、86、94 行斷定同質化影片無法轉換、容易觸發偵測，並將缺乏流量連到必然違規封號。官方支持「重複、過度發布或其他違規內容可能受處置」，也明確允許符合規範的 AI 內容；無法據此證明上述轉換率與處罰機率。[AI 使用規範](https://help.shopee.tw/portal/4/article/201316)、[社群規範第 7.1 節](https://help.shopee.tw/portal/4/article/163819)

   建議保留暫不開發的決策，理由改為缺少收益、成本與合規流程驗證。這涉及決策前提，並非單純語氣微調。

4. **已完成任務與產出檔**

   本篇已封存，沒有 `T-...` 任務、已完成任務或指定產出檔。另讀到的 `docs/ai-monetization-playbook-and-index.md:80` 僅為索引摘要，未發現承接上述錯誤的具體實作。因此 `task_impact` 為空。

下一步：整合者修正上述兩項，再只針對改動處複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2 節蝦皮列：合併平台基本分潤與賣家加碼後，列出各渠道單筆上限。",
      "problem": "未說明所列金額是蝦皮回饋上限，容易被誤讀為包含賣家加碼的總佣金上限，影響收益估算。",
      "evidence": "https://help.shopee.tw/portal/10/article/123916 ; https://help.shopee.tw/portal/10/article/123921",
      "fix": "拆開平台回饋與賣家加碼；將金額標為平台回饋上限，並說明賣家加碼依當下費率與賣家預算規則計算。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.1 節與第 3 節將缺乏實拍的同質化影片判為無法轉換，並將缺乏流量的自動化推廣連到違規封號。",
      "problem": "沒有轉換實測或偵測機率資料。官方只支持違規、過度發布或重複內容可能受處置，不能證明缺乏流量或使用自動化必然導致違規封號；此推論已被用作不開工程任務的理由。",
      "evidence": "notes/2026-11-15-amazon-associates-shopee-affiliate-fact-check.md:83 ; notes/2026-11-15-amazon-associates-shopee-affiliate-fact-check.md:86 ; notes/2026-11-15-amazon-associates-shopee-affiliate-fact-check.md:94 ; https://help.shopee.tw/portal/4/article/201316 ; https://help.shopee.tw/portal/4/article/163819",
      "fix": "將轉換瓶頸、偵測機率與個別帳號處置標為未查證；保留官方可證明的違規風險，並以缺少收益、成本及合規驗證作為暫不開發的理由。"
    }
  ],
  "task_impact": []
}
```
