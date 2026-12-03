# 獨立審查報告：2026-11-14-will-baoge-howtolivebetter-taiwan-edition-life-guide-restored

- reviewer: codex/gpt-6.1-sol@01a23c2c-9f37-7790-9c5b-38f7061a1fd3
- content_sha256: b825622d16f0911a91f9e96b7d1195abc7830235b9c69702f23f35eb46494a9b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c2c-9f37-7790-9c5b-38f7061a1fd3

---
結論：`changes_requested`，共 **4 處更正**。未修改任何檔案；內容雜湊與指定值一致。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Facebook 圖片與留言，保留作者的 `full` 聲明。涉及留言內容的主張，需 Chrome 道補讀。

2. **事實查核：需更正。**  
   以台灣版歷史 commit `5f9301639680acb6723131e2e071501c96c9986b` 比對，確認當時為 772 條、書籍與程式分別使用 CC BY 4.0／MIT，且明載尚未逐條核完。四處問題詳列於下方 findings。歷史星數、fork 數與「24 個 Issue／PR 全數關閉」未取得完整當日快照，不另判錯。

3. **證據分級：需更正。**  
   倉庫結構、skill 規則及轉換設定有一手原始碼支持；留言內容屬作者整理的二手資訊；「停用 push 即保證不誤開 PR」則是超出設定能力的推論。來源規範也不能省略原創新聞報導的例外。

4. **已完成任務產出：無。**  
   本篇為 `archived`，沒有任務 ID、任務勾選項目或對應產出檔，`task_impact` 為空。下一步由整合者修正四處後送再審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "核心事實將引用來源限為期刊論文與官方文件。",
      "problem": "同日 README 明列少數案件可引用署名原創新聞；CLAUDE.md 也規定五項收錄條件。筆記後段有提到例外，摘要卻寫成沒有例外。",
      "evidence": "https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/README.md",
      "fix": "改為主要引用期刊論文與官方文件，少數案件依規則收錄署名原創新聞並附存檔。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節與技術架構將自動檢查限為電話及地域說明。",
      "problem": "當時的 locale checker 已檢查大陸審限、跨省就醫、ICP、公積金等特定制度殘句，也檢查 skill 必備說明；book workflow 另有引用、統計等檢查。這些仍不等於逐條事實查核，但不能描述為只有兩類檢查。",
      "evidence": "https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/tools/check-zh-tw-locale.mjs ; https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/.github/workflows/book.yml",
      "fix": "說明自動檢查涵蓋電話、地域說明、部分制度殘句及結構一致性；法規與制度是否正確仍須人工核對。"
    },
    {
      "kind": "evidence",
      "claim": "本地安全配置被描述為足以保證任何變更或 PR 都不會誤送上游。",
      "problem": "本機確實將兩個 upstream 的 push URL 設為 DISABLE，但它只限制經這些 remote 名稱進行的 Git 推送。GitHub CLI 可另選 PR 目標倉庫，這項設定不能提供筆記宣稱的絕對保證。",
      "evidence": "C:/GitHub/HowToLiveBetter/.git/config ; https://git-scm.com/docs/git-remote ; https://cli.github.com/manual/gh_pr_create",
      "fix": "改為可阻止經指定 upstream remote 的一般推送；PR 仍須明寫 --repo SanHsien/HowToLiveBetter 並核對建立後 URL。"
    },
    {
      "kind": "fact",
      "claim": "處置段將 clone 後可直接引用的本地正文位置寫成 references/book/。",
      "problem": "一般 clone 的正文位於倉庫根目錄 book/。references/book/ 是建置離線 skill 壓縮包後的配置；本機原始 skill 目錄也沒有該資料夾。前面的取得正文表分得正確，處置段卻混用了兩者。",
      "evidence": "https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/skills/life-decision-guide/README.md",
      "fix": "本地 clone 改指 C:/GitHub/HowToLiveBetter/book/；若要使用 references/book/，先建置並解開離線 skill 包。"
    }
  ],
  "task_impact": []
}
```
