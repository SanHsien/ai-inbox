# 獨立審查報告：2026-10-24-felix-rieseberg-how-to-be-more-ambitious

- reviewer: codex/gpt-6.1-sol@01a28150-0306-78a1-8304-7605f7a8b680
- content_sha256: fea90e5c1a1bb6facecb4f03a310c5e5143bf1a6ca722f69b4279eae89c0b211
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28150-0306-78a1-8304-7605f7a8b680

---
結論：`changes_requested`，1 項 blocking：筆記宣稱已落地深度四問，但完成的範本用了另一組問題。

已依 repo 入帳算法核對內容雜湊，與指定值一致。未修改任何檔案。

### 1. 原始資料讀完度

不在本次範圍。為查核事實已讀作者原文；未檢視圖片與社群留言。`source_review` 沿用作者聲明 `full`，不重新背書。

### 2. 事實查核

作者姓名、頁尾自述職務、發布日期、四維框架、深度四問與主要範例，皆與[作者原文](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)相符。

目標設定研究的摘要，也符合 [Locke 與 Latham 論文](https://med.stanford.edu/content/dam/sm/s-spire/documents/PD.locke-and-latham-retrospective_Paper.pdf)的核心結果；不能據此推論困難目標必然提升模型表現。

### 3. 證據分級

- **一手確認**：作者對框架、方法與自身工作流程的描述。
- **二手轉述**：Facebook 摘要與留言盤點；本次未重驗，不作為核心判定依據。
- **本地延伸**：五領域提示、停損與 DoD 設計，屬採納方案。

**Blocking 更正：完成紀錄與產出不符。**

筆記 `T-20261024-01` 宣稱範本已涵蓋深度四問；但 [templates/ambition-prompt-checklist.md](templates/ambition-prompt-checklist.md) 面向二列的是下一步、重用成果、迴避問題及同行挑剔點，對照案例也沿用這組問題。它們並非原文的專家方法、原始材料、工具與獨立驗證四問。範本雖另有材料和工具勾選項，仍不足以支持完成紀錄。

建議恢復原文四問，或明標這是另訂的延伸問題，並同步更正完成紀錄。

**Minor**：筆記把可執行工具寫成外部裁判的必要條件；原文僅視為理想形式。這是要求強度的微調，不另列 finding。

### 4. 已完成任務產出

- **T-20261024-01**：範本及改寫案例受上述四問錯置影響。
- **T-20261024-02**：已讀 [docs/external-judge-audit.md](docs/external-judge-audit.md)。文件已揭露結構檢查不證明語意正確，未發現需另列的錯誤前提。
- **T-20261025-02**：已讀驗證器與測試。野心範本檢查只確認標題、勾選數及前後對照存在，無法辨識四問錯置；結構通過不能替完成紀錄背書。本次未重跑測試。

下一步由整合者修正範本與完成紀錄，再針對差異複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "T-20261024-01 完成紀錄宣稱範本已涵蓋深度四問。",
      "problem": "範本面向二及改寫案例使用另一組問題，並非筆記正確轉述的原文四問；完成紀錄與產出不符，會誤導後續派工。",
      "evidence": "templates/ambition-prompt-checklist.md（面向二、套用檢查表）；notes/2026-10-24-felix-rieseberg-how-to-be-more-ambitious.md（第1節、T-20261024-01）；https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/",
      "fix": "將範本及案例對齊原文四問；若保留現有問題，明標為本地延伸並更正任務完成紀錄。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261024-01",
      "file": "templates/ambition-prompt-checklist.md",
      "issue": "面向二及改寫案例將另一組問題稱為深度四問，未忠實落地原文方法。"
    },
    {
      "task": "T-20261025-02",
      "file": "tools/verify_compliance_and_matrix_docs.py",
      "issue": "verify_ambition_prompt_checklist 只驗結構，無法辨識四問錯置；其通過結果不能證明範本內容符合原文，對應測試亦未涵蓋此問題。"
    }
  ]
}
```
