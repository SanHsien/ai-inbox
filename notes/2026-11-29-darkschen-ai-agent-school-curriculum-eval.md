---
id: "2026-11-29-darkschen-ai-agent-school-curriculum-eval"
title: "「AI Agent 自學網（陳盟升 Darks）」Pi Agent 課程架構、收費分層與設計理念評估"
source_url: "https://agentschool.lifecheatslab.com/zh"
source_platform: "Web (AI Agent 自學網) / 社群轉貼"
author: "陳盟升 Darks (人生攻略研究所 lifecheatslab.com)"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-carbon@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "已完整免登入檢視首頁、/zh/learn（5 階段 49 堂課綱）、/zh/pricing、/zh/downloads（30 份企劃書清單）、/zh/showcase 及 L0 全部 10 堂公開課文與嵌入影片；L1（7 堂免費課）與 L2/L3 7 堂試看課需 Google 登入、其餘 25 堂與企劃書下載需付費解鎖，未登入亦未取得貼文原社群網址。"
tags:
  - pi-agent
  - codex
  - curriculum
  - agent-architecture
  - telegram-bot
status: archived
cluster: 3
cluster_role: "Pi課程體系拆解"
short_title: "AI Agent自學網拆解"
---

# 「AI Agent 自學網（陳盟升 Darks）」Pi Agent 課程架構、收費分層與設計理念評估

- **來源連結**：[AI Agent 自學網](https://agentschool.lifecheatslab.com/zh)（陳盟升 Darks / 人生攻略研究所 [`lifecheatslab.com`](https://lifecheatslab.com/)；營運實體 `FireGenesis LLC`）
- **發布平台 / 作者**：`Web` / `陳盟升 Darks`（搭配使用者提供之推廣短文）
- **分析日期**：`2026-11-29`
- **當前狀態**：`📦 已歸檔 (Archived)`
- **相關交叉參照**：[`notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md`](./2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md)（同作者 Darks 之 `portaly.cc/darks` 與 MIT 開源 `n8n-learning-site` 前代資源與 Zeabur 停運搬遷指南整理）

---

## 0. 原始資料盤點

- **公開頁面實測讀取（免登入）**：
  - 首頁、`/zh/learn`（完整 `5` 階段 `49` 堂課表，含 `46` 支影片總長 `8h 37m`、31 堂實作估算工時 `25h 39m`）、`/zh/pricing`（顯示 `154` 位付費會員）、`/zh/downloads`（Windows `%USERPROFILE%\AI-Agent\` / Mac `~/AI-Agent/` 目錄指引與 **30 份 `.md` 企劃書檔名清單**）、`/zh/showcase`（學員 Telegram `/wait`、`/stop`、`[BTW 旁路問答]` 與 Web Console 截圖）、`/zh/quiz/ai-money`（25 題 6 階段變現測驗）。
  - **L0 築基全部 10 堂（`L0-00`–`L0-09`）**：全文與嵌入 YouTube 影片（`NgA4IId9tH4`、`1ot7JVn7QQo`、`5GiFpTgwL50`、`WRCLeRlwGO4`、`k9PCHICw6kI` 等）可免登入直接閱讀；內容涵蓋「為何自建而非做第二個 OpenClaw/Hermes」、四筆帳成本拆解、訂閱／API／地端選型、`SOUL.md`/`MEMORY.md` 第二大腦、資料流權限、API/MCP 重用與交接卡觀念。
- **登入牆與付費牆邊界**：
  - **需 Google 登入免費解鎖**：L1 喚醒全部 7 堂（`L1-01` 把 Pi 改造成專屬 Agent、`L1-02`–`L1-06` 理論含 Codex \$20/mo、企劃書帶寫法、Telegram Bot Token/`.env`、故障求助、`L1-07` 上傳 GitHub 私有倉）以及 L2/L3 標記免費試看之 7 堂（`L2-01`、`L2-04`、`L2-05`、`L2-06`、`L3-06`、`L3-07`、`L3-09`）。
  - **需付費解鎖與權限落差**：其餘 25 堂（L2–L4）、L2–L4 `.md` 企劃書下載包、共學區 Discord 與「357 人預約 / 209 份問卷」需求報告。另 `/zh/downloads` 清單包含 `L1-01` 且顯示通用鎖定提示，但 `/zh/pricing` 比較表明列免費版含「L1 課程與免費企劃書」，兩頁提示存在落差（未登入，未實測實際下載權限）。
- **對分析的影響**：實測釐清推廣短文所稱「L1-01 + 其他 6 篇」即對應 **L1 喚醒共 7 堂課（須先登入 Google 帳號才能看，非完全免登入公開）**；且首頁文案寫「L0 7 篇、L1–L4 39 堂」，實際 `/zh/learn` 課綱已擴充至 L0 10 篇＋L1–L4 39 堂（合計 49 堂）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者與產品）**：`陳盟升 Darks`（人生攻略研究所），推出以 **Pi Agent** 為改造基底的系統化實作課程平台「AI Agent 自學網」。
- **What（課程五階段與定價結構）**：
  - **核心技術路線**：以 **空白 Codex（ChatGPT Plus \$20/mo，無預裝 MCP / Skills / `AGENT.md`）** 為基準開發驗證環境，讓不會寫程式的使用者把課程提供的 **`.md` 企劃書**交給 Codex（或 Claude Code / Gemini / DeepSeek / Kimi）直接實作，透過 Telegram Bot + `.env` + 私有 GitHub 倉庫控管個人 Agent。
  - **五階段課綱（49 堂）**：
    | 階段 | 堂數 | 權限 | 核心能力模組 |
    | :--- | :--- | :--- | :--- |
    | **L0 築基** | 10 堂（理論） | 免登入公開 | 自建動機、四筆帳、訂閱/API/地端選型、第二大腦、資料流安全、MCP 重用、交接卡 |
    | **L1 喚醒** | 7 堂（2 實作＋5 理論） | Google 登入免費 | Pi 改造（`L1-01` 60m）、Codex \$20 操作、Telegram Token/`.env`、GitHub 私有倉（`L1-07`） |
    | **L2 心智** | 11 堂（全實作） | 付費（4 堂登入試看） | 本地交接與自測、`SOUL.md`/日記、夢境系統（定時整理對話）、主動關懷、網頁主控台、外掛/Markdown Skill、多 Agent 群聊邊界、`/btw` `/wait` `/stop`、多人議會 |
    | **L3 賦能** | 10 堂（8 實作＋2 理論） | 付費（3 堂登入試看） | 任務台、排程、子 Agent 派工、記憶宮殿、無嵌入模型簡易本地 RAG、RSS 晨報、生圖管線、瀏覽器自動化、n8n/API 自動發文 |
    | **L4 治理** | 11 堂（10 實作＋1 理論） | 付費 | 行事曆看板、財務帳本、語音管線、獨立網頁對話、媒體庫、API/MCP 串接與自主發布、瀏覽器外掛、成長治理、多平台開發管理 |
  - **收費方案（Stripe 一次買斷，網站顯示 154 名付費會員，未查核交易紀錄）**：免費版 \$0（L0＋L1 課程與免費企劃書＋7 堂試看）｜純上課 NT\$3,490（無企劃書）｜純開發 NT\$5,290（僅文章＋30 份 `.md` 企劃書）｜自學 NT\$7,290（文章＋影片＋企劃書＋更新）｜共學 NT\$9,890（含 Discord＋問卷報告＋30 分鐘諮詢資格：須加入共學方案、完成 L2 全部課程、分享作品並通過審核，前 20 位合格者須於 2026/12/31 活動截止前完成諮詢預約；額滿提前結束、待審作品不占名額、購買不保留名額）。
- **Why（解決痛點）**：針對「看過很多 AI 教學卻仍做不出每天會用的個人 Agent」的斷層，將 1,000+ 小時自建經驗拆成 30 份可讓 AI 直接照做的標準化 `.md` 企劃書與從零起步的空白環境測試。
- **How（商業與教學漏斗）**：
  ```text
  L0 免登入公開（10 堂觀念＋YouTube）──▶ Google 登入解鎖 L1（L1-01 做出 Pi+TG 原型＋6 篇入門）
                                               │
                                               ▼
                             7 堂 L2/L3 免費試看（夢境/主控台/晨報/生圖）
                                               │
                                               ▼
                    一次買斷分層變現（純課 $3,490 / 純企劃書 $5,290 / 自學 $7,290 / 共學 $9,890）
  ```
- **When & Where（適用對象）**：想從零建立個人專屬 Telegram + Pi Agent 的非工程師或剛起步自學者；將規格寫成 `.md` 交由 AI 實作的開發工作流教學。
- **Key Metrics / Numbers**：`5` 階段、`49` 堂課（`46` 支影片 `8h 37m`）、`30` 份 `.md` 企劃書、`154` 位付費會員；基準環境為 `ChatGPT Plus US$20/mo` 空白 Codex。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - 本機環境已具備更完整的多平台工程體系：`Antigravity` + `Claude Code` + `Codex` + `Hermes`、`agent-assets`（SSOT）、`ai-inbox`、`agent-safety-checks` 與 `zhtw-vocab-guard`。
- **落差與採納判斷**：
  - **值得參考的產品／教學設計**：
    1. **「空白 Codex（無 MCP/Skills/AGENT.md）」基準驗證**：講師宣稱以全新 Codex 作為驗收基準，設計意圖是降低前置工具依賴（首頁亦說明各課仍需準備功能所需基本環境或服務；本次未獨立重現）。
    2. **把課程拆成「文章影片（NT\$3,490）」與「純企劃書 `.md`（NT\$5,290）」分售**：直接體現「結構化可執行規格（`.md` 企劃書）」本身即具備高商品價值。
    3. **L2–L4 架構模組對照**：`L2-04` 夢境系統（定時整理對話）、`L2-10`（`BTW`/`WAIT`/`STOP` 控制）與 `L3-05`（不依賴嵌入模型的簡易本地 RAG）在概念上與本機既有 `daily-debrief` / `build_index.py` 索引思路相通。
  - **不適用／無須新增任務**：本網站屬商業付費課程（核心 L2–L4 `.md` 企劃書與實作鎖在付費牆內；本次未確認原始碼授權及官方公開 GitHub 倉庫位置，不直接由付費牆推導為閉源），且 L1 入門目標（Pi + Telegram Bot + GitHub 私有倉）已遠低於本機現行多 Agent 工作流成熟度，無須新增開發或購買採納任務。

---

## 3. 拆解待辦事項（Action Items）

- **待辦事項**：無（已完成公開課綱、定價分層與免費內容實測盤點，歸檔至集群 3 備查；若維護者後續自行登入 Google 帳號檢視 `L1-01`–`L1-07` 細節，可再視需要補註）。
