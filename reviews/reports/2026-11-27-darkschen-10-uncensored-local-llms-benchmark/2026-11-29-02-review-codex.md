# 獨立審查報告：2026-11-27-darkschen-10-uncensored-local-llms-benchmark

- reviewer: codex/gpt-6.1-sol@01a2252b-ac10-7a30-985b-d461d5e1ce18
- content_sha256: 55badcebd7552e60d67b370f4190b720e27cb9fcbac7234d625bd140077a6b63
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2252b-ac10-7a30-985b-d461d5e1ce18

---
結論：`changes_requested`，共 2 處更正。未修改任何檔案。

筆記內容雜湊與指定值一致：`55badcebd7552e60d67b370f4190b720e27cb9fcbac7234d625bd140077a6b63`。

1. **原始資料讀完度：不在本次範圍。** 沿用作者聲明 `partial`。本次未讀圖片與留言；涉及留言原意的判斷需 Chrome 道補讀。

2. **事實查核：未完成，不列入結果 scope。** 網路工具回報帳號額度限制，直接連線官方網站也遭環境拒絕。因此，模型版本、架構、官方硬體需求、引擎支援與顯卡規格均未取得一手核對結果；不因無法存取而判定筆記錯誤。

3. **證據分級：需更正 2 處。**

   - **「10 款模型」混淆模型與配置數。** 表格有十列，但按筆記自身命名，只有六種模型；其中 Qwen Flash Next 占四列、Hy4-Flash 占兩列，差別是量化配置。正文已稱「10 組」，標題與表格標題應同步改為「六種模型、十組量化配置」。出處：[筆記標題與表格](notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md#一10-款模型社群二手測速與作者評語取自貼文與終端機截圖備註欄之首選與品質排序屬原作者主觀意見未附標準化品質比較證據)。

   - **Strata 清單的概括超出所列證據。** 第三節把整份內建模型清單概括為都有審查，但所列依據只有作者及一名留言者的提醒，沒有清單版本、逐項模型卡或測試紀錄。應改為「作者與留言者建議另下載去審查版本；內建清單是否全部如此尚未查證」。這是證據強度問題，不代表已證明該說法為假。出處：[筆記第三節](notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md#三留言區關鍵避坑與工作流模式)。

   測速與品質排名已明標二手實測、主觀意見，這部分不另列更正。本機下載與 SHA-256 紀錄的清冊無權讀取，未獨立確認。

4. **已完成任務產出：無適用項目。** 本篇沒有 `T-...` 任務，且明載不另開實作任務。第四節是下載紀錄，未宣稱已驗證推論；沒有可列入 `task_impact` 的已完成任務產出。

下一步：作者修正上述兩處，再補官方來源查核；本報告不放行尚未完成的 `facts` 範圍。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "標題與第一節稱為十款模型。",
      "problem": "依表格自身命名，十列實際涵蓋六種模型，部分列僅是同模型的不同量化配置；正文則已使用十組，計數口徑不一致。",
      "evidence": "notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md:3,39,43-56",
      "fix": "標題與表格標題改為六種模型、十組量化配置，避免把配置數當成模型數。"
    },
    {
      "kind": "evidence",
      "claim": "第三節將 Strata 內建模型清單概括為都有審查。",
      "problem": "筆記只列作者與留言者提醒，沒有清單版本、逐項模型卡或測試證據，不能據此確認整份清單的普遍性質。",
      "evidence": "notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md:74-76",
      "fix": "明標為作者與留言者的建議，並註明內建清單是否全部如此尚未查證；若保留全面性結論，須補對應版本與逐項證據。"
    }
  ],
  "task_impact": []
}
```
