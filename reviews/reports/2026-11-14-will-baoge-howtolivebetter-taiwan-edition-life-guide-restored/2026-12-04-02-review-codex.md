# 獨立審查報告：2026-11-14-will-baoge-howtolivebetter-taiwan-edition-life-guide-restored

- reviewer: codex/gpt-6.1-sol@01a2418b-535c-7c92-8d98-ca89c7fc51d7
- content_sha256: 7f13716e9de299be1843ec91cf3571a2dce416888ee6eb8493506d5ed05a7a61
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2418b-535c-7c92-8d98-ca89c7fc51d7

---
結論：`changes_requested`，**1 處更正**。全程唯讀，未執行上游程式、未修改檔案。筆記雜湊與指定值一致。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Facebook 原文、圖片或留言；保留作者的 `source_review: full`。留言內容與數量需 Chrome 道另核。

2. **事實查核：仍需更正一處。**  
   比對本地 Git 保存的台灣版 commit `5f9301639680acb6723131e2e071501c96c9986b`（2026-11-17），確認當時為 772 條、書籍與程式分別採 CC BY 4.0／MIT，並明載尚未逐條核完。

   上輪四項退修已有對應修改：新聞來源例外、檢查涵蓋範圍、推送設定與 PR 的差別、本地正文位置。但筆記第 104 行仍把兩個 workflow 的權限與發布行為混寫：
   
   - `zh-tw-locale.yml`：僅檢查，不建置、不發布。
   - `book.yml`：建置四種電子書，要求 `contents: write`，非 PR 事件使用 `github.token` 發布。

   證據：[固定版本 book.yml](https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/.github/workflows/book.yml)，第 36、124–170 行；[實際 Release](https://github.com/doggy8088/HowToLiveBetter/releases/tag/epub-latest) 也顯示自動發布紀錄。固定版本網頁未能讀取，上述程式碼由本地 Git 物件核對。

3. **證據分級：已區分來源與限制。**  
   倉庫結構、授權、skill 規則及 workflow 有一手檔案支持；電話查核與修正紀錄可由 [Issue #1](https://github.com/doggy8088/HowToLiveBetter/issues/1)、[PR #2](https://github.com/doggy8088/HowToLiveBetter/pull/2) 確認。Facebook 留言整理本輪未獨立核實；歷史星數、fork 數及 24 個 Issue／PR 的當日完整快照無法查證，不據此判錯。未逐條驗證醫療、法律內容，不能由檢查腳本推定正確。

4. **任務與產出驗收：無適用項目。**  
   本篇為 `archived`，沒有任務 ID、已完成任務或指定產出檔，`task_impact` 為空。下一步由整合者修正 workflow 描述後再送審。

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
      "kind": "fact",
      "claim": "台灣化流程圖將兩個 workflow 都描述為僅檢查，且不建置、不發布、不用憑證。",
      "problem": "不建置、不發布、不用憑證僅適用於 zh-tw-locale.yml。固定版本的 book.yml 會建置 EPUB、PDF、離線 HTML 與 Anki，設定 contents: write，並在非 pull_request 事件以 github.token 發布至 epub-latest。",
      "evidence": "https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/.github/workflows/book.yml ; https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/.github/workflows/zh-tw-locale.yml ; 本地核對來源：C:/GitHub/HowToLiveBetter 的同一 commit Git 物件",
      "fix": "分開描述：locale workflow 僅檢查；book workflow 另做引用與統計檢查、電子書建置，並於非 PR 事件使用 GitHub token 發布。"
    }
  ],
  "task_impact": []
}
```
