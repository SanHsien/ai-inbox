---
id: "2026-12-21-maplekuo-yourwhitepeach-claude-duet-12-cases-eval"
title: "Maple Kuo 轉譯 @YourWhitePeach《Claude Duet 12 個使用案例》盤點：多 Agent 分工、高耗額度回饋與社群疑問"
source_url: "https://www.facebook.com/groups/1224997379198346/permalink/1482090130155735/"
source_urls:
  - "https://www.facebook.com/groups/1224997379198346/permalink/1482090130155735/"
  - "https://x.com/yourwhitepeach/status/2133794493447213541"
source_platform: "Facebook (Claude Taiwan)"
author: "Maple Kuo（譯自 @YourWhitePeach）"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 3
source_replies: 20
source_review_note: "2026-12-21 透過瀏覽器完整讀取 Facebook Claude Taiwan 社團貼文（1482090130155735，2026-12-19 16:36）、3 張繁中化附圖（Claude Duet 頻道列表 1–12 與 AI 每週用量監控小工具）及所有可見留言（含作者補貼之 X 原文連結 x.com/yourwhitepeach/status/2133794493447213541，X 原文未另行開啟）。"
status: archived
cluster: 1
cluster_role: "Duet十二案例盤點"
short_title: "Claude Duet 12案例與多Agent分工"
tags:
  - claude-duet
  - meta-muse
  - multi-agent
  - quota-burn
  - personal-agent
  - workflow
---

# Maple Kuo 轉譯 `@YourWhitePeach`《Claude Duet 12 個使用案例》盤點

- **來源貼文**：[Facebook Claude Taiwan — Maple Kuo（`1482090130155735`）](https://www.facebook.com/groups/1224997379198346/permalink/1482090130155735/)（`2026-12-19 16:36`，361 讚／20 留言／142 分享）
- **原文連結（作者於「所有留言」補充，未另開 X）**：[`@YourWhitePeach`（`2133794493447213541`）](https://x.com/yourwhitepeach/status/2133794493447213541)
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（個人多 Agent 頻道化分工參考案例與額度耗損回饋，無開源倉庫或新工具，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-11-12-austinlo49-claude-duet-resets-fable52.md`](2026-11-12-austinlo49-claude-duet-resets-fable52.md)（Claude Duet 研究預覽與 limit resets）
  - [`notes/2026-12-21-hujiaxi-orca-ide-bots-vs-muse-herdr-eval.md`](2026-12-21-hujiaxi-orca-ide-bots-vs-muse-herdr-eval.md)（Orca IDE Bots / Muse / Duet / Herdr 定位比較）

---

## 0. 原作者 12 個 Claude Duet 頻道案例與其他 Agent 分工

1. **Claude Duet 12 個頻道（依附圖 1–2 繁中介面整理）**：
   - `1-交易工作台`（圖表分析、反駁意見、新聞與資料蒐集）、`2-YouTube短影片`（3 頻道製作與上傳管理）、`3-Coupang評論`、`4-Postype網路小說`（BL 類轉與 Muse 合作）、`5-X交易AI`（縮圖與 ICT 術語邏輯查錯）、`6-部落格`（Blogger 全交 Claude；Naver 交 Bird）、`7-交易`（BTC／Nasdaq 對話腦力激盪）、`8-音樂工作室`、`9-繪圖`（白道犬圖，串接 Codex 與 Gemini）、`10-Claude小工具`（見附圖 3 之每週用量監控小工具）、`11-AppStore遊戲`、`12-小遊戲`（CrazyGames / Toss）。
2. **其他 Personal Agent / CLI 分工**：
   - **Muse**：IG 輪播帳號、Threads 管理（譯者 Maple Kuo 本人亦稱目前用 Muse 多於 Duet，偏重消滅新聞 clickbait）。
   - **Grok**：路怒侵權檢舉；**Pickle**：刷米／競賽／新股申購；**Bird**：Naver 部落格與日常；**hark momo**：育兒查詢。
   - **GPT + `codex cli`** / **Gemini + `agy cli`**：大量產圖（Nano Banana）。
3. **附圖 3（AI 每週用量監控小工具）**：深色卡片顯示每週重置倒數與百分比（示範值：`Muse 100%`、`Claude 60%`、`Gemini 18%`、`ChatGPT 29%`、`Grok 45%`）。

---

## 1. 社群留言關鍵反饋與實務限制

- **與 Claude Code / 一般對話的差異混淆**：多位留言者表示看不出這些案例為何非用 Duet 不可；譯者回應現在各家比的是生態整合（故自己較常用 Meta 生態的 Muse）。正向回饋則集中於「按頻道名稱啟動背景工作」與「透過 Duet 遠端操控家裡本機 CLI」。
- **額度消耗極快（費用風險）**：留言者 `HN Yeh` 稱 3 天燒 `$500`；`吳永隆` 稱每日不到 8 小時燒 `$75`（合併 3D 遊戲、整併百份簡報與生成樂譜／音訊）；另有兩名留言者反映免費／付費額度皆耗得極快。
- **Muse 用量抓取限制**：留言 `Frank Chang` 針對附圖 3 提醒「外部抓不到 Muse 的額度」，顯示跨平台統一用量儀表仍有 API／權限限制（與本機不碰瀏覽器 Cookie 的原則一致）。
- **雲端 Agent 的實體邊界**：`米慶雲` 提醒若實體執行與決策負擔仍在人身上，雲端 Agent 僅止於建議與提醒。

---

## 2. 歸檔決議

- **維持 `archived`**：主要價值在於記錄「依業務領域拆頻道」的實戰配置與社群對 **Duet 高耗額度**、**Muse 外部難抓用量** 的真實回饋；無須新增待辦。
