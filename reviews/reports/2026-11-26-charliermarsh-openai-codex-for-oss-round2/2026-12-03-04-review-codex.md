# 獨立審查報告：2026-11-26-charliermarsh-openai-codex-for-oss-round2

- reviewer: codex/gpt-6.1-sol@01a23c13-8239-7e92-ac9e-6daeed48666d
- content_sha256: 820ca64aa9cd2684f56f8f05b2d7b574ef5f8601c56124c3b56dc05f404bf8fd
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c13-8239-7e92-ac9e-6daeed48666d

---
審查結論：`changes_requested`，共 **1 處更正**。筆記雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度（source）**

   不在本次範圍。沿用作者聲明 `full`，不重新判定圖片與留言是否讀完。X 主文及續樓無法直接讀取，相關主張未因此列為錯誤。

2. **事實查核（facts）**

   **更正 F1：Anthropic 現行申請門檻已更新。**

   筆記第 0 節仍將 5,000 星或每月百萬下載列為現行資格。官方條款第 2.1 節目前列的是：500 個相依倉庫、100 個相依套件、每月合計 20 萬下載、基金會／語言專案維護者、近一年 100 筆外部合併 PR、20 位外部貢獻者，或 OpenSSF criticality score 達 0.4 等途徑；第 2.2 節另保留生態影響力例外。建議更新比較段落，或將舊門檻明確標為歷史資訊並附當時來源。[官方條款](https://www.anthropic.com/claude-for-oss-terms)、[申請頁](https://claude.com/contact-sales/claude-for-oss)。

   其餘已確認：
   
   - OpenAI 提供半年 ChatGPT Pro，含 Codex；API credits 與 Codex Security 可另行審核，資格評估包含使用情況、生態重要性與活躍維護。[方案頁](https://developers.openai.com/community/codex-for-oss)、[條款](https://learn.chatgpt.com/docs/codex-for-oss-terms)。
   - Pro 100 月費為 100 美元；這只能確認方案價格，不能單獨證明資助目前仍配發該層級。[方案說明](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers)。
   - Rust Foundation 確認 OpenAI 的 60 萬美元總承諾，包含白金會員費與額外生態支援。[基金會公告](https://rustfoundation.org/media/rust-foundation-welcomes-openai-as-platinum-member-announces-donation-to-rust-project/)。

3. **證據分級（evidence）**

   - **一手來源已確認**：上述官方方案、條款、價格及 Rust Foundation 公告。
   - **二手紀錄**：筆記引用的前次 Chrome 審查報告，可追溯作者回覆的整理，但本次未直接重讀留言。
   - **本次未獨立確認**：5,000／10,000 名額、GitHub Sponsors 16 萬美元、鼓勵重新申請、貼文日期及互動數。原文與續樓讀取受限，不據此新增 finding；作者回覆的個案條件需 Chrome 道補讀確認。

4. **已完成任務產出（task_impact）**

   筆記為 `archived`，沒有任務 ID、已完成任務或對應產出檔，`task_impact` 為空。

下一步：整合者修正 F1，再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 1,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節將 5,000+ GitHub Stars 或每月 100 萬+ 套件下載量列為 Anthropic 現行資格。",
      "problem": "現行官方條款第 2.1 節已改列相依數、每月合計 20 萬下載、維護者身分、外部貢獻與 criticality score 等資格；筆記混用了舊數字與現行方案。",
      "evidence": "https://www.anthropic.com/claude-for-oss-terms ; https://claude.com/contact-sales/claude-for-oss",
      "fix": "依現行條款更新資格比較，保留生態影響力例外；若保留舊門檻，須標為歷史資訊並附當時來源。"
    }
  ],
  "task_impact": []
}
```
