# 獨立審查報告：2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval

- reviewer: codex/gpt-6.1-sol@01a222ca-08d3-7380-bd0e-3621d26b0e84
- content_sha256: fb9a6854b88283d35a0b14fa51174a387c577b41fef7018fe9bd9bbee55020f4
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-28
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a222ca-08d3-7380-bd0e-3621d26b0e84

---
結論：`changes_requested`，共 2 處更正。筆記內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度（source）**

   YouTube 原頁讀取受限，未能獨立觀看影片、截圖與留言。貼文留言計數未知，實讀留言 0 則、作者圖片 0 張。本次移除 `source` 範圍，保留作者的 `full` 聲明，不因存取失敗列更正。

2. **事實查核（facts）**

   官方資料確認：
   
   - Blender 文字編輯器可用 `Alt+P` 執行 Python。[Blender 官方手冊](https://docs.blender.org/manual/en/2.83/editors/text_editor.html)
   - Edimakor 音樂影片功能要求含人聲音訊，長度為 10–180 秒，最多七張角色圖，並區分敘事與演唱模式。[Edimakor 官方說明](https://edimakor.hitpaw.com/video-editing-tips/halloween-music-video-maker.html)
   - Edimakor 確有多模型影片生成整合。[官方功能頁](https://edimakor.hitpaw.com/features/ai-video-generator.html)

   發布日期、觀看數、台幣促銷價、點數換算與片中模型選項未取得足夠證據，不宣稱已核實，也不據此判錯。

3. **證據分級（evidence）**

   - **更正 1：耗時推論過強。** 第 2 節由生成等待時間推導整套流程遠超三分鐘，但沒有端到端計時。筆記自己的流程圖又把 Blender 控片與歌曲生成 MV 分為兩條路徑，不能直接把 Blender 除錯時間算進歌曲 MV 的必要耗時。應改為：依筆記轉述，生成等待約三至五分鐘；完整製作耗時未量測，標題適用範圍仍待核對。出處：`notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md:64–87`。
   - **更正 2：單次示範被推廣為通用效果。** 第 3 節把灰盒影片加角色圖描述成能直接控制鏡頭與時間軸，但第 2 節已承認沒有對照實驗；也未列其他模型的輸入契約與重現結果。應標為待驗證的移植方向，限定模型必須支援影片與圖片共同參考，效果仍需測試。出處：同筆記第 2、3 節；[Edimakor 官方功能頁](https://edimakor.hitpaw.com/features/ai-video-generator.html)只能確認功能整合，不能證明跨模型效果。

4. **任務影響（task_impact）**

   唯一任務 `T-20261127-01` 尚未完成，沒有已完成產出受影響。其預定文件為 `docs/3d-gui-agent-control-bridge.md`；整合時應採用上述「待驗證方向」措辭，避免將影片示範寫成本機已實測結果。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第2節斷言完整流程耗時遠超三分鐘，並納入 Blender 腳本除錯時間。",
      "problem": "沒有端到端計時；筆記流程圖將 Blender 控片與歌曲生成 MV 分為兩條路徑，未證明 Blender 是歌曲 MV 的必要步驟。",
      "evidence": "notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md，第1節 How 流程圖及第2節 Evidence、Reasoning",
      "fix": "改為依筆記轉述生成等待約三至五分鐘，完整製作耗時未量測；核對標題適用範圍後再評價。"
    },
    {
      "kind": "evidence",
      "claim": "第3節將灰盒影片與角色資料卡雙輸入描述為可直接控制鏡頭運動與時間軸，並可移植至其他工作流。",
      "problem": "筆記承認只有單次展示且無對照實驗，也未提供替代模型的輸入契約與重現證據，結論超出證據範圍。",
      "evidence": "notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md，第2節及第3節；https://edimakor.hitpaw.com/features/ai-video-generator.html",
      "fix": "標為待驗證的移植方向；限定支援影片與圖片共同參考的模型，並將控片效果留待實測。"
    }
  ],
  "task_impact": []
}
```
