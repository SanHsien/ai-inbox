---
id: "2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra"
title: "OpenAI Developers《Rethinking skills and prompts for GPT-6 Astra》：Skills 觸發、AGENTS.md 與完成標準調優評估"
source_url: "https://x.com/OpenAIDevs/status/2098480213244117065"
source_platform: "X (@OpenAIDevs) / OpenAI Developers Blog"
author: "OpenAI Developers (@OpenAIDevs) / Eric Provencher"
analyzed_at: "2026-11-28"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-neon@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-12-23"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 89
source_review_note: "2026-12-23 補讀後共看過 1 張畫面或圖片、89 則留言／平台顯示 283。先前紀錄：已完整讀取原 X 貼文、連結預覽卡、OpenAI Developers 官方部落格英文全文（https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en）及前 3 則公開回覆；其餘回覆（總計 283 則）受 X 未登入牆阻擋無法載入。"
tags:
  - gpt-6-astra
  - agents-md
  - skills
  - prompt-engineering
  - codex
  - progressive-disclosure
status: done
cluster: 3
cluster_role: "Astra規則調優"
short_title: "GPT-6 Astra規則優化指南"
---

# OpenAI Developers《Rethinking skills and prompts for GPT-6 Astra》：Skills 觸發、AGENTS.md 與完成標準調優評估

- **來源貼文**：[OpenAI Developers (@OpenAIDevs) X 貼文](https://x.com/OpenAIDevs/status/2098480213244117065)（`2026-09-12` 上午 2:34 發布；283 回覆、2,066 轉發、1.5 萬讚、2.5 萬書籤、622.4 萬瀏覽）
- **官方原文**：[Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra?site_locale=en)（`2026-09-11` 發布，`Codex` 分類，作者 `Eric Provencher`）
- **分析日期**：`2026-11-28`
- **當前狀態**：`🔴 待辦 (Pending)`

---

## 0. 原始資料盤點

> 以無頭瀏覽器開啟原 X 貼文並點擊連結卡進入 OpenAI Developers 官方全文（英文原版 `?site_locale=en`），同時讀取未登入狀態可見之前 3 則網友回覆；第 4 則起受 X 未登入牆（`查看所有回覆`）阻擋。

- **X 貼文正文**：
  > Get more out of GPT-6 Astra by revisiting your skills, AGENTS.md, and task prompts.
  > Make skill triggers specific, load guidance when it's relevant, and define what done looks like.
- **連結卡與引用**：無獨立附圖／影片／引用貼文；唯一連結卡指向上述 OpenAI Developers 官方部落格文章，該文內另附 `AGENTS.md` 官方網站連結（`https://agents.md/`）。
- **網友留言重點（可見 3 則）**：
  - `@EatMyTarts17`（7 萬瀏覽、212 讚）抱怨模型在一年內連改三次就要重寫全套專案指令與 Skills 並不合理；
  - `@0hmslice`（4.7 萬瀏覽、283 讚）質疑「AGI 還需要我們手動調 `.md` 嗎」；
  - `@stark4833`（4 萬瀏覽、80 讚）認為 Astra 對話過度謹慎、免責聲明感過重，不如 `4o`/`4.1` 自然。
- **對分析的影響**：
  - 官方建議本質上是**針對高對齊／高自主模型（GPT-6 Astra）縮減「為舊模型寫的冗長防呆與過度約束」**；但從留言反彈與本庫多模型並用現況來看，**不可單純依 Astra 特性刪光護欄**，必須區分「可情境化延遲載入的說明」與「跨模型共用的硬閘門」。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：OpenAI Developers（作者 `Eric Provencher`）。
- **What**：針對 `GPT-6 Astra` 提出四個維度的 `SKILL.md`、`AGENTS.md` 與任務提示詞重構指南。
- **Why**：為早期模型（如 Sol、Luna）設計的冗長觸發詞、無條件必讀文件清單、僵化步驟表與嚴格「先問再做」邊界，在載入給 GPT-6 Astra 時會造成 context 膨脹、過早停下反問，或在多餘測試上空轉。
- **How（四大調優原則）**：
  1. **Better skills（精準觸發與漸進揭露）**：
     - `description` 盡量簡短地交代技能用途與明確觸發條件（當載入多個 Skills 時 Codex 會截斷過長描述；過寬或互撞的觸發詞會拉進無關指示）。文中舉例 Postgres migration skill 應寫成：`"Use when adding or changing a migration, or reviewing its rollout."`。
     - 採 **漸進揭露（Progressive Disclosure）**：多工作流 Skill 的根目錄文件只當極簡路由器，指向輔助文件與腳本，避免一開始就把全部內容塞進 context。
     - 減少不必要的死板「行程表／食譜（itineraries or recipes）」，但需留意團隊其他成員是否仍在使用 Sol 或 Luna。
  2. **Up-to-date `AGENTS.md`（情境式文件與預授權安全測試）**：
     - 定期清理過時鷹架，不要規定每次編輯前都必須先讀整疊文件或全庫地圖。
     - 改為**情境式引用（contextual reference）**：例如改服務邊界才讀 `architecture.md`、改資料庫結構才讀 `database.md`、準備部署才讀 `deployment.md`。
     - 移除泛用「記得跑測試／檢查工作」催促語（Astra 會主動跑，舊提醒反而誘發重複測試）；改為在 `AGENTS.md` **明確預授權已知安全的工作流**（例如：允許用可拋棄的假資料 fixture、不連生產環境跑本地測試，修錯後直接重跑，不必每步請示）。
  3. **Decision boundaries（調校決策邊界）**：
     - 改寫原本為舊模型設下的強硬「先問再做（ask first）」護欄；GPT-6 Astra 判斷與對齊較強，會把字面嚴格的禁止條款當真而在你希望繼續執行時提前停住。
  4. **Persistence（事前定義完成標準）**：
     - 相較於 GPT-5.6 Sol，GPT-6 Astra 對「何時算可以停」較猶豫，常在第一版實作完成後就停下來等待審查。
     - 應在任務提示詞**一開始就寫明完成標準（Define completion upfront）**（例如要求包含執行驗證、檢視結果並修掉失敗），避免強迫第一輪結束後一定要停下來核對；若需持續探索，也要寫明探索範圍與停止條件。
- **When & Where**：導入 GPT-6 Astra（或同級高推理／高對齊模型）進行 Codex 開發、重構現有 `SKILL.md` 與專案 `AGENTS.md` 時。
- **Key Metrics / Numbers**：無量化消融數據（屬官方工程實務建議）。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - [`docs/cross-platform-skill-spec.md`](../docs/cross-platform-skill-spec.md)（本庫跨平台 `SKILL.md` 相容與提示詞定錨規格）
  - [`docs/agent-memory-and-prompting-best-practices.md`](../docs/agent-memory-and-prompting-best-practices.md)（Agent 記憶與高槓桿提示詞規範）
  - `C:\GitHub\agent-assets\rules\AGENTS.md`（跨 Agent 共用入口，目前採按需讀取 `knowledge/` 的架構，正符合「情境式引用」）
- **落差與採納判斷**：
  - **高度契合的部分**：
    - 「情境式引用文件」「Skill 根文件做極簡路由＋漸進揭露」「明確預授權無生產副作用的本地測試重跑」「在提示詞開頭寫明完成標準（含執行與修錯）」，皆可直接強化本庫現有 Skill 與提示詞規格。
  - **跨模型混用的風險評估與本庫政策（不可照單全收，尚待跨模型對照實測）**：
    - 官方原文提醒團隊須留意協作者實際使用的模型（例如為 Sol 或 Luna 調整的指引可能過度限制 Astra，反之不同模型對指引詳略的需求不同）。**本庫延伸風險評估（尚未實測）**：在本庫同時混用 Sol、Luna、Flash 與 Astra 等多模型的環境中，若單為迎合 Astra 而刪除步驟定錨或安全確認，推測可能增加其他較輕量模型跳步或越界的風險；同時**保留關鍵不可逆操作的硬閘門**屬本庫既定安全政策，因此採納方向應限於「**情境式載入＋明確完成定義（DoD）＋預授權安全本地閉環**」。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261128-01`**｜**[優先級：低]** 將 OpenAI《Rethinking skills and prompts for GPT-6 Astra》之觸發詞精簡、漸進揭露、情境式 `AGENTS.md` 原則，與跨平台 `SKILL.md` 首句定錨／防跳步語法一併納入 `docs/cross-platform-skill-spec.md`（已併入 `T-20261122-01`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\cross-platform-skill-spec.md`（收錄於集群 3）
  - **具體做法**：於文件補充：(1) 高自主模型（GPT-6 Astra）之短精準 `description`、根 `SKILL.md` 路由＋漸進揭露、情境式文件引用與多模型共用安全折衷規範；(2) 併入原 `T-20261122-01` 之 Gemini / Claude / Antigravity `SKILL.md` 相容性檢查清單、「首句技能名稱定錨」與「前置步驟防跳步防呆語法」。
  - **驗收標準（DoD）**：`docs/cross-platform-skill-spec.md` 完成上述兩項增補，且執行 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：更新 docs/cross-platform-skill-spec.md 第 4 節補入 GPT-6 Astra 觸發精簡、漸進揭露、情境式 AGENTS.md 與多模型安全折衷規範（承接 T-20261122-01）；verify_inbox.py 通過

- [ ] **`T-20261128-02`**｜**[優先級：低]** 將「前置定義完成標準（防過早暫停）」與「已知安全本地測試閉環預授權」提示詞模式補入 `docs/agent-memory-and-prompting-best-practices.md`
  - **狀態**：⚪ 不做（已併入 T-20261128-04 統一批次增補 docs/agent-memory-and-prompting-best-practices.md）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\agent-memory-and-prompting-best-practices.md`（收錄於集群 1）
  - **具體做法**：於高槓桿提示詞與邊界設計章節補充：(1) 針對易在初版實作後停下求審的模型，於任務提示詞直接寫入「實作→執行測試→修正失敗→重驗」完成標準；(2) `AGENTS.md` 中區分「禁止越權動作」與「明確預授權本地無害測試重跑」，避免模型每一步都停下請示。
  - **驗收標準（DoD）**：`docs/agent-memory-and-prompting-best-practices.md` 完成補充，且執行 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：
  - **實作紀錄 / 證據**：

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 1 張畫面或圖片、89 則留言／平台顯示 283。
- 影響：補強原結論，未推翻。
- @johnhelmuth_ 附實例：Astra 因 skill 內「對外發布前須再取得明確授權」字句而停下；建議讓 Astra 自查 skills 找出並改掉停頓點
- @Johan_vd_Meer 指 openai-docs skill 觸發過度，已在 config.toml 停用；@yp0c5t 也質疑 openai/skills 自動載入耗額度（未查證）
- @StevenShawX：每刪一條指令都要拿當初促成它的失敗案例回測，否則檔案變短卻悄悄丟掉控制
- @SubhashY0310：「完成定義」要含證據（產物存在、測試過、副作用已驗、無未決核准），不只輸出形狀
- 其餘多為額度抱怨與附和；@cbratschi 回報 Astra 提早停、同設定在 5.6 Sol 正常
