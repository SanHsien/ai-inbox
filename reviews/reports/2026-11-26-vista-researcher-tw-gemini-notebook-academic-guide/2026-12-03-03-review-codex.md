# 獨立審查報告：2026-11-26-vista-researcher-tw-gemini-notebook-academic-guide

- reviewer: codex/gpt-6.1-sol@01a23c26-24d1-7383-8674-a9f1cdfd98b9
- content_sha256: 7f4ae5a049871f1ac9b3bb0f0985bf33a012294c32ba9781b11206e5548435b5
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c26-24d1-7383-8674-a9f1cdfd98b9

---
**結論：`changes_requested`，1 處更正。** 筆記內容雜湊與指定值相符；未修改任何檔案。本次完成 `facts`、`evidence`、`task_impact`，未完成 `source`。

1. **原始資料讀完度（source）**

   已重新開啟[原始簡報](https://deck.researcher.tw/decks/gemini-notebook-research-guide/#1)，讀取可取得的正文，但未逐張檢視全部 SVG 圖表與封面，因此移除 `source` 範圍，不判定作者的 `full` 有誤。

   實際檢視圖片 0 張、讀取留言 0 則；文字頁未呈現留言區或留言計數，未獨立確認是否確為 0 則。JSON 保留作者的 `source_review: full`，不代表本次重新認證。

2. **事實查核（facts）**

   **F1：筆記第 63 行「消費者版無公開 API」需要更正。**

   Google 官方文件已列出 Gemini Notebook API 與官方 MCP 的公開預覽，且明確限定目前支援**個人 Google 帳號**，尚不支援 Workspace 帳號。官方文件標示更新日期為 2026-11-19，早於筆記分析日期。[API 說明](https://developers.google.com/notebook/docs)、[帳號與驗證條件](https://developers.google.com/notebook/docs/quickstart)

   建議改為：個人帳號已有官方 API／MCP 公開預覽，可建立與管理筆記本、匯入來源；讀取筆記本資訊與產生成品仍列在路線圖。不可把「尚無完整問答、生成能力」寫成「沒有公開 API」。[官方路線圖](https://developers.google.com/notebook/docs/roadmap)

   其餘主要數據核對結果：

   - Tozuka 的 100 案例、引用定位 95%、完整 TNM 判斷 86%，與論文相符。[原始論文](https://arxiv.org/html/2410.10869v1)
   - Hagar 的 2/15、出錯回答平均 3 個幻覺，以及詮釋越界，與論文相符；筆記已限制其適用範圍。[原始論文](https://arxiv.org/html/2509.25498v1)
   - Samaan 的 57 篇、1,710 格、91.17%、17.7 人時及推估人工 165.1 人時均相符，預印本狀態也已標明。[PubMed](https://pubmed.ncbi.nlm.nih.gov/42396330/)
   - 三篇火星研究的語音摘要均在結尾出現幻覺，有原始研究支持。[原始研究](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025CN000282)

3. **證據分級（evidence）**

   - **一手來源已確認**：上述研究數據、個人帳號回饋最長保留 3 年、Workspace 資料保障，以及 Chat View 不撤銷底層存取權。[隱私說明](https://support.google.com/gemininotebook/answer/17004255?hl=en)、[分享說明](https://support.google.com/gemininotebook/answer/16322204?hl=en)
   - **二手來源／作者經驗**：20 篇後回答平均化、8–15 篇核心配置、掃描 PDF 靜默失敗。筆記已清楚降格，無須再更正。
   - **未獨立確認**：2026 年 9 月每日提問與語音摘要額度的歷史快照。現行官方頁已改採運算用量、5 小時刷新與每週上限；這不足以反證筆記明標的歷史數字，不列 finding。[現行用量說明](https://support.google.com/gemininotebook/answer/17670842)

4. **任務影響（task_impact）**

   本篇只有 `T-20261126-03`，狀態為「不做」，沒有已完成任務。已查看目標 `templates/academic-reading-prompt.md`，未見本篇提議的新增模組，也未見上述 API 錯誤前提。`task_impact` 為空。

下一步由整合者修正 F1，重新送審；`source` 另派能逐張檢視圖片的審查者。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 63 行：消費者版無公開 API",
      "problem": "官方文件已提供個人 Google 帳號可用的 Gemini Notebook API 與 MCP 公開預覽，文件更新日期為 2026-11-19。缺少完整問答或生成能力，不等於沒有公開 API。",
      "evidence": "https://developers.google.com/notebook/docs ; https://developers.google.com/notebook/docs/quickstart ; https://developers.google.com/notebook/docs/roadmap",
      "fix": "改寫為個人帳號已有官方 API／MCP 公開預覽，支援建立與管理筆記本及匯入來源；讀取筆記本資訊與產生成品仍在路線圖，並與 Enterprise API 分開說明。"
    }
  ],
  "task_impact": []
}
```
