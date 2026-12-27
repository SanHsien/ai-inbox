# 獨立審查報告：2026-12-26-chixun-muse-line-webhook-longpoll-eval

- reviewer: codex/gpt-6.2-sol@01a2b5c9-8249-7233-8b56-d1502cdec940
- content_sha256: 17a146d99e03123526872091d646482a23513e481c5ce29ae772969c9d70df78
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5c9-8249-7233-8b56-d1502cdec940

---
## 本次修改範圍

```diff
--- notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md
+++ notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md
@@ -13,7 +13,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
+revised_by: "codex/gpt-6.2-sol@01a2b5c9-8249-7233-8b56-d1502cdec940"
 revised_at: "2026-12-27"
 source_review: partial
 source_reviewed_at: "2026-12-26"
@@ -68,7 +68,7 @@
 ## 1. 核心架構與機制（5W1H 初篩）
 
 - **Who / What**：訊馳（`@chi.xun`）針對 `Muse` 接 LINE 官方帳號（Messaging API）撰寫的「低空轉監控架構提示詞」。
-- **Why**：常見中繼輪詢讓 AI 每 20 秒醒來查一次（每日 `4,320` 次空轉，24×60×3），燒額度且容易拖到 `replyToken` 失效而被迫改耗每月推播（`push`）額度。
+- **Why**：若 AI 每 20 秒輪詢，全天無事件時會空查 `4,320` 次（24×60×3）。輪詢等待會占用 `replyToken` 的可用時間。權杖失效後，若仍需傳訊且符合收件條件，可另用 `push`。推播計入當月訊息量，是否另收費取決於方案與用量。 [推播條件](https://developers.line.biz/en/reference/messaging-api/#send-push-message) [LINE 計費規則](https://developers.line.biz/en/docs/messaging-api/pricing/)
 - **How**：
 
 ```text
@@ -89,8 +89,8 @@
 
 - **官方 LINE Messaging API 事實核對（`2026-12-26`）**：
   - `X-Line-Signature` 驗簽：官方文件要求以 `channel secret` 對 **raw request body** 計算 `HMAC-SHA256` 後轉 `Base64` 比對；須在 JSON 解析前完成並採常數時間比對（文章未提及 `compare_digest`／`timingSafeEqual`）。
-  - `replyToken`：官方文件明載**僅限單次使用且為短期效期（須儘快回覆）**，未公布保證分鐘數（單次 API call 最多可夾帶 5 則訊息物件）；重複呼叫失敗與過期後須退回計費之 `push` 均與文章一致。
-  - **Webhook 重送去重（文章遺漏）**：官方文件包含 **`webhookEventId`** 與 **`deliveryContext.isRedelivery`** 欄位；若僅靠 append-only `events.jsonl` 行數前進而無 `webhookEventId` 去重，LINE 平台逾時重送會造成重複執行。
+  - `replyToken`：只能用一次。LINE 要求收到 Webhook 後 1 分鐘內使用，實際可用時間會受網路延遲等因素影響，應儘快回覆。重送也以收到後 1 分鐘為使用條件。原權杖已用過，或距事件發生已滿 20 分鐘時，重送的權杖無法使用。每次 reply API 最多帶 5 則訊息物件。 [LINE 回覆規格](https://developers.line.biz/en/reference/messaging-api/#send-reply-message-reply-token)
+  - **Webhook 重送去重（文章遺漏）**：LINE 預設關閉 Webhook 重送。啟用後，若伺服器未回 `2xx`，平台可能重送，送達仍可能失敗。同一事件也可能因網路路由等原因重複送達。重送沿用 `webhookEventId`，並以 `deliveryContext.isRedelivery` 標記。`events.jsonl` 的行數只能記錄讀取進度，應依 `webhookEventId` 持久去重，避免重複執行。 [LINE 重送規格](https://developers.line.biz/en/docs/messaging-api/receiving-messages/#webhook-redelivery)
 - **兩處內文前後落差**：
   1. **「不要輪詢／接近零延遲」vs「每 5 秒查一次行數」**：文章主標反對輪詢，但實作步驟明確寫出「主機端**每 5 秒**查一次事件檔行數」。嚴格來說這是**「伺服器端短間隔輪詢＋長連線等待（long-poll hold）」**，並非作業系統事件推播（如 `inotify`、`tail -F` 或 pub/sub），喚醒前平均仍等待約 `2.5` 秒（0–5 秒）；核心價值在於把輪詢成本留在無 LLM 的主機腳本上。
   2. **「幾秒內收到」vs 端到端回覆延遲**：主貼文主打「幾秒內 MUSE 就收到」，但作者在回覆中自承「接受很快問題 AI 回覆很慢，實測大概跟 `@bobopow13_`（`40–50` 秒中繼／`15` 秒直轉）差不多」，且測試截圖顯示 `11:30` 發送、`11:31` 回覆（無秒數，無法證明總延遲在數秒內）。
```

1. **原始來源**　不在本次範圍。
2. **事實**　LINE 公布回覆權杖的 1 分鐘使用條件。失效後可視收件條件另用推播，計入當月訊息量。Webhook 重送預設關閉，啟用後未回 `2xx` 才可能重送。
3. **證據**　`Webhook 入列 -> Muse 收到 -> 使用者收到回覆`。2.5 秒是事件均勻到達時的平均輪詢等待。分鐘級截圖與網友數字無法量出全程耗時。常數時間比對的依據可補引官方 SDK。 [LINE Python SDK](https://github.com/line/line-bot-sdk-python/blob/073747edb1a6c9104db91446b35aea6f14c199c7/linebot/v3/webhook.py#L40-L85)
4. **任務影響**　12/26 的目標文件尚無四路線矩陣。`gpt-ai-assistant` 已有驗簽及去重，`line-desktop-mcp` 已記載唯讀邊界。README 與部署指南各有一處須補重送啟用條件。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "replyToken 失效後被迫改耗每月推播額度",
      "problem": "推播是有收件條件的替代方式。計入月訊息量與另收費是兩件事。",
      "evidence": "https://developers.line.biz/en/reference/messaging-api/#send-push-message https://developers.line.biz/en/docs/messaging-api/pricing/",
      "fix": "將推播改列為符合條件時的選項，說明月訊息量與方案計費。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "官方只說 replyToken 為短期效期，未列出具體使用條件",
      "problem": "官方明列收到 Webhook 後 1 分鐘內使用，並列出重送時的兩項例外。原文省略了這些實作條件。",
      "evidence": "https://github.com/line/line-developers-docs-source/blob/05768696127cf70a90b859b0acf20c1020071899/docs/en/reference/messaging-api/index.html.md#L4662-L4678",
      "fix": "補上 1 分鐘、實際可用時間會變動、單次使用與重送例外。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "LINE 平台逾時重送會造成重複執行",
      "problem": "原文遺漏平台重送預設關閉、啟用後未回 2xx 才會嘗試重送，以及其他原因也可能造成重複送達。",
      "evidence": "https://github.com/line/line-developers-docs-source/blob/05768696127cf70a90b859b0acf20c1020071899/docs/en/docs/messaging-api/receiving-messages/index.html.md#L164-L211",
      "fix": "寫清楚重送條件與送達限制，並以 webhookEventId 去重。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-09",
      "file": "SanHsien/gpt-ai-assistant/README.md",
      "issue": "第 64 行「讓 LINE redelivery」欠缺頻道須先啟用 Webhook redelivery 的前提。"
    },
    {
      "task": "T-20261227-09",
      "file": "SanHsien/gpt-ai-assistant-docs/docs/getting-started.md",
      "issue": "第 35 行只寫開啟 Use webhook，部署步驟欠缺另一項 Webhook redelivery 設定。"
    }
  ]
}
```
