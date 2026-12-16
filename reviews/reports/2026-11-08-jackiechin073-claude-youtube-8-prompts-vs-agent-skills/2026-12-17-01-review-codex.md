# 獨立審查報告：2026-11-08-jackiechin073-claude-youtube-8-prompts-vs-agent-skills

- reviewer: codex/gpt-6.1-sol@01a28005-6c9c-7123-bbf3-a3130ea46d73
- content_sha256: e005c21db2daed73100c4dfac0d21366b0ab941ff58f09328afb46be5d32162a
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 5；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28005-6c9c-7123-bbf3-a3130ea46d73

---
結論：`changes_requested`。有 5 項影響工具能力與比較前提的問題；未修改任何檔案。

內容雜湊已在審查前後核對，均符合指定值：
`e005c21db2daed73100c4dfac0d21366b0ab941ff58f09328afb46be5d32162a`

1. **原始資料讀完度：不在本次範圍。** 未重新讀取 Threads 圖片與留言；沿用作者的 `source_review: full`，不重新認證其完整度。
2. **事實查核：發現 3 項工具描述錯誤。** 標題檢查器的公式與截斷設定、剪輯工具的輸入與門檻，以及知識庫篇數，均與來源不符，詳見下方 findings。
3. **證據分級：發現 2 項核心推論過度。** 語氣設定不能當作營利審核防線；也沒有實驗支持泛用提示詞必然產生低品質內容。AUC 數字則符合 [Instagram 專案作者的自述](https://github.com/Jakeschincariol/instagram-agent-skill#what-i-actually-measured-which-is-the-part-worth-reading)，筆記已註明未重現，可保留。
4. **任務影響：已審完，無受影響任務。** 筆記為 `archived`，沒有任務 ID、完成項目或 DoD 產出；第 4 節的跨篇收錄與工具連結不屬於本篇已完成任務。

另有兩點屬小幅補註，不另列退修：政策名稱已更新為非真實內容；留言提及的觀看時數門檻應補上時間窗與 Shorts 替代途徑。見 [營利政策](https://support.google.com/youtube/answer/1311392)及 [YPP 資格](https://support.google.com/youtube/answer/72851)。

下一步由整合者修正下列 5 項，再只覆核修改處。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 5,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2 節圖示將 21 種公式歸給 title.py；第 3 節描述其模擬 42–50 字元截斷。",
      "problem": "title.py 沒有公式分類功能；其 MOBILE、DESKTOP、HARD 常數分別為 40、60、100。21 種公式屬於 yt-script 的 hookscore.py 與 hooks.json。",
      "evidence": "https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-package/title.py ; https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-script/hookscore.py",
      "fix": "把公式分類移至開場鉤子工具；標題工具改寫為以 40 字元模擬手機截斷，並註明這是工具採用的估計值。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節將 retention.py 與 deadair.py 都列為留存 CSV 工具；第 3 節將剪輯門檻寫成 3 秒。",
      "problem": "retention.py 才讀取留存 CSV；deadair.py 讀取 SRT、VTT 或 Whisper JSON，預設以超過 0.45 秒的字幕間隔標記停頓，另用規則辨識填充詞與重講。它不是依 3 秒門檻判斷廢話，也不直接讀留存 CSV。",
      "evidence": "https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-edit/deadair.py ; https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-retention/retention.py",
      "fix": "分開描述留存分析與逐字稿剪輯；將停頓預設門檻改為 0.45 秒，可透過 --floor 設定，並保留人工判讀限制。"
    },
    {
      "kind": "fact",
      "claim": "第 3 節將 YouTube Brain 描述為 156 篇知識庫。",
      "problem": "專案 README 列的是 67 篇筆記與 156 筆來源，筆記將來源數誤寫為文章篇數。",
      "evidence": "https://github.com/AgriciDaniel/youtuber#whats-inside",
      "fix": "改為 67 篇附來源筆記、156 筆來源；附核對日期或固定版本，避免後續數量變動混淆。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節圖示把 voice.md 列為防止 YPP 判定重複自動化內容的防線。",
      "problem": "voice.md 是受眾、語氣、禁用詞與不可宣稱事項的文字設定，沒有營利合規驗證機制。YouTube 審查的是頻道與影片的原創性、實質差異及價值，不能由語氣設定推得審核保障。",
      "evidence": "https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/templates/voice.md ; https://support.google.com/youtube/answer/1311392",
      "fix": "改為協助維持個人口吻與避免無根據宣稱；移除防止 YPP 判定的能力主張，註明仍須依成片與頻道內容檢查政策。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.1 節斷言，大量選題要求會因生成空間與注意力限制，必然產生重疊、缺乏競爭力的內容。",
      "problem": "該節沒有提供模型版本、對照輸出或評估實驗。引用專案的 hook 測試只涉及短影音開頭評分，不能證明泛用提示詞必然失敗，也不能證明 Skill 整體較優。",
      "evidence": "notes/2026-11-08-jackiechin073-claude-youtube-8-prompts-vs-agent-skills.md（第 2.1 節）; https://github.com/Jakeschincariol/instagram-agent-skill#what-i-actually-measured-which-is-the-part-worth-reading",
      "fix": "將必然結果改為作者提出的風險假說，明示未做提示詞對照實驗；將工具對照限縮為可由程式碼確認的功能差異。"
    }
  ],
  "task_impact": []
}
```
