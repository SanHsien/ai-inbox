---
id: "2026-12-25-lifehacker-momo-catlendar-workstation-eval"
title: "抹抹《Catlendar 離線單檔任務工作站》案例評估：AI 產 JSON 單向匯入鏡像、三層備份與 barefooty/catlendar-app 實查"
source_url: "https://ai.lifehacker.tw/work/project-2753c8c1-c901-4433-b0b2-cd5b76683bb0/"
source_urls:
  - "https://ai.lifehacker.tw/work/project-2753c8c1-c901-4433-b0b2-cd5b76683bb0/"
  - "https://github.com/barefooty/catlendar-app"
  - "https://barefooty.github.io/catlendar-app/"
source_platform: "ai.lifehacker.tw (超級 AI 個體)"
author: "抹抹"
analyzed_at: "2026-12-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_by: "codex/gpt-6.2-sol@01a2b5c9-8f62-7932-8ccc-88776c61adaf"
revised_at: "2026-12-27"
source_review: partial
source_reviewed_at: "2026-12-25"
source_images: 9
source_replies: 0
source_review_note: "2026-12-25 已完整讀取正文（發布日 2026-11-21）、9/9 張文章配圖，並以 GitHub API 實查 barefooty/catlendar-app（HEAD a7b4341，2026-12-09）、README.md、functions/ 檔案與 GitHub Pages（3,524,996 bytes，HTTP 200）；頁尾 GitHub 帳號留言區未登入讀取。"
status: done
cluster: 3
cluster_role: "單檔AI協作站"
short_title: "Catlendar與JSON鏡像模式"
tags:
  - claude-code
  - offline-html
  - local-storage
  - ux-audit
  - cloudflare-pages
  - ai-agent-case
  - lifehacker-tw
---

# 抹抹《Catlendar 離線單檔任務工作站》案例評估

- **來源連結**：[沒有程式背景的大學行政兼 PM，用 Claude Code 打造離線單檔任務工作站（`ai.lifehacker.tw`）](https://ai.lifehacker.tw/work/project-2753c8c1-c901-4433-b0b2-cd5b76683bb0/)（移除原網址之訂閱者追蹤參數 `ck_subscriber_id`）
- **公開倉庫實查**：[`barefooty/catlendar-app`](https://github.com/barefooty/catlendar-app)（`0` stars、`0` forks、**無 `LICENSE`**、HEAD `a7b4341`、`pushed_at: 2026-12-09T01:55:14Z`）
- **線上展示頁**：[`barefooty.github.io/catlendar-app`](https://barefooty.github.io/catlendar-app/)（HTTP `200`、`3,524,996` bytes，約 `3.5 MB`）
- **發布平台 / 作者**：`ai.lifehacker.tw (超級 AI 個體)` / `抹抹`（大學開放式課程計畫行政兼 PM，發布日 `2026-11-21`）
- **分析日期**：`2026-12-25`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：雖不搬運無 `LICENSE` 程式碼，但「AI 產 JSON 單向匯入鏡像＋自動快照＋三層備份」與同批離線單檔 HTML 互動防呆範式可合併進 `SanHsien/html-anything`、`SanHsien/agent-skill-lecture-builder` 與 `SanHsien/sticker-forge` 規格筆記，開立 `T-20261227-08`）
- **相關交叉參照**：
  - [`notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)（同體系母資料夾架構 `000_Agent`/`100_Todo`/`200_Reference` 評估）
  - [`notes/2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md`](2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md)（同批離線單檔 HTML 案例）

---

## 0. 原始資料盤點與倉庫差異核對

- **作者圖片（`9/9` 張文章配圖，不含頁尾推薦作品封面）**：
  - 圖 1–2：首頁「今天先看這裡」四象限（7 天內截止、輪到我、等別人超線、隨手記）與淺／深雙主題（橘貓／柴犬）。
  - 圖 3：自然語言快速解析（輸入「下週三 寄名單給晴光大學 [核對 寄出 通知]」即時轉出日期與 3 個核選框）。
  - 圖 4：Google Apps Script 個人雲端同步 3 步驟精靈（`v66` 階段架構）。
  - 圖 5–7：追案看板總覽表、單校進度頁、以及 `.json` 更新檔匯入預覽（「匯入前會自動拍一張快照當還原點」）。
  - 圖 8–9：手機版 `375×812` 雙視圖，以及 6 種身分一鍵配置引導精靈（頁尾顯示 `Catlendar v66.5 (2026-10-27)`）。
- **公開倉庫 [`barefooty/catlendar-app`](https://github.com/barefooty/catlendar-app) 實查落差**：
  - **版本演進超出文章快照**：文章停在 `v66`（`2026-10-27`，Google Apps Script 同步、聲稱公開 repo 只放 `index.html`、`manifest.json` 與兩個 icon），但公開倉庫已於 `2026-11-03`（commit `8257b3c`）推進至 **`v67`**，新增 **`functions/_middleware.js`（5,317 字元）與 `functions/api/sync.js`（2,752 字元）**，在 Cloudflare Pages 版提供站台密碼閘門（讀 `env.SITE_PASSWORD`），由 `/api/sync` 寫入 D1。GitHub Pages 與本機檔案版仍可使用個人 Google Apps Script 同步。至 `2026-12-09` 已達 **`v67.2`**（`a7b4341`）。[雙後端說明](https://github.com/barefooty/catlendar-app/blob/a7b4341c774c4e3f9b75d74f647090113939a49c/index.html#L11796-L11800)
  - **README 未同步與授權缺漏**：倉庫 `README.md` 仍停留在舊版描述（只列 `index.html`／`manifest.json`／兩個圖示，未更新 `functions/` 與 D1 同步機制），且**根目錄無 `LICENSE` 檔**（預設保留全部權利，不可任意複製散布）。
- **網友留言重點**：頁尾需 GitHub 登入，未讀取。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：抹抹（無程式背景大學行政兼 PM）＋ Claude Code 分身「牛寶」。
- **What**：單檔離線 HTML 個人任務與追案工作站 `Catlendar`（自 2026-07-23 迭代至 66 版、公開庫最新 `v67.2`），整合 21 校跨校選課／60 餘校暑期線上課程名單進度與窗口電話簿。
- **Why**：Notion 與 Excel 雙向同步容易漏改，且市售模板強迫使用者折合工具形狀；而 `localStorage` 單檔網頁 AI 寫不進去，導致工具掉出 AI 協作資料流。
- **How**：
  - **核心資料流（AI 產檔 → 人按匯入）**：
    ```text
    口述進度變更 ──▶ Claude Code 更新專案快照並產出 追案更新檔_日期.json
                                                    │
    唯讀鏡像看板 ◀── 嘗試建立本機快照 ◀── 人拖入按「確認匯入」（作者自述約 3 秒）
    ```
  - **三種備份與復原機制**：作者自述曾遇 4 次 `localStorage` 清空，第 1 次靠對話紀錄重建，後 3 次約 30 秒無損還原。機制包括手動匯出 `.json`、每日首次開啟及匯入前嘗試建立本機快照（合計最多 5 份），以及選用雲端同步。快照與主資料共用 `localStorage`，可復原誤操作。整個儲存區清空後，須從先前匯出的 `.json` 或已同步的雲端副本還原。快照寫入失敗後，匯入流程仍會嘗試套用更新。[快照存放與錯誤處理](https://github.com/barefooty/catlendar-app/blob/a7b4341c774c4e3f9b75d74f647090113939a49c/index.html#L10704-L10722)、[匯入流程](https://github.com/barefooty/catlendar-app/blob/a7b4341c774c4e3f9b75d74f647090113939a49c/index.html#L5338-L5345)
  - **v53 棄用體檢與減法重構**：作者在 v53 想放棄使用時，AI 先解析真實備份檔＋實測匯入 60 筆 Notion 待辦（自動分類命中 `0` 筆、估耗 45 分鐘）＋Nielsen 十原則＋「設計師反駁自身結論」，定位出兩大根因（掉出資料流＋14 模組定位膨脹），後續改成「凍結新功能、唯讀鏡像、導覽 11→6 格、去懲罰化文案」。
  - **維運治理**：將鐵則、地雷與資料救援 SOP 寫成 `catlendar` skill，另以 `歸檔判斷 skill` 每兩週健檢資料夾；回歸測試以隔離設定檔 Selenium 無頭 Chrome 執行（`v60` 為 223 項）。
- **Key Metrics / Numbers**：3 個月迭代 66 版（repo 已至 `v67.2`）、約 `3.5 MB` 單檔、v60 回歸測試 223 項、60 筆待辦自動分類命中 `0` 筆（誠實揭露失敗數據）；**未宣稱具體省下時數**。

---

## 2. 啟發與適用性評估

- **對既有工作流的高價值參考**：
  1. **「先量摩擦再砍功能」的自我體檢流程**：AI Coding 讓寫功能成本趨近零，最危險的反而是**功能膨脹導致使用者不想打開**；用真實資料實測＋對抗式角色反駁自身結論，與本庫的獨立審查／止損思維高度相通。
  2. **跨邊界資料流設計（「AI 產更新檔 → 人確認匯入」）**：面對瀏覽器 `file://` 或需人工放行之目標系統，與其強開危險自動化寫權限，不如設計「確定性差異檔＋匯入前自動快照＋一鍵預覽確認」。
  3. **備份必須演練還原路徑**：反面教訓同樣清晰——「因為怕丟資料一直備份」反而造成版本混亂，改為明確保留輪轉上限與定期演練還原。
- **不適用 / 風險提醒**：
  - 公開 repo 無 `LICENSE`，不得直接複用其程式碼或角色素材。
  - 若參考其 `v67` Cloudflare Pages `SITE_PASSWORD` 閘門，需留意單一共用密碼模式僅適合個人自用，不適合多使用者或敏感商業資料系統。

---

## 3. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對個人既有 repo，`SanHsien/html-anything`（`412` 份技能檔）尚未涵蓋「單檔離線工具防呆、零外連本機 File API、AI 產 JSON 單向匯入與匯入前自動快照」，`SanHsien/agent-skill-lecture-builder` 尚未收錄互動教材去冗餘操控原則，`SanHsien/sticker-forge` 已有九宮格切圖但尚未補記 gutter 縫隙內縮與銳化／超解析邊界。重啟並合併同批 5 篇概念案例為單一跨 repo 規格吸收任務（**嚴禁複製無 `LICENSE` 程式碼或素材，僅提煉通用設計原則**）。

- [x] **`T-20261227-08`**｜**[優先級：低]** 提煉離線單檔 HTML 防呆／JSON 單向匯入、互動教材與九宮格切圖邊界原則，分別合併至 `html-anything`、`agent-skill-lecture-builder` 與 `sticker-forge` 規格文件
  - **目標範圍**：`SanHsien/html-anything`、`SanHsien/agent-skill-lecture-builder` 與 `SanHsien/sticker-forge`（文件／規範範本層，不複製任何無授權外部程式碼）
  - **具體做法**：
    1. 彙整本篇（AI 產 `.json` 單向匯入與人工確認、匯入前確認還原點已寫入、區分本機快照與外部備份、先量摩擦再砍功能，見[快照實作](https://github.com/barefooty/catlendar-app/blob/a7b4341c774c4e3f9b75d74f647090113939a49c/index.html#L10704-L10722)）、[`2026-12-25-lifehacker-timyang-class-break-timer-eval.md`](2026-12-25-lifehacker-timyang-class-break-timer-eval.md)（brainstorm 規格問答＋零外連本機 File API）與 [`2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md`](2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md)（資料／規則／入口分離＋不預選防呆），以通用設計守則形式併入 `SanHsien/html-anything` 文件或範本指引。
    2. 彙整 [`2026-12-25-zhong-chenghua-turtle-island-safety-game-eval.md`](2026-12-25-zhong-chenghua-turtle-island-safety-game-eval.md)（心智圖先看骨架、指畫面改隱喻、砍掉無助教學的操控介面）與 [`2026-12-21-janestreet-socratic-tutor-skill-eval.md`](2026-12-21-janestreet-socratic-tutor-skill-eval.md) 提問節奏原則，補充至 `SanHsien/agent-skill-lecture-builder` 互動教材設計指引（標明參考出處與授權邊界）。
    3. 對照 [`2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md`](2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md)，在 `SanHsien/sticker-forge` 既有九宮格切圖說明中補記「行列縫隙 gutter 內縮裁切」與「Canvas 插值銳化 vs AI 超解析」實作邊界。
  - **驗收標準（DoD）**：三座目標 repo 對應設計文件或規範完成增補、各自既有測試維持綠燈，且全程僅收錄通用架構原則並標明出處，零無授權程式碼或素材搬運。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：三座目標 repo 通用原則合併並通過各自驗證閘門與遠端 CI/CodeQL：SanHsien/html-anything@0c7be7f2a、SanHsien/agent-skill-lecture-builder@80dea9b、SanHsien/sticker-forge@e26fa8d（零未授權程式碼搬運）。
