---
id: "2026-12-25-tonnylotus-bidding-eval-ai-employee-eval"
title: "Tonny Liu（@tonnylotus）《AI 分身「小柳」投標評估》案例評估：標案平行決策單流程與自評「九成」風險指標之證據邊界"
source_url: "https://www.threads.com/@tonnylotus/post/DgKzN-Dmd10"
source_urls:
  - "https://www.threads.com/@tonnylotus/post/DgKzN-Dmd10"
  - "https://ai.lifehacker.tw/work/"
source_platform: "Threads"
author: "Tonny Liu (@tonnylotus)"
analyzed_at: "2026-12-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-25"
source_images: 1
source_replies: 0
source_review_note: "2026-12-25 透過已登入瀏覽器完整讀取主貼文（2026-11-25 22:59 UTC+8，465 瀏覽／6 讚／1 回覆／1 分享）與 1/1 張成果報告附圖（p1080x1080），並核對附圖頁尾網址 works.lifehacker.tw（HTTP 200 轉址 ai.lifehacker.tw/work/）；惟介面與 JSON 顯示 direct_reply_count=1 但 reply_threads=null（無論最新／熱門排序皆空白，推測為私人帳號或已隱藏／刪除），未讀到該 1 則回覆。"
status: archived
cluster: 1
cluster_role: "標案平行評估案例"
short_title: "AI分身小柳4案投標評估"
tags:
  - bidding-evaluation
  - multi-agent
  - parallel-workflow
  - agent-skills
  - ai-agent-case
  - threads
  - lifehacker-tw
---

# Tonny Liu（`@tonnylotus`）《AI 分身「小柳」投標評估》案例評估

- **來源貼文**：[Threads `@tonnylotus`（`DgKzN-Dmd10`）](https://www.threads.com/@tonnylotus/post/DgKzN-Dmd10)（`2026-11-25 22:59 UTC+8`，`465` 次瀏覽／`6` 讚／`1` 回覆／`1` 分享，`#我的AI員工`）
- **附圖頁尾查證網址**：`works.lifehacker.tw`（HTTP `200` 轉址至 [`ai.lifehacker.tw/work/`](https://ai.lifehacker.tw/work/)）
- **發布平台 / 作者**：`Threads` / `Tonny Liu (@tonnylotus)`（台灣，附圖標註模板由《超級 AI 個體》雷蒙設計）
- **分析日期**：`2026-12-25`
- **當前狀態**：`⚪ 已封存 (Archived)`（業務端「案件資料夾 → 平行決策單」Skill 化案例；無公開 Skill 原始碼或量化驗證報告，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-25-lifehacker-momo-catlendar-workstation-eval.md`](2026-12-25-lifehacker-momo-catlendar-workstation-eval.md)（同批「從聊天改為資料夾＋Skill 協作」案例）

---

## 0. 原始資料盤點

- **作者圖片（`1/1` 張成果報告資訊圖）**：
  - 四張數據卡：`4 案`（一次評估標案數）、`約 1 小時`（4 案決策單＋設備對照表）、`3 份`（順手擬好的書面疑義）、`九成`（抓得出的風險因子，**括弧明註「我自己的感覺」**）。
  - 流程圖：`我丟案件資料夾 → 跑標前風險評估 → 分案平行寫決策單（高亮） → 核對預算、截止日 → 一起回報給我`。
  - 產出 Skill 清單：`投標決策 Skill`、`書面疑義 Skill`、`績效版月報 Skill`、`名片錄入`、`標前風險評估工具`、`小柳的工作資料夾`。
  - 引述框（比正文多出「突然」二字）：從「把 AI 用成聊天、我在幫它糾錯」轉為「對著手機或電腦說就好」。
- **作者留言補充 / 網友留言**：介面顯示 `1` 則回覆，但切換 `最新`／`熱門` 及無參數網址均為空白（內嵌 JSON `reply_threads: null`），未讀到內容。
- **對分析的影響**：附圖補齊了正文未寫出的五步管線、Skill 清單，以及「九成」實屬主觀自評的關鍵註記。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Tonny Liu（五十幾歲主管）＋ AI 分身「小柳」。
- **What**：把標案評估工作流封裝為多個 Skill（投標決策、書面疑義、績效版月報、標前風險評估），一個傍晚處理 4 案。
- **Why**：過去單案需耗時半天到一週（翻招標文件、開會、詢價），易漏掉條文文字坑與規格對應設備。
- **How**：
  ```text
  投入案件資料夾 ──▶ 標前風險評估 ──▶ 分案平行產決策單 & 設備對照表
                                                │
                             回報主管 ◀── 核對預算與截止日
  ```
- **Key Metrics / Numbers**：自述以前 `半天到一週／案` → 現在 `4 案約 1 小時`、擬好 `3 份` 書面疑義、風險捕捉率 `九成（主觀自評）`。

---

## 2. CQR 論證檢驗（證據邊界）

- **Claim（核心主張）**：將標案資料夾交給平行處理的 AI Skill 管線，可大幅壓縮評估時間（半天~一週 → 4 案約 1 小時）並抓出九成風險因子。
- **Evidence（證據）**：僅作者自述單次「一個傍晚 4 案」經驗與一張成果報告摘要圖；**無公開脫敏招標範例、Skill Prompt／程式碼、漏抓率測試或人工覆核紀錄**。
- **Reasoning（邏輯與局限）**：
  - 「`九成`」已由作者本人誠實標註為「`我自己的感覺`」，**不可當成客觀召回率（recall）基準**；且「1 小時」多半未計入前期建立 3 支 Skill 與後續人工核對廠商報價、實際投標文件簽核的時間。
  - 商業／政府標案屬高法律與金額風險情境：條文罰則、資格門檻、預算、截止日與書面疑義內容必須由專人逐項回查原件（PDF 表格／附錄掃描頁極易漏讀），亦須確認招標文件是否允許送往外部雲端模型（保密義務與資料訓練條款）。

---

## 3. 歸檔決議

- **維持 `archived`**：方向上清楚示範了「從單輪聊天轉向案件資料夾＋多 Skill 分案平行處理」的管理者落地模式，惟證據層級屬個人心得自述、無可驗證原始碼，故僅歸檔存參並註明高風險標案之人工覆核與保密邊界。
