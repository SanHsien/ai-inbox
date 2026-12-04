# 獨立審查報告：2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval

- reviewer: codex/gpt-6.1-sol@01a24033-4c46-7511-b6fc-c53f2648c207
- content_sha256: dcf61bf50243c1de3b3c4c5706bfef3c63b9df2132c265ff8321426be8e5e622
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24033-4c46-7511-b6fc-c53f2648c207

---
結論：`changes_requested`，1 處證據分級須更正。指定內容雜湊相符，審查期間未修改任何檔案。

1. **原始資料讀完度（source）**

   已讀提供的公開欄位、完整說明、字幕及 2 則留言。該次資料的留言計數為 2，實讀 2，皆為作者發布的下載連結與章節表，與筆記紀錄相符。觀看次數從筆記的 2,726 增至資料中的 2,729，屬不同時間快照，不列錯誤。

   未觀看影片畫面，未複核作者記錄的 11 張截圖，也未操作兩種留言排序。因此從結果排除 `source`，保留作者 `full` 聲明，不因本次存取限制列更正。[原影片](https://www.youtube.com/watch?v=KEPovpoio9U)

2. **事實查核（facts）**

   - 字幕確認：02:11–02:19 說明同時上傳建模影片與角色資料卡；03:46–03:48 宣稱 Wan 3.0 最長 30 秒；06:10–06:12 說明等待 3–5 分鐘。這些只能確認為影片作者說法，不能視為獨立效能驗證。[原影片](https://www.youtube.com/watch?v=KEPovpoio9U)
   - 官方介面確認音訊 10–180 秒、須含人聲、最多 7 張圖、五種比例及最高 1080p，與筆記一致。[官方介面](https://app.edimakor.ai/jp/studio/ai-music-video-generator)
   - 官方方案確認永久版含一台電腦授權、10,000 點；Auto-Pick 最多 667 次、文字／圖片轉影片最多 63 次，線上方案另列續訂條款。[官方購買頁](https://edimakor.hitpaw.com/buy-video-editor.html?linksource=header)
   - Blender 官方手冊確認 `Alt-P` 可執行 Python 腳本。[官方手冊](https://docs.blender.org/manual/en/2.83/editors/text_editor.html)

   台幣歷史報價、畫面模型標籤及實際成片效果未獨立複核；不以現行方案反推歷史紀錄有誤。

3. **證據分級（evidence）**

   最近退修的三項已修正：667 次的功能名稱、桌面與線上方案區分、替代能力改列推算／待驗證。

   **更正 1：分潤關係未獲證實。** 筆記第 62、104 行將下載導流直接定性為分潤。已讀資訊欄、字幕及留言只能確認推廣連結，未提供作者收取佣金的聲明；短網址目的地本次亦無法核實。這不表示沒有分潤，而是目前證據不足以確定。建議改為「含產品下載導流連結；是否涉及分潤未確認」。[原影片及說明](https://www.youtube.com/watch?v=KEPovpoio9U)

   證據層級應維持：官方功能與方案為一手確認；影片耗時與效果為作者示範／宣稱；跨工具替代及分潤關係為推算或未查證。

4. **任務影響（task_impact）**

   僅有 `T-20261127-01`，已關閉為「不做」，沒有已完成任務須驗收。已讀目標文件 `docs/3d-gui-agent-control-bridge.md`，未見本篇提議的灰盒雙輸入路徑增補，沒有本篇完成產出須回修。

下一步：整合者修正分潤措辭；影片畫面與完整來源審查另行補核。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 2,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第1節與第3節將產品下載導流定性為分潤關係。",
      "problem": "已讀公開說明、字幕及兩則作者留言可確認產品推廣與下載連結，但未取得作者佣金或分潤關係的一手證明；不能僅憑導流連結作確定判斷。",
      "evidence": "https://www.youtube.com/watch?v=KEPovpoio9U",
      "fix": "將第62、104行的分潤定論改為含產品下載導流連結，是否涉及分潤未確認；若保留定論，補作者揭露或可核實的關係證據。"
    }
  ],
  "task_impact": []
}
```
