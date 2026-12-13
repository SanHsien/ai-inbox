# 獨立審查報告：2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval

- reviewer: codex/gpt-6.1-sol@01a26dc7-48aa-7cb3-9814-2fa2a5d14780
- content_sha256: b2e16e3619620d727606bcbf4e5125dd1771eb228f7a8ddcfed96a4214ac71ed
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-13
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a26dc7-48aa-7cb3-9814-2fa2a5d14780

---
結論：`pass`，未發現可證實的 blocking 錯誤；X 圖片條文仍未完成一手查證，不能解讀為全部主張均已確認。

依 repo 的內容雜湊規則計算，結果與指定的 `b2e16e3619620d727606bcbf4e5125dd1771eb228f7a8ddcfed96a4214ac71ed` 一致。前次報告沒有退修項目，本次補查其留下的事實缺口；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。**  
   沿用作者聲明 `partial`；未檢視作者圖片，圖片數填 `0`，留言數填 `-1`。

2. **事實查核：已核對可取得的一手來源，無 blocking 更正。**
   - OpenAI 文章的日期、作者，以及精簡 skill 描述、按需閱讀文件、限定安全流程授權、預先定義完成條件等摘要，與[官方原文](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)一致。
   - Astra 不支援筆記列出的取樣參數；工具呼叫須使用 Responses API，但仍支援不含工具呼叫的 Chat Completions。筆記未明言全面取消後者，不列為錯誤。參見[官方遷移指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)。
   - Marcos 曾在 Vercel Next.js 團隊任職，由[本人網站](https://hernanz.io/)確認。
   - [X 主貼文](https://x.com/MarcosHernanz/status/2083954734487212511)、[第八條補充](https://x.com/MarcosHernanz/status/2084060569045541027)及[免責聲明](https://x.com/MarcosHernanz/status/2083966981762687246)均無法取得可讀原文。因此，七條規則逐字內容、第八條、免責聲明及歷史精確計數仍屬未查證；讀取限制不列為筆記錯誤。
   - **Minor**：前次建議將 60B tokens 標為作者自述，仍可保留為日後措辭改善，不構成退修理由。

3. **證據分級：不在本次範圍。**

4. **任務與產出檔：不在本次範圍。**  
   未新增 `task_impact` 結論。

下一步：只需由能讀取 X 原圖的審查者補核上述條文與作者補充，避免重跑已確認項目。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts"],
  "findings": [],
  "task_impact": []
}
```
