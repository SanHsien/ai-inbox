# 獨立審查報告：2026-10-19-android-official-skills-google-coding-agent

- reviewer: codex/gpt-6.1-sol@01a281b2-b3fd-7db2-ae32-8ea582a25785
- content_sha256: ea3395935fe5427e68a3e27f84390b12a86ed05b17acd9126e7317e4aadbdac4
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a281b2-b3fd-7db2-ae32-8ea582a25785

---
結論：`changes_requested`，共 2 項 Blocking。未修改任何檔案。依 repo 的內容雜湊算法核對，結果與派工值一致。

1. **原始資料讀完度：不在本次範圍**

   沿用作者的 `partial`；未審社群圖片與留言，圖片數填 0、留言數填 -1。

2. **事實查核：需修正**

   - **F1：XML View 並未全面廢棄。** 第 1.1 節把 XML 描述成廢棄技術，容易導向全面移除 View。官方仍提供 XML、`findViewById` 的使用文件；官方遷移技能也要求漸進遷移、保留互通，只刪除沒有其他引用的資源。應改成「依需求遷移既有 XML」，移除全面禁用的前提。[官方 Layout 文件](https://developer.android.com/develop/ui/views/layout/declaring-layout)、[官方遷移技能](https://github.com/android/skills/blob/main/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/SKILL.md)。

   - **F2：工作流圖把指引誇大成自動強制能力。** 第 1.2 節將技能描述成會自動附帶 Lint 規則並禁止過時程式碼，但未提供對應實作來源。官方 README 說明的是供代理使用的指引，並要求人工複查；遷移技能要求建置、畫面比對與測試，沒有支持圖中的統一強制機制。應刪除該保證，或補上確實執行它的程式與驗證證據。[官方 README](https://github.com/android/skills#disclaimer)、[官方遷移技能](https://github.com/android/skills/blob/main/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/SKILL.md)。

   官方來源可確認專案歸屬、Apache-2.0 授權及安裝方式。歷史版本數量的 API 此次無法讀取，未將讀取失敗列為筆記錯誤。

3. **證據分級：需同步修正正文**

   官方 README／技能檔屬一手證據；社群轉述與原貼文日期推測不能取代官方功能規格。第 0 段及第 1.2 節末尾雖已補充限制，前面的圖與敘述仍保留錯誤前提；應直接修正文，避免讀者照圖實作。

4. **已完成任務產出：已審，僅回報**

   - `T-20261019-05`：
     - `docs/android-official-skills-anti-hallucination.md` 第 2.3 節仍要求全面移除 `findViewById`、`ViewBinding`。即使標為本 repo 延伸，也不能由 XML 已廢棄的前提支持。
     - `tools/verify_re_and_android_specs.py:287`、`:294` 把上述禁用要求納入驗證，會讓錯誤前提持續留在產出。
     - 手冊第 4 節仍把技能效果描述成確定性保證，應與官方要求複查的限制一致。
   - `T-20261019-06`：已讀 Windows 驗證報告。它記錄版本、技能列舉及專案建立，也揭露沙盒外殘留；未發現本次兩項錯誤前提直接影響這些紀錄。此次未重跑安裝，不能將歷史紀錄視為本次實測。

下一步由整合者修正文、手冊及驗證要求，再針對改動複審。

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
      "claim": "第 1.1 節將 XML View 描述成已廢棄技術。",
      "problem": "官方仍支援 XML View；官方遷移技能採單一版面漸進遷移並保留互通，不能據此全面禁用 View。",
      "evidence": "https://developer.android.com/develop/ui/views/layout/declaring-layout ; https://github.com/android/skills/blob/main/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/SKILL.md",
      "fix": "改為依需求漸進遷移既有 XML，保留仍被引用的 View、資源及互通程式碼，並同步修正產出中的全面禁用要求。"
    },
    {
      "kind": "evidence",
      "claim": "第 1.2 節工作流圖宣稱技能會自動附帶 Lint 規則並禁止過時程式碼。",
      "problem": "未提供對應的強制機制或實作證據；官方指引要求複查與驗證，不能據此宣稱整套技能具有自動保證。",
      "evidence": "https://github.com/android/skills#disclaimer ; https://github.com/android/skills/blob/main/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/SKILL.md",
      "fix": "改寫為代理依技能執行建置、測試與人工複查；若保留自動 Lint 主張，須補上對應程式、適用範圍及驗證證據。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261019-05",
      "file": "docs/android-official-skills-anti-hallucination.md",
      "issue": "第 2.3 節要求全面移除 findViewById 與 ViewBinding，延續 XML View 應全面淘汰的錯誤前提。"
    },
    {
      "task": "T-20261019-05",
      "file": "tools/verify_re_and_android_specs.py",
      "issue": "第 287 至 294 行把禁用 findViewById、ViewBinding 等要求納入驗證，會持續保留錯誤前提。"
    },
    {
      "task": "T-20261019-05",
      "file": "docs/android-official-skills-anti-hallucination.md",
      "issue": "第 4 節把技能效果描述成確定性保證，未保留官方要求複查結果的限制。"
    }
  ]
}
```
