# 獨立審查報告：2026-11-15-rikyu-geometric-vector-logo-mcp

- reviewer: codex/gpt-6.1-sol@01a27eaf-e448-7b03-a0d4-805dbaf652f8
- content_sha256: c2c077ff16d201c19c1deb1debd1335f4bcfcc7b06336187b3ac64f965c302c4
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a27eaf-e448-7b03-a0d4-805dbaf652f8

---
結論：`changes_requested`。發現 1 項核心證據推論錯誤；已完成任務的產出未受影響。未修改任何檔案，派審內容雜湊一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不重新認證。

2. **事實查核**

   - 官網確認支援 Claude、Codex、Cursor 的 MCP 整合；目前 Pro、Max 包含 MCP 與商用權，Free 不包含。這是官方功能宣告，本次未實測協定。[官方首頁](https://rikyu.ai/)
   - 官方條款將服務提供者列為鈴木海星，與筆記作者識別相符。[官方條款](https://rikyu.ai/ja/terms)
   - LogoLoom 的設計與後處理分工符合 README；固定版本程式碼確有未固定版本的 npx 備援與 shell 字串組裝。[README](https://github.com/mcpware/logoloom/blob/main/README.md)、[固定版本原始碼](https://github.com/mcpware/logoloom/blob/9e5de3e95d24fd86ea9af3cbe77749df088ad176/src/tools/image-to-svg.mjs)
   - **Minor**：目前 Free 為初次 1,000 點，與筆記記錄的 2,000 點不同。筆記已註明查閱日期，不能以今天的方案反證歷史記錄；建議補上最新狀態。[現行定價](https://rikyu.ai/)

3. **證據分級**

   **Blocking：付費資格不能證明 MCP 會扣點。**

   筆記文首與第 0 節以 MCP 屬付費方案，否定「不消耗額度」。這混淆兩件事：

   ```text
   需訂閱才能使用 MCP --> 使用資格
   每次操作是否扣點  --> 點數計費規則
   ```

   現行定價只確認前者，未交代後者。此外，搜尋取得的官方日文頁舊索引曾宣傳透過 MCP 設計時不用顧慮點數；這也不能當成現行免扣點保證，但足以說明筆記不應斷言與官方相反。[官方日文頁](https://rikyu.ai/ja)

   建議統一改為：**MCP 需付費方案；是否扣除 Rikyū 點數、適用哪些操作，尚未實測或取得明確計費規則。上游模型額度另計。**

   幾何構造機制與留言實測已標為轉述或未查證，無須另列更正。

4. **已完成任務的產出檔**

   已讀 `T-20261115-03` 的 `docs/local-svg-logo-options-review.md`。報告以 LogoLoom 固定版本原始碼評估風險，並明確排除 Rikyū 計費與協定驗證；暫不安裝的結論未建立在上述錯誤推論上，無受影響項目。

下一步：整合者修正同一推論的各處表述，再只複審改動處。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "文首與第 0 節以 MCP 列於付費方案，判定不消耗額度的說法與官網不符。",
      "problem": "付費方案的使用資格不能證明每次 MCP 操作會扣點。現行定價未提供逐項扣點規則，官方日文頁舊索引亦曾宣傳 MCP 設計不必顧慮點數；筆記把尚未查證的計費推論寫成核心澄清。",
      "evidence": "https://rikyu.ai/ ; https://rikyu.ai/ja ; https://rikyu.ai/ja/terms",
      "fix": "保留 MCP 需付費方案的確認結果；將扣點結論改為尚未實測或取得明確規則，分開說明訂閱費、Rikyū 點數與上游模型額度，並同步修正文首及第 0 節的重複表述。"
    }
  ],
  "task_impact": []
}
```
