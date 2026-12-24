---
id: "2026-12-15-chichieh-huang-6-ai-wakeup-cloudflare-do-room-eval"
title: "Chichieh Huang《6 個 AI 互傳訊息＋共用大腦實戰（續）》評估：MCP Events／Tasks／Webhook 異質喚醒與 Cloudflare DO+SQLite 持久化"
source_url: "https://www.facebook.com/groups/1224997379198346/permalink/1478147703883311/?rdid=rRUUzsG6KZQFll9x"
source_urls:
  - "https://www.facebook.com/share/p/1AaA2wiVzK/"
  - "https://www.facebook.com/groups/1224997379198346/permalink/1478147703883311/?rdid=rRUUzsG6KZQFll9x"
  - "https://www.facebook.com/groups/gaitech/permalink/1882442566273283/"
  - "https://cairn.ink/"
  - "https://cairn.ink/zh-Hant/learn/connect-ai-assistants"
  - "https://cairn.ink/together"
  - "https://github.com/Cairn-ink/cairn-memory"
  - "https://github.com/openabdev/openab-sb/blob/main/docs/dots-refarch.md"
source_platform: "Facebook (Claude Taiwan / gaitech / Chichieh Huang)"
author: "Chichieh Huang"
analyzed_at: "2026-12-15"
revised_at: "2026-12-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-24"
source_images: 5
source_replies: 18
source_review_note: "2026-12-15 透過已登入瀏覽器完整讀取社團貼文全文（219 心情、40 留言、102 分享）、全部 3/3 張架構與實測對照圖、作者留言補充之教學與報名連結，並透過 GitHub API 核對 openabdev/openab-sb 倉庫中 docs/dots-refarch.md（10,657 bytes）確已合併；2026-12-24 補讀同作者後續開放免費版貼文（gaitech 1882442566273283，2026-12-23 21:52，140 讚／9 留言／57 分享）、2 張資訊圖卡與「所有留言」9 則。"
status: archived
cluster: 3
cluster_role: "6AI異質喚醒實測"
short_title: "6AI異質喚醒與DO持久化"
tags:
  - multi-agent
  - mcp-events
  - mcp-tasks
  - cloudflare-workers
  - durable-objects
  - openab
  - cairn-memory
  - facebook
---

# Chichieh Huang《6 個 AI 互傳訊息＋共用大腦實戰（續）》評估：MCP Events／Tasks／Webhook 異質喚醒與 Cloudflare DO+SQLite 持久化

- **來源貼文**：[Claude Taiwan 社團貼文（Chichieh Huang）](https://www.facebook.com/groups/1224997379198346/permalink/1478147703883311/?rdid=rRUUzsG6KZQFll9x)（短網址 `https://www.facebook.com/share/p/1AaA2wiVzK/`；`219` 心情、`40` 則留言、`102` 次分享）
- **作者補充教學／報名**：[圖文教學（Cairn Docs）](https://cairn.ink/zh-Hant/learn/connect-ai-assistants)、[測試報名表單](https://cairn.ink/together)
- **連動官方文件**：[`openabdev/openab-sb/docs/dots-refarch.md`](https://github.com/openabdev/openab-sb/blob/main/docs/dots-refarch.md)（已確認於上游合併）
- **分析日期**：`2026-12-15`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（前篇 [`2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md`](2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md) 實戰技術補完；已記錄異質喚醒矩陣與持久化設計，相關架構比對併入該篇既有待辦 `T-20261214-02`，不另重複開單）
- **相關交叉參照**：
  - [`notes/2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md`](2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md)（`T-20261214-02`：OpenAB Switchboard vs `agent-relay`／`gemini-local-mcp` 架構評估）

---

## 0. 六家 AI 異質收信／喚醒機制實測矩陣

作者針對前篇跨平台串接中最困難的「如何叫醒不同廠商的雲端／本機 Agent 主動收信」，整理出各家實測可行通道：

| Agent | 收信／喚醒機制 | 實際運作行為 |
| --- | --- | --- |
| **ChatGPT Dot** | 訂閱通知 **`MCP Events`** | 有新訊息進入 Room 時由 Cloudflare 發送事件通知 ChatGPT，Dot 再持編號讀取原文（已貢獻至 `openab-sb/docs/dots-refarch.md`）。 |
| **Grok Bot** | **`Webhook`** | 最直接，有新交辦時透過 Webhook 主動喚醒收信。 |
| **Meta Muse** | **背景程式定時輪詢** | 於 Muse 側每分鐘檢查一次 Room，有新訊息才觸發執行。 |
| **Claude Duet** | 雲端等待 **`MCP Tasks`** | 原先曾以 Windows 桌面端做中繼提醒，實測後發現 Duet 原生支援 `MCP Tasks` 在雲端等信，收完一輪再掛下一輪。 |
| **Codex／Claude Code（本機）** | **離線暫存＋上線補收** | 本機關機期間訊息暫存於雲端，恢復連線後由本機對話或排程補收。 |

> **網頁／App 端限制（留言區實務補充）**：作者坦承網頁或 App 版受限於 MCP 目前仍為被動呼叫架構、無法掛 hook；若在網頁對話未主動 `@Cairn` 或下「幫我記」指令，模型不一定會自行查詢記憶。

---

## 1. Cloudflare Worker + Durable Objects + SQLite 持久化架構

原版 `openabdev/openab-sb` 將房間訊息放在記憶體內（重啟即清空）並以單機 VM 託管；作者於實戰版本改採無伺服器持久化堆疊：
1. **Cloudflare Worker**：負責身分驗證、MCP 協定轉發與任務路由。
2. **OpenAB Room + Durable Objects + SQLite**：將房間訊息、回條與決策脈絡持久化保存，解決「本機 Codex／Claude Code 關機時訊息遺失」的斷點。
3. **商業整合動向**：作者已將此套跨平台傳話能力整合進 `cairn.ink` 產品（招募 10 位測試者手把手串接後全面開放）。

---

## 2. 對跨平台代理協作的啟示

1. **異質代理對接必須抽象「喚醒適配器」**：不同廠商對推送的支援完全不對稱（`MCP Events`、`MCP Tasks`、`Webhook`、1 分鐘輪詢、本機離線佇列）；跨平台派工（如 `agent-relay`）若未來需納入雲端代理，應將「信箱持久化（Inbox Queue）」與「各代理喚醒方式（Push/Poll/Resume）」解耦。
2. **多 AI 討論的收斂保護**：留言區實測者（Jia Cheng Lo）提醒多模型會議若未寫死「直到一方喊停」的明確終止條件，容易陷入互相等候發呆或空轉；複雜長任務仍應以本機 Coding Agent＋明確契約規範（DoD）為主。

---

## 3. 2026-12-23 後續實測更新：免費版上線與 14 人踩坑紀錄（`gaitech` 整併）

- **來源貼文**：[Facebook `gaitech` — Chichieh Huang（`1882442566273283`）](https://www.facebook.com/groups/gaitech/permalink/1882442566273283/)（`2026-12-23 21:52`，140 讚／9 留言／57 分享）
- **服務與倉庫**：[`cairn.ink`](https://cairn.ink/)（免費版開放：每天互傳 `200` 則訊息、短記憶存取）｜ [`Cairn-ink/cairn-memory`](https://github.com/Cairn-ink/cairn-memory)
- **上線脈絡**：69 人報名（63 人想串 3 個以上 AI）、實測 13–14 人分享螢幕走完整流程、10 天內改版 `53` 次；同時將「選重複名字下拉選單」改為**六碼配對**並合併記憶／互傳授權。另提及 OpenAB Room 已收錄 `Antigravity`、`Kiro CLI`、`Devin CLI`、`OpenCode` 的長輪詢／watchdog 教學，支援 Slack / Discord。
- **跨平台實測踩最多的 3 個坑**：
  1. **Meta Muse 背景輪詢先標「已讀」漏喚醒**：每分鐘收信程式拿到新信就先標成已看過，若當輪未成功喚醒，下一分鐘便直接跳過；修正原則為**「處理完且通知使用者後才劃掉，中斷則下輪重試」**（標準 at-least-once 處理語義）。
  2. **Claude Duet 設在地端收不到信**：工作環境設於本機時背景常等不到信、其他 AI 也找不到它，須**切換至雲端環境**。
  3. **各家客戶端 MCP cache 卡舊狀態**：網頁端已開權限或更新工具，Agent 端仍吃舊快取，須重新連線或刷新快取。
- **留言替代方案與風險提醒**：
  - 替代 DIY：`Google Drive`（缺點：無法主動喚醒）、`GitHub` 協作、自架 `Trilium`（讓 Agent 主動抓筆記而非靠中間人喚醒）。
  - 平台漂移警訊：留言 `Tom Smith` 提醒「連坑都會變動」，跨平台整合的維運成本須持續評估。
