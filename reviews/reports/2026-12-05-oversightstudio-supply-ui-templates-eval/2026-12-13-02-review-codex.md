# 獨立審查報告：2026-12-05-oversightstudio-supply-ui-templates-eval

- reviewer: codex/gpt-6.1-sol@01a26b43-e5bb-7ff0-b165-39b844a46dd2
- content_sha256: 528adf112c62b87229e13fb4352d78167af253332038c3fe4751dbc5233eb357
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-12-13
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a26b43-e5bb-7ff0-b165-39b844a46dd2

---
結論：`changes_requested`。完成 facts、evidence 補審，發現 1 項核心分類錯誤；未修改檔案。

筆記內容雜湊與指定值一致。前次報告沒有退修項目，但 facts、evidence 因限額未完成，本次補足。

1. **原始資料讀完度：不在本次範圍。** 未讀作者圖片與留言；`source_review` 保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：完成。**
   - 官方確認有 300 個單檔 `.tsx` React 元件，30 個可免費複製但需帳號，全套方案為每月 US$39。[元件頁](https://supply.madebyoversight.com/components)
   - Shipframe 確為 App Store／Google Play 截圖製作工具。[官方網站](https://getshipframe.com/)
   - Lucide 官方目前列出 2,184 個 SVG 圖示，支持筆記「1,500+」說法；主授權為 ISC，沿用 Feather 的部分另有 MIT 聲明。[首頁](https://lucide.dev/)、[授權頁](https://lucide.dev/license)
   - **Blocking：筆記把整個模板庫稱為「170+ Claude 網站模板」。** 官方目前分列 196 個模板與 22 個 AI-ready 模板，並明示 AI 提示詞僅提供給 AI-ready 模板。不能把模板總數直接當成 Claude 可用數量。未取得分析日快照，因此不斷言當時的確切數字，但筆記的分類缺乏一手支持。[模板列表](https://supply.madebyoversight.com/?collection=all)、[方案說明](https://supply.madebyoversight.com/pricing)

3. **證據分級：完成。**
   - **一手已確認：** 元件數量、免費限制、方案價格、Shipframe 用途與 Lucide 授權。
   - **二手轉述：** Threads 互動數字與留言內容，本次未重新確認。
   - **推算／未查證：** 商業導流動機、本機已有「完整」設計體系及無須訂閱，屬作者評估。建議明寫為判斷；屬 minor，不另列 findings。官方另有 41 個免費 sections，「僅 30 個免費」應限定為 React 元件。[Sections 頁](https://supply.madebyoversight.com/sections)

4. **已完成任務的產出檔：不在本次範圍。** 沿用前次結果，不重審；本次 `task_impact` 留空。

下一步：整合者區分模板總數與 AI-ready 數量，補來源及查核日期，再聚焦複審該項。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "170+ Claude 網站模板",
      "problem": "把模板總數直接當成 Claude 可用模板數量。官方目前分列 196 個模板與 22 個 AI-ready 模板，方案說明限定 AI 提示詞只提供給 AI-ready 模板；分析日的對應數量未取得歷史證據。",
      "evidence": "https://supply.madebyoversight.com/?collection=all ; https://supply.madebyoversight.com/pricing",
      "fix": "改為商業網站模板庫，僅部分標示 AI-ready 並提供 AI 提示詞；若保留 170+，須附分析日一手證據，且區分模板總數與 Claude 可用數量。"
    }
  ],
  "task_impact": []
}
```
