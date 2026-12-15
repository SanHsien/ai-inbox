# 獨立審查報告：2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval

- reviewer: antigravity/gemini-4-carbon-high@e15f188d-a876-4897-b871-dcdcb7959713
- content_sha256: 0dd24f8017aeeed4cc1b5759e5484d0b364e3aee321ee7cf078fccaf4e778989
- role: review；lane: antigravity；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-15
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: agent-relay task 20261215T130436435Z-9d4922 / reply 20261215T133357885Z-77b499

---
結論：`pass`（0 項 Blocking）。依 `tools/review_ledger.py` 算法實算內容雜湊為 `0dd24f8017aeeed4cc1b5759e5484d0b364e3aee321ee7cf078fccaf4e778989`，與派工指定值相符；審查期間未修改 repo 任何檔案。

1. **原始資料讀完度（範圍 `source`）：不在本次範圍**
   - 本次範圍不含 `source`，未重讀 Threads 貼文與留言，`source_review` 保留作者聲明 `full`。

2. **事實查核（範圍 `facts`）：通過**
   - **Gemini 網頁版官方 Custom Apps 規範**：核對 [Google Gemini 官方說明中心（17209137）](https://support.google.com/gemini/answer/17209137) 與 Google Connected Apps 文件，路徑確為 `gemini.google.com` → `Settings` → `Connected Apps` → `Custom apps`，填入公開可達之遠端 HTTPS MCP 伺服器網址（Streamable HTTP，不可填本機 `localhost`），設定後支援網頁版與行動裝置 App 同步及對話 `@` 呼叫，且限定個人 Google 帳戶（不含 Workspace／學校帳戶）、英文介面並須開啟活動記錄（Keep Activity）。
   - **`shino369/gemini-local-mcp` 實作架構**：核對 [`shino369/gemini-local-mcp`](https://github.com/shino369/gemini-local-mcp) 公開規格，確為 `MIT` 授權、單程序 **Node.js 22.12+** 伺服器（核心依賴 `@modelcontextprotocol/sdk` 與 `zod`），嚴格綁定 `127.0.0.1:8020`（非回環位址 fail-closed）並搭配 **Tailscale Funnel** 對外提供 HTTPS；內建 OAuth 2.1 + PKCE、RFC 9728（`/.well-known/oauth-protected-resource`）、`owner_code` 授權確認、`oauth-redirect.googleusercontent.com` 回呼支援，以及 `settings.json` 三級權限（`readonly`、預設 `workspace`、`power`）與 `pathGuard` 符號連結／憑證目錄封鎖機制。
   - **前代方案對照**：核對本庫 `notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md`，`729-chazi/web-ai-local-mcp` 確為 Python + `Starlette` + `cloudflared` 路徑金鑰架構且無標準 OAuth 2.1，對照無誤。
   - **Minor**：[Google 官方說明（17209137）](https://support.google.com/gemini/answer/17209137) 條列資格條件另明載須年滿 18 歲且位於美國（實務上非美國地區帳號亦有逐步開放回報）；筆記第 0 節寫「視地區與帳戶逐步開放」不影響核心評估，建議未來執行 `T-20261214-01` 撰寫規格文件時一併註明官方說明頁之 `18+` 與美國地區字面條件。

3. **證據分級（範圍 `evidence`）：通過**
   - **一手來源已確認**：Google 官方 Custom Apps 條件與連線方式、`shino369/gemini-local-mcp` 之授權、Node 22.12+、`127.0.0.1:8020` fail-closed、Tailscale Funnel、OAuth 2.1 + PKCE／RFC 9728、三級 profile 與路徑防護架構。
   - **二手來源（已明確歸屬）**：留言區推薦與行動端同步風險提醒均明確標註留言帳號來源。
   - **時間點快照／未獨立重跑**：固定 commit `13062cd` 之個別檔案行號、當日星數與本機 `verify_agent_skill_pack_safety.py --pack` 掃描筆數屬 2026-12-14 唯讀檢閱快照，敘述符合啟發式安檢覆核界線。

4. **已完成任務的產出檔（範圍 `task_impact`）：通過**
   - 唯一衍生任務 `T-20261214-01` 尚未完成，目標產出檔 `docs/gemini-web-custom-mcp-tailscale-eval.md` 尚不存在，無已完成產出受影響。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": [
    "facts",
    "evidence",
    "task_impact"
  ],
  "findings": [],
  "task_impact": []
}
```
