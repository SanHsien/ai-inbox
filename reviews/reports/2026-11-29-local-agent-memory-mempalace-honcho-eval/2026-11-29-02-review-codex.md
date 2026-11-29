# 獨立審查報告：2026-11-29-local-agent-memory-mempalace-honcho-eval

- reviewer: codex/gpt-6.1-sol@01a22779-2532-7093-a010-d00a81ca4425
- content_sha256: 5e1ad3ef0f0d9e3f3ec0f4c27a77e9a72914acd693fa85d6c5f87e17cf8aaee9
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22779-2532-7093-a010-d00a81ca4425

---
結論：`changes_requested`，1 處更正。內容雜湊與指定值相符；未修改任何檔案。

本次依提供的官方文件節錄核對。線上讀取遭遇用量限制，未完成即時查證；以下不把文件宣稱當成實測結果。

1. **原始資料讀完度（source）**

   未取得原 LINE 訊息、圖片及社群留言，無法核對貼文計數與實際留言數。因此排除 `source` 範圍，保留作者的 `partial`。圖片、留言填 0，只代表本次未讀到。

2. **事實查核（facts）與前次退修回歸**

   已逐項對照[最近一次退修報告](reviews/reports/2026-11-29-local-agent-memory-mempalace-honcho-eval/2026-11-29-01-review-codex.md)：

   - **MemPalace 架構：修正不完整。** 正文已補原文儲存、語意檢索與預設 ChromaDB，但架構圖仍以「本機空間樹 + AAAK 壓縮」概括現行功能。第 0、1 節又把空間分層和 AAAK 一起列為歷史／待查證說法；官方節錄其實明載現行索引使用 wings、rooms、drawers。空間分層與 AAAK 必須分開判斷。[官方 README](https://github.com/MemPalace/mempalace/blob/main/README.md)
   - **基準數字：已修正。** 已區分官方文件的 `96.6% R@5`，以及缺版本與指標定義的社群數字。
   - **登入態與 Cookie：已修正。** 已分開頁面內容存取、腳本能力及尚未驗證的 Cookie 邊界。
   - **Honcho：已修正。** 特定 Ollama 配置、會議紀要與成本比較均已加上證據限制。
   - **競品比較：已修正。** 已標明來自 browser-mcp-lite 作者，且未逐項獨立查證。

   即時星數、移轉歷史、memory-lancedb-pro 授權及 Judy 三層記憶文章，本次未獨立確認。Webwright／CUAWright、Hermes、OpenAI Windows 執行方式未出現在本篇，沒有相關回歸項目。

3. **證據分級（evidence）**

   - **一手文件可確認：** MemPalace 的原文儲存、結構化語意檢索、預設 ChromaDB 與文件所列基準；Honcho 的背景處理、自架選項；browser-mcp-lite 的工具與權限宣稱。
   - **二手轉述：** MemPalace 的舊基準、AAAK 與 120 tokens，以及原 LINE 的評論。
   - **未驗證：** 執行期隔離、Cookie 實際可讀範圍、效能及維運成本。

   唯一更正是架構摘要未同步證據分級。建議改為：

   ```text
   MemPalace：原文儲存 + wings/rooms/drawers 結構化語意檢索
              預設 ChromaDB；AAAK 另列歷史版本待查
   ```

4. **任務影響（task_impact）**

   僅有 `T-20261129-04`，尚未完成；`docs/mempalace-and-browser-mcp-lite-eval.md` 不存在，沒有已完成產出受影響。

   DoD 已補明靜態檢閱限制，前次建議已落實。下一步只需修正架構摘要與空間分層的證據定位，再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、1 節將空間分層與 AAAK 一併列為歷史／待查證說法，但 How 架構圖仍以本機空間樹加 AAAK 壓縮描述 MemPalace。",
      "problem": "提供的官方 README 明載現行索引使用 wings、rooms、drawers，並描述原文儲存、語意檢索與預設 ChromaDB；不能把空間分層與 AAAK 視為同一證據狀態，也不能在架構圖把尚待版本查證的 AAAK 寫成現行能力。",
      "evidence": "https://github.com/MemPalace/mempalace/blob/main/README.md",
      "fix": "將現行架構寫為原文儲存、wings/rooms/drawers 結構化語意檢索及可替換後端（預設 ChromaDB）；AAAK 壓縮另列為歷史版本待查，並同步修正第 0、1 節與架構圖。"
    }
  ],
  "task_impact": []
}
```
