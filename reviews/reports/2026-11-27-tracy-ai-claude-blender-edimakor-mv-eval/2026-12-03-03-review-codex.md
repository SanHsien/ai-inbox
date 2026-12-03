# 獨立審查報告：2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval

- reviewer: codex/gpt-6.1-sol@01a23c3d-8873-7e10-9760-6e79382e6f83
- content_sha256: b536042a5faa4f5eeea44b20ed1d6202ff22b096414b575fe5a8587f3694a0d8
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c3d-8873-7e10-9760-6e79382e6f83

---
結論：`changes_requested`，1 處證據分級需修正。內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度（source）**

   [原影片](https://www.youtube.com/watch?v=KEPovpoio9U)無法讀取，未取得逐字稿、影片畫面與留言；平台留言計數亦無法確認。本次移除 `source` 範圍，保留作者的 `full` 聲明，不因存取限制列更正。

2. **事實查核（facts）**

   - 官網確認 MV 支援 10–180 秒含人聲音訊、四種音訊格式、最多 7 張圖片、五種比例與最高 1080p，與筆記一致。[官方介面](https://app.edimakor.ai/jp/studio/ai-music-video-generator)
   - 官方購買頁確認永久版為一台電腦、10,000 點，並列出轉影片最多 63 次、Auto-Pick 最多 667 次；線上方案另有續訂條款。[官方方案](https://edimakor.hitpaw.com/buy-video-editor.html?linksource=header)
   - Blender 官方手冊確認可用 `Alt-P` 執行 Python 腳本。[官方手冊](https://docs.blender.org/manual/en/3.6/editors/text_editor.html)
   - 影片發布日期、台幣歷史價格、畫面中的模型版本與等待時間，本次無法獨立確認；不以現行價格反推歷史記錄有誤。

3. **證據分級（evidence）**

   **更正 1：第 3 節的替代能力寫得過度確定。**  
   筆記將既有 API／開源／本機工作流能取代 Edimakor 功能寫成定論，但同節也承認雙輸入契約與鏡頭控制效果尚待實測，未提供替代工具、功能對照或驗收紀錄。

   出處：`notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md:101`、`:104`。建議改為「推算／待驗證的替代方向」；不採購的決策可以保留。

   官方輸入限制與方案資訊屬一手確認；影片效果與耗時目前僅能視為筆記轉述；跨工具移植與功能替代屬推算。

4. **任務影響（task_impact）**

   本篇只有 `T-20261127-01`，狀態為「不做」，沒有已完成任務，因此沒有須追查的完成產出，`task_impact` 為空。

下一步：整合者修正替代能力的證據語氣；影片與留言另派可讀取來源的審查者補審。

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
      "claim": "第3節不採納段落斷言既有獨立模型API或開源／本機工作流可取代Edimakor功能",
      "problem": "未提供替代工具、功能對照或驗收證據；同節又明列其他模型／API的雙輸入契約與鏡頭控制效果尚待實測，替代能力應列為推算。",
      "evidence": "notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md:101; notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md:104",
      "fix": "保留不採購決策，將功能替代改標為推算／待驗證；若要維持確定語氣，補具名替代工具、官方輸入契約與實測證據。"
    }
  ],
  "task_impact": []
}
```
