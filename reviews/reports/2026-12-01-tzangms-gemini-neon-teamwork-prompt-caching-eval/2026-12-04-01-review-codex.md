# 獨立審查報告：2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval

- reviewer: codex/gpt-6.1-sol@01a2400f-b97f-7e73-9c71-0f91ce0579fd
- content_sha256: 1718efb8fcb5fef47044441f96966a079d401cf6feee1ac1791b26dbe7949e75
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2400f-b97f-7e73-9c71-0f91ce0579fd

---
結論：`changes_requested`，共 3 處更正。內容雜湊與指定值一致；全程唯讀，未修改檔案。

目前工作樹未找到本篇既有審查紀錄或退修報告。筆記標示修訂日為 2026-12-01；Git 歷史因物件讀取權限不足而無法核對，不能確認最近修訂改了哪些內容。

1. **原始資料讀完度：不在本次範圍。**  
   未實際讀取 Facebook 正文、作者圖片與留言。沿用作者聲明 `partial`；社群引述與圖表轉錄是否準確，需 Chrome 道補讀。

2. **事實查核：名稱與算術核對通過，額度結論需修。**  
   官方文件可確認 [Gemini 4 Neon](https://aistudio.google.com/docs/models)、[Claude 模型與快取機制](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)，以及 `/swarm`、`/teamwork` 功能存在。表內六筆相對降幅與四筆百分點增幅計算一致；這只確認算術，未確認原始量測。

3. **證據分級：以下 3 處需更正。**
   - **F1：指標被寫成診斷與品質保證。** 筆記第 72 行從彙總命中率推到能定位失效原因、確保品質未退化，但未提供逐請求紀錄、指標定義、樣本數或評分規則。官方說明的是相同輸入下快取不改變輸出，不能證明本次縮減提示內容後品質不變。應改為待驗證的觀測建議。[出處：Claude 快取文件](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)；筆記第 49～61、72 行。
   - **F2：一天耗盡被推成週額度耗盡。** 筆記所整理的留言未交代耗盡的是五小時額度、週額度或其他額度，卻在第 73、83 行指定為週額度。官方明列五小時與每週限制，不能互換。應保留為社群耗額警訊，註明週期未確認，需 Chrome 道補讀。[出處：官方方案文件](https://antigravity.google/docs/plans/)；筆記第 64～66、73、83 行。
   - **F3：社群建議被升格為預設路由。** 第 73 行把 `/swarm` 設為多數場景的預設，但官方建議日常程式工作先用單一 agent；工作能拆成獨立部分時才用 `/swarm`，且它也會加速耗額。應區分社群偏好、官方用途與本機政策。[出處：官方模式選擇指南](https://antigravity.google/docs/swarm/#choose-between-swarm-teamwork-boost-and-subagents)。

4. **任務影響：沒有已完成任務產出受影響。**  
   唯一任務 `T-20261201-02` 尚未勾選；已讀取 `docs/model-burn-rate-routing-matrix.md`，未找到本任務的新增內容，也未見驗收證據。整合者應先修正上述前提，再更新文件與驗收。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 72 行將彙總指標視為失效診斷與品質保證",
      "problem": "未提供指標定義、逐請求紀錄、樣本數與評分規則；無法由彙總命中率及單次評分推得原因已定位或品質未退化。",
      "evidence": "notes/2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval.md:49-72；https://platform.claude.com/docs/en/build-with-claude/prompt-caching",
      "fix": "改為可協助觀測的候選指標；品質結論限於作者自述的未知測試集，不宣稱保證。"
    },
    {
      "kind": "evidence",
      "claim": "第 73、83 行指定單日耗盡的是週額度",
      "problem": "筆記所列留言未交代額度週期；官方存在五小時與每週限制，現有證據不足以指定為週額度。",
      "evidence": "notes/2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval.md:64-83；https://antigravity.google/docs/plans/",
      "fix": "改為社群回報一天耗盡可用額度，週期未確認；需 Chrome 道補讀，取得明確證據後再判定。"
    },
    {
      "kind": "evidence",
      "claim": "第 73 行把 swarm 設為多數場景的預設",
      "problem": "社群偏好不足以支持通用預設；官方建議日常工作先用單一 agent，能拆分的廣泛任務才選 swarm，並提醒其耗額較快。",
      "evidence": "notes/2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval.md:73；https://antigravity.google/docs/swarm/#choose-between-swarm-teamwork-boost-and-subagents",
      "fix": "分開標示社群建議與官方用途；單一 agent 為日常起點，swarm 用於可拆分工作，teamwork 用於長時間、多里程碑專案。"
    }
  ],
  "task_impact": []
}
```
