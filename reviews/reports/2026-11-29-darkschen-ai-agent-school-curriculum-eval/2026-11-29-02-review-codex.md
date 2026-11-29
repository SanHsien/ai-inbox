# 獨立審查報告：2026-11-29-darkschen-ai-agent-school-curriculum-eval

- reviewer: codex/gpt-6.1-sol@01a22788-7915-7da1-874f-73b0bf91a827
- content_sha256: 119fc2c339f24c2de4144c612a8cc1418bd8515697c830bea0accfc91615cb49
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22788-7915-7da1-874f-73b0bf91a827

---
結論：`changes_requested`，剩 **1 處更正**。內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度（source）**

   網頁查證回報帳號額度鎖定，已停止重試。本次僅核對提供的五頁官方節錄，未取得原社群貼文、圖片、留言、完整課文及影片內容。

   因此移除 `source` 範圍，沿用作者的 `partial`。觀看圖片 0 張；留言計數未知，未讀取留言。這些存取限制不列為筆記錯誤。

2. **事實查核（facts）**

   已比對[前次退修報告](reviews/reports/2026-11-29-darkschen-ai-agent-school-curriculum-eval/2026-11-29-01-review-codex.md)、修訂差異與官方節錄：

   - **企劃書權限：已修正。** 已區分 L1 免費企劃書及 L2–L4 付費下載，保留兩頁提示落差與未登入限制。[定價](https://agentschool.lifecheatslab.com/zh/pricing)、[下載](https://agentschool.lifecheatslab.com/zh/downloads)
   - **諮詢資格：尚未修完整。** 第 1 節補上共學身分、作品審核、期限及名額限制，但仍漏掉「完成 L2 全部課程」。此外，官方要求活動截止前完成諮詢預約，不能只寫成期限前分享作品並通過審核。[定價](https://agentschool.lifecheatslab.com/zh/pricing)
   - 課程堂數、影片總長、實作估算及四種方案價格，與提供的官方節錄一致；154 人已限定為網站顯示值。[課程地圖](https://agentschool.lifecheatslab.com/zh/learn)、[定價](https://agentschool.lifecheatslab.com/zh/pricing)

3. **證據分級（evidence）**

   - **一手來源支持：** 官方公布的課綱、標價、方案權益、下載清單及講師自述；本次依提供的節錄核對，未即時刷新。
   - **二手來源：** 學員作品自述，不能證明所有課程功能均已獨立驗證。
   - **推算／未查證：** 實際學習成效、企劃書可複現性、原始碼授權及公開倉庫位置。

   前次兩項證據問題均已修正：空白 Codex 已改為講師聲明並註明未獨立重現；閉源及無公開倉庫的斷言已撤回。[首頁](https://agentschool.lifecheatslab.com/zh)

4. **已完成任務影響（task_impact）**

   第 3 節沒有任務 ID、已完成任務或指定產出檔，無連帶產出需回報。下一步補齊諮詢資格與預約期限，再送審；來源範圍另行補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節收費方案中的共學諮詢資格與活動期限摘要",
      "problem": "仍漏列完成 L2 全部課程的必要條件；2026/12/31 是須完成諮詢預約的活動期限，現文只描述期限前分享作品並通過審核，未完整表達要求。",
      "evidence": "https://agentschool.lifecheatslab.com/zh/pricing ; https://agentschool.lifecheatslab.com/zh",
      "fix": "補明加入共學方案、完成 L2 全部課程、分享作品並通過審核；前 20 位合格者須於 2026/12/31 活動截止前完成諮詢預約。保留額滿提前結束、待審作品不占名額及購買不保留名額。"
    }
  ],
  "task_impact": []
}
```
