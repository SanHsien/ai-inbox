# 獨立審查報告：2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline

- reviewer: codex/gpt-6.1-sol@01a280d1-7d05-7ca1-bc75-67cbdbf1db49
- content_sha256: f7202050c8878a508f4dd9923dad252a76901a6bb08521e91df8b7a7aa6cae66
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280d1-7d05-7ca1-bc75-67cbdbf1db49

---
結論：**changes_requested**。發現 2 項核心事實問題，另有 1 項完成產出需整合者處理。未修改任何檔案；審查前後依 repo 演算法計算的內容雜湊均符合派工值。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言；`source_review` 依要求保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：完成，2 項 Blocking**

   - **Starter Story 過度概括**：第 1、2 節把案例庫描述為全面透明、均有從零到年入百萬的完整過程。創辦人僅表示幾乎所有訪談會分享營收，不能支持全部財務資料完整公開，也不能推成所有案例皆達百萬年收。[官方說明](https://www.starterstory.com/pat-walls)
   - **Justin Welsh 利益率與人力描述失準**：2025-06-07 本人自述利益率約 89%，並提到妻子、外包客服與合作伙伴協助；筆記未限定期間，寫成超過 90% 的營業利益率與單人維運。原文的 profit margin 也不能直接認定為會計上的營業利益率。[本人文章](https://justinwelsh.me/essays/my-10m-journey)

   Noah Kagan 的 48 小時取得三位付費客戶門檻有[官方依據](https://noahkagan.com/validate-a-business-idea/)；Justin 約 150 美元產品定價有[歷史本人文章支持](https://justinwelsh.me/essays/my-million-dollar-social-media-sales-funnel)，應保留日期。

3. **證據分級：完成**

   - **一手來源已確認**：上述 Noah 方法、Justin 歷史定價；沉浸式翻譯的[翻譯功能](https://immersivetranslate.com/en/)、Glasp 的[字幕與時間戳功能](https://glasp.co/posts/how-to-see-a-summary-of-a-youtube-video-with-glasp)、Litit 的[摘要功能](https://chromewebstore.google.com/detail/litit/hmngblikgamkhaffddjodjfbhligaclb)。
   - **二手來源**：網友 Artifact。筆記已明說未經查證，未拿來替數字背書，無須退修。
   - **推算／未查證**：Brett 每月固定服務價格與數位遊牧定位，本次未取得足夠一手證據；筆記已加未查證聲明，不因此新增 finding。萃取管線亦已標明為 repo 延伸設計。
   - 第 0 節的保留聲明有幫助，但仍應修正已查出問題的核心數字與全面性描述。

4. **任務影響：完成，只回報**

   - `T-20261031-28`、`T-20261031-29`：均標「不做」，沒有已完成產出須追查。
   - `T-20261031-30`：已讀完 `templates/solopreneur-48h-validation-canvas.md`。第 11、29、47–49 行把簽意向、留卡或預約導入列為開發放行依據；這些未付款行動不能等同 Noah 的三位付費客戶。整合者應區分「需求探索」與「付費驗證」，或明說是自行放寬的門檻。此項只列 `task_impact`，不計入更正數。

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
      "kind": "fact",
      "claim": "第 1、2 節：100% 透明公開",
      "problem": "官方只說幾乎所有訪談分享營收，不能支持全面公開財務資料，也不能把案例庫概括為全部從零達到百萬年收的完整紀錄。",
      "evidence": "https://www.starterstory.com/pat-walls",
      "fix": "改為創業者訪談案例庫，多數訪談提供營收自述；完整度與營收規模須逐案確認。案例數補上統計日期及來源。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節：超過 90% 營業利益率",
      "problem": "2025-06-07 本人自述利益率約 89%，並有妻子、外包客服與伙伴協助；筆記未限定期間，且把 profit margin 直接寫成營業利益率。",
      "evidence": "https://justinwelsh.me/essays/my-10m-journey",
      "fix": "補上日期及本人自述標籤，使用利益率約 89%；說明無員工但有外包與伙伴協助，避免推定會計口徑。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261031-30",
      "file": "templates/solopreneur-48h-validation-canvas.md",
      "issue": "第 11、29、47–49 行將未付款意向、留卡或預約列為放行依據，與 Noah 的三位實際付費客戶門檻不同。應區分探索與付費驗證，或標示為自行調整的規則。官方依據：https://noahkagan.com/validate-a-business-idea/"
    }
  ]
}
```
