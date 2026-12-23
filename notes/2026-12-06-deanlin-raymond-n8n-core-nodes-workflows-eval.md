---
id: "2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval"
title: "n8n 中文社群、核心節點實戰與 LINE OA 四食譜綜合歸檔（林鼎淵×雷蒙三十×Darks×Akashio×Darrell×T客邦）"
source_url: "https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E6%8E%8C%E6%8F%A1%E9%87%8D%E8%A6%81%E7%AF%80%E9%BB%9E-node-%E4%BD%BF%E7%94%A8%E6%83%85%E5%A2%83-set-loop-over-items-if-code-http-request-wait-e8c804619b57"
source_urls:
  - "https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E5%9C%A8-google-sheet-%E8%87%AA%E5%8B%95%E5%BB%BA%E7%AB%8B-seo-%E9%97%9C%E9%8D%B5%E5%AD%97%E7%9F%A9%E9%99%A3-eeb1e6e2e2ba"
  - "https://medium.com/dean-lin/n8n-%E6%95%99%E5%AD%B8-%E6%8E%8C%E6%8F%A1%E9%87%8D%E8%A6%81%E7%AF%80%E9%BB%9E-node-%E4%BD%BF%E7%94%A8%E6%83%85%E5%A2%83-set-loop-over-items-if-code-http-request-wait-e8c804619b57"
  - "https://raymondhouch.com/lifehacker/digital-workflow/n8n-automated-custom-emails/"
  - "https://www.bnext.com.tw/article/83041/how-to-use-n8n-2025"
  - "https://portaly.cc/darks"
  - "https://darkschen.github.io/n8n-learning-site/"
  - "https://n8n.akashio.com/article/welcome"
  - "https://www.darrelltw.com/n8n-update-log/"
  - "https://www.techbang.com/posts/125774-how-to-send-rss-to-line-with-n8n"
  - "https://www.techbang.com/posts/127750-n8n-line-backup-gdrive#top"
  - "https://www.techbang.com/posts/127839-apify-gemini-point-assistant"
  - "https://www.techbang.com/posts/127784-n8n-auto-translate-line-voice"
video_url: "https://www.youtube.com/watch?v=CgPEN3sewwA"
source_platform: "Medium ＋ raymondhouch.com ＋ 數位時代 ＋ GitHub Pages ＋ Darrell TW ＋ T客邦"
author: "林鼎淵 (Dean Lin) ＋ 侯智薰 (雷蒙) ＋ 陳盟升 Darks ＋ Akashio ＋ Darrell ＋ chris"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 22
source_replies: 13
source_review_note: "2026-12-23 補讀後共看過 22 張畫面或圖片、13 則留言／平台顯示 19。先前紀錄：2026-12-06 已完整讀取林鼎淵×雷蒙 4 篇＋1,564 行 YT 字幕（14 圖）、中文社群生態 4 站（Darks 學習站/Portaly、Akashio、Darrell 2.0.0–2.38.1 實測）、以及 T客邦 LINE OA 四篇全文與 8 張畫布圖（22 圖合計）；已同步整併同日兩篇純歸檔 n8n 筆記。"
status: archived
cluster: 4
cluster_role: "n8n中文生態總歸檔"
short_title: "n8n中文生態與實戰歸檔"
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
   - `CgPEN3sewwA`（2025-04，第 625–658 行）提醒 LINE OA 自動化推播收費收緊後，個人警報／通知預設優先用免按則計費的 Telegram Bot（註：仍受 [Telegram Bot API 官方發送速率限制](https://core.telegram.org/bots/faq#my-bot-is-hitting-limits-how-do-i-avoid-this) 約束，非無限吞吐量），並在 Additional Fields 關閉 `Append n8n Attribution`（消除 `Message is sent by n8n` 頁尾）；設定好工作流時區為 `Asia/Taipei` 再啟用，開發過程堅持單步 `Execute step` 逐顆測試。

---

## 2. 本機資產核對

- `C:\GitHub\n8n\在-google-sheet-自動建立-seo-關鍵字矩陣-.json`（`21` 節點，含 `create_sheet`、`loop_key_words_1st`、`loop_key_words_2nd`、`query_key_words_1st/2nd`、`format_query_result`）已確認對應林鼎淵本篇公開工作流並封存於本機凍結備份庫，無須額外重抓或新增重複任務。

---

## 3. 中文社群生態地圖與 Darrell `2.x` 實測陷阱整併（原 `2026-12-06-n8n-zh-community-resources-map-eval` 併入）

- **四大入口比較**：
  - [`darkschen.github.io/n8n-learning-site/`](https://darkschen.github.io/n8n-learning-site/)（MIT 開源 [`DarksChen/n8n-learning-site`](https://github.com/DarksChen/n8n-learning-site)）＋ [`portaly.cc/darks`](https://portaly.cc/darks)：五大核心模板已轉免費下載，首頁明示 Zeabur `2026/12/31` 停運（改推 Hostinger VPS 搬遷指南）；對應本機 `每日將自架工作流程備份到-google-雲端硬碟，並啟用變更偵測功能-.json`。相關作者筆記見 [`2026-11-29-darkschen-ai-agent-school-curriculum-eval.md`](./2026-11-29-darkschen-ai-agent-school-curriculum-eval.md)。
  - [`n8n.akashio.com/article/welcome`](https://n8n.akashio.com/article/welcome)：清醒定位「n8n 不是高併發工業製品」，不宜直面高併發 C 端；含私有部署與 SQLite 膨脹排查。
  - [`darrelltw.com/n8n-update-log/`](https://www.darrelltw.com/n8n-update-log/)（`2.0.0–2.38.1` 實機預覽驗證；`3.x` 與升級檢核清單任務 `T-20261206-12` 獨立收錄於 [`2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md`](./2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)）：
    1. **`Webhook + Respond to Webhook`** 於 `<=2.37.0` 中途失敗仍回 `HTTP 200` 空包（`2.38.1` 改回 `HTTP 500`）。
    2. **`Gmail Trigger` 單輪逾 `100` 封靜默漏信**（須同時升級節點版本 `>=1.4` 才啟用 `nextPageToken` 翻頁）。
    3. **Expression 對唯讀 `$json` 陣列 `.sort()` / `.push()` 靜默失效**（`2.35–2.37.0`，`2.38.1` 改 copy-on-write）。
    4. **舊版錯誤訊息解析缺陷與外部 Task Runner 同步升級要求**：原始錯誤訊息被遮蔽成 `Unknown error` 的根因是舊版錯誤解析邏輯缺陷，[PR `#36820`](https://github.com/n8n-io/n8n/pull/36820)（收錄於 `2.38.1`）已針對解析缺陷修復；Darrell 個案為主實例升級後舊版外部 Runner 尚未同步更新而未取得修復。依[官方 Task Runners 文件](https://docs.n8n.io/hosting/configuration/task-runners/)，外部 Runner 本身須與主實例保持版本同步，才能確保修復一致生效。另含 `2.37.0` Anthropic Prompt Caching 與 `2.33.0` Google/MS 自訂 Scope 紀錄。

---

## 4. T客邦 n8n × LINE OA 四篇實作食譜整併（原 `2026-12-06-techbang-n8n-line-oa-recipes-eval` 併入）

> 四篇（`125774` RSS 推播、`127750` LINE→GDrive 備份、`127839` Apify+Gemini 美食報告、`127784` LINE 語音轉繁中）完整盤點並比對 [`castlen3` 27 節點模板](./2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md) 與本機凍結備份（`定時傳送新聞、氣象到-line-.json` 32 節點、`line訊息api：推播訊息和回復-.json` 10 節點）。

- **可參考之架構與防雷重點**：
  1. 單一 `Webhook POST` 用多個 `Filter`（`image/video/file`、`text contains`、`type == "audio"`）＋ `allowedGroups` 白名單 `Code` 節點可演進為多合一 LINE OA；注意文章 `127750` 原稿第 8 行 `const defaultFolderId = 'folder;` 缺右側單引號（貼上會 `SyntaxError`）。
  2. **`replyToken` 時效限制**：`127839` Apify 爬蟲耗時 2–3 分鐘遠超 `replyToken` 期限，長耗時流程應改走 `Gmail`／`/push`（或先 `/reply` 回應「查詢中」）；走 `/broadcast` 則會消耗官方帳號免費推播則數。因本機 `C:\GitHub\n8n` 實例已停用凍結，均併入歸檔不再開立任務。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 22 張畫面或圖片、13 則留言／平台顯示 19。
- 影響：補強原結論，未推翻。
- youtube.com 嵌入影片 19 則留言讀到 13 則：有人照做「指定節點名稱」仍紅字抓不到（有 1 則回覆未讀到）
- youtube.com 留言：14 天試用開成 enterprise 後 internal key 受限、問能否改回；另有觀眾認為停用 Code 解法後不需 Merge 節點（均未見作者解答內容）
- youtube.com 留言：有觀眾指出沒有程式基礎不易上手；其餘為稱讚、問課程與工具
- 未讀：Medium 兩篇以外的 T客邦等頁留言區，以及影片其餘約 6 則回覆
