# 獨立審查報告：2026-11-25-google-procedural-graphs-self-evolving-agents

- reviewer: codex/gpt-6.1-sol@01a2233c-c2a9-7101-bc2f-f6a03ab81786
- content_sha256: 26708f6b943204debde09a28c77dcd70d6cbc431f5e5fad7e2eabe80e7822f3e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2233c-c2a9-7101-bc2f-f6a03ab81786

---
**結論：`changes_requested`，共 2 處更正。** 筆記內容雜湊與指定值一致；未修改任何檔案。

### 1. 原始資料讀完度（source）

已開啟 [arXiv 摘要](https://arxiv.org/abs/2609.09153)、HTML 與 PDF，核對相關正文、公式及實驗表格。但圖片擷取只回傳文字索引，未取得可目視檢查的圖像，因此不能聲稱已看完全部 6 張圖。

本次移除 `source` 範圍，保留作者的 `partial`，不列為更正。實際看過圖片 0 張；arXiv 無貼文留言計數，讀到留言 0 則。

### 2. 事實查核（facts）

作者、機構、發表月份、三元組結構、節點配對失敗時回退全圖，以及驗證集與測試集數字，未發現錯誤。

**更正 1：驗證門檻的文字會誤導。**

位置：筆記第 1 節對照段。

「未提升或持平即回滾」容易被解讀為持平也拒絕，且與第 0 節矛盾。論文公式 (5) 明確接受持平候選；應改為：

```text
候選分數 >= 目前分數 -> 接受
候選分數 <  目前分數 -> 回滾
```

出處：[論文 §3.3，公式 (5)](https://arxiv.org/html/2609.09153v1#S3.SS3)。

### 3. 證據分級（evidence）

- **一手來源已確認**：論文描述的機制與實驗數字；代表作者報告，本次未重跑實驗。
- **第三方自述**：社群重實作與 [Harness² issue #201](https://github.com/google-research/harness2/issues/201)。筆記已有標示，分級適當。
- **推算／未充分支持**：以下成本比較。

**更正 2：局部導引的成本優勢缺少比較條件。**

位置：筆記第 1 節第 2 點及任務執行步驟。

論文支持局部導引比「全圖生成式導引」省 token，不能直接推成比全量規則注入更省。表 3 中，局部生成式導引的總 token 在三個基準均高於全圖直接注入。另應說清楚：導引模型先讀子圖，再產生提示給求解模型。出處：[論文 §3.2](https://arxiv.org/html/2609.09153v1#S3.SS2)、[§5.5 表 3](https://arxiv.org/html/2609.09153v1#S5.SS5)。

建議限縮比較對象；套用到本地規則庫的效益標為待實測。

### 4. 任務影響（task_impact）

本篇只有 `T-20261125-04`，尚未完成。已讀取 `docs/harness2-recursive-agent-harnessing-spec.md`，目前沒有本篇要求新增的 PG 對照節，無已完成產出須回報。

整合者應先修正上述兩點，再更新任務說明與送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第1節 Validation Gating 括號內的回滾條件",
      "problem": "文字容易被解讀為持平也回滾，與論文公式及第0節矛盾。",
      "evidence": "https://arxiv.org/html/2609.09153v1#S3.SS3",
      "fix": "明寫分數提升或持平皆接受，只有下降才回滾。"
    },
    {
      "kind": "evidence",
      "claim": "第1節第2點及任務步驟將局部導引概括為降低提示詞膨脹",
      "problem": "未區分全圖生成式導引與全圖直接注入；表3不支持對後者的總token節省，亦未證明本地規則庫效益。",
      "evidence": "https://arxiv.org/html/2609.09153v1#S5.SS5",
      "fix": "限縮為相較全圖生成式導引的結果，補明子圖經導引模型轉成提示，本地效益列為待實測。"
    }
  ],
  "task_impact": []
}
```
