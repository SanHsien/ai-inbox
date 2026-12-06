---
id: "2026-12-06-techbang-n8n-line-oa-recipes-eval"
title: "T客邦 n8n × LINE OA 四篇實作食譜合輯：RSS 推播、Google Drive 備份、Apify＋Gemini 美食代理與語音轉繁中（歸檔備查）"
source_url: "https://www.techbang.com/posts/125774-how-to-send-rss-to-line-with-n8n"
source_urls:
  - "https://www.techbang.com/posts/125774-how-to-send-rss-to-line-with-n8n"
  - "https://www.techbang.com/posts/127750-n8n-line-backup-gdrive#top"
  - "https://www.techbang.com/posts/127839-apify-gemini-point-assistant"
  - "https://www.techbang.com/posts/127784-n8n-auto-translate-line-voice"
source_platform: "T客邦 (techbang.com)"
author: "chris"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: partial
source_reviewed_at: "2026-12-06"
source_images: 8
source_replies: 0
source_review_note: "2026-12-06 已完整讀取四篇 T客邦文章全文、所有嵌入程式碼與 API JSON 範例（2025-10-14、2026-02-03、2026-02-10、2026-02-17；四篇合計 175 張操作截圖中，已透過組合網格視覺檢視每篇前 2 張共 8 張畫布／設定核心截圖，其餘重複性步驟點擊圖未逐張開啟）；留言區需登入會員，未登入狀態下顯示為 0 則。"
status: archived
cluster: 4
cluster_role: "T客邦LINE工作流"
short_title: "T客邦n8n串接LINE四例"
tags:
  - n8n
  - line-messaging-api
  - gemini
  - apify
  - google-drive
  - rss
  - archived-eval
---

# T客邦 n8n × LINE OA 四篇實作食譜合輯：RSS 推播、Google Drive 備份、Apify＋Gemini 美食代理與語音轉繁中（歸檔備查）

- **來源連結**：
  1. [`RSS 定時傳送新聞到 LINE`](https://www.techbang.com/posts/125774-how-to-send-rss-to-line-with-n8n)（`2025-10-14` 發布、`2025-12-25` 更新，`35` 圖）
  2. [`LINE 圖片與檔案自動備份至 Google 雲端硬碟`](https://www.techbang.com/posts/127750-n8n-line-backup-gdrive#top)（`2026-02-03` 發布、`2026-07-22` 更新，`55` 圖）
  3. [`Apify ＋ Gemini 自動抓取 Google Maps 商家評分與評論`](https://www.techbang.com/posts/127839-apify-gemini-point-assistant)（`2026-02-17` 發布、`2026-02-21` 更新，`56` 圖）
  4. [`n8n 自動轉譯 LINE 群組語音訊息（Gemini Analyze audio）`](https://www.techbang.com/posts/127784-n8n-auto-translate-line-voice)（`2026-02-10` 發布，`29` 圖）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（本機 `C:\GitHub\n8n` 實例已自 `2026-10` 起停用並依其 `ROADMAP.md` 凍結為唯讀備份，且庫內已收錄 `定時傳送新聞、氣象到-line-.json`、`line訊息api：推播訊息和回復-.json` 等近似工作流，因此整合歸檔不再對已停用實例開新任務）
- **相關交叉參照**：
  - [`notes/2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md`](./2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md)（開源 27 節點 LINE 家庭群組 Bot 與實戰排查經驗）
  - [`notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md`](./2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md)（LINE OA 推播免費額度收緊後建議改用 Telegram 之實務補充）

---

## 0. 原始資料與四篇架構盤點

| 篇名 | 觸發方式 | 核心節點與外部 API 組合 | 實作亮點與原稿潛在坑點（審查核對） |
| :--- | :--- | :--- | :--- |
| **1. RSS → LINE** | `Schedule Trigger`（`9am`） | `RSS Read` (Google News) → `HTTP Request` (`tinyurl.com`) → `Edit Fields` → `Aggregate` → `POST /v2/bot/message/broadcast` | 示範先用 `Aggregate` 合併多篇再以 `.replaceAll(",", "")` 清陣列逗號；**注意走 `/broadcast` 會消耗 LINE 官方帳號有限推播訊息則數** |
| **2. LINE → Google Drive** | `Webhook POST` | `Filter` (`image` OR `video` OR `file`) → `Code`（依 `groupId \|\| userId` 對應 `folderMap`）→ `GET api-data.line.me/.../content` → `Google Drive Upload` → `POST /message/reply` | 實作群組／個人資料夾分流、時間戳命名與零推播額度消耗的 `replyToken` 回覆；**原稿程式片段第 8 行 `const defaultFolderId = 'folder;` 漏了右側單引號，直接貼上會 SyntaxError** |
| **3. LINE 觸發 Apify＋Gemini 美食報告** | 同條 `Webhook` 分支 | `Filter` (`text contains "好評推薦："`) → 群組 ID 白名單 `Code` → `Apify (Google Maps Scraper)` (`minRating: 4.2`, `1 month`, `maxReviews: 10`) → `Get dataset items` → `Aggregate` → `Basic LLM Chain` (`gemini-2.5-flash`) 輸出 `<table>` HTML → `Gmail` → `POST /message/reply` | **踩雷警報**：Apify 地圖爬蟲實測需時 2–3 分鐘（原文亦自述需 2–3 分鐘），遠超 LINE Messaging API `replyToken` 有效期限；若流程跑完再打 `/message/reply` 往往失效，實務應改走 `Gmail`＋`/push`（或先即刻 `/reply`「查詢中」） |
| **4. LINE 群組語音轉繁中** | 同條 `Webhook` 分支 | `Filter` (`type == "audio"`) → 群組白名單 `Code` → 下載 `api-data.line.me` Binary → `Gemini Analyze audio` (`gemini-2.5-flash`) → `POST /message/reply`（剔除 Prompt 原字） | 示範共用同一個 `Webhook` 透過多個 `Filter` 分支演進成「存檔＋查店＋語音轉寫」三合一 LINE OA，並明確設定 `allowedGroups` 白名單擋未授權群組 |

---

## 1. 對現有庫與未來重啟的參考價值

1. **單一 LINE Webhook 多路複用模式**：第 2、3、4 篇串聯呈現「`Webhook` → 依 `message.type` 或指令前綴 `Filter` → `allowedGroups` 權限閘門」的漸進擴充法，對照 [`castlen3/line-family-comment-bot`](./2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md) 的開源 27 節點模板更具模組可讀性。
2. **`replyToken` 時效與額度取捨**：個人低頻群組互動可優先用 `/message/reply` 避免推播額度消耗；但凡涉及爬蟲（Apify）或長耗時任務，不可期待 2 分鐘後仍能成功用同一組 `replyToken` 回覆。
3. **本機備份盤點**：`C:\GitHub\n8n` 已存有 `定時傳送新聞、氣象到-line-.json`（`32` 節點）與 `line訊息api：推播訊息和回復-.json`（`10` 節點）；日後若維護者依 `C:\GitHub\n8n\ROADMAP.md` 重新啟用新實例，可將本篇整理的白名單檢查與 Apify `/reply` 時效注意事項作為改版參考。
