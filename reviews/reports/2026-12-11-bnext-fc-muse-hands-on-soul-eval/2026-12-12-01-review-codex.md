# 獨立審查報告：2026-12-11-bnext-fc-muse-hands-on-soul-eval

- reviewer: codex/gpt-6.1-sol@01a268a3-fda9-7032-9732-86ab11ee3e08
- content_sha256: 7780b93fc197107a0d61f87ef45adacf7a325aa24ab3c19000d039b6a12d36a2
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a268a3-fda9-7032-9732-86ab11ee3e08

---
**結論：pass，未發現 Blocking 問題。** 核心安全結論有官方文件支持；部分市場數字與實測細節仍只能視為媒體轉述。

筆記內容雜湊依 repo 正規化規則核對，與指定值一致；交付前再次確認未變更。未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   兩站原文皆無法透過網頁工具讀取，未檢視作者圖片及留言。不判定雙站全文一致，也不下修作者的 `source_review: full`。

2. **事實查核：核心主張通過**

   - Meta 官方公告確認：Muse 於 2026-09-08 推出，使用專屬虛擬機器，可在關閉 App 後繼續工作，也能利用 Instagram 收藏內容。[官方公告](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
   - 官方確認 Soul、Memory 的用途與 Identity 入口，以及關閉互動資料用於後續 AI 改善的設定。[資料管理說明](https://www.meta.com/help/superintelligence/2225571704857152/?helpref=faq_content)
   - 官方確認同帳號中心的 Facebook、Instagram、Threads 自動連接；操作另受連接器及核准設定管理。筆記「不能只靠 Soul 約定」的核心結論合理，但這不等於安全機制絕不失效。[連接器說明](https://www.meta.com/en-gb/help/superintelligence/1687253048996149/)、[操作核准說明](https://www.meta.com/gu-in/help/superintelligence/1385290430137537/)
   - Dots 採用 GPT-6 Astra 有官方公告支持；Claude Duet 官方支援清單包含台灣。[OpenAI 公告](https://openai.com/index/introducing-dots/)、[Duet 說明](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)

   **Minor：** Grok Bot 的 100 美元並非唯一價格，官方也列有較低價格方案。筆記將它放在「文內對比」脈絡，且未據此建立待辦，不列 Blocking；建議補上方案及報導時間。[官方價格](https://docs.grok.com/x-subscription/pricing)

3. **證據分級：通過，保留查證限制**

   - **一手已確認：** 上述發布日期、背景執行、個人化檔案、連接器及核准機制。
   - **二手來源：** 台灣 12 月 10 日推出有中央社報導支持；下載數屬第三方估算，不能當作 Meta 官方統計。[中央社](https://www.cna.com.tw/news/ait/202612100045.aspx)、[下載數報導](https://ppc.land/metas-muse-gains-5-million-downloads-in-its-first-3-weeks/)
   - **本次無法獨立確認：** 兩站作者與更新時間、七張圖片、排程卡、商品價格與庫存、六小時追蹤設定，以及 IG 行程 PDF 範例的實際完成程度。筆記已將這些放在文章實測盤點，並註明 IG 範例僅有提示詞，因此不把存取限制列為作者錯誤。
   - **Minor：** Instinct 的百億美元估值應保留「媒體報導／洽談」限定；目前取得的報導描述的是融資談判，不能直接證明已完成交易。[報導來源](https://www.theinformation.com/articles/ai-agent-startup-instinct-talks-10-billion-valuation/)

4. **任務與產出檔影響：無**

   此篇為 `archived`，沒有任務 ID、已完成任務或對應產出檔。未發現須交由整合者修正的任務前提。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
