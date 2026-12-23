---
id: "2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval"
title: "Magic Ai art／巫昆誼《Meta Muse AI 台灣正式上線實測》評估：10 秒分段生成、中文口播缺陷與 Google/Meta 連接器邊界"
source_url: "https://www.facebook.com/groups/sdaitw/permalink/1601479158422666/"
source_urls:
  - "https://www.facebook.com/groups/sdaitw/permalink/1601479158422666/"
  - "https://www.facebook.com/permalink.php?story_fbid=pfbid0JkY1BDkmMgFVp6rrYdkVsGpFhxRhaoBWtySVnXM7KAQzGsUdf6XTfRWk8VJQB5yJl&id=61552028536072"
  - "https://youtu.be/jcUevW06fhQ"
source_platform: "Facebook (Stable Diffusion 台灣社群v2) / YouTube"
author: "巫昆誼 / Magic Ai art"
analyzed_at: "2026-12-10"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 3
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 3 則／平台顯示 3（留言已齊；影片畫面仍未抽看）。先前紀錄：2026-12-10 透過未登入瀏覽器完整讀取社團貼文主文（2026-12-10 19:48 發表）、轉分享粉專原文、1/1 張封面拼接圖與社團全部 1/1 則留言（作者補上 YouTube 影片 jcUevW06fhQ），並以 yt-dlp + 本機 Whisper (RTX 3060 CUDA) 完成 703 秒影片逐字稿轉寫（192 行）；受未登入限制，社團發文者個人連結、獨立相片頁與原粉專 1 則隱藏留言無法取得，且影片畫面未抽格檢視。"
status: archived
cluster: 1
cluster_role: "Muse台灣上線實測"
short_title: "Meta Muse台灣上線實測"
tags:
  - muse-bot
  - meta-muse
  - ai-video
  - google-workspace
  - facebook
  - youtube
---

# Magic Ai art／巫昆誼《Meta Muse AI 台灣正式上線實測》評估：10 秒分段生成、中文口播缺陷與 Google/Meta 連接器邊界

> [!NOTE] 資料來源：已完整讀取 Facebook 社團貼文與轉分享粉專原文，並以 `tools/video_transcript.py`（`yt-dlp` 下載音訊 + `faster-whisper` CUDA 轉寫）取得 YouTube 教學影片 [`jcUevW06fhQ`](https://youtu.be/jcUevW06fhQ)（`703` 秒）完整逐字稿（`192` 行）；Whisper 轉寫已知誤聽如 `Cdance`（Seedance）、`Mata/Metal`（Meta）、`Botsap`（WhatsApp）、`數位全包`（數位錢包）、`Reals 的 Video Scale`（對應貼文所述 `Muse Video Skill`）；**影片畫面未抽格檢視**。

- **來源連結**：
  - 社團貼文：[Stable Diffusion 台灣社群v2（巫昆誼）](https://www.facebook.com/groups/sdaitw/permalink/1601479158422666/)（`2026-12-10 19:48` 發表）
  - 來源粉專：[Magic Ai art](https://www.facebook.com/permalink.php?story_fbid=pfbid0JkY1BDkmMgFVp6rrYdkVsGpFhxRhaoBWtySVnXM7KAQzGsUdf6XTfRWk8VJQB5yJl&id=61552028536072)
  - 教學影片：[YouTube《Meta Muse AI 台灣正式上線怎麼用？從註冊、生成影片到串接 Google 工具》（11:43）](https://youtu.be/jcUevW06fhQ)
- **分析日期**：`2026-12-10`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（產品台灣區開放動態與實測紀錄，維持既有不導入閉源託管 SaaS 決議）
- **相關交叉參照**：
  - [`notes/2026-12-05-will-muse-bot-invite-1b-tokens-eval.md`](2026-12-05-will-muse-bot-invite-1b-tokens-eval.md)（`Muse Bot` 10 億 Token 活動與不導入決議）
  - [`notes/2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md`](2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md)（`Muse` 遠端橋接權限邊界）

---

## 0. 原始資料盤點（貼文、封面圖與 703 秒影片逐字稿）

- **上線與帳戶機制（`2026-12-10` 凌晨台灣開放）**：
  - 免 VPN 即可直接使用 Facebook 帳號偵測註冊，免費方案給予每週重置額度（作者實測生成數十支短片仍未用完），設定內仍提供刮刮樂邀請碼雙向領取 `10 億 Token`。
- **影片生成實測表現與限制（逐字稿 `01:29–07:34`）**：
  - **時間控制**：預設每段固定 `10 秒`；直接指定非 10 秒往往不準，較穩作法是生成 10 秒後再下指令「補 5 秒」。
  - **強項**：單張產品圖轉「直播帶貨風」或 6 張分鏡圖串接 `1 分鐘` SCP 預告片時，社群互動 UI（讚、愛心、即時滾動留言）擬真度高。
  - **弱項**：(1) **中文口播與中文字幕錯字偏多**（實測「日本旭光黑松」出現大量誤聽與錯字，作者第二輪改用英文台詞）；(2) 自產 BGM 品質普通，建議自行上傳外部 BGM 由其自動循環補齊；(3) 作者另示範在 Codex 安裝 `Muse Video Skill` 輔助撰寫分鏡提示詞後貼回執行。
- **連接器與整合範圍（逐字稿 `07:39–10:44`）**：
  - 支援串接 Google 全家桶（Gmail、Google Calendar、Drive、Sheets）、Meta 自家平台（Facebook、Instagram、Threads）、GitHub、WhatsApp 訊息頻道與數位錢包（作者提醒代理無權讀取信用卡帳密明細）。

---

## 1. 對現有系統的啟發與歸檔決議

- **不改變既定不導入決議**：儘管 Meta Muse AI 已解除台灣地區限制並提供高免費額度與便捷的 OAuth 連接器，但其仍屬閉源雲端託管 SaaS。依本庫資料與憑證隔離原則，**不將個人主要 Gmail、Google Drive、GitHub 寫入權限授權給閉源雲端 Agent**；中文影片口播與程式化影音生產仍維持本機可控方案（Seedance／ElevenLabs／Remotion／本機 Whisper）。
- **歸檔結論**：維持 `archived` 作為 Meta Muse AI 台灣區上線時間點（`2026-12-10`）與實測優缺點存檔，不建立待辦任務。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 3 則／平台顯示 3（留言已齊；影片畫面仍未抽看）。
- 影響：不影響原結論。
- 沒有新的實質資訊。
