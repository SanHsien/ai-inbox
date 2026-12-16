# 獨立審查報告：2026-10-26-llm-burn-rate-cache-routing-benchmark

- reviewer: codex/gpt-6.1-sol@01a280f3-3c2a-7153-bad6-c73b1545f850
- content_sha256: b536075f3ba730cd6ed64a51d550e7700034d3077938f80b719053729c066a5f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a280f3-3c2a-7153-bad6-c73b1545f850

---
結論：**changes_requested**。有 2 項會誤導模型選擇與長程派工的問題。未修改任何檔案。

依 repo 的分析內容雜湊算法核對，結果與指定的 `b536075f3ba730cd6ed64a51d550e7700034d3077938f80b719053729c066a5f` 相符。

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `unavailable`；未讀作者圖片與留言，不因此列更正。

2. **事實查核：有 2 項 blocking**

   - **不同情境的耗額比，被當成模型倍率與已知根因。**  
     `50% ÷ 24 ≈ 2.08%/小時`、`100% ÷ 4 = 25%/小時`，相除約 12 倍，算術正確。但兩筆工作不同，沒有 token、快取或重試紀錄，無法歸因於模型本身。筆記據此要求骨架生成全面降級，已超出數據能支持的結論。完成產出也明確承認這不是同條件對照，原因只是猜測。  
     出處：[速查表第 2、3 節](docs/model-burn-rate-routing-matrix.md)。建議把根因改為待驗證假說，路由建議改為依任務品質與實際用量判斷。

   - **`/goal` 被寫成能穩定避開五小時上限。**  
     官方說明 `/goal` 用於持續推進與完成條件，沒有保證自動控制耗額速率；官方用量頁仍列 Luna 的五小時估計範圍及可能的週限制。無法用這些資料證明全天不中斷。  
     出處：[長程工作說明](https://learn.chatgpt.com/docs/long-running-work)、[官方用量頁](https://learn.chatgpt.com/docs/pricing)。建議保留為未驗證個案，刪除保證語氣，加入用量監控與暫停條件。

   另核對：Terra 的 Plus 估計範圍、相對 Sol 的 credits 費率，以及舊模型 Fast 內含額度 2.5 倍，與目前[官方用量頁](https://learn.chatgpt.com/docs/pricing)相符；目前頁面不能獨立證明歷史新增日期。

3. **證據分級：須收斂核心推論**

   - **一手已確認**：相同前綴可重用快取、穩定內容放前面，以及快取可降低輸入處理延遲。[官方快取文件](https://developers.openai.com/api/docs/guides/prompt-caching)
   - **二手來源**：沒有可回查的原始文章或作者紀錄，不能確認來源身分。
   - **推算／未查證**：耗額觀察、12 倍比值的模型歸因、24 小時不中斷、75%～90% 命中率。

   第 0 節已揭露來源限制，因此不因來源缺失退修；退修原因是後文仍把核心推論用於確定的操作建議。快取百分比已有整體免責說明，建議在該段就近標註，列 minor。

4. **已完成任務產出：已審完**

   - `T-20261026-01`：已讀 `docs/model-burn-rate-routing-matrix.md` 對應內容。第 2、3、10.2 節已限制 12 倍的解讀，無須再當成固定倍率。
   - 同產出第 5 節標題仍把避限方法與官方佐證並列，容易讓人誤以為官方支持 `/goal` 控制耗額。正文已有保留，但標題應同步收斂。
   - `T-20261026-02`、`T-20261026-03` 均標為不做，沒有已完成產出可驗收；未查閱私有 repo。

下一步由整合者修正兩項核心推論與產出標題，再針對改動複審。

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
      "kind": "evidence",
      "claim": "第 1 節把不同任務的約 12 倍耗額比歸因於模型思考與快取，並據此要求骨架生成全面降級。",
      "problem": "算術比值正確，但任務條件不同，沒有 token、快取與重試紀錄，不能推出模型固定倍率或已確認根因；此推論直接影響路由建議。",
      "evidence": "docs/model-burn-rate-routing-matrix.md，第 2、3、10.2 節",
      "fix": "標為不同情境的未驗證觀察與算術推算；根因改為假說，路由依實際任務品質及用量決定。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節認定 Luna 配合 /goal 能均勻運行，全天不中斷並避開五小時限制。",
      "problem": "官方文件未提供自動控制耗額速率或不中斷保證；Luna 仍有五小時估計用量範圍及可能的週限制。",
      "evidence": "https://learn.chatgpt.com/docs/long-running-work ; https://learn.chatgpt.com/docs/pricing",
      "fix": "改成未驗證個案，不保證持續時間或避限；加入用量監控、接近上限暫停及恢復條件。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261026-01",
      "file": "docs/model-burn-rate-routing-matrix.md",
      "issue": "第 5 節標題把避開五小時限制的方法與官方佐證並列；官方僅支持方案用量範圍，未支持 /goal 控制耗額或保證不中斷，標題應與正文限制一致。"
    }
  ]
}
```
