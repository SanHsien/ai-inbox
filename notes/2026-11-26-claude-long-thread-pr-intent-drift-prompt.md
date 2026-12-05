---
id: "2026-11-26-claude-long-thread-pr-intent-drift-prompt"
title: "長對話收斂與 PR 意圖漂移稽核提示詞評析：無術語時序敘事＋行內粗體標註偏離項目"
source_url: "https://github.com/SanHsien/ai-inbox"
source_platform: "使用者直接提供全文（實戰 Prompt 片段，無原始 URL）"
author: "未具名（使用者提供）"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; codex/gpt-6.2-sol@01a21765-3f7c-7ed1-93a3-ae4311b8a38b"
revised_at: "2026-12-05"
source_review: full
source_images: 0
source_replies: 0
source_reviewed_at: "2026-12-04"
source_review_note: "已完整讀取私有文字對話來源（Antigravity 原始使用者訊息：類型 USER_INPUT / 來源 USER_EXPLICIT）；屬純文字私有對話，無公開 URL、圖片或評論（圖片與留言計數不適用），僅代表讀完該提示詞原文，未涵蓋其他未提供之對話情境。"
status: archived
cluster: 1
cluster_role: "PR意圖漂移稽核"
short_title: "長對話PR意圖漂移稽核"
tags:
  - prompt-engineering
  - intent-drift
  - pr-review
  - context-management
  - claude-code
---

# 長對話收斂與 PR 意圖漂移稽核提示詞評析：無術語時序敘事＋行內粗體標註偏離項目

- **來源**：使用者直接提供實戰 Prompt 原文：
  > `In your own words, without jargon, narrate each step in the order it actually happens, and bold inline anything in the current PR that has drifted from my most recently stated intent.`
- **分析日期**：`2026-11-26`
- **當前狀態**：`📦 已封存（Archived）`，原任務已併入 `T-20261128-04`。
- **相關交叉參照**：
  - [`docs/agent-memory-and-prompting-best-practices.md`](../docs/agent-memory-and-prompting-best-practices.md)（Agent 記憶與提示詞最佳實踐目標文件）
  - [`notes/2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts.md`](./2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts.md)（長對話防走偏與提示詞紀律）

---

## 0. 原始資料盤點與提示詞四重機制拆解

- **原始資料盤點**：本筆記收錄之提示詞來自私有文字對話原始使用者訊息（類型 `USER_INPUT`、來源 `USER_EXPLICIT`），經核對與全文逐字一致；屬私有純文字對話，**無公開 URL、圖片或評論（圖片與留言不適用）**，亦無額外提供之對話前後文或使用情境紀錄。

1. **`In your own words, without jargon`（禁止術語複述）**：
   - 設計推論（尚未實測）：要求模型改用白話重述因果脈絡，減少單純照抄檔名、符號名或工程術語的敷衍摘要；惟模型產出的白話敘事不等於其真實內部決策證據，仍須對照實際程式碼、測試與執行紀錄核實。
2. **`narrate each step in the order it actually happens`（依實際發生時序敘事）**：
   - 設計推論（尚未實測）：要求按執行順序（Step 1 → Step 2 → Step 3）陳述流程而非按資料夾分塊摘要，有助人工審查者比對假設或降級分支，但不能保證自動揭露全部隱藏問題。
3. **`from my most recently stated intent`（以「最新明確意圖」為準）**：
   - 長對話中需求常經多輪修正；指定對照「**最近一次陳述的意圖**」，避免 Agent 拿早期已被推翻的討論當作合規依據。
4. **`bold inline anything in the current PR that has drifted`（行內粗體標註漂移）**：
   - 將差異標記直接嵌入敘事流中，**方便人工定位模型已辨識出的偏離處**（呈現格式本身不保證零漏報；實務使用時應一併提供最新需求與實際 `git diff` 逐項核對，資訊不足時要求模型明示限制）。

---

## 1. 與本專案現有架構的對照與啟發

- 本庫規則已要求「計畫中途發現方向錯了就講出來並修正計畫，不要默默做成另一個樣子」，但缺少一條在**長對話結束、準備 Merge PR 前**一鍵對帳的標準提示詞。
- 這句單行 Prompt 零依賴且跨平台（Claude Code / Codex / Antigravity 皆可直接貼用），極適合收錄進 [`docs/agent-memory-and-prompting-best-practices.md`](../docs/agent-memory-and-prompting-best-practices.md) 作為「長對話收斂與 PR 意圖漂移稽核」標準句式。

---

## 2. 拆解出的待辦任務 (Action Items)

- [ ] **`T-20261126-04`**｜**[優先級：低]** 將「無術語時序敘事＋行內粗體標註偏離最新意圖」PR 稽核提示詞補入 `docs/agent-memory-and-prompting-best-practices.md`
  - **狀態**：⚪ 不做（已併入 T-20261128-04 統一批次增補 docs/agent-memory-and-prompting-best-practices.md）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\agent-memory-and-prompting-best-practices.md`（收錄於集群 1）
  - **執行步驟**：
    1. 在 `docs/agent-memory-and-prompting-best-practices.md` 新增「長對話收斂與 PR 意圖漂移稽核（Post-Session Intent-Drift Audit）」小節，收錄原文句式與四項設計原理（去術語、時序敘事、對齊最新意圖、行內粗體標註漂移）。
    2. 註明可搭配閱讀實際 `git diff` 使用，避免模型僅憑對話記憶回答。
  - **驗收標準（DoD）**：`docs/agent-memory-and-prompting-best-practices.md` 完成上述句式與限制補充，且 `python tools/verify_inbox.py` 驗證通過。
