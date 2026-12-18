# 獨立審查報告：2026-11-06-threads-facebook-post-income-claim-fact-check

- reviewer: codex/gpt-6.1-sol@01a2893d-3046-7de3-804b-67502c956895
- content_sha256: 1fe3de836836be5e0c5ab45842619ec63aac7f104fbe106da24d1f7a9cced9d1
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-18
- verdict: pass；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2893d-3046-7de3-804b-67502c956895

---
## 本次修改範圍

```diff
--- notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md
+++ notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md
@@ -1,6 +1,6 @@
 ---
 id: 2026-11-06-threads-facebook-post-income-claim-fact-check
-title: "Threads「臉書發文賺得比月薪多」貼文查核：作者自曝後台數據反證、複製貼上農場訊號與副業引流話術"
+title: "Threads「臉書發文賺得比月薪多」貼文查核：後台證據不足、複製貼上農場訊號與副業引流話術"
 source_url: "https://www.threads.com/@museta1023/post/DfV_eKhn4ZV"
 source_platform: "Threads (@museta1023)"
 author: "@museta1023"
@@ -21,12 +21,13 @@
   - side-hustle-scam-signal
   - rpm
 written_by: "legacy/unknown@pre-review; codex/gpt-6.2-sol@01a28185-6723-72b1-ba22-4163c5b04535"
-revised_at: "2026-12-17"
+revised_at: "2026-12-18"
+revised_by: "codex/gpt-6.1-sol@01a2893d-3046-7de3-804b-67502c956895"
 ---
 
 # Threads「臉書發文賺得比月薪多」貼文查核：後台證據不足、複製貼上農場訊號與副業引流話術
 
-> **2026-12-17 修正**：索引標題保留原版本；其中「數據反證」不是本篇修訂後的結論。目前證據不足以支持月收入宣稱，也不足以否定它。單篇收益不能代表帳號整月收入。
+> **2026-12-18 複審修正**：索引標題與正文統一為證據不足。目前證據不足以支持月收入宣稱，也不足以否定它。單篇收益不能代表帳號整月收入；[Meta 官方收益指標](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)以符合收益資格的瀏覽為分母，本篇的總瀏覽換算不可直接視為官方收益率。
 
 - **來源連結**：[Threads 貼文：@museta1023](https://www.threads.com/@museta1023/post/DfV_eKhn4ZV) ｜ [分享短網址](https://www.threads.com/share/_sWStvKhI)
 - **抓取時間**：2026-11-06（貼文 2026-11-05 發布；2026-11-16 重審時顯示 18 萬次瀏覽、1,268 讚、177 則留言）
@@ -75,7 +76,7 @@
     - 其餘新讀到的是「謝謝」「了解」「可以教一下嗎」這類。
 - **對分析的影響**：
   - 圖片數據逐項核對無誤，第 2 節的 RPM 換算不用改。表格原寫「新增追蹤」，圖上欄位是「追蹤人數」，已改。
-  - `luffy_yunn` 的 8 萬粉實測回報補進第 2 節，作為「比月薪多」不成立的第二個佐證。
+  - `luffy_yunn` 自述 8 萬粉絲、月入難破一萬，補進第 2 節；僅為未獨立驗證的個人經驗轉述，不能作為否定其他帳號月收入的佐證。
   - `yueyuknows` 的觀察與第 4 節「非原創內容會被限制收益」同方向，已補進第 3 節。
   - 第 3 節原引的「也沒那麼多其實」這則留言，重審時未登入頁面看不到，改寫成目前讀得到的留言。
   - 互動數更新為重審當下的數字。結論（不衍生任務）不變。
```

結論：**pass**。前次退修的 1 項 Blocking 已修正；僅修改指定筆記，未改作者、任務狀態，未 commit／push。

1. **source：不在本次範圍。** 未讀圖片與留言，保留作者聲明 `full`。
2. **facts：通過。** [Meta 官方說明](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)確認收益率分母為符合收益資格的瀏覽；筆記已區分總瀏覽換算與官方指標。
3. **evidence：修正後通過。** 指定筆記第 3、29、78 行已統一為「證據不足」；他人收入自述明列未獨立驗證，不能否定作者月收入。
4. **task_impact：通過。** 筆記為 `archived`，無任務 ID，且明載不衍生待辦，沒有產出檔須追查。

審前內容雜湊符合派工值。修後內容雜湊：`be71d438906e6fcbf19b9b684bce5165f3d9dc2f3cab3bb6d9e4be0852d9f265`。聚焦檢查通過；後續由管線補修訂身分、綁定雜湊並驗證入帳。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "索引標題稱「作者自曝後台數據反證」，第0節將其他帳號自述作為「比月薪多」不成立的佐證。",
      "problem": "單篇收益與他人經驗不足以否定帳號整月收入，與正文證據不足的結論矛盾。",
      "evidence": "notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md:3、29、78、123-125；https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/",
      "fix": "標題改為後台證據不足，開頭統一結論並附Meta官方收益指標來源；他人自述限定為未獨立驗證的個人經驗，不作否定月收入的佐證。",
      "fixed": true
    }
  ],
  "task_impact": []
}
```
