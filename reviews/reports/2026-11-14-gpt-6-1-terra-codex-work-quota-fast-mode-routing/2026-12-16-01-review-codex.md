# 獨立審查報告：2026-11-14-gpt-6-1-terra-codex-work-quota-fast-mode-routing

- reviewer: codex/gpt-6.1-sol@01a27f38-54ee-7b23-b496-69518dfd7cd0
- content_sha256: ff02e4444c3f18cab7908db760a8541409c3a62df6ed959c38d7eae584d1fdf8
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a27f38-54ee-7b23-b496-69518dfd7cd0

---
結論：**pass**。未發現會誤導任務實作的 blocking 錯誤。依 repo 的內容雜湊算法核對，結果與指定雜湊一致；全程未修改檔案。

1. **原始資料讀完度：不在本次範圍**

   保留作者聲明 `partial`；不覆核圖片、影片與留言讀完度。

2. **事實查核：通過**

   - 官方現行表仍列 Plus 每 5 小時估計訊息數：Terra 35–285、Sol 6.1 15–160；credits 單價分別為 25／1.25／125、50／2.5／250。Fast 對這兩款模型為訂閱內含 2.5x、credits 2x；舊款 Ultrafast 為 8x／6x。均與筆記相符。[官方價格頁](https://learn.chatgpt.com/docs/pricing)
   - 中點比值約 1.83、端點比值約 1.78–2.33，計算正確；筆記已說明是粗估，不能保證同任務省一半。
   - 官方 10 月公告支持當時 Terra 在 Work／Codex 提供、方案整體額度不變的描述。現行介面名稱已有更新，不能據此判定歷史記述錯誤。[ChatGPT 發布紀錄](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)、[模型發布紀錄](https://help.openai.com/en/articles/9624314-model-release-notes)
   - 現行 Business Fast 有限期按 Standard 費率計算的例外；筆記與產出已標示歷史查證日期，這是更新提醒，不列退修。[官方價格頁](https://learn.chatgpt.com/docs/pricing)

3. **證據分級：通過**

   官方費率、區間推算、社群實測與本機小樣本已有區分；沒有把社群意見當成官方品質保證。

   Minor：結尾省額建議宜加上「相同 token 組成」條件，避免把單價半價理解為同任務必省一半。筆記前文已有估計值與反例限制，不列 blocking。[官方用量說明](https://learn.chatgpt.com/docs/pricing)

4. **已完成任務產出：通過，附兩點提醒**

   - `T-20261114-01`：已讀 `docs/model-burn-rate-routing-matrix.md` 第 9 節。數字、推算與限制相符，另有新模型倍率更正。
   - `T-20261114-02`：已標示不做，沒有待查產出；未讀私有偏好庫。
   - `T-20261114-03`：已讀第 9.7 節、`results.json`、任務、測試與腳本。八筆結果與表格相符，且明確表示無法確認 2 倍或 2.5 倍；本次未重跑模型。

   提醒：第一筆起始額度缺值，因此 Terra 三次合計不能當完整量測；另保存的測試位置與腳本預期目錄不同，且未附生成程式，現有資料只能核對紀錄，不能完整重現。兩點不推翻目前的保守結論，交整合者處理。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": [
    {
      "task": "T-20261114-03",
      "file": "docs/model-burn-rate-routing-matrix.md",
      "issue": "第 9.7 節將 Terra 三次 Standard 耗額合計為約 3 點，但 results.json 第一筆起始額度為 null；合計應標示含假設，不能視為完整量測。不影響該節無法確認倍率的結論。"
    },
    {
      "task": "T-20261114-03",
      "file": "docs/evidence/terra-sol-burn-2026-11-16/run.py",
      "issue": "腳本從 hidden/ 複製隱藏測試，但保存的測試位於證據目錄根層，且未附生成程式與完整執行紀錄。現有資料可核對摘要，不能完整重現既有驗收；建議補充重現方式。"
    }
  ]
}
```
