# 獨立審查報告：2026-10-31-cloudflare-agents-sdk-browser-run-verification-loop

- reviewer: codex/gpt-6.1-sol@01a280dc-52e7-79f2-83f8-ef81da700a05
- content_sha256: 8d17740d1093997ca013b0f6c058a497de294a40dbbab88081a6c097cad79d8d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280dc-52e7-79f2-83f8-ef81da700a05

---
結論：**changes_requested**。發現 4 項會誤導架構或驗證實作的問題。未修改任何檔案；審查前後內容雜湊均與派工值一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言。`source_review` 沿用作者聲明 `full`，不代表本次重新確認。

2. **事實查核：3 項 blocking 問題**

   - **休眠、保存與計費（第 1、2.1 節）**：等待外部 API、網頁載入時，不會因此自動休眠；未完成 I/O、處理中的請求及開啟的對外連線都可能阻止休眠。休眠會丟棄記憶體狀態，重要資料必須先寫入持久儲存。免收執行時長費也不等於全部成本為零。應改寫生命週期與儲存邊界。[官方生命週期](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/)、[官方計費](https://developers.cloudflare.com/durable-objects/platform/pricing/)

   - **CDP 錯誤攔截（第 2.2 節）**：列出的三個事件不足以保證捕捉未處理例外及其堆疊。未處理 JavaScript 例外應另外監聽 `Runtime.exceptionThrown`；HTTP 404 狀態也不能直接等同 JavaScript 例外堆疊。[官方 Runtime 定義](https://chromedevtools.github.io/devtools-protocol/v8/Runtime/#event-exceptionThrown)、[官方 Network 定義](https://github.com/ChromeDevTools/devtools-protocol/blob/master/pdl/domains/Network.pdl)

   - **Tunnel 存取安全（第 2.3 節）**：範例指令建立公開的臨時網址，沒有自動替訪客加上身分驗證，也不是固定 Tunnel。加密連線與存取授權應分開說明，不能直接稱為已取得安全權限。[官方 Quick Tunnels 文件](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)

3. **證據分級：1 項 blocking 問題**

   - **一手來源已確認**：Agents 以 Durable Object 為執行環境；Browser Run 支援 Chromium、Puppeteer／Playwright／CDP 與工作階段重用；Live View 支援人工接手。[Agents 文件](https://developers.cloudflare.com/agents/)、[Browser Run 文件](https://developers.cloudflare.com/browser-run/)、[人工接手公告](https://developers.cloudflare.com/changelog/post/2026-07-28-human-in-the-loop/)
   - **二手來源**：第 0 段轉述的社群貼文內容，本次沒有重新確認。
   - **推算／未查證，須更正**：第 2.1 節把傳統工具呼叫描述成操作兩三次就耗盡上下文，並宣稱 Code Mode 能根本解決問題。官方支持批次組合、過濾中間結果，但沒有支持上述操作次數或效果保證。應刪除數字，或補上模型、資料量與實測條件。[官方 Code Mode 文件](https://developers.cloudflare.com/agents/tools/codemode/)

   Minor：60 秒上限與 Secrets 注入已標成自擬建議，不退修；Code Mode 建議補註仍屬實驗功能。

4. **任務與產出影響：已審完**

   `T-20261031-07`、`T-20261031-08`、`T-20261031-09` 全部標為「不做」，沒有已完成任務。以下指定產出均不存在，因此沒有產出檔受影響項目：

   - `docs/cloudflare-agents-browser-run-spec.md`
   - `tools/verify_browser_coding_loop.py`
   - `tests/test_verify_browser_coding_loop.py`
   - `templates/cloudflare-durable-agent-browser-template.md`

   下一步：由整合者修正上述 4 項，再只核對修正差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第1、2.1節將外部等待視為自動休眠，並宣稱狀態完整保存及零成本。",
      "problem": "未完成I/O與處理中的請求可能阻止休眠；休眠會丟棄記憶體狀態。免收執行時長費不代表儲存、請求及瀏覽器均免費。",
      "evidence": "https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/ ; https://developers.cloudflare.com/durable-objects/platform/pricing/",
      "fix": "列出休眠條件，區分記憶體與持久儲存，移除暫存檔案完整保存及整體零成本的保證。"
    },
    {
      "kind": "fact",
      "claim": "第2.2節將列出的三個CDP事件描述為可立即捕捉各類錯誤的精確堆疊。",
      "problem": "未處理JavaScript例外需要Runtime.exceptionThrown；HTTP錯誤狀態不等同JavaScript例外，也不保證具有堆疊。",
      "evidence": "https://chromedevtools.github.io/devtools-protocol/v8/Runtime/#event-exceptionThrown ; https://github.com/ChromeDevTools/devtools-protocol/blob/master/pdl/domains/Network.pdl",
      "fix": "補上例外事件，分開處理console輸出、未處理例外、HTTP狀態與載入失敗，移除全面保證。"
    },
    {
      "kind": "fact",
      "claim": "第2.3節將範例Tunnel指令描述為建立臨時或固定通道並賦予安全存取權限。",
      "problem": "該指令建立公開臨時網址，預設持有網址者即可存取；加密通道不會自動提供訪客身分驗證。",
      "evidence": "https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/",
      "fix": "明確標為公開Quick Tunnel；固定Tunnel與存取驗證另列設定，避免混同連通、加密與授權。"
    },
    {
      "kind": "evidence",
      "claim": "第2.1節宣稱傳統工具呼叫兩三次即耗盡上下文，而Code Mode可根本解決上下文膨脹。",
      "problem": "沒有提供模型、上下文容量、輸出大小或實測；官方僅支持批次組合與過濾中間結果，未保證該次數及效果。",
      "evidence": "https://developers.cloudflare.com/agents/tools/codemode/",
      "fix": "刪除操作次數與根本解決的保證，改為可減少中間資料進入上下文；數字若保留須附實測條件。"
    }
  ],
  "task_impact": []
}
```
