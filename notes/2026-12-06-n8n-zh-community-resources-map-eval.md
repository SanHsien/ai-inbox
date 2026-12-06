---
id: "2026-12-06-n8n-zh-community-resources-map-eval"
title: "n8n 中文社群教學生態地圖：Darks 學習站／Portaly、Akashio 現代魔法與 Darrell 2.x 實測避坑紀錄（歸檔備查）"
source_url: "https://www.darrelltw.com/n8n-update-log/"
source_urls:
  - "https://portaly.cc/darks?ck_subscriber_id=3940148628"
  - "https://darkschen.github.io/n8n-learning-site/"
  - "https://n8n.akashio.com/article/welcome"
  - "https://www.darrelltw.com/n8n-update-log/"
source_platform: "Portaly / GitHub Pages / NotionNext / Darrell TW"
author: "陳盟升 Darks、評論尸＆汐箋 (Akashio)、Darrell"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 0
source_replies: 0
source_review_note: "2026-12-06 已完整讀取 4 個中文資源入口全文與結構資料：portaly.cc/darks 商店全品項列表、darkschen.github.io/n8n-learning-site 完整前端 JS 資料包（47,846 bytes、41 筆課程模組標題與 URL，開源倉庫 DarksChen/n8n-learning-site）、n8n.akashio.com/article/welcome 完整目錄與導論、以及 darrelltw.com/n8n-update-log 截至 2026-09-03 之 2.0.0–2.38.1 全實測版本紀錄（原站皆無文章留言區，主要技術情報為文字與連結圖譜）。"
status: archived
cluster: 3
cluster_role: "n8n中文社群地圖"
short_title: "n8n中文社群生態與避坑"
tags:
  - n8n
  - community-resources
  - changelog
  - self-hosted
  - zeabur
  - hostinger
  - archived-eval
---

# n8n 中文社群教學生態地圖：Darks 學習站／Portaly、Akashio 現代魔法與 Darrell 2.x 實測避坑紀錄（歸檔備查）

- **來源連結**：
  1. 陳盟升 Darks Portaly 商店：[`portaly.cc/darks`](https://portaly.cc/darks)（註：原始書籤含個人訂閱追蹤參數 `ck_subscriber_id`，筆記已清理保留純網址）
  2. 陳盟升開源學習站：[`darkschen.github.io/n8n-learning-site/`](https://darkschen.github.io/n8n-learning-site/)（GitHub MIT 開源：[`DarksChen/n8n-learning-site`](https://github.com/DarksChen/n8n-learning-site)）
  3. 赤潮中文教程：[`簡單易懂的現代魔法（n8n 中文使用教程）`](https://n8n.akashio.com/article/welcome)（評論尸、汐箋）
  4. Darrell 版本避坑筆記：[`n8n 版本更新紀錄心得（2.0.0–2.38.1）`](https://www.darrelltw.com/n8n-update-log/)（`2025-02-27` 建立、`2026-09-03` 更新）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（社群資源與版本踩坑基準中，高工程價值的 `2.38.1` 靜默失敗修正與升級規則已併入 `T-20261206-12` 檢核表任務，見[官方技術筆記](./2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)；本篇保留繁簡中文入口定位與各站商業／技術邊界對照）
- **相關交叉參照**：
  - [`notes/2026-11-29-darkschen-ai-agent-school-curriculum-eval.md`](./2026-11-29-darkschen-ai-agent-school-curriculum-eval.md)（同作者 Darks 後續轉往 Pi Agent 之《AI Agent 自學網》分析）
  - [`notes/2026-10-23-zeabur-october-2026-security-incident.md`](./2026-10-23-zeabur-october-2026-security-incident.md)（Zeabur 資安事件與 `2026-12-31` 停運時程交叉確認）
  - [`notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md`](./2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)（官方 `3.x` Changelog 與自架升級檢核任務 `T-20261206-12`）

---

## 1. 四大中文學習入口定位比較

| 資源入口 | 定位與授權／商業狀態 | 實測關鍵內容與限制 |
| :--- | :--- | :--- |
| **`darkschen.github.io/n8n-learning-site/` ＋ `portaly.cc/darks`** | MIT 開源靜態學習站（可本機 `npm run dev`）＋創作者模板商店 | 1. **商業線更迭**：原售《一人公司超級個體包》（NT\$3,998／5,498）已標註「實戰版已停售」，五大核心模板（AI 知識助手、專屬新聞編輯室、LinkedIn 開發、一鍵多平台發文、WordPress AI 編輯）與 Chrome 風格外掛皆已改為 **免費下載版本**；另保留高階 Email 漏斗與各類變現課程。<br>2. **Zeabur 停運公告**：學習站首頁已明示 Zeabur `2026/12/31` 停運（12/1 停續費），改提供「AI 輔助挑選替代平台」Prompt 及學員 **Hostinger VPS** 一年期搬遷指南（另含 3 分鐘 Google Drive 自動備份工作流，對應本機 `C:\GitHub\n8n\每日將自架工作流程備份到-google-雲端硬碟，並啟用變更偵測功能-.json`）。 |
| **`n8n.akashio.com/article/welcome`** | NotionNext 驅動之免費中文教程（帶商業推薦碼聲明） | 提出清醒的低代碼定位：「n8n 不是高併發工業製品，而是讓 AI 擁有雙手（透過 API 與世界互動）的手工藝城堡」，穩定度與可維護性遜於傳統軟體工程，**不宜對外直接承接高併發 C 端服務**；涵蓋私有部署、Python 第三方庫、國產大模型、MCP、Deep Research 與 SQLite 膨脹排查。 |
| **`darrelltw.com/n8n-update-log/`** | 高含金量實機預覽驗證版更新追蹤（僅涵蓋到 `2.38.1`，更早 `0.x/1.x` 另存檔；`3.x` 新版須查官方 Changelog） | 在預覽站實測抓出多個官方簡單帶過、實戰卻會造成資料 silently dropped 的嚴重 Bug（見下節）。 |

---

## 2. Darrell 實測揭露的 `2.x` 靜默失敗高危陷阱（直接匯入 `T-20261206-12`）

1. **`Webhook + Respond to Webhook` 半路失敗回 `HTTP 200` 空包（`2.38.1` 前通病）**：在 `2.37.0` 及更早版本，流程走到 `Respond to Webhook` 之前若中途拋錯，呼叫端仍收到 `200 OK`（0 bytes），導致外部監控與重試完全失效；`2.38.1` 起改回 `HTTP 500 {"message": "Error in workflow"}` 並記錄失敗節點。
2. **`Gmail Trigger` 單輪逾 `100` 封靜默漏信（綁定節點版本，只升主程式無效）**：舊版單輪僅拉第一頁約 `100` 封便推動時間游標，夾在更舊的未抓信件直接永久漏掉；`2.38.1` 改成 `nextPageToken` 翻頁（最多 20 頁約 `2,000` 封），但**修復綁在節點版本 `1.4` 以上**，既有工作流裡的舊節點（如 `1.3`）升級主程式後仍會靜默漏信，須打開節點 Settings 確認或更換。
3. **Expression 對唯讀 `$json` 陣列 `.sort()` / `.push()` 靜默失效**：`2.35`–`2.37.0` 會不報錯回傳 `null` 或假長度；`2.38.1` 改成求值範圍內 copy-on-write 才恢復正常。
4. **外部 Task Runner 版本不同步蓋掉真錯誤**：自架開啟 `N8N_RUNNERS_MODE=external` 時，即使主程式已升級，若未同步升級 task runner Docker image，`Code` 節點的非標準 Error（如 PostgreSQL 小寫 `error`）仍會全被吞成 `Unknown error`。
5. **其他關鍵演進節點**：`2.37.0` 支援 Anthropic Prompt Caching；`2.35.0` 社群版開放 n8n AI Assistant；`2.33.0` HTTP Request 錯誤保留回應本文＋Google/MS 自訂 OAuth Scope；`2.29.0` 警示排程默默停止問題；`2.21.0` 新增 14 種 Trigger Webhook 簽名驗證。
