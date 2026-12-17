# 獨立審查報告：2026-11-08-google-research-harness2-recursive-agent-harnessing

- reviewer: codex/gpt-6.1-sol@01a28339-7848-7170-ad79-e2b9a4a1909f
- content_sha256: 88741b0efee8b5e618d5a874bff79e7707329580e02a7c1d898a3567aa6063c4
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28339-7848-7170-ad79-e2b9a4a1909f

---
結論：`pass`。前次兩項 blocking 均已修正；本次只核對退修項目、修改處與任務產出，未修改任何檔案。依 repo 算法計算的內容雜湊與派工值相符。

### 1. 原始資料讀完度

不在本次範圍。未讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

### 2. 事實查核

前次兩項退修均已排除：

- **基準成績**：已區分 Gemini／OpenCode 單步 `k=1` 的 `72.4 → 77.5（+5.1）`，以及平行 `k=5` 的 `72.4 → 80.8（+8.4）`；GLM-5 單步 `64.2 → 75.7（+11.5）` 也相符。[論文表 1、表 6](https://arxiv.org/html/2610.14224v1)
- **平行合成數量**：文字與流程圖均已補上兩類各 K 個候選、K 個獨立合成程序及 K 份合成結果，符合[官方實驗指南](https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md#recursion-modes)。

### 3. 證據分級

上述修正均有一手來源支持；論文成績已限定模型、執行器與預算，未宣稱為本次實測。

前次 minor 仍在：LAB 的 `+11.8%` 宜改成「增加 11.8 個百分點」，不因此退修。[論文摘要](https://arxiv.org/html/2610.14224v1)

### 4. 已完成任務產出

本篇只有已完成的 `T-20261108-03`，已讀產出 [docs/harness2-recursive-agent-harnessing-spec.md](docs/harness2-recursive-agent-harnessing-spec.md)。

未沿用錯誤的 Gemini 單步成績；流程也明示為本地規範。前次提醒的第 5 節證據更新仍待整合：官方記載 Codex 曾在 JobBench 驗證時自行下載該題評分規準。這能證實取得評分規準，不能據此推論取得標準答案或證實作弊。[官方事件說明](https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md#web-access)

下一步由整合者補充產出文件的事件證據；不計入筆記更正數。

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
      "task": "T-20261108-03",
      "file": "docs/harness2-recursive-agent-harnessing-spec.md",
      "issue": "第5節尚未補充官方已記錄的事件：Codex曾在JobBench驗證時自行下載該題評分規準。建議補上 https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md#web-access ，並保留取得評分規準不等於取得標準答案或證實作弊的區分。"
    }
  ]
}
```
