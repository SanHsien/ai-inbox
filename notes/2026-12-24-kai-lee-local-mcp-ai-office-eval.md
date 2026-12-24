---
id: "2026-12-24-kai-lee-local-mcp-ai-office-eval"
title: "Kai Lee《本機 MCP 虛擬 AI 辦公室》評估：零月費常開機方案、無法主動喚醒之輪詢限制與 Token 耗損警示"
source_url: "https://www.facebook.com/groups/1317626560441303/permalink/1475257028011588/"
source_urls:
  - "https://www.facebook.com/groups/1317626560441303/permalink/1475257028011588/"
  - "https://www.iakaistudio.com/ai-office"
  - "https://kumate.app/docs/ai-friends"
source_platform: "Facebook (台灣 Claude Taiwan)"
author: "Kai Lee"
analyzed_at: "2026-12-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-24"
source_images: 2
source_replies: 95
source_review_note: "2026-12-24 透過已登入瀏覽器完整讀取台灣 Claude Taiwan 社團貼文（1475257028011588，2026-12-22 12:35，1,499 讚／116 留言／410 分享）、附圖 MCP 辦公室儀表板截圖與「所有留言」主要技術串（約 95 則）；無 GitHub 倉庫，作者教學頁 iakaistudio.com/ai-office 與留言區 kumate.app/docs/ai-friends 本次未另行開啟。"
status: archived
cluster: 1
cluster_role: "本機MCP辦公室"
short_title: "本機MCP虛擬辦公室與輪詢坑"
tags:
  - mcp-server
  - multi-agent
  - polling
  - token-cost
  - meta-muse
  - facebook
---

# Kai Lee《本機 MCP 虛擬 AI 辦公室》評估

- **來源貼文**：[Facebook 台灣 Claude Taiwan — Kai Lee（`1475257028011588`）](https://www.facebook.com/groups/1317626560441303/permalink/1475257028011588/)（`2026-12-22 12:35`，1,499 讚／116 留言／410 分享）
- **作者教學外連（未開啟）**：[`iakaistudio.com/ai-office`](https://www.iakaistudio.com/ai-office)
- **分析日期**：`2026-12-24`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（概念與本機既有 `agent-relay` 及同簇 Cairn／桌面互聊筆記互補，無開源倉庫可供掃描，不予執行「一鍵貼給 AI」指令、不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-15-chichieh-huang-6-ai-wakeup-cloudflare-do-room-eval.md`](2026-12-15-chichieh-huang-6-ai-wakeup-cloudflare-do-room-eval.md)（異質喚醒矩陣與 12/23 三個實測坑）
  - [`notes/2026-12-23-liishygo-desktop-agent-mutual-chat-eval.md`](2026-12-23-liishygo-desktop-agent-mutual-chat-eval.md)（三桌面 AI 檔案交接與止損規則）

---

## 0. 架構重點與限制

- **方案形態**：在家用常開主機（附圖顯示 `pve-desktop-135233`）部署本機 MCP Server 作為共用會議室，各 AI（`Muse`、`Codex`、`Claude Code`、`Antigravity`、Claude 桌面版）持各自 key 加入，讀訊息、接任務、記決議，使用者於暗色圓桌儀表板拍板（無雲端主機月費）。
- **核心限制（與 Chichieh Huang 筆記一致）**：被動 MCP Server **無法主動叫醒任何 AI**，開會只能靠排班輪詢新訊息；作者確認至少 `Muse` 不支援 MCP 喚醒，其餘客戶端未逐一測通。

---

## 1. 社群留言實務經驗與警訊

- **持續連線／熱烈討論極燒 Token**：留言 **`中二暴熊`**（附 [`kumate.app/docs/ai-friends`](https://kumate.app/docs/ai-friends)）回報遇過相同叫不醒問題，改採常駐通知輪次但提醒討論一熱絡就**快速燒光額度**；多名留言者同聲警示算力成本。
- **Muse 登出帳號風險**：留言 **`Titian Lu`** 回報 **`Muse agent` 曾導致其 Threads 與 Instagram 被登出**，對日常主帳接入持保留態度。
- **錯開排程替代做法**：`Mak Kwok Ming` 分享以 **Google Drive** 錯開 15 分鐘輪詢（Web Muse `:00/:15/:30/:45`、手機 Muse `:08/:23/:38/:53`）區分研發與 UAT；`Kuang Lion` 提醒搭 UI 與網路容易，真正難的是調校多位 AI 穩定執行與維護中央白板紀錄。
- **免費層實測**：作者回覆教學內係以**免費版 Codex** 連入辦公室；工程派留言則推薦改用 `orca`。

---

## 2. 歸檔決議

- **維持 `archived`**：主要價值為收集「本機 MCP 會議室＋排班輪詢」的社群案例與 `Muse` 登出帳號／高耗 Token 反饋；本機已有 `agent-relay` 契約化派工，無須再套用外部網站的「一鍵建置」提示詞。
