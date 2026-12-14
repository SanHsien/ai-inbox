---
id: "2026-12-05-will-muse-bot-invite-1b-tokens-eval"
title: "Will 保哥《Muse Bot 邀請碼交換所（10 億 Tokens 活動）》評估：閉源雲端託管 Agent 定位與不導入決議"
source_url: "https://www.facebook.com/100064322940906/posts/1619370000217083/"
source_platform: "Facebook"
author: "Will 保哥的技術交流中心"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-musebot"
status: archived
cluster: 1
cluster_role: "雲端託管Agent動態"
short_title: "Muse Bot邀請碼評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 8
source_review_note: "2026-12-05 已完整讀取 Facebook 貼文全文（Will 保哥的技術交流中心 posts/1619370000217083，分享短網址 1WuiJKWajS，計 184 心情、26 留言、21 分享）、邀請碼交換頁連結（muse-invite-6tq.pages.dev）及可見留言（含陳嘉慶找不到兌換處、劉睿昕反映 VPN 無法申請、Ivy Charlotte 對比 grokbot 與留言互貼邀請碼）。因屬閉源託管 SaaS 促銷與課程導流且本機已有自建 Hermes/agent-relay 體系，直接歸檔不開待辦。"
tags:
  - muse-bot
  - cloud-agent
  - promotion
  - saas
---

# Will 保哥《Muse Bot 邀請碼交換所（10 億 Tokens 活動）》評估：閉源雲端託管 Agent 定位與不導入決議

- **來源連結**：
  - Facebook 貼文：[Will 保哥的技術交流中心（posts/1619370000217083）](https://www.facebook.com/100064322940906/posts/1619370000217083/)（短網址 `https://www.facebook.com/share/1WuiJKWajS/`，`2026-12-02` 發表）
  - 邀請碼交換頁：[`muse-invite-6tq.pages.dev`](https://muse-invite-6tq.pages.dev/)
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（閉源雲端託管產品促銷與課程導流，不導入本地工作流）

---

## 0. 原始資料盤點（貼文與留言區反饋）

- **貼文內容**：分享「Muse 邀請碼交換所」網頁，主張註冊 Muse Bot 後 48 小時內輸入推薦碼可獲得「永久有效 10 億 Tokens 額度」，並同步推廣《Muse Bot 實戰全攻略》課程。
- **留言區實測狀況（`8` 則可見主留言）**：
  - `陳嘉慶` 反映「竟然找不到兌換的地方了」；`劉睿昕` 反映「VPN 都無法申請」；多數留言為網友互貼邀請碼（`A6E9ZO`、`CSX1OF`、`Z9KQOA`、`GQ5GJ4`）。
  - 同粉絲頁後續討論（`12/04` 貼文留言）亦有用戶反映「一直要核可很囉唆」、「token 消耗快」。

---

## 1. 落差核對與歸檔結論

- **對應現有系統 / 專案**：
  - 本機已具備 **Hermes Agent + `agent-relay` + Claude Code / Codex** 多 Agent 體系，可在本機執行並接本機檔案系統、瀏覽器、排程與 Git worktree；資料是否外傳取決於模型供應商、外部工具與設定。依 2026-12-13 審查所引 [Claude Code 資料流文件](https://code.claude.com/docs/en/data-usage#local-claude-code-data-flow-and-dependencies)，本機執行仍會透過網路傳送提示與模型輸出；本筆記未查證完整部署資料流及金鑰保存方式，不保證金鑰或資料完全留在本機。
  - **不導入原因**：(1) `Muse Bot` 屬閉源雲端託管商業服務，註冊與區域風控不透明；(2) 所謂「10 億 Tokens」受限於平台指定模型與活動條款（已有用戶反映兌換入口不明或註冊受限）；(3) 本機任務自動化與跨裝置執行需求已由現有架構完整覆蓋。
- **歸檔結論**：維持 `archived` 作為產業動態存檔，不建立待辦任務。
