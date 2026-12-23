---
id: "2026-12-03-yangmicky-anthropic-9-skill-categories-eval"
title: "Threads 評估：Anthropic 團隊 9 類內部 Skill 分類與 Micky Yang 54 個 Skill 實戰盤點——觸發式描述與 Gotchas 治理"
source_url: "https://www.threads.com/@yangmicky/post/DgcCeYFE0tz"
source_platform: "threads"
author: "Micky Yang (@yangmicky)"
analyzed_at: "2026-12-03"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 9
source_replies: 7
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 7 則／平台顯示 7。先前紀錄：2026-12-03 透過未登入瀏覽器讀取完整貼文正文、媒體檢視器全部 9/9 張輪播圖卡與 6/7 則可見回覆（含作者首則附官方連結回覆）；剩餘 1 則未登入不顯示。文內所引 Anthropic 原文（claude.com/blog/lessons-from-building-claude-code-how-we-use-skills）待任務階段直接開啟核對。"
status: done
cluster: 3
cluster_role: "9類Skill分類"
short_title: "Anthropic9類Skill盤點"
tags:
  - agent-skills
  - skill-md
  - claude-code
  - codex
  - gotchas
  - threads
---

# Threads 評估：Anthropic 團隊 9 類內部 Skill 分類與 Micky Yang 54 個 Skill 實戰盤點——觸發式描述與 Gotchas 治理

- **來源貼文**：[Threads Micky Yang (`DgcCeYFE0tz`)](https://www.threads.com/@yangmicky/post/DgcCeYFE0tz)（原分享連結 `https://www.threads.com/share/BBbtCvRsFi`；發布時間 `2026-12-02 15:39 UTC+8`；瀏覽 `3.6 萬`、讚 `337`、回覆 `7`、轉發 `51`、分享 `468`）
- **作者附註官方來源（首則回覆）**：
  - Anthropic 原文（Thariq Shihipar）：`https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills`
  - Claude Code Skill 文件：`https://code.claude.com/docs/en/skills`
  - Codex Skill 文件：`https://developers.openai.com/codex/skills`
  - Agent Skills 開放標準：`https://agentskills.io/`
- **發布平台 / 作者**：`threads` / `Micky Yang (@yangmicky)`
- **分析日期**：`2026-12-03`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md)（Skill 策展、上下文預算與重疊檢查規範）
  - [`notes/2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval.md`](./2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval.md)（`SKILL.md` 跨平台通用規格與 `agentskills.io`）

---

## 0. 原始資料盤點（貼文、9 張圖卡與 6/7 則留言）

- **9 張輪播圖卡完整拆解**：
  1. **核心原則（圖 1–2）**：Thariq Shihipar 整理 Claude Code 團隊內部數百個 Skill 歸納出 9 類，強調「好的 Skill 只屬於一類，什麼都想做的會讓 AI 搞混」。結構上 Skill 是資料夾（`SKILL.md` + `references/` + `scripts/` + `assets/`），開工只讀名稱與 `description`，用到才讀完整 `SKILL.md` 與附隨檔案。
  2. **九大分類（圖 3–5）**：
     - (1) 函式庫與 API 參考（`billing-lib`）、**(2) 產品驗證（`signup-flow-driver`，官方指稱對產出品質幫助最明顯）**、(3) 資料取得與分析（`funnel-query`）
     - (4) 流程與團隊自動化（`standup-post`，留紀錄便於比對變化）、(5) 程式碼樣板（`new-migration`）、(6) 程式碼品質與審查（`adversarial-review`）
     - (7) CI/CD 與部署（`babysit-pr`）、(8) Runbook 排查手冊（`oncall-runner`）、(9) 基礎設施維運（`cost-investigation`，破壞性動作須加護欄）
  3. **撰寫準則（圖 6–7）**：
     - **`description` 寫觸發條件而非功能摘要**：寫「什麼時候叫它」（例如 `盯PR到合併，聽到babysit就上場`），不寫「一個監控PR狀態的完整工具」。
     - **內容精簡＋`Gotchas` 段落**：不寫 AI 本來就會的事、講目標與限制而非死板步驟；遇到一次真實踩坑就補一條 `Gotchas`。
  4. **作者 54 個 Skill 本機盤點結果（圖 8）**：
     - 瀏覽器、社群圖卡各發現兩個重疊 Skill，改為寫明分工。
     - 流水線 Skill 目錄內塞了 **114 份舊備份**，全數搬去封存。
     - 僅對真正踩過的坑補 `Gotchas`（例如瀏覽器組補「不准開日常用的 Chrome」），沒踩過坑的不硬寫。
  5. **跨平台格式（圖 9）**：Claude Code（`.claude/skills`）與 Codex（`.agents/skills`）皆建立於 `agentskills.io` 開放標準。
- **留言區盤點（`6/7` 則可見；1 則未顯示）**：
  - `@yangmicky` 首則回覆補齊上述 4 條官方連結；`@f33d.0x7f` 認同拿 54 個 Skill 對照九類重寫描述的清理價值；`@alert.human` 詢問 54 個中哪類佔最多及有無難以歸類者（作者未回覆）。

---

## 1. 對現有系統的啟發與落差評估

- **對齊並強化本機 Skill 策展規範**：[`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md) 已規範 `SKILL.md` 大小與重疊檢查；本篇進一步提供了可參考的三大治理基準：
  1. **單一主要職責參考（非官方強制規範）**：[Anthropic 原文（`Types of skills`）](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/#types-of-skills) 將九類定位為內部經驗框架並明言分類並非定論，而非普遍強制規則。建議新增或整理 Skill 時**參考九類判斷主要職責**，出現責任混雜或觸發混淆時再評估拆分（若本 repo 後續選擇設為單一分類強制門檻，須明標為本 repo 自訂策展政策）。
  2. **觸發式 `description` 範本**：把使用者實際口語指令與觸發時機寫進 `description`，避免佔用啟動上下文卻叫不準。
  3. **目錄衛生與 `Gotchas` 實證原則**：定期清理 Skill 資料夾內累積的舊備份／無用檔案（比照圖 8 清出 114 份舊備份），且 `Gotchas` 只記錄真實發生過的坑。

---

## 2. 行動清單（Action Items）

- [x] **`T-20261203-01`**｜**[優先級：低]** 唯讀核對 Anthropic 原文《Lessons from Building Claude Code: How We Use Skills》與 Claude／Codex 官方文件，將「九類職責對照與混雜拆分準則」、「觸發式 `description` 寫法」與「`Gotchas`／目錄清理準則」補入 `docs/agent-skills-curation-and-context-budget-spec.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\agent-skills-curation-and-context-budget-spec.md`
  - **執行步驟**：
    1. 唯讀開啟 `https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills`、`https://code.claude.com/docs/en/skills` 與 `https://developers.openai.com/codex/skills`，核對九大分類英文原文、Product Verification（第 2 類）官方建議與 `Gotchas` 範例。
    2. 在 `docs/agent-skills-curation-and-context-budget-spec.md` 新增或補充對應章節：九類職責參考表（明標係 Anthropic 內部經驗框架而非強制分類；若本庫採單一主要職責原則，明標為本 repo 自訂策展政策，責任混雜／觸發混淆時評估拆分）、觸發式 `description` 正反例、實戰 `Gotchas` 增補規則，以及定期檢查 Skill 資料夾是否夾帶舊備份／死檔的衛生條款。
    3. 引用非 legacy 筆記時須使用反引號路徑，並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：更新 `docs/agent-skills-curation-and-context-budget-spec.md`，附官方原文查證日期與網址，包含九類職責參考與自訂政策標註、觸發式描述準則與 `Gotchas`／目錄清理規範，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：更新 docs/agent-skills-curation-and-context-budget-spec.md 第 13 節補入 Anthropic 九類職責參考與自訂政策標註、觸發式描述正反例、Gotchas 與目錄衛生條款；verify_inbox.py 通過

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 7 則／平台顯示 7。
- 影響：不影響原結論。
- 沒有新的實質資訊。
