# 獨立審查報告：2026-11-19-anthropic-building-always-on-agents-blueprint

- reviewer: codex/gpt-6.1-sol@01a27087-127a-73d0-ae41-d683bd5c1d69
- content_sha256: 8fefde3f47aed43b3205b384cf6768bde94c777be50663cf1192c1a060d409ec
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-14
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a27087-127a-73d0-ae41-d683bd5c1d69

---
審查結論：**pass，未發現 Blocking 錯誤**。已完成三項指定範圍，未修改任何檔案。

依 repo 的內容雜湊規則計算，結果符合派審值 `8fefde3f47aed43b3205b384cf6768bde94c777be50663cf1192c1a060d409ec`；審查前後筆記未變。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Threads 圖片與留言；保留作者聲明 `source_review: full`。

2. **事實查核：通過。**  
   官方原文確認作者 William Hu、日期 2026-11-13、五大原語、每個收件匣同時只有一個工作程序，以及延後工具呼叫的保存與續跑機制。78% 是 Opus 5.5 相較 Opus 5 的每個解決任務成本降幅，40% 對應一般工作負載；兩數確實出現在同篇文章。[官方文章](https://claude.com/resources/articles/building-always-on-agents)、[官方成本文件](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)

3. **證據分級：通過。**  
   架構與成本數字有一手來源；網友意見維持具名轉述。產出文件也明示程式流程推論與未實測限制，未發現需要退修的證據升級。78% 不應延伸解讀成所有任務都能省下相同比例。[官方成本文件](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)

4. **任務影響：已完成檢查。**  
   唯一任務 `T-20261119-04` 已完成，已讀取 `docs/always-on-relay-gap-check.md`。文件正確區分來源事件去重、工單鎖與信箱單一工作程序，未沿用錯誤前提。另有一處內部矛盾交由整合者處理：第 5 節把 `max_concurrent = 2` 說成通知上限，但第 3.5 節已正確說明它限制收進來的工作量。建議刪除通知上限的說法。

下一步：整合者可入帳本次審查，並修正上述產出文件敘述。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": [
    {
      "task": "T-20261119-04",
      "file": "docs/always-on-relay-gap-check.md",
      "issue": "第 5 節將 max_concurrent = 2 解讀為同時通知的上限；第 3.5 節則指出它限制收進來的工作量，不是通知量。建議刪除通知上限的說法，避免誤認已有通知節流。"
    }
  ]
}
```
