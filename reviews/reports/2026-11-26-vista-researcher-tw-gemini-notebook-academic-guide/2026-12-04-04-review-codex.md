# 獨立審查報告：2026-11-26-vista-researcher-tw-gemini-notebook-academic-guide

- reviewer: codex/gpt-6.1-sol@01a2416b-19ff-7b12-a567-2918fdaf0618
- content_sha256: 2a026a94bc6e8907a75d26fdfd3665e806026f1b54de0a295712ab11b5ad5508
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2416b-19ff-7b12-a567-2918fdaf0618

---
**結論：`pass`，0 處更正；僅適用 `facts`、`evidence`、`task_impact`。`source` 尚未完成。**

審查日期：2026-12-04。內容雜湊符合指定值，審查前後筆記未變；未修改任何檔案。

1. **原始資料讀完度（source）**

   已重新開啟[原始簡報](https://deck.researcher.tw/decks/gemini-notebook-research-guide/)，讀取可擷取正文，導覽顯示共 101 頁。補充節錄僅作交叉比對，沒有當成原文全讀。

   未逐張檢視 28 張 SVG 與封面，實際檢視圖片為 0 張。文字頁未呈現留言區或計數，實際讀到留言 0 則，但未獨立確認總數。因此移除 `source` 範圍，保留作者的 `full` 聲明，不因工具限制列為更正。

2. **事實查核（facts）**

   最近三輪退修項目均已修正：

   - **官方 API**：現稿正確寫出個人帳號已有 API／MCP 公開預覽、尚不支援 Workspace；讀取筆記本資訊與產生成品仍列於路線圖。[官方入口](https://developers.google.com/notebook/docs)、[帳號條件](https://developers.google.com/notebook/docs/quickstart)、[路線圖](https://developers.google.com/notebook/docs/roadmap)
   - **容量與隱私**：已保留 `500,000 words` 單位，並區分個人、Workspace／教育及 Google Cloud 方案；回饋可能人工審閱、最長保留三年的描述相符。[容量說明](https://support.google.com/gemininotebook/answer/16269187?hl=en)、[方案保障](https://support.google.com/gemininotebook/answer/16213268?hl=en)、[回饋政策](https://support.google.com/gemininotebook/answer/17004255?hl=en)
   - **研究數字**：Tozuka 已改為案例層級的 95／100，完整 TNM 正確率為 86%；Hagar 已交代 2／15 次回答及出錯回答平均三個幻覺；Samaan 已標示預印本及人工工時為推估。均與原始研究相符。[Tozuka](https://arxiv.org/html/2410.10869v1)、[Hagar](https://arxiv.org/html/2509.25498v1)、[Samaan](https://pubmed.ncbi.nlm.nih.gov/42396330/)
   - **社群工具**：現稿依文件區分內部介面、逆向協定與瀏覽器操作，未再一律判為未授權；PleasePrompto 的封存日期相符。[roomi-fields](https://github.com/roomi-fields/gemini-notebook-mcp)、[tmc/nlm](https://github.com/tmc/nlm)、[PleasePrompto](https://github.com/PleasePrompto/notebooklm-mcp)

   更名日期、用戶／組織數及程式碼分析功能也有[Google 公告](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)支持。未發現新增更正。

3. **證據分級（evidence）**

   - **一手來源已確認**：上述官方功能、政策、專案狀態與研究在自身實驗條件內的數據。
   - **二手轉述／作者經驗**：20 篇後平均化、核心層 8–15 篇、掃描 PDF 靜默失敗。現稿已明示經驗性質與未獨立證實的限制，未當成通用規格。
   - **推估／未獨立確認**：Samaan 人工工時已正確標為推估；2026 年 9 月每日額度未取得同期官方快照，只能確認簡報如此記載。筆記已標明歷史基線，不能當成現行額度；[現行官方說明](https://support.google.com/gemininotebook/answer/17670842?hl=en)已採運算用量制。

4. **任務影響（task_impact）**

   本篇只有 `T-20261126-03`，已標為「不做」，沒有已完成任務。已讀取 `templates/academic-reading-prompt.md`，未見本任務提議的新增模組，無已完成產出需要回修；也不將未實作視為驗收通過。

下一步僅需另補逐張圖像與來源讀完度審查。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
