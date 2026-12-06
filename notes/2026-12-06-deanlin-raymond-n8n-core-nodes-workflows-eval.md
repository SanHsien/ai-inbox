---
id: "2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval"
title: "林鼎淵×雷蒙三十《n8n 核心節點模式、SEO 關鍵字矩陣與客製群發實戰》（含 36 分鐘 YouTube 實作逐字稿與本機備份對照）歸檔備查"
source_url: "https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E6%8E%8C%E6%8F%A1%E9%87%8D%E8%A6%81%E7%AF%80%E9%BB%9E-node-%E4%BD%BF%E7%94%A8%E6%83%85%E5%A2%83-set-loop-over-items-if-code-http-request-wait-e8c804619b57"
source_urls:
  - "https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E5%9C%A8-google-sheet-%E8%87%AA%E5%8B%95%E5%BB%BA%E7%AB%8B-seo-%E9%97%9C%E9%8D%B5%E5%AD%97%E7%9F%A9%E9%99%A3-eeb1e6e2e2ba"
  - "https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E6%8E%8C%E6%8F%A1%E9%87%8D%E8%A6%81%E7%AF%80%E9%BB%9E-node-%E4%BD%BF%E7%94%A8%E6%83%85%E5%A2%83-set-loop-over-items-if-code-http-request-wait-e8c804619b57"
  - "https://raymondhouch.com/lifehacker/digital-workflow/n8n-automated-custom-emails/"
  - "https://www.bnext.com.tw/article/83041/how-to-use-n8n-2025"
video_url: "https://www.youtube.com/watch?v=CgPEN3sewwA"
source_platform: "Medium (@dean-lin) ＋ raymondhouch.com ＋ 數位時代 ＋ YouTube"
author: "林鼎淵 (Dean Lin) ＋ 侯智薰 (雷蒙)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: partial
source_reviewed_at: "2026-12-06"
source_images: 14
source_replies: 0
source_review_note: "2026-12-06 已完整讀取兩篇 Medium（2025-01-14）全文、雷蒙寄信文（2024-12-17）與數位時代長文（2025-04-23）全文；透過組合網格視覺檢視 14 張核心工作流／介面標註圖；以 WP REST API 確認雷蒙寄信文為 0 則留言（Medium 為技術專欄無展開對話，數位時代無留言區）；並以 yt-dlp 取得嵌入 36 分鐘實戰影片 CgPEN3sewwA 之官方 zh-TW 字幕（1,564 行）全文；同時比對本機 C:\\GitHub\\n8n 已匯入的對應工作流 JSON。"
status: archived
cluster: 4
cluster_role: "核心節點與入門流"
short_title: "n8n核心節點與實戰教學"
tags:
  - n8n
  - loop-over-items
  - webhook
  - seo-matrix
  - email-automation
  - telegram
  - archived-eval
---

# 林鼎淵×雷蒙三十《n8n 核心節點模式、SEO 關鍵字矩陣與客製群發實戰》（含 36 分鐘 YouTube 實作逐字稿與本機備份對照）歸檔備查

> [!NOTE] 資料來源：已完整讀取上述四篇文章全文、視覺檢視 `14` 張核心圖解與本機 `C:\GitHub\n8n\在-google-sheet-自動建立-seo-關鍵字矩陣-.json`（`21` 節點實檔），並以 `yt-dlp --compat-options no-certifi` 取得數位時代文內嵌入 YouTube 影片 [`CgPEN3sewwA`](https://www.youtube.com/watch?v=CgPEN3sewwA)（`2,169` 秒／`41,005` 次觀看）之官方 `zh-TW` 字幕（`1,564` 行、`14,072` 字）。片中出現之付費課程與自建 GPTs 助教屬推廣內容，本筆記僅提煉可獨立驗證之工程節點與踩坑技巧。

- **來源連結**：
  1. 林鼎淵（`2025-01-14`）：[`在 Google Sheet 自動建立 SEO 關鍵字矩陣`](https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E5%9C%A8-google-sheet-%E8%87%AA%E5%8B%95%E5%BB%BA%E7%AB%8B-seo-%E9%97%9C%E9%8D%B5%E5%AD%97%E7%9F%A9%E9%99%A3-eeb1e6e2e2ba)
  2. 林鼎淵（`2025-01-14`）：[`掌握重要節點使用情境：Set、Loop Over Items、If、Code、HTTP Request、Wait`](https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E6%8E%8C%E6%8F%A1%E9%87%8D%E8%A6%81%E7%AF%80%E9%BB%9E-node-%E4%BD%BF%E7%94%A8%E6%83%85%E5%A2%83-set-loop-over-items-if-code-http-request-wait-e8c804619b57)
  3. 侯智薰 雷蒙（`2024-12-17`）：[`寄出大量客製化通知信、專屬優惠碼`](https://raymondhouch.com/lifehacker/digital-workflow/n8n-automated-custom-emails/)
  4. 侯智薰 數位時代（`2025-04-23`）：[`n8n 介面說明與常用節點一次看`](https://www.bnext.com.tw/article/83041/how-to-use-n8n-2025) ＋ 嵌入影片 [`CgPEN3sewwA`](https://www.youtube.com/watch?v=CgPEN3sewwA)
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（本機 `C:\GitHub\n8n` 已實際匯入存檔《在 Google Sheet 自動建立 SEO 關鍵字矩陣》（`21` 節點），且基礎教學之高價值除錯規則已萃取整理於下方清單）

---

## 1. 經兩位作者交叉印證的 6 項 n8n 核心避坑模式

1. **「明確指定節點名稱」防插節點爆錯（兩文與 36 分鐘影片重申）**：
   - 不要僅依賴預設 `{{ $json.field }}` 讀上一顆節點；一旦後續在中途插入 `Code` 或 `Edit Fields` 節點，下游就會讀錯來源或全紅。
   - **正統寫法**：Expression 使用 `{{ $('node_name').item.json.field_name }}`（Code 節點搭配 `$node["node_name"].json["field_name"]`）。雷蒙於 `CgPEN3sewwA`（1247–1355 行）實機演示開通支線未加前綴隨即紅字報錯的完整過程。
2. **`Loop Over Items` 嵌套迴圈重置公式（林鼎淵 SEO 矩陣實作）**：
   - `Loop Over Items` 預設不會清空上一輪累計資料，嵌套兩層迴圈（第一層關聯字 → 第二層關聯字）時，須將 `If` 節點前置並把 `done` 回接檢查 `{{ $runIndex }} < {{ $json.keys().length }}`，同時在 `Loop Over Items -> Options -> Reset` 填入 `{{ $prevNode.name === 'if' }}`。跨節點累積陣列可透過 `$getWorkflowStaticData('global')` 讀寫（並設 `Wait 2.5s` 避免寫入 Google Sheets API 超限）。
3. **Webhook 文件過期防線——「真單抓 JSON → Edit Pinned Data → JSON Crack」（`CgPEN3sewwA` 715–860 行）**：
   - 雷蒙實測 Portaly 訂單 Webhook 時發現**第三方平台官方文件給的範例 JSON 欄位名稱早已過期對不上**。正統做法：先發一筆真實測試單（自己下單再退款）截獲實際 Payload → 在 Webhook Output 按編輯貼上並 **Pin data** 作為後續各步測試夾具 → 結構過深時貼進 JSON Crack 轉樹狀圖看清鍵值。
4. **半形冒號破壞表單鍵值解析 vs `Simplify` 取捨**：
   - 若上游問卷題目文字自帶 `https://`（含半形冒號），部分整合節點轉出的文字鍵值會錯位斷行。可選擇由小型 AI 節點按指定格式重組，或用 `Code` 節點正則清洗（截圖貼給 AI 修 JS 約 5 分鐘可定稿）；對 Notion Database 僅取顯示值時保持 `Simplify` 開啟即可，避免大量 ID 與色碼雜訊。
5. **群發寄信與錯誤容錯（`On Error: Continue` ＋ Notion 回寫）**：
   - 超過 `50` 人群發應避開 Gmail BCC 防進垃圾信箱，改採 `Notion Get Many` → `Loop Over Items (batch=1)` → `Gmail HTML`（帶入個人唯一優惠碼）→ 回寫 Notion Checkbox（已發信勾選）→ `Wait 10s`（98–100 筆約 1,000 秒）。設定節點 `On Error: Continue (using error output)` 避免單一失效地址中斷整批寄信。
6. **Telegram 取代 LINE 推播與除錯紀律**：
   - `CgPEN3sewwA`（2025-04，第 625–658 行）提醒 LINE OA 自動化推播收費收緊後，個人警報／通知預設優先用免費無限額度的 Telegram Bot，並在 Additional Fields 關閉 `Append n8n Attribution`（消除 `Message is sent by n8n` 頁尾）；設定好工作流時區為 `Asia/Taipei` 再啟用，開發過程堅持單步 `Execute step` 逐顆測試。

---

## 2. 本機資產核對

- `C:\GitHub\n8n\在-google-sheet-自動建立-seo-關鍵字矩陣-.json`（`21` 節點，含 `create_sheet`、`loop_key_words_1st`、`loop_key_words_2nd`、`query_key_words_1st/2nd`、`format_query_result`）已確認對應林鼎淵本篇公開工作流並封存於本機凍結備份庫，無須額外重抓或新增重複任務。
