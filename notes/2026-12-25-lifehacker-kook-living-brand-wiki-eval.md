---
id: "2026-12-25-lifehacker-kook-living-brand-wiki-eval"
title: "kokotseng《KOOK Living 品牌知識庫》案例評估：保留第一人稱原稿、區分暫定與定案及公開／私人隔離輸出"
source_url: "https://ai.lifehacker.tw/work/project-7c6c2b15-3edf-4382-9c4e-ba0cc242e1d0/"
source_urls:
  - "https://ai.lifehacker.tw/work/project-7c6c2b15-3edf-4382-9c4e-ba0cc242e1d0/"
  - "https://wiki.kook-living.com/"
source_platform: "ai.lifehacker.tw (超級 AI 個體)"
author: "kokotseng"
analyzed_at: "2026-12-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-25"
source_images: 5
source_replies: 0
source_review_note: "2026-12-25 已完整讀取正文（發布日 2026-11-21）、5/5 張文章配圖，並實查公開上線站點 wiki.kook-living.com（HTTP 200，161,660 bytes）；無公開原始碼倉庫，頁尾 GitHub 留言區未登入讀取。"
status: archived
cluster: 3
cluster_role: "品牌知識庫工作流"
short_title: "KOOK品牌Wiki與公開隔離"
tags:
  - personal-wiki
  - knowledge-management
  - brand-kb
  - chatgpt
  - ai-agent-case
  - lifehacker-tw
---

# kokotseng《KOOK Living 品牌知識庫》案例評估

- **來源連結**：[用 ChatGPT 整理 KOOK Living 創業故事、個人 Wiki、品牌知識庫（`ai.lifehacker.tw`）](https://ai.lifehacker.tw/work/project-7c6c2b15-3edf-4382-9c4e-ba0cc242e1d0/)（移除原網址之訂閱者追蹤參數 `ck_subscriber_id`）
- **公開站點實查**：[`wiki.kook-living.com`](https://wiki.kook-living.com/)（HTTP `200`、`161,660` bytes，約 `162 KB`）
- **發布平台 / 作者**：`ai.lifehacker.tw (超級 AI 個體)` / `kokotseng`（KOOK Living 共享廚房創辦人，發布日 `2026-11-21`）
- **分析日期**：`2026-12-25`
- **當前狀態**：`⚪ 已封存 (Archived)`（知識治理原則具參考價值，無公開開源工具或本機缺口待辦）
- **相關交叉參照**：
  - [`notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)（同體系本地知識庫與 SSOT 工作流）

---

## 0. 原始資料盤點與線上站點核對

- **作者圖片（`5/5` 張文章配圖，不含頁尾推薦作品封面）**：
  - 圖 1–2：公開首頁（標示 `超級 AI 個體・課程版 PERSONAL WIKI`、`22 公開條目`、`18 原文圖片`、`公開 品牌知識庫`）。
  - 圖 3–4：原文書架內頁（保留 2019-01-15 第一人稱、標點、表情符號與配圖，並明示「編輯標記」為整理者節錄範圍）。
  - 圖 5：2017–2026 歷程圖（重資產營運轉向輕資產營運，含共煮聚會、場地租借、企業團建、疫情轉型酷煮食材包、顧問輔導等階段），並標註 3D 模擬圖非完工實景。
- **公開站點 [`wiki.kook-living.com`](https://wiki.kook-living.com/) 實查結果**：
  - 頁面 `<title>` 目前仍顯示 **`KOOK Living Wiki｜本機預覽`**（從課程模板直接發布時漏改正式標題，屬於常見小細節疏失）。
  - 檢索 HTML 內 `私人` 字樣共 `5` 處，上下文皆為場地租借文案（私人聚會／私人派對／私人住宅），**未見內部經營條目外洩跡象**。
- **網友留言重點**：頁尾需 GitHub 登入，未讀取。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：kokotseng（KOOK Living 創辦人），為 2027 品牌十週年整理公司理念、標準與創業故事。
- **What**：兼具內部（27 篇私人完整條目）與外部（22 篇公開條目、18 張原圖、11 個原文入口）之品牌 Wiki，另做私人 GitHub 備份。
- **Why**：想法散落在不同時期文章與對話中，但過度濃縮成「品牌宣言」又會遺失創辦人的第一人稱語氣與當時情境。
- **How**：
  - 先用 **ChatGPT 深度訪談**（從人員招募重點切入）產出 5 份標準文件作為種子。
  - 再以課程的 **`personal-wiki`** 補回既有原稿，明確區隔「當年原文」與「整理說明」。
  - **三條明確的知識庫護欄**：
    1. **保真而非全濃縮**：要求保留原文、口吻、標點與節錄說明，且將故事同步回填至主題條目。
    2. **狀態誠實標記**：嚴防 AI 把「暫時這樣想」改寫成「正式定案標準」，或為求前後一致直接覆蓋不同時期說法。
    3. **實體隔離的公開輸出**：私人條目不得只從選單隱藏（須從公開檔案與搜尋索引徹底排除）；反過來，公開判斷依據為「來源是否原本已公開」，而非只看主題關鍵字（避免過度刪節）。
- **Key Metrics / Numbers**：27 篇私人條目、22 篇公開條目、12 個指定公開來源、11 個原文入口、18 張原圖；**未量測總工時或節省時間**。

---

## 2. 啟發與適用性評估

- **值得對照本庫（`ai-inbox` / `agent-assets`）的規則**：
  1. **區分「既有做法／歷史案例／AI 歸納框架」**：與本庫 `AGENTS.md` 鐵律高度呼應——整理 AI 筆記與記憶時，不可將「推測／暫定想法」誤存為「已拍板決策」。
  2. **公開倉庫隔離原則**：本庫為公開倉庫，私人內容不應僅靠摺疊或隱藏目錄處理，而是比照本案「實體不納入公開建置輸出」並以 `verify_inbox.py` 靜態守門；同時「曾公開過的資訊」也無須因題目敏感字誤刪。
- **觀察到的細節缺口**：
  - 公開上線站點 `<title>` 仍遺留 `｜本機預覽`，顯示上線檢核清單可加一條「檢查 HTML `<title>` 與預覽標記是否移除」。
  - 文內未提供 `personal-wiki` 原始碼或自動檢查公開／私人隔離的腳本，隔離目前仍仰賴人機逐項覆核。

---

## 3. 歸檔決議

- **維持 `archived`**：良好的品牌知識治理與「公開／私人雙版本」實作範例，無開源工具可搬運，無須另開待辦。
