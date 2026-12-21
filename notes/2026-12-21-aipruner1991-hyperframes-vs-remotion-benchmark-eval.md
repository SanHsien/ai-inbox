---
id: "2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval"
title: "AI極簡析（@aipruner1991）《HyperFrames vs Remotion 三組實測》：安全區取捨、Token 暴增兩倍與遙測關閉參數"
source_url: "https://www.threads.com/@aipruner1991/post/DhDCl2jkmP8"
source_urls:
  - "https://www.threads.com/@aipruner1991/post/DhDCl2jkmP8"
  - "https://github.com/heygen-com/hyperframes"
  - "https://medium.com/@aipruner1991/heygen-%E9%96%8B%E6%BA%90-hyperframes-%E8%AE%93%E9%96%8B%E7%99%BC%E8%80%85%E7%94%A8%E7%B4%94%E7%B6%B2%E9%A0%81%E5%B0%B1%E8%83%BD%E5%8F%AB-ai-%E8%87%AA%E5%8B%95%E5%81%9A%E5%87%BA%E7%9F%AD%E5%BD%B1%E9%9F%B3-a9f46ae6ce55"
source_platform: "Threads"
author: "AI極簡析 (@aipruner1991)"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 8
source_replies: 6
source_review_note: "2026-12-21 透過未登入瀏覽器完整讀取主貼文（DhDCl2jkmP8，2026-12-17 19:11 UTC+8）、4 則作者自回、1 則社群提問與回覆、8 項輪播圖影（1 支比較影片、6 張實測資訊圖卡、1 張 3 組抽格對照表）；並以 gh api 複核 heygen-com/hyperframes 最新中繼資料（111,404 stars、Apache-2.0、倉庫約 594 MB 故未 clone）。Medium 全文未另開啟。"
status: archived
cluster: 2
cluster_role: "影片Skill實測"
short_title: "HyperFrames對比Remotion實測"
tags:
  - hyperframes
  - remotion
  - video-generation
  - agent-skills
  - token-cost
  - telemetry
  - threads
---

# AI極簡析（`@aipruner1991`）《HyperFrames vs Remotion 三組實測》

- **來源貼文**：[Threads `@aipruner1991`（`DhDCl2jkmP8`）](https://www.threads.com/@aipruner1991/post/DhDCl2jkmP8)（`2026-12-17 19:11 UTC+8`，378 瀏覽／5 讚／6 留言／11 分享；附 Medium 長文連結）
- **開源倉庫**：[`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)（`2026-12-21` `gh api` 複核：**`111,404` stars、`10,430` forks、`Apache-2.0`**、`pushed_at: 2026-12-21`）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（控制變因三組實測數據與環境／隱私參數留存，無立即影片產製需求，不預裝、不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md`](2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md)（10 個影片剪輯 Skills 清單含 `hyperframes`）
  - [`notes/2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval.md`](2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval.md)（基於 `hyperframes` 的 `MarketingAgent` 評估 `T-20261219-01`）

---

## 0. 三組對照實測數據（Grok CLI Agent 模式 + `gemini-4-argon-medium`）

題目為 10 秒直式咖啡店宣傳片（9 項規格）與 8 秒橫式產品發表片（10 項動態要求），比較 **HyperFrames（有裝 Skill）**、**HyperFrames（沒裝 Skill）**、**Remotion** 三組：

| 指標 | HyperFrames（有裝 Skill） | HyperFrames（沒裝 Skill） | Remotion |
| --- | --- | --- | --- |
| **基礎驗收（文字重疊／黑畫面／秒數）** | 滿分（9/9） | 滿分（9/9） | 滿分（9/9） |
| **直式社群安全區（TikTok / Reels 遮擋）** | **通過**（優惠按鈕縮進安全框） | 按鈕超出右下邊界易被遮擋 | 未特別處理安全區 |
| **Token 消耗（直式）** | **`129 萬`** | `53 萬` | — |
| **Token 消耗（橫式）** | **`171 萬`**（比 Remotion 多一倍以上） | `72 萬` | 低於有裝 Skill 組 |
| **10 秒動畫轉檔中位數（5 次）** | **`6.83 秒`**（`v0.10.46`，5 個平行截圖 worker） | 同左 | **`6.42 秒`**（舊版 `v0.8.164` 慢 2.5 倍的差距已抹平） |

---

## 1. 環境門檻、隱私參數與選型結論

- **本機環境限制**：必須 **`Node.js >= 22.19`**（Node 20 會直接拋錯中斷）且本機須安裝 **`FFmpeg`**。
- **隱私遙測關閉**：官方 Skill 執行時預設會提示回傳一次使用紀錄，可於環境變數設定 **`HYPERFRAMES_NO_TELEMETRY=1`** 關閉。
- **情境選型結論（實測作者建議）**：**只在批次製作直式社群短片時載入官方 Skill** 以守住平台按讚／說明安全框；橫式或一般影片不載入 Skill 可省下一半以上 Token 且驗收同為滿分。
- **其他註記**：圖卡提醒專案建立超過 280 天，近期漲星為小修補版再爆紅；作者亦於留言澄清本貼文展示影片多數係以 `tela + minimax h3` 製作，僅部分為 HyperFrames。
