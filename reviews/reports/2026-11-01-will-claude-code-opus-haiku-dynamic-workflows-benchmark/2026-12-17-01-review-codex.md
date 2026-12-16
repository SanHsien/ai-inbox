# 獨立審查報告：2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark

- reviewer: codex/gpt-6.1-sol@01a28076-245c-7d01-b285-f7adec60a9a3
- content_sha256: bc178529130fc48c564a585d58f8773e1e1bcbac33e93aa6648c070af49be845
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a28076-245c-7d01-b285-f7adec60a9a3

---
結論：`changes_requested`，共 3 項 blocking。已完成 `facts`、`evidence`、`task_impact` 審查；內容雜湊符合指定值，全程未修改檔案。

1. **原始資料讀完度：不在本次範圍。**  
   不查 Facebook 圖片及留言；`source_review` 沿用作者的 `unavailable`。

2. **事實查核：兩項設定錯誤須修正。**

   - **子代理設定方式缺乏官方依據。** 第 2.3 節雖已警告範例屬推測，後續步驟仍宣稱參數能強制指定模型。官方設定表未列該組鍵名，CLI 文件也未列該參數。應改用官方記載的子代理 `model` 欄位或環境變數，並說明優先順序。[設定表](https://code.claude.com/docs/en/settings-reference)、[CLI 文件](https://code.claude.com/docs/en/cli-reference)、[子代理模型設定](https://code.claude.com/docs/en/sub-agents#choose-a-model)。
   - **`high` 不等於 `ultracode`。** 前者是推理深度，後者是動態工作流編排開關；設定 `effortLevel: "high"` 不會因此啟用 ultracode。這會直接誤導配置。[官方模型設定](https://code.claude.com/docs/en/model-config#adjust-effort-level)。

   Opus 5.5、Haiku 5.5 與動態工作流均有官方文件，不能判為虛構功能。[模型清單](https://platform.claude.com/docs/en/models/overview)、[工作流文件](https://code.claude.com/docs/en/workflows)。

3. **證據分級：一項核心推論須修正。**

   - **一手確認：** 工作流由 JavaScript 編排，執行環境與主對話分離，中間結果保留在腳本變數。[官方架構說明](https://code.claude.com/docs/en/workflows#how-a-workflow-runs)。
   - **筆記轉述、未獨立確認：** 283 個代理、7 小時、週額度不到 10%、速度優於 GPT-6-Luna。
   - **Blocking：** 第 5 節將這些未完成任務的自述，升格成數百代理並行及可靠生產能力的證明。累計啟動數不能證明同時執行數，更沒有完成品質證據。官方亦分別定義並行限制與每次執行的累計呼叫上限。[官方限制](https://code.claude.com/docs/en/workflows#behavior-and-limits)。應改成單次經驗轉述，撤除已證實可靠生產的結論。

   Minor：Haiku 5.5 的發布日期可精確改為 2026-10-07；不因此退修。[官方日期](https://platform.claude.com/docs/en/models/haiku-5-5/overview)。

4. **任務影響：已審完，無已完成產出受影響。**

   - `T-20261101-04`：不做；`docs/claude-code-dynamic-workflows-guide.md` 不存在。
   - `T-20261101-05`：不做；評估器與對應測試檔均不存在。
   - `T-20261101-06`：不做；`templates/claude-dynamic-workflows-config.json` 不存在。

下一步由整合者修正下列三項；既有來源限制註記可保留。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2.3 節將推測的子代理模型參數與設定鍵列為可強制生效的操作步驟。",
      "problem": "官方設定表未列 subagentModel、features.dynamicWorkflows、maxConcurrentSubagents、maxTotalSubagents，CLI 文件未列 --subagent-model；段首警告沒有消除後續操作說明的錯誤前提。",
      "evidence": "https://code.claude.com/docs/en/settings-reference ; https://code.claude.com/docs/en/cli-reference ; https://code.claude.com/docs/en/sub-agents#choose-a-model",
      "fix": "撤除推測配置的操作指示，改寫為官方支援的子代理 model 欄位或 CLAUDE_CODE_SUBAGENT_MODEL，並交代覆寫優先順序及強制套用的限制。"
    },
    {
      "kind": "fact",
      "claim": "第 2.3 節將 high 推理深度與 UltraCode 模式視為等價設定。",
      "problem": "high 是推理深度；ultracode 是獨立的工作流編排開關。effortLevel 設為 high 不會自動啟用 ultracode。",
      "evidence": "https://code.claude.com/docs/en/model-config#adjust-effort-level ; https://code.claude.com/docs/en/settings-reference#ultracode",
      "fix": "分開說明 effortLevel 與 ultracode；需要自動工作流時使用官方記載的 ultracode 設定或指令。"
    },
    {
      "kind": "evidence",
      "claim": "第 5 節把單次未完成實測推導為數百代理並行，以及已達可靠生產能力。",
      "problem": "筆記第 0 節已承認沒有任務內容、完成結果及可重現資料。累計 283 個代理不能證明同時並行數，耗時與配額自述也不能證明產出可靠性。",
      "evidence": "notes/2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark.md 第 0、1、5 節 ; https://code.claude.com/docs/en/workflows#behavior-and-limits",
      "fix": "改成筆記留存的單次經驗轉述；明寫並行峰值、完成品質與可重現性未查證，撤除已證實可靠生產能力的結論。"
    }
  ],
  "task_impact": []
}
```
