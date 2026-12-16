# 獨立審查報告：2026-10-28-grok-oauth-subscription-proxy-api-bypass

- reviewer: codex/gpt-6.1-sol@01a280ec-9452-7173-b73f-f1594e44718c
- content_sha256: 01f0881811ae731dc880a92b8712c70a83f9f467a035e83157c93fa69ccf8969
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 5；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280ec-9452-7173-b73f-f1594e44718c

---
結論：**changes_requested**，共 5 項 blocking 問題。未修改任何檔案、未讀取真實憑證。

依 `tools/review_ledger.py` 的計算方式，內容雜湊與派審值一致：
`01f0881811ae731dc880a92b8712c70a83f9f467a035e83157c93fa69ccf8969`

1. **原始資料讀完度**

   不在本次範圍。未重讀 Facebook 圖片、留言；保留作者聲明 `full`，不代表本次重新確認。圖片實讀數為 0，留言數填 -1。

2. **事實查核**

   - **F1：把客戶端行為推成後端鑑權與計費漏洞。** 社群程式碼可證明代理會送出特定標頭、使用 OAuth 憑證，不能證明服務端只檢查這些資訊。專案也明寫請求仍受帳號額度與限制約束。因此，筆記對後端驗證與計量被繞過的定論缺乏證據，應改列未驗證假設。[代理原始碼](https://github.com/kimws/grok-oauth/blob/main/src/upstream.ts)、[專案風險聲明](https://github.com/kimws/grok-oauth#security-privacy-and-operational-cautions)

   - **F2：不能由 OpenAI 相容與串流透傳，推導所有 Coding Agent 都能直接使用。** Claude Code 的閘道須提供其支援的協議，包含 Anthropic Messages；Codex 現行設定則使用 Responses。這個代理確實有 Responses 路由，但不能因此保證所有列名工具與功能均相容。應逐一列出版本、協議及測試結果。[Claude Code 協議要求](https://code.claude.com/docs/en/llm-gateway-protocol#api-formats)、[Codex 設定](https://developers.openai.com/codex/config-reference/)、[代理路由程式碼](https://github.com/kimws/grok-oauth/blob/main/src/server.ts)

   - **F3：OAuth 回呼流程描述錯誤。** 程式接收的是授權碼，再由客戶端換取 token，並非回呼直接簽發兩種 token。這是核心機制錯誤，需更正。[登入程式碼](https://github.com/kimws/grok-oauth/blob/main/src/oauth-login.ts)

     ```text
     瀏覽器回呼授權碼
       -> 客戶端以授權碼與 PKCE verifier 換取 token
       -> 儲存憑證
     ```

   - **F4：憑證外洩後果被擴大成整個 X 帳號與付款資訊遭劫持。** OAuth 授權有資源與權限範圍；目前證據只能支持憑證遭濫用的風險，無法證實該 Grok 憑證具有完整 X 帳號或付款資料存取權。應限定為已授權服務與操作範圍，其餘標未查證。[RFC 6749 §1、§3.3](https://www.rfc-editor.org/rfc/rfc6749.html)

   - **F5：封號後不能申訴的說法錯誤。** 官方條款第 9 節明列申訴途徑；單一網友回報也不能支持高頻使用必然或極易封號。應改寫為有停權風險、發生率未確認，並保留申訴資訊。[官方條款第 9 節](https://x.ai/legal/terms-of-service)

3. **證據分級**

   - **一手來源已確認**：社群專案存在；程式具備 OAuth 授權碼交換、401 後刷新重試，以及本機 API 路由。這些是專案自身行為的證據，不能代替 xAI 服務端實作證據。
   - **二手來源**：筆記轉述的封號經驗、廠商執法態度。這次未重讀留言，不獨立背書。
   - **推算／未查證**：後端完整驗證邏輯、計量被繞過、完整帳號與付款資料劫持，以及所有 Agent 均能無縫使用。以上涉及核心前提，納入 F1、F2、F4、F5。

4. **已完成任務產出**

   - **T-20261028-13**：已讀 `docs/saas-subscription-and-api-defense-spec.md`。文件明列後端驗證說法未確認，也說明 audience 分流與裝置綁定的限制；未發現沿用上述錯誤定論。
   - **T-20261028-14**：依搬移註記，已讀 `C:/GitHub/agent-safety-checks/tools/audit_oauth_credentials.py` 及對應測試。檢查聚焦檔案權限、ACL、Git 追蹤與監聽設定，不依賴完整帳號遭劫持的假設。本次未執行工具或測試。
   - **T-20261028-15**：已讀 `templates/upstream-proxy-fallback-policy.md`。範本明確限於官方 API 與本機模型，未把訂閱代理納入正式回退路徑。

   未發現需因本次 findings 修改的產出句子，`task_impact` 留空。下一步由整合者修正筆記，再只核對這 5 項與改動處。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 5,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 1、2.1 節與架構圖將服務端驗證描述為只查標頭及有效 token，並認定已繞過 API 計量。",
      "problem": "代理端送出哪些資料不能證明服務端只驗證哪些資料；專案明示帳號額度與限制仍適用，未能證實計量漏洞。",
      "evidence": "https://github.com/kimws/grok-oauth/blob/main/src/upstream.ts ; https://github.com/kimws/grok-oauth#security-privacy-and-operational-cautions ; docs/saas-subscription-and-api-defense-spec.md 第 1、10 節",
      "fix": "區分已確認的代理行為與未驗證的後端假設，移除已證實繞過計量與完整掌握後端驗證邏輯的定論。"
    },
    {
      "kind": "fact",
      "claim": "第 1、2.2 節把 OpenAI 相容端點與串流透傳視為所有列名 Coding Agent 都能直接完整使用的充分條件。",
      "problem": "各工具要求的協議不同；Claude Code 的協議要求不能由 Chat Completions 透傳滿足，Codex 則使用 Responses。代理有 Responses 路由也不等於所有工具功能均已驗證。",
      "evidence": "https://code.claude.com/docs/en/llm-gateway-protocol#api-formats ; https://developers.openai.com/codex/config-reference/ ; https://github.com/kimws/grok-oauth/blob/main/src/server.ts",
      "fix": "按工具列出版本、必要協議、轉換層與驗證狀態，刪除全體無縫相容的保證。"
    },
    {
      "kind": "fact",
      "claim": "第 2.1 節將 access token 與 refresh token 描述為由瀏覽器回呼直接簽發。",
      "problem": "程式先接收授權碼，再以授權碼與 PKCE verifier 向 token endpoint 換取 token。",
      "evidence": "https://github.com/kimws/grok-oauth/blob/main/src/oauth-login.ts",
      "fix": "改成回呼取得授權碼、客戶端交換 token、最後儲存憑證的流程。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.3 節認定 Grok refresh token 外洩會導致完整 xAI／X 帳號及綁定付款資訊遭劫持。",
      "problem": "未提供該憑證具有完整 X 帳號或付款資料權限的證據；OAuth 憑證的影響取決於授權資源與 scope，不能直接擴張成完整帳號控制。",
      "evidence": "https://www.rfc-editor.org/rfc/rfc6749.html#section-1 ; https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3",
      "fix": "限定為授權範圍內的服務濫用風險；完整 X 帳號與付款資料影響標為未查證。"
    },
    {
      "kind": "fact",
      "claim": "第 2.3 節表示高頻使用極易導致主帳號封禁，而且不能申訴。",
      "problem": "未有發生率證據支持極易封號；官方條款第 9 節明列帳號停權或終止的申訴途徑。",
      "evidence": "https://x.ai/legal/terms-of-service",
      "fix": "改為有違規停權風險、發生率未確認；刪除不能申訴的斷言並補官方申訴途徑。"
    }
  ],
  "task_impact": []
}
```
