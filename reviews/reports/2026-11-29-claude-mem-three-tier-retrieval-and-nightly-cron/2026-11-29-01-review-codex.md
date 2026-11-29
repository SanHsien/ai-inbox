# 獨立審查報告：2026-11-29-claude-mem-three-tier-retrieval-and-nightly-cron

- reviewer: codex/gpt-6.1-sol@01a22675-7db3-7ac0-83e5-17e2b21a3daf
- content_sha256: e56da1442a4bf320697f83a0724b6f13819925c85f07916d6a075fe541ba6ab9
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 4；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22675-7db3-7ac0-83e5-17e2b21a3daf

---
結論：**changes_requested，共 4 處更正**。已完成 `facts`、`evidence`、`task_impact`；LINE 原訊息未提供，`source` 不列入已審範圍。未修改任何檔案，也未讀取本機記憶、設定或排程。

1. **原始資料讀完度**

   已讀筆記、審查 SOP 與提供的官方公開文件節錄。網路查證失敗，因此未獨立重開即時來源；LINE 圖片、留言總數均未知，實際讀到 0 張、0 則。保留作者的 `partial`，不因存取限制列更正。

2. **事實查核**

   - **檢索流程需更正**：官方流程如下，第二層是時間線脈絡，第三層是完整觀察紀錄，不能直接等同摘要與原始對話。

     ```text
     search → timeline → get_observations
     索引      時間線       完整觀察紀錄
     ```

     出處：[官方搜尋文件](https://docs.claude-mem.ai/usage/search-tools)。

   - **數字缺乏佐證**：節錄支持每筆索引約 50–100 tokens、完整觀察紀錄約 500–1,000 tokens；未支持筆記的 800、35,000、920。35,000 ÷ 920 約為 38，算術成立，但不能據此認定是官方實測壓縮成效。出處：[官方搜尋文件](https://docs.claude-mem.ai/usage/search-tools)。

   - **夜間 Cron 應標為替代構想**：README 描述 hooks 將活動交給本機 worker，再由另一個 agent 整理觀察及工作階段摘要；未支持每個 hook 都各自呼叫付費 API，也未證明單次夜間排程具有相同效果。出處：[官方 README](https://github.com/thedotmack/claude-mem#how-it-works)。

   - **分類來源需拆開**：官方搜尋文件區分觀察類型與概念標籤，不能把筆記列出的四項直接當成同一套官方分類。`gotcha`、`trade-off`、`problem-solution` 的正式定義與配色，在提供節錄中未確認。出處：[官方搜尋文件](https://docs.claude-mem.ai/usage/search-tools)。

   README 節錄支持 Apache-2.0 與 `<private>` 功能的官方宣告，但未查核過濾程式碼；不能延伸成全面隱私保證。星數、Vault-for-LLM 的即時狀態、LINE 日期及本機既有落實情況均未獨立確認，不判為錯誤。

3. **證據分級**

   - **一手文件節錄支持**：官方三步檢索、單筆 token 估值、worker 整理流程。
   - **二手轉述**：LINE 作者的設計建議；本次未取得原訊息。
   - **推算／未查證**：38 倍成效、五個付費 hooks 的成本前提、夜間替代效果、分類配色及本機落實程度。

   修訂時應明確分開官方功能、LINE 構想與作者對本機的設計建議。

4. **任務與產出影響**

   筆記已歸檔，沒有任務 ID 或已完成任務，故無產出檔可追查。下一步由整合者修正下列四處後再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "索引層→摘要層→原文層",
      "problem": "官方三步流程的第二層是時間線脈絡，第三層是完整觀察紀錄，不等於摘要與原始對話。",
      "evidence": "https://docs.claude-mem.ai/usage/search-tools",
      "fix": "改列 search、timeline、get_observations；另將摘要與原文分層標為設計延伸。"
    },
    {
      "kind": "evidence",
      "claim": "約38倍壓縮比",
      "problem": "提供的官方節錄未支持 800、35,000、920 tokens；算術比值不能當成官方實測成效，且完整檢索成本須包含時間線與選取紀錄。",
      "evidence": "https://docs.claude-mem.ai/usage/search-tools",
      "fix": "補上原始案例、版本與量測方式；無法補證時移除數字，或明標為未查證轉述。"
    },
    {
      "kind": "evidence",
      "claim": "夜間Cron替代付費Hook",
      "problem": "官方描述 hooks 交付活動給 worker，再由另一個 agent 整理；未證明五個 hooks 各自付費呼叫 API，也未證明夜間排程效果相同。",
      "evidence": "https://github.com/thedotmack/claude-mem#how-it-works",
      "fix": "標為筆記提出的替代構想；移除未佐證的付費呼叫前提，成本與效果保留待驗證。"
    },
    {
      "kind": "evidence",
      "claim": "四項細粒度語義分類",
      "problem": "筆記未區分官方觀察類型、概念標籤與自行設計的分類；提供節錄不足以確認四項名稱及配色都是官方規格。",
      "evidence": "https://docs.claude-mem.ai/usage/search-tools",
      "fix": "分列官方已確認類型與設計建議；其餘分類和配色須補官方定義，否則標為未查證轉述或自訂設計。"
    }
  ],
  "task_impact": []
}
```
