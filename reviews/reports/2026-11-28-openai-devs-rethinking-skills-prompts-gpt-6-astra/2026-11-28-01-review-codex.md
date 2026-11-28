# 獨立審查報告：2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra

- reviewer: codex/gpt-6.1-sol@01a222d9-2301-7eb2-ac46-1e626f7acac9
- content_sha256: 5e18f59b2a3f9d7deeddc3149a03a2bb3343411c71e75c84dafb577c29c397c2
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-28
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a222d9-2301-7eb2-ac46-1e626f7acac9

---
結論：`changes_requested`，共 2 處更正。內容雜湊符合指定值；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `partial`。X 原貼文回傳 403，未核實貼文時間、互動數與留言內容；需 Chrome 道補讀，不因此列為筆記錯誤。本次未檢視作者圖片，留言數填 `-1`。

2. **事實查核：1 處更正**

   官方頁面確認作者 Eric Provencher、發布日期 2026-09-11，以及精簡描述、漸進載入、情境式文件引用與事前定義完成標準等建議。[官方原文](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en)

   **F1：第 1 節將描述限制為「只寫何時使用」，超出原文。** 官方範例同時保留技能用途與觸發條件；重點是簡短、精準，並未禁止說明用途。建議改為「簡短交代用途及明確觸發條件」。[出處：Better skills](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en#better-skills)

3. **證據分級：1 處更正**

   - **一手來源已確認**：上述官方建議。模型行為比較屬官方實務觀察，文章未提供量化對照實驗。
   - **二手來源**：第 0 節三則留言是網友意見，不能證明跨模型行為；本次未重新讀取。
   - **推算／未查證**：第 2 節對 Flash 與較輕量模型的風險推論。

   **F2：第 2 節將移除指引會造成較輕量模型跳步或越界寫成確定結果。** 原文只提醒 Sol、Luna 與 Astra 可能需要不同指引，未討論 Flash，也未證明上述因果。建議標為「本庫風險評估，尚待跨模型實測」；保留安全閘門可作為本庫政策。[出處：Better skills](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en#better-skills)

4. **任務影響：已審完**

   - `T-20261128-01`：未完成；預定產出 `docs/cross-platform-skill-spec.md`。
   - `T-20261128-02`：未完成；預定產出 `docs/agent-memory-and-prompting-best-practices.md`。

   沒有已完成任務產出需回報。整合者修正上述兩處後再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節 Better skills：將 description 限制為只交代使用時機。",
      "problem": "官方要求描述簡短且觸發條件明確；官方正面範例仍包含技能用途，沒有要求只能寫使用時機。",
      "evidence": "https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en#better-skills",
      "fix": "改為簡短交代技能用途及明確觸發條件，避免過寬或互相衝突的描述。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節跨模型限制：移除步驟或安全確認會使較輕量模型跳步或越界，並將 Flash 納入討論。",
      "problem": "官方僅提醒不同模型可能需要不同指引，未討論 Flash，也未提供移除指引導致跳步或越界的實測；筆記將風險推論寫成確定結果。",
      "evidence": "https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en#better-skills",
      "fix": "將此段明標為本庫風險評估、尚待跨模型實測；保留硬安全閘門另列為本庫政策。"
    }
  ],
  "task_impact": []
}
```
