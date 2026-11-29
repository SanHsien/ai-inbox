# 獨立審查報告：2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap

- reviewer: codex/gpt-6.1-sol@01a22654-fff1-7171-bdd3-c635c32370b5
- content_sha256: b85787befa0852cfe8cc832d29b0f5fe54bac7c30846d57e406860938661b30f
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22654-fff1-7171-bdd3-c635c32370b5

---
結論：`changes_requested`，共 3 處證據表述需更正。未修改任何檔案。

1. **原始資料讀完度（source）**

   未完成。筆記未提供原文連結；本次搜尋與官方 repo 讀取遭帳號額度限制，未取得外部內容。圖片讀取 0 張、留言讀取 0 則，貼文留言總數未知。

   保留作者的 `partial`，不因本次讀不到而列更正；結果範圍移除 `source`，原文及留言需另行補審。

2. **事實查核（facts）**

   未完成，結果範圍移除 `facts`。工具功能、CRAP 公式、實驗數字、Levelsio 發言日期及 YC／QM 關係，均未取得一手來源核對。本報告不判定它們為假。

3. **證據分級（evidence）**

   完成，發現 3 處。位置均在[受審筆記](notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md)。

   - **F1：實驗數字與品質結果寫成已確認事實。** 第 0～2 節反覆採用耗時、模型相同、CRAP 結果及品質全面勝出的說法，但來源只有未附原文的轉述。應統一標為「二手轉述，未獨立核實」，品質比較另需評分方法與實驗產物。
   - **F2：對照條件同時改變，卻歸因於編排。** 第 1～2 節把結果歸因於角色切分與上下文割裂；筆記自己記載 Gherkin、提示詞及 CRAP 門檻也一起改變，因此無法分離各項影響。應改成「可能解釋」，刪除已驗證因果的語氣。
   - **F3：Levelsio 發言與延伸論點缺少出處。** 第 0～1 節將發言日期、對 Uncle Bob 實驗的承接關係、模型廠商吸收 harness 的預測，以及 YC／QM 關係連寫，未附對應來源。應分別補來源；查不到就標未查證，不能把筆記作者的推論歸給 Levelsio。

4. **已完成任務產出（task_impact）**

   完成。第 4 節明列無待辦，沒有任務 ID、已完成任務或需追查的產出檔。下一步是修正上述證據語氣，再補原文與官方來源查核。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 3,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0～2 節的實驗耗時、相同 Grok 模型、CRAP 結果與品質全面勝出敘述。",
      "problem": "只有未附原文的二手轉述，卻反覆以已確認結果表述；本次無法查證數字及品質比較。",
      "evidence": "notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md，第 0～2 節及 source_url",
      "fix": "統一標為二手轉述、未獨立核實；補原始實驗連結、模型版本、產物與品質評分方法。"
    },
    {
      "kind": "evidence",
      "claim": "第 1～2 節將耗時與品質差異歸因於多角色交接造成上下文割裂。",
      "problem": "依筆記自身敘述，編排方式、Gherkin、提示詞及 CRAP 門檻同時改變，不能據此分離編排的因果影響。",
      "evidence": "notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md，第 1 節 What、Why 與第 2 節 Reasoning",
      "fix": "改列可能解釋，說明對照條件不一致；移除宣稱已驗證編排造成損耗的語氣。"
    },
    {
      "kind": "evidence",
      "claim": "第 0～1 節的 Levelsio 發言日期、承接 Uncle Bob 實驗的關係、harness 吸收論及 YC／QM 敘述。",
      "problem": "各項說法沒有對應來源，無法查證哪些是本人發言、哪些是筆記作者延伸。",
      "evidence": "notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md，第 0 節 Pieter Levels 與第 1 節巨觀推論",
      "fix": "分別補發言永久連結及 YC／QM 官方來源；缺證部分標未查證，作者延伸推論另行標示。"
    }
  ],
  "task_impact": []
}
```
