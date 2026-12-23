---
id: "2026-11-24-brayden-chen-muse-ai-agent-10-use-cases"
title: "Brayden Chen YouTube 實測評析：《Muse 10 個實用玩法》——Meta 生態無縫打通、SOUL.md 跨代理遷移與電商反爬蟲／延遲限制"
source_url: "https://youtu.be/KXqfCnoHCcM"
source_platform: "youtube"
author: "Brayden Chen (@braydenchen)"
analyzed_at: "2026-11-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a2374b-c2f7-7a41-95db-630488f5a51f"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_images: 15
source_replies: 381
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 補讀後共看過 15 張畫面或圖片、381 則留言／平台顯示 381。先前紀錄：已完整解析影片資訊欄（含 13 段章節與 6 組 FAQ）、全片 10:14 音訊 Whisper 逐字稿（324 段）及全部 381 則 YouTube 留言（邀請碼洗版不抄錄）；未擷取影片畫面截圖。"
status: archived
cluster: 4
cluster_role: "Muse實測與限制"
short_title: "MetaMuse十種玩法與限制"
tags:
  - meta-muse
  - ai-agent
  - soul-md
  - meta-ecosystem
  - anti-bot
  - stripe
---

# Brayden Chen YouTube 實測評析：《Muse 10 個實用玩法》——Meta 生態無縫打通、SOUL.md 跨代理遷移與電商反爬蟲／延遲限制

- **來源影片**：[`youtu.be/KXqfCnoHCcM`](https://youtu.be/KXqfCnoHCcM)（頻道：`Brayden Chen`，發布於 `2026-09-24`，片長 `10:15`，`94,992` 次觀看、`584` 讚、`381` 則留言）
- **分析日期**：`2026-11-24`
- **當前狀態**：`⚪ 歸檔參考 (Archived — 不另開工單)`
- **相關交叉參照**：
  - [`notes/2026-11-10-asha-muse-registration-vpn-referral-evaluation.md`](./2026-11-10-asha-muse-registration-vpn-referral-evaluation.md)（Meta Muse 跨區註冊、年齡驗證與邀請碼機制評估）
  - [`notes/2026-11-24-lichangzhang-4-ai-employees-workflow-patterns.md`](./2026-11-24-lichangzhang-4-ai-employees-workflow-patterns.md)（留言 #45 提及 Meta Muse 近期隱私／權限問題與定位比較）

---

## 0. 原始資料盤點（資訊欄、10:14 逐字稿與 381 則留言）

- **10 個實測玩法（`00:00–07:57`）**：
  1. **Facebook Marketplace 上架二手物**：傳入閒置麥克風照片與 3 句要求，自動撰寫商品文案並送出刊登（片中畫面顯示當時仍在 Facebook 審核、尚未正式上架；資訊欄明確註明僅示範刊登，非已成交）。
  2. **Instagram / Threads 自動發文**：免經 Meta Business 後台或手動申請 API，約 10 秒完成發帖；片中 Muse 說明 Threads 定時發文每次仍要使用者親自點確認才會發出。
  3. **Facebook Marketplace 找二手辦公家具＋Messenger 議價**：依半徑（SF 30 miles）與預算篩選升降桌（\$90）／椅子（\$25），可寄送整理至 Gmail / WhatsApp，並透過 Messenger 直接與賣家約面交。
  4. **餐廳訂位**：以雲端瀏覽器自動開啟餐廳網站填寫手機／Email 完成早午餐訂位並收確認信。
  5. **定時蒐集開卡與賠償資訊**：每週五排程彙整銀行／信用卡開卡獎勵與集體訴訟資格（作者提醒敏感個資操作仍應由本人親自執行）。
  6. **社群熱門貼文研究**：抓取過去 24 小時 IG / Threads 指定主題爆款貼文與寫作結構。
  7. **旅遊郵輪規劃**：依時間與出發地（11–12 月、舊金山／洛杉磯）查詢郵輪，確認偏好的 Virgin 無墨西哥航線後改列其他業者與價格。
  8. **週末活動篩選**：依範圍（SF 35 miles）、興趣（WNBA 季後賽、古董與家具市集）與預算推薦週末行程。
  9. **購物研究（遭 Amazon 封鎖）**：實測查詢 MagSafe 腳架時，**Amazon 自動阻擋 AI Agent 請求**；作者改從 Reddit 與 Shopify 商店找推薦，再自行回購物平台下單。
  10. **YouTube 同主題封面研究**：蒐集同主題高表現影片之縮圖設計供參考。
- **`SOUL.md` 遷移與連接器生態（`07:57–09:06`）**：
  - **影片演示之跨代理匯入概念**：作者於該段示範請既有的 Claude / ChatGPT 將個人偏好與寫作風格整理為 `SOUL.md` 內容並填入 Muse 的 Soul 設定以加速冷啟動（屬影片示範，是否支援直接上傳檔案或等效跨平台匯入尚未經本庫實測）。
  - **設定頁可見整合**：Apple Calendar、Apple Reminders、Google Calendar、Google Docs、Instagram Messages、OpenTable、**Printify**（作者未實測商品上架）、**Wallet + Stripe**（影片設定頁描述）。付款整合的官方名稱為 **Link 的代理錢包（由 Stripe 提供）**，經使用者確認後可代為下單付款。[Stripe 官方公告](https://stripe.com/gb/newsroom/news/stripe-helps-meta-muse-shop-with-link)
- **用量與開放地區（`09:06–10:15`）**：
  - 作者實測玩半天消耗約 30% 週額度（每週重置一次）；錄影當日（`2026-09-23`）僅限美國開放，邀請碼雙方各得 10 億 Token。
- **381 則留言重點（大量推薦碼接力不予抄錄）**：
  - **速度限制（留言 #375 作者親回）**：回應速度偏慢，較適合「不要求即時回覆的每週／隔日定時背景任務」，不適合高即時性對話。
  - **電商反爬蟲封鎖擴大（留言 #328、#360、#364）**：日本用戶實測日本多家購物網站與 Amazon 同樣阻擋 Muse。
  - **權限與相容缺口**：不支援 iOS 17（#368）、WhatsApp 對話內容讀取受限（#289–290）、部分 Facebook 帳號連結異常導致 Messenger 讀不到對話（#244）。
  - **地區更新（留言 #372–373、#380）**：留言指出加拿大與日本後續已可直連。

---

## 1. 評估結論與不另開工單理由

- **核心價值**：Meta Muse 的真正差異化不在模型智商，而在**一階生態整合（Facebook Marketplace / IG / Threads / Messenger / WhatsApp）與零 API 申請門檻的行動端 UX**；另分析者建議可參考其 Soul 概念（影片 `07:57–09:06` 示範由 Claude/ChatGPT 整理 `SOUL.md` 內容填入 Muse），將使用者偏好外顯為獨立 Markdown 檔案以供跨 Agent 平台手動遷移（實際是否可直接匯入未經實測，亦未與其他冷啟動方案做成本效益比較）。
- **工程與風險邊界**：
  - 在影片示範的 Amazon 與部分留言回報的日本購物網站及當時測試條件下會遭反爬蟲防護阻擋（不推論所有具反爬蟲防護的網站皆不可用），實務上遇阻時建議退回公開討論區（Reddit）蒐集資訊並改由人工下單。
  - 涉及金流（Link 的代理錢包（由 Stripe 提供））、社群帳號授權與敏感個資時風險高（對應 `2026-11-10-asha` 與 `2026-11-24-lichangzhang` 筆記之資安提醒）。[Stripe 官方公告](https://stripe.com/gb/newsroom/news/stripe-helps-meta-muse-shop-with-link)
- **不另開工單理由**：本片屬消費級生活助手功能展示與限制紀錄，本庫已有 `agent-assets` SSOT 承載跨 Agent 偏好與規則遷移，且無需導入 Meta Muse 作為開發或自動化依賴，故採純歸檔參考。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 15 張畫面或圖片、381 則留言／平台顯示 381。
- 影響：與原文說法牴觸，正文已依此修正。
- 畫面：用法1 的刊登草稿為 Hollyland Lark M2、$60、cash only；Muse 回覆「已送出但還沒正式上架，Facebook 審核中」
- 畫面：Muse 明言 Threads 定時發文每次都要使用者親自點確認才會發出
- 畫面：Connectors 清單另有 Google Sheets／Slides／Tasks、Outlook、Messenger、Notion、Spotify、Tailscale 等；字卡註明部分工具插件需付費
- 畫面字卡與筆記一致：找家具 SF 30 miles、預算 200 美元以下（桌 $90、椅 $25）、半天約 30% 週額度、2026.09.23 僅限美國
