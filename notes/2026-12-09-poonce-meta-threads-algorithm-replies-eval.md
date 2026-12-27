---
id: "2026-12-09-poonce-meta-threads-algorithm-replies-eval"
title: "PoOnce 拆解《Meta 官方 Threads 推薦與回覆演算法》評估：回覆即獨立貼文、推進討論訊號與主題聚焦"
source_url: "https://www.threads.com/@poonce_official/post/DgsAfaokb5O"
source_urls:
  - "https://www.threads.com/share/BAV7C9LEac"
  - "https://www.threads.com/@poonce_official/post/DgsAfaokb5O"
source_platform: "Threads (@poonce_official)"
author: "PoOnce (@poonce_official)"
analyzed_at: "2026-12-09"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-27"
source_review: partial
revised_by: "codex/gpt-6.2-sol@01a2b5d1-40a4-7e50-a947-5a7cb6c5aa28"
source_reviewed_at: "2026-12-23"
source_images: 6
source_replies: 219
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 219 則／平台顯示 622，其餘未繼續讀。先前紀錄：2026-12-09 透過瀏覽器完整讀取主貼文（DgsAfaokb5O，34 萬瀏覽、5,911 讚、507 回覆）、2 則作者續串（DgsAgqukdtq、DgsAiETm-up）與全部 6/6 張資訊圖卡；留言區受未登入牆限制僅讀到前 5 則一級留言。已透過 search_web 核對 Meta 官方 about.fb.com 說明（Replies as Standalone Posts、價值導向分發與 Dear Algo 用戶控制）核心口徑相符；圖卡中「50/50 時間分配」與「60-120 字」屬作者操作建議。"
status: done
cluster: 4
cluster_role: "Threads演算法規則"
short_title: "Meta Threads演算法拆解"
tags:
  - threads
  - meta
  - algorithm
  - social-media
  - content-strategy
---

# PoOnce 拆解《Meta 官方 Threads 推薦與回覆演算法》評估：回覆即獨立貼文、推進討論訊號與主題聚焦

- **來源貼文**：[PoOnce Threads 串文（`DgsAfaokb5O`）](https://www.threads.com/@poonce_official/post/DgsAfaokb5O)（短網址 `https://www.threads.com/share/BAV7C9LEac`，`2026-12-08 20:30` 發布；含 2 則作者續串與 6 張圖卡；`34 萬`瀏覽、`5,911` 讚、`507` 留言）
- **分析日期**：`2026-12-09`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：個人已維護 `SanHsien/claude-skill-social-post` 與 `SanHsien/social-ai-scraper-analysis`，尚未補入 Meta 2026-12 官方推薦更新與「禁自動海巡回覆、僅半自動草稿」防封號紅線，開立 `T-20261227-10`）
- **相關交叉參照**：
  - [`notes/2026-11-30-hao0321-editkin-social-post-integration-eval.md`](2026-11-30-hao0321-editkin-social-post-integration-eval.md)（社群發文 Skill 整合評估）
  - [`notes/2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md)（Threads 巡邏與自動回覆風險評估）

---

## 0. 原始資料盤點（串文、6 張圖卡與 Meta 官方查證）

- **Meta 官方指引核對（`search_web` 查證 `about.fb.com` 一致）**：
  1. **回覆可獨立獲得推薦**（圖 2）：回覆可作為獨立貼文在動態消息中獲得推薦，觸及既未追蹤回覆者、也未追蹤原作者的讀者。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
  2. **推薦訊號與個人偏好**（圖 3）：Meta 會預測讀者是否按讚、回覆、收藏、分享、追蹤、停留或滑過，並結合其他訊號決定是否推薦。若預測讀者會跳過或隱藏貼文，或將作者設為靜音，貼文出現在該讀者動態中的機會可能降低。貼文的早期表現也會影響後續推薦範圍。讀者可透過「有興趣／沒興趣」調整個人推薦。`Dear Algo` 於 2026-02-11 公告開始推出，讀者可用公開貼文要求多看或少看某個主題，單次調整為期三天。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)、[Meta 功能公告](https://about.fb.com/news/2026/02/threads-dear-algo/)
  3. **Meta 鼓勵能推進討論的回覆**（圖 4）：Meta 建議補充有用的細節、分享第一手經驗或提出不同觀點。圖卡稱罐頭附和（「寫得真好」「+1 同意」「推推」）「幾乎無權重」，屬 PoOnce 的推論，具體權重未經證實。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
  4. **內容具體與興趣標籤匹配（圖 5，區分官方建議與作者策略）**：Meta 官方建議維持內容具體、貼合讀者興趣配對並使用相關社群或主題標籤；至於圖卡主張「帳號必須維持單一垂直領域、雜食混發會破壞整體分發」屬**作者 PoOnce 的個人經營建議／待驗證假設**，非 Meta 官方硬性規定。
- **作者實戰建議（圖 6，非 Meta 官方硬規定）**：每日經營時間採 `50/50` 分配——一半去同領域討論串留 `60–120` 字實戰補充，一半回主頁發單一領域且具收藏價值的主文。
- **可見留言反應（`5/507` 則，其餘受登入牆阻擋）**：`@small_chiang` 印證隨手留言比主文更容易爆讚；`@artisan_lion` 與 `@thenir.tw` 反映過度迎合演算法會帶來經營疲勞，且小編容易在互動過程中分心滑文。

---

## 1. 對現有系統的啟發與歸檔決議

- **對既有社群發文／巡邏評估的對照補充**：
  - [Meta 官方 Threads 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)明確鼓勵能推進討論的實質回覆（該推薦說明未涉及自動化風險判定，亦未公開具體權重數值）；結合本庫先前對低資訊量自動回覆與平台合規的風險考量（見 [`2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md)），仍維持**不採自動罐頭巡邏回覆**之保守政策。
  - 若未來以輔助寫作工具（如 [`2026-11-30-hao0321-editkin-social-post-integration-eval.md`](2026-11-30-hao0321-editkin-social-post-integration-eval.md)）協助經營 Threads，應優先輔助整理「**具第一手實戰細節或不同視角的討論型回覆草稿**」，並配合與內容相關之社群／主題標籤（單一垂直主題則作為作者建議之待驗證操作假設，不當作官方技術限制寫死），再由人工審閱發布。
- **歸檔結論**：維持 `archived` 存檔備查。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 219 則／平台顯示 622，其餘未繼續讀。
- 影響：補強原結論，未推翻。
- 作者 @poonce_official 於 12-10 留言推自家工具 Po Once 的 Threads 關鍵字海巡（免費版限 1 組關鍵字，Starter NT$600／月、7 天試用），其海巡回覆建議帶商業利益
- @darkseoking 另發 16 段長文對照官方說法，判斷骨架沒錯但屬「選擇性揭露」的公關版教學（個人分析）
- @theblindspot.official 指出 Meta 原文有一句圖卡沒放：不保證單篇貼文能被多少人看到
- @tsai_gloria 補充：原文提到系統會看對方過去與你互動的次數，有人回覆就接著回
- 以上留言內容為個人說法，未另行查證。

---

## 2. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對個人社群工具倉庫 [`SanHsien/claude-skill-social-post`](https://github.com/SanHsien/claude-skill-social-post) 與 [`SanHsien/social-ai-scraper-analysis`](https://github.com/SanHsien/social-ai-scraper-analysis)，兩者雖已有 Threads 主題與演算法文檔，但尚未納入 Meta 2026-12-07 說明的回覆推薦機制（[推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)）、2026-02-11 公告開始推出的 `Dear Algo`（[功能公告](https://about.fb.com/news/2026/02/threads-dear-algo/)），以及 [`2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md) 之防封號半自動草稿紅線。重啟並開立合併任務。

- [x] **`T-20261227-10`**｜**[優先級：低]** 將 Meta 2026-12 Threads 官方推薦規則與防封號半自動草稿紅線合併至 `SanHsien/claude-skill-social-post` 與 `SanHsien/social-ai-scraper-analysis`
  - **目標範圍**：`SanHsien/claude-skill-social-post`（Threads 規範與回覆草稿護欄）＋`SanHsien/social-ai-scraper-analysis`（互動指標權重／分析維度說明）
  - **具體做法**：
    1. 在 `SanHsien/claude-skill-social-post` 補入 Meta 2026-12 官方指引（回覆可獨立獲得推薦，Meta 建議以實質內容推進討論），並把「單一垂直領域／50-50 時間分配」標為待驗證假設，排除商業海巡工具偏見。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
    2. 併入 [`2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md) 的防封號紅線：禁止自動關鍵字海巡發送回覆，僅允許整理「具實戰細節的半自動討論草稿」交由人工審閱與發送。
    3. 檢視 `SanHsien/social-ai-scraper-analysis` 是否可在報表註解補充「回覆推進度／非罐頭互動」觀察維度（不更動既有資料格式契約）。
  - **驗收標準（DoD）**：兩座 repo 對應文件與規則更新完成，區分官方事實與社群假設，並通過各 repo 既有測試／驗證腳本。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：[SanHsien/claude-skill-social-post@3db12e4](https://github.com/SanHsien/claude-skill-social-post/blob/3db12e4/docs/THREADS_2026_12_GUARDRAILS.md) 區分 Meta 官方指引與社群假設，僅產生草稿，由維護者審閱及發布。[SanHsien/social-ai-scraper-analysis@1f1c605](https://github.com/SanHsien/social-ai-scraper-analysis/blob/1f1c605/docs/THREADS_INTERACTION_METRICS_NOTES.md) 補充離線報表的回覆品質判讀，不改評分公式，不提供自動回文。兩庫 CI 與 CodeQL 均通過。
