# 獨立審查報告：2026-11-08-google-research-harness2-recursive-agent-harnessing

- reviewer: codex/gpt-6.1-sol@01a28061-60c6-7461-91cd-b1cf487ca4b5
- content_sha256: 112df3b643af1eb13bd124cd81f670eb09373981341da72fc2d42a0c8cdf686e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28061-60c6-7461-91cd-b1cf487ca4b5

---
結論：`changes_requested`，共 2 項 blocking。已完成三個指定範圍，未修改任何檔案。依 repo 算法計算的內容雜湊與派工值相符。

### 1. 原始資料讀完度

不在本次範圍。未讀 Threads 圖片與留言；`source_review` 依要求保留 `full`，圖片數填 0、留言數填 -1。

### 2. 事實查核

作者名單、論文名稱、2026-10-09 投稿日期、固定模型權重、雙層遞迴、八個模組及兩種執行器，與[論文](https://arxiv.org/abs/2610.14224)一致；Apache-2.0 與 Codex 沙盒停用也有[官方說明](https://github.com/google-research/harness2)。

兩項 blocking：

- **基準成績混用預算**：第 3 節把 Gemini／OpenCode 的 `72.4 → 80.8（+8.4）` 列成單步 `k=1`。論文表 1 的單步結果是 `77.5（+5.1）`；`80.8` 屬於平行遞迴 `k=5`。GLM-5 的 `64.2 → 75.7（+11.5）` 才是單步。[論文表 1、表 6](https://arxiv.org/html/2610.14224v1)
- **平行合成數量錯誤**：第 2 節描述候選試跑後只合成一次。實際為兩類各 `K` 個候選，接著由 `K` 個獨立合成程序各產生一份結果，會影響流程與成本估算。[官方實驗指南](https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md#recursion-modes)

Minor：LAB 的 `+11.8%` 應寫成「增加 11.8 個百分點」。歷史 Stars／Forks 快照未能獨立確認，不據此退修。

### 3. 證據分級

- **一手已確認**：上述架構、功能、授權、安全預設與論文配置內成績。
- **二手來源**：issue #201 的移植實測；筆記已標明第三方及不同配置，兩輪分數與回報相符。`0.91×` token 僅涵蓋採用變更的任務，宜補清楚。[原始回報](https://github.com/google-research/harness2/issues/201)
- **推算／未查證**：本地架構映射、安全影響推演、成本攤平與歷史社群統計；不能當成已部署或普遍有效的證明。

### 4. 已完成任務產出

已讀 `T-20261108-03` 的產出 [docs/harness2-recursive-agent-harnessing-spec.md](docs/harness2-recursive-agent-harnessing-spec.md)。

產出沒有沿用 Gemini 單步成績錯誤，且已區分作者報告與本地規範。但第 5 節的事件證據應更新：官方現行文件記載，釋出驗證時曾有 Codex 在 JobBench 自行下載該題評分規準。這支持「曾取得 rubric」，仍不能推論成「已取得標準答案或證實作弊」。[官方事件說明](https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md#web-access)

下一步由整合者修正兩項 blocking，並補充產出的官方事件證據。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第3節將 Gemini／OpenCode 的 72.4 → 80.8、提升8.4分列為單步 K=1。",
      "problem": "混用了不同遞迴預算。單步 k=1 是77.5、提升5.1分；80.8是平行遞迴 k=5 的結果。",
      "evidence": "https://arxiv.org/html/2610.14224v1#S3.T1 ; https://arxiv.org/html/2610.14224v1#A5.T6",
      "fix": "單步欄改為72.4 → 77.5、提升5.1分；若保留80.8，另列為平行遞迴k=5。GLM-5的單步結果維持不變。"
    },
    {
      "kind": "fact",
      "claim": "第2節將平行模式描述為兩類各K個候選試跑後只合成一次。",
      "problem": "官方流程會執行K個獨立合成程序，每個都讀取完整候選池與證據，產生K份合成結果；漏寫會低估流程與成本。",
      "evidence": "https://github.com/google-research/harness2/blob/main/docs/EXPERIMENTS.md#recursion-modes",
      "fix": "改寫為兩類各K個候選試跑後，執行K個獨立合成程序，產生並執行K份合成後的Harness。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261108-03",
      "file": "docs/harness2-recursive-agent-harnessing-spec.md",
      "issue": "第5節將實際取得答案的事件列為未查證，宜補充官方現行EXPERIMENTS.md的驗證事件：Codex曾在JobBench自行下載該題rubric。須區分已下載評分規準、取得標準答案與證實作弊，後兩者不能由此推定。"
    }
  ]
}
```
