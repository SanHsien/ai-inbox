# 獨立審查報告：2026-11-25-google-procedural-graphs-self-evolving-agents

- reviewer: codex/gpt-6.1-sol@01a23c07-b466-7a51-8148-902556255e14
- content_sha256: d792c7de2d61c1a870438fc70798ab51139853b21dea365926731bba97275d22
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a23c07-b466-7a51-8148-902556255e14

---
結論：**changes_requested，2 筆更正**。完成 `facts`、`evidence` 審查；內容雜湊與指定值相符，未修改任何檔案。

1. **原始資料讀完度（source）**

   已開啟論文 HTML 與 PDF，核對相關正文、附錄及表格；圖表擷取未回傳可檢視影像，無法確認六張圖的全部內容。因此移除 `source` 範圍，保留作者的 `partial`，不列為更正。arXiv 沒有貼文留言計數；本次未讀留言。

2. **事實查核（facts）**

   作者、機構、發表日期及主要機制與[論文](https://arxiv.org/abs/2609.09153)相符。兩筆更正如下：

   - **驗證流程少了前置條件。** 第 0 節稱所有修改均須跑驗證集；實際先做結構檢查，不合格候選直接拒絕、不跑驗證集。建議補成：

     ```text
     候選修改 → 結構檢查 → 驗證集評分 → 持平或提升才接受
                     └失敗 → 拒絕並記錄
     ```

     出處：[§3.3、附錄 B.6](https://arxiv.org/html/2609.09153v1#A2.SS6)。

   - **附錄名稱誤用 HTML 錨點。** 第 0 節的「附錄 A5」應為「附錄 E／E.1」；第 1 節的「附錄 A8」應為「附錄 H」。網址中的 `A5`、`A8` 是頁面識別碼。出處：[PG 附錄 E](https://arxiv.org/html/2609.09153v1#A5)、[Harness² 附錄 H](https://arxiv.org/html/2610.14224v1#A8)。

3. **證據分級（evidence）**

   - **一手來源確認：** 85% 測試集存活率、第二輪驗證集 80% 存活率，以及每月工具呼叫由 17.23 降至 3.08，筆記已正確分開。[論文 §5.4、E.1](https://arxiv.org/html/2609.09153v1#A5.SS1)
   - **二手來源：** 第三方重實作及 Harness² 的外部實測，筆記已標示其身分，未冒充官方結果。[重實作 README](https://github.com/vikm2o/proceduralgraph)、[issue #201](https://github.com/google-research/harness2/issues/201)
   - **推算／待驗證：** 本地規則庫效益已註明待實測；無新增更正。

4. **已完成任務產出（task_impact）**

   不在本次範圍；未審查產出檔。

下一步由作者修正上述兩筆，再送審；來源圖片另補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節將驗證集實測描述為所有修改的必要步驟。",
      "problem": "論文先做編輯套用與結構檢查；不合格候選在驗證集執行前即拒絕。附錄 E.2 的第五輪就是跳過驗證的案例。",
      "evidence": "https://arxiv.org/html/2609.09153v1#S3.SS3 ; https://arxiv.org/html/2609.09153v1#A2.SS6 ; https://arxiv.org/html/2609.09153v1#A5.SS2",
      "fix": "改為先做結構檢查，只有合格候選才跑保留驗證集；分數持平或提升才接受，結構不合格者直接拒絕並記錄。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節標示附錄 A5；第 1 節標示附錄 A8。",
      "problem": "把 HTML 錨點識別碼當成論文附錄名稱。PG 的相關資料位於附錄 E／E.1；Harness² 的提示詞位於附錄 H。",
      "evidence": "https://arxiv.org/html/2609.09153v1#A5 ; https://arxiv.org/html/2610.14224v1#A8",
      "fix": "分別改稱附錄 E／E.1 與附錄 H；保留有效的網址錨點。"
    }
  ],
  "task_impact": []
}
```
