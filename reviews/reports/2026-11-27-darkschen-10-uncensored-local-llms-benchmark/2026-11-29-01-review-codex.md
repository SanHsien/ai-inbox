# 獨立審查報告：2026-11-27-darkschen-10-uncensored-local-llms-benchmark

- reviewer: codex/gpt-6.1-sol@01a222e6-bceb-71e0-9218-1b2d680a6ef1
- content_sha256: baf8749d022846bfe47b2a925187c9a46e50150b19ff7b9abe6bc8f6fa27a701
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a222e6-bceb-71e0-9218-1b2d680a6ef1

---
結論：`changes_requested`，2 處證據表述需修正。筆記雜湊符合指定值；未修改任何檔案。官方來源查證未完成，不能視為事實查核通過。

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `partial`。本次未讀圖片或留言；留言相關主張需 Chrome 道補讀。

2. **事實查核：未完成**

   網頁工具遭帳號額度鎖定；直連官方網站也遭沙箱網路限制。因此未確認模型名稱、版本、參數、功能、硬體規格及速度數字，不把讀取失敗列為筆記錯誤。結果 `scope` 移除 `facts`，需另派補查。

3. **證據分級：2 處更正**

   - **F1：效能資料被延伸為性價比與品質結論。**  
     核心結論的首選推薦，以及表格中的品質排序，沒有附成本、品質評測或同條件比較證據。貼文測速應列為二手實測；推薦與品質判斷另標作者意見或未查證推論。這不是判定推薦錯誤，而是證據不足以支持目前語氣。  
     出處：[筆記核心結論與基準表](notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md)。

   - **F2：下載校驗與本機可運行的證據混用。**  
     第四節列出下載量與 SHA-256 校驗，結尾卻以本機可運行模型收集結案。下載完整性不能證明引擎相容、記憶體足夠或推論成功。建議限縮為下載與校驗完成；若保留可運行判斷，另附載入及推論紀錄。本次無權讀取外部清單，因此不否定下載或校驗本身。  
     出處：[筆記第四節](notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md)。

4. **已完成任務的產出檔**

   本篇沒有 `T-...` 任務，也沒有已完成任務產出檔可追查。第四節為下載紀錄，其證據表述已列 F2；`task_impact` 為空。

下一步：修正上述證據語氣，另補官方來源查核。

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
      "claim": "核心結論的性價比首選推薦，以及基準表的品質排序",
      "problem": "筆記所列測速資料未附成本、品質評測或同條件比較證據，卻延伸為性價比與品質結論。",
      "evidence": "notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md:38-55",
      "fix": "將測速標為社群二手實測；推薦與品質排序明列為作者意見或未查證推論，或補足比較證據。"
    },
    {
      "kind": "evidence",
      "claim": "第四節以本機可運行模型收集作為結案結論",
      "problem": "本節列出的下載量與 SHA-256 校驗只能支持檔案完整性，不能支持本機載入與推論成功；本次亦未能讀取外部清單。",
      "evidence": "notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md:81-88",
      "fix": "將結案範圍限縮為下載與校驗完成；若保留可運行判斷，補上引擎版本、載入設定、記憶體用量及實際推論紀錄。"
    }
  ],
  "task_impact": []
}
```
