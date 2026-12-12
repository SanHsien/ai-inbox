# 獨立審查報告：2026-12-05-momo-wong-hk-capyframe-chatgpt-video-plugin-eval

- reviewer: codex/gpt-6.1-sol@01a26b48-038d-7b63-9ddc-b8b901f96997
- content_sha256: 7cf8ae64a19fd2b7f029eb6dee5c974616e8a5a47054c53fd3b1b6962dcacc7f
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-12-13
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a26b48-038d-7b63-9ddc-b8b901f96997

---
結論：`changes_requested`，共 2 項 blocking 更正。前次未完成 facts、evidence，本次補審；正規化雜湊符合指定值，未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。** 未查看原貼圖片與留言，沿用作者聲明 `full`，不代表重新確認。

2. **事實查核：完成。**
   - 官方確認：ChatGPT 產生計畫與場景圖；對話內起草、預覽及修改不扣 CapyFrame AI credits，但仍受方案片長與儲存限制。ChatGPT 面板不能直接匯出 MP4，須開啟編輯器。[官方說明](https://capyframe.com/chatgpt)
   - **Blocking 1：本機整合結論過度絕對。** 官方目前提供 MCP，支援 Codex、Claude Code 建立影片、配音及取得 MP4。因此雲端渲染限制不能直接推出「無法整合本機工作流」。此證據僅確認目前功能，不足以判定 12 月 5 日是否已提供。[官方 MCP 文件](https://capyframe.com/mcp)

3. **證據分級：完成。**
   - **一手來源已確認**：上述生成分工、比例、繁體中文支援及匯出邊界。[官方說明](https://capyframe.com/chatgpt)
   - **二手轉述**：貼文示範耗時、作者身分與留言內容，本次未重新確認。
   - **Blocking 2：架構與成本推論寫成已驗證結論。** 官方頁支持計畫與場景圖的生成分工，未提供足以確認 JSON、SVG、確定性渲染實作或成本大幅下降的技術證據與比較測試。不扣該平台生成點數，也不等於總成本已證明下降。[生成說明](https://capyframe.com/chatgpt)、[方案與額度](https://capyframe.com/pricing)

4. **已完成任務的產出檔：不在本次範圍。** 沿用前次已完成的結果，不重審。

下一步：修正整合限制，將架構與降成本說法標為推論，再核對這兩處修改即可。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "無法與本機工作流整合",
      "problem": "官方目前提供支援 Codex、Claude Code 的遠端 MCP，可建立影片、配音及取得 MP4。雲端渲染與無法整合本機工作流不是同一限制；目前文件不能證明分析當日是否已有此功能。",
      "evidence": "https://capyframe.com/mcp",
      "fix": "改為無法完全離線渲染；補註目前可透過遠端 MCP 整合本機代理，但仍依賴帳號、網路及方案額度。歷史可用性未確認。"
    },
    {
      "kind": "evidence",
      "claim": "能大幅降低生片成本",
      "problem": "官方說明支持 ChatGPT 產生計畫與場景圖、對話內操作不扣 CapyFrame AI credits，未提供 JSON／SVG 與確定性渲染實作證據，也沒有總成本比較測試。筆記將架構推論與成本效益寫成已驗證結論。",
      "evidence": "https://capyframe.com/chatgpt ; https://capyframe.com/pricing",
      "fix": "保留官方確認的生成分工；將 JSON／SVG、確定性渲染及降低成本標為設計推論或待驗證假設，刪除已驗證大幅降成本的語氣。"
    }
  ],
  "task_impact": []
}
```
