# 獨立審查報告：2026-11-06-threads-facebook-post-income-claim-fact-check

- reviewer: codex/gpt-6.1-sol@01a2806e-88ac-7933-8864-f18715bd06bc
- content_sha256: 2b6f50a552a22e7cea15b59f2c4b0a017d430a0f092cfc1634c092e250a25a4b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2806e-88ac-7933-8864-f18715bd06bc

---
結論：`changes_requested`，有 2 項影響核心結論的證據推論錯誤。未修改任何檔案；依 repo 算法核對的內容雜湊與派工值一致。

1. **原始資料讀完度：不在本次範圍**

   原始 Threads 無法開啟，未查看作者圖片及留言。保留作者聲明 `full`，不將存取限制列為錯誤；圖片數填 0、留言數填 -1。

2. **事實查核：完成可讀資料的核心查核**

   - Meta 官方確認 Content Monetization 整合三項既有收益計畫，涵蓋影片、圖片與文字貼文。[官方公告](https://about.fb.com/news/2024/10/monetize-content-facebooks-new-streamlined-program/)
   - 官方說明仍採邀請制；後台填表是表達參與意願，不保證取得資格。收益依內容表現計算，官方費率指標以「符合收益資格的瀏覽」為分母。[官方說明](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)
   - 主要發布非原創內容可能被降低推薦或取消營利資格，筆記的大方向有官方支持。[原創政策說明](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
   - 按筆記提供的數字驗算：每千次總瀏覽約 US$0.0479；增加 7,816% 對應 79.16 倍，回推約 34,361 次平均瀏覽，算術成立。但圖片數值、收益統計期間、台灣支援資格與課程招生細節，本次未獨立確認。

3. **證據分級：2 項 Blocking**

   **第一項：單篇證據不足，被寫成收入宣稱已遭反證。**

   [筆記第 2、5 節](notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md)以單篇 US$130.33、其他帳號自述及推估流量，判定月收入宣稱不成立。單篇收入無法代表帳號整月所有內容收入；他人低收入也無法排除有人收入較高。發布日期本身亦不能證明收益統計涵蓋完整 14 個月。

   ```text
   單篇收益 -> 只能檢視該篇證據
   帳號月收入 -> 需要同月完整收益與統計期間
   ```

   應改為「目前提供的證據不足以支持月收入宣稱」，刪除已反證及只能歸因於倖存者偏差或隱藏分母的斷言。

   **第二項：假設同一費率的試算，被寫成實際平均收益。**

   [筆記第 0、2 節](notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md)由平均瀏覽套用該篇收益比例，得到每篇約 US$1.6。這需要各篇收益資格、內容類型及費率相同等假設，不能視為實際平均收益；Meta AI 的回答也不能補足這些證據。[官方收益指標說明](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/)

   應標為固定比例下的假設試算；約兩千萬瀏覽的估計同樣須附此限制，不能寫成普遍收益門檻。

4. **任務影響：已審完**

   筆記為 `archived`，第 5 節明載不衍生待辦，全文沒有任務 ID，因此沒有已完成任務或產出檔可追查，`task_impact` 為空。下一步由整合者修正上述兩項推論，再針對修改處複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "作者自己的截圖就反證了主張",
      "problem": "單篇收益與其他帳號的收入自述不足以否定帳號整月收入或有人收入超過月薪；發布日期也不足以確認收益涵蓋完整14個月。筆記把未獲支持的宣稱寫成已遭反證，影響核心結論。",
      "evidence": "notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md 第2、5節；https://about.fb.com/news/2024/10/monetize-content-facebooks-new-streamlined-program/",
      "fix": "改為目前提供的證據不足以支持月收入宣稱；移除已反證及只能是倖存者偏差或隱去分母的斷言。收益期間須有後台統計範圍佐證，否則列為未確認。"
    },
    {
      "kind": "evidence",
      "claim": "平均一篇約1.6美元",
      "problem": "由平均瀏覽量套用單篇收益比例，只能得到固定比例假設下的試算，不能確認實際平均收益。Meta官方費率以符合收益資格的瀏覽為分母；Meta AI回答不能證明各篇費率與收益資格相同。",
      "evidence": "notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md 第0、2節；https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/",
      "fix": "明標為假設其他貼文具有相同收益比例時的試算；區分每千次總瀏覽收益與官方合格瀏覽費率。兩千萬瀏覽估計須附相同假設，移除Meta AI回答作為支持結論的證據。"
    }
  ],
  "task_impact": []
}
```
