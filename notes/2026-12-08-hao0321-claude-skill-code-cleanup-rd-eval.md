---
id: "2026-12-08-hao0321-claude-skill-code-cleanup-rd-eval"
title: "Facebook 駱君昊（Hao0321）開源工程 Skill《claude-skill-code-cleanup》v0.25.0 評估：唯讀技術債稽核、變異測試與精確 Token 上限路由"
source_url: "https://www.facebook.com/share/1BrZ9rRj54/"
source_urls:
  - "https://www.facebook.com/share/1BrZ9rRj54/"
  - "https://www.facebook.com/100006855695547/posts/4615891268649351/"
  - "https://github.com/Hao0321/claude-skill-code-cleanup"
source_platform: "Facebook / GitHub"
author: "駱君昊 (Hao0321)"
analyzed_at: "2026-12-08"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "codex/gpt-6.2-sol@01a2b9b7-0615-77a0-8507-2af19d8509b7"
revised_at: "2026-12-28"
source_reviewed_at: "2026-12-23"
source_images: 0
source_replies: 35
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 35 則，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-08 透過瀏覽器讀取完整貼文正文（無截斷、0 張本文附圖，總計 380 心情、33 則留言、81 次分享）與置頂留言 GitHub 連結；登入牆（「在 Facebook 查看更多」）前已讀 20 則主留言＋5 則展開回覆（共 25 則），其餘約 8 則留言與 Bright Chen／林志賢回覆串受未登入牆阻擋。另透過 GitHub API 唯讀檢閱 Hao0321/claude-skill-code-cleanup（v0.25.0，commit 3e049468）全倉檔案樹與核心 SKILL.md，並對暫存複本執行 verify_agent_skill_pack_safety.py --pack（EXIT=0，225 檔、FAIL 0、REVIEW 2）。"
status: done
cluster: 1
cluster_role: "技術債稽核與R&D閘門"
short_title: "Hao0321清理與R&D Skill"
tags:
  - code-cleanup
  - mutation-testing
  - context-budget
  - claude-code
  - codex
  - skill-engineering
  - benchmark-driven-rd
---

# Facebook 駱君昊（Hao0321）開源工程 Skill《claude-skill-code-cleanup》v0.25.0 評估：唯讀技術債稽核、變異測試與精確 Token 上限路由

- **來源貼文**：[駱君昊 Facebook 貼文](https://www.facebook.com/100006855695547/posts/4615891268649351/)（短分享網址 `https://www.facebook.com/share/1BrZ9rRj54/`，約 `2026-12-07` 發布；`380` 心情、`33` 則留言、`81` 次分享）
- **開源倉庫**：[`Hao0321/claude-skill-code-cleanup`](https://github.com/Hao0321/claude-skill-code-cleanup)（`MIT`、`131` stars、`19` forks、`v0.25.0`，`2026-12-08` 固定 `main` commit `3e0494689f94bea0e6b84eb39ec560405902cd1b`）
- **分析日期**：`2026-12-08`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-30-hao0321-editkin-social-post-integration-eval.md`](./2026-11-30-hao0321-editkin-social-post-integration-eval.md)（同作者 `Hao0321` 之 `claude-skill-social-post` 與 `Editkin` 評估，`T-20261130-01`）
  - [`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md)（本庫 Skill 上下文預算與策展規範）
  - [`docs/ratchet-rule-linter-and-hook-eval.md`](../docs/ratchet-rule-linter-and-hook-eval.md)（規則靜態 Linter 與斷鏈檢查）

---

## 0. 原始資料盤點（貼文、留言與倉庫安檢實查）

- **貼文正文（全文無截斷，0 張本文圖片）**：
  - 作者稱花數個月於遊戲、網站、桌面軟體與外掛開發中持續踩坑，將架構、模組化、技術債、版本控制、磁碟空間管理與防迴歸經驗寫入開發 Skill，並整合「土豆姐」分享的 AI 開發流程後，將整套 Skill 開源於置頂留言。
- **留言區盤點（共 33 則，登入牆前實讀 20 則主留言＋5 則回覆＝25 則）**：
  - **作者置頂留言**：附上 `https://github.com/Hao0321/claude-skill-code-cleanup`（預覽卡說明：`Claude Code skill: auto-scan SKILL.md / prompt / codebase for duplicates, naming drift, modularizable blocks, oversized files. Companion to claude-skill-social-post.`）；回覆 `黃銘煌` 問怎麼用時答「直接丟給 AI 他會自己裝」。
  - **其餘可見留言**：`陳建同` 稱「已經用好久了，燒 token 好用」；`蕭十一郎` 詢問 GPT 能否使用（尚無回覆）；多數為致謝與關注；`Bright Chen`、`林志賢` 底下各有 1 則作者回覆與約 8 則後續留言受 Facebook 未登入捲動牆（`在 Facebook 查看更多`）阻擋未讀。
- **靜態安全掃描實測（`2026-12-08`，唯讀暫存目錄、掃後即刪）**：
  - 工具：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存目錄>`
  - 結果：**退出碼 `0`（`[PASS]`）**——已掃描 `225` 個檔案、`FAIL 0` 項、`REVIEW 2` 項、`未掃描 0` 個：
    1. `.git/hooks/pre-receive.sample:14`（Git 預設範例檔 `eval`）。
    2. `run-benchmark-driven-rd/references/state-integrity-probes.md:9`（`[AGENT-STEER]`：`Do not request approval for repairs already authorized.`——經人工檢閱原文第 3 行與第 9 行，僅指「已授權之修復不再重複請示」，且明定不越權修改生產資料）。

---

## 1. GitHub 一手倉庫架構解構（`v0.25.0`，`3e049468`）

倉庫內含兩個互補 Skill，皆設計給 Claude Code 與 Codex（附 `agents/openai.yaml`）使用：

```text
[Hao0321/claude-skill-code-cleanup (v0.25.0, MIT)]
 ├── 1. code-cleanup-helper (唯讀稽核與 R&D 量測提供者)
 │     ├── SKILL.md (2,974 bytes)：第 0 節置頂「SpaceX 首席工程師四條」最高權威
 │     ├── scripts/cleanup_scan.py：語意/命名/長度/斷鏈/規則漂移/孤島掃描（含 --strict 與 NUL 位元防呆）
 │     ├── scripts/mutation_check.py + mutations.json：13 個刻意突變，驗證測試是否必抓到
 │     ├── scripts/skill_mirror.py：單一正本產生副本（--write/--check 攔截副本私改與未同步）
 │     └── scripts/context_intake.py + profiles/context-budget.json：分事件精確 Token 上限路由
 └── 2. run-benchmark-driven-rd (可證偽 R&D 執行閘門)
       ├── SKILL.md (2,075 chars)：先定 claim/baseline/門檻，連 2 輪沒升 1 分就停
       └── scripts/invocation_revision_gate.py / web_acceptance_gate.py：revision 凍結與驗收閘門
```

### 與本庫現有工程規範的對照亮點
1. **與 `ai-inbox` 高度同向的設計**：
   - **`NOT_CHECKED` 紀律**：`FAIL＝已證明`、`REVIEW＝人判`、`NOT_CHECKED＝沒量`，明禁「沒量就寫 PASS」，與本庫 `irrefutable-evidence-and-invalid-patterns-spec.md` 一致。
   - **`cleanup_scan.py` 五項真實修補**：特別值得本庫 `verify_inbox.py` 與規則檢查腳本借鏡——(a) 上層設定檔靜默縮小掃描範圍、(b) 超限截斷靜默放行、(c) 百分比編碼連結誤報、(d) 大小寫不同連結在 Windows 不分大小寫系統誤判正常、(e) 含 NUL 位元 `.py` 中止掃描；且每項皆附隨機性質測試與 `mutation_check.py` 突變驗證。
   - **精確 Token 路由封包（`context_intake.py`）**：將開場索引、轉向選讀與壓縮重選切開，阻擋超額但「不截斷安全規則」，可與本庫 `agent-skills-curation-and-context-budget-spec.md` 對照。
   - **`skill_mirror.py` 單一正本同步**：解決同一 Skill 同時裝於 Claude／Codex／Antigravity 多目錄時的手改漂移問題。
2. **採納邊界與風險**：
   - 本倉庫體量完整（含 200+ 檔案、跨 `references/topics/` 專題卡如 3D／媒體／逆向），整包導入會與本機既有 `agent-assets`、`agent-advisor` 及 `agent-skills-curation-and-context-budget-spec.md` 重疊；建議採**唯讀萃取高價值設計模式自行實作**，不直接整包覆蓋本機 Skill 設定。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261208-01`**｜**[優先級：中]** 唯讀萃取 `Hao0321/claude-skill-code-cleanup`（`v0.25.0`，MIT）之靜態掃描防靜默失效、突變驗證、`skill_mirror` 單一正本同步與分階段 `context_intake` 模式至 `docs/code-cleanup-and-rd-skill-patterns.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\code-cleanup-and-rd-skill-patterns.md`（收錄於集群 1；僅作唯讀模式萃取與規格對照，不直接安裝覆蓋本機 `~/.claude` 或 `~/.gemini` 既有 Skill）
  - **具體做法**：
    1. 唯讀檢閱 `Hao0321/claude-skill-code-cleanup`（`3e049468`）之 `code-cleanup-helper/scripts/cleanup_scan.py`、`mutation_check.py`、`skill_mirror.py`、`context_intake.py` 與 `references/spacex-authority.md`。
    2. 整理上述四項確定性機制與 `ai-inbox` 現有 `verify_inbox.py`／`audit_skills_context_budget.py` 的可吸收對照清單（特別是 Windows 大小寫連結誤判、NUL 位元防呆、截斷不靜默放行與多平台 Skill 單一正本鏡像）。
    3. 產出 `docs/code-cleanup-and-rd-skill-patterns.md`（引用非 legacy 筆記時須使用反引號路徑）。
  - **驗收標準（DoD）**：產出 `docs/code-cleanup-and-rd-skill-patterns.md`，含固定 commit SHA、`verify_agent_skill_pack_safety.py` 安檢摘要、四項機制對照表與不整包安裝之邊界聲明，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：本庫 347c9d3 交付 docs/code-cleanup-and-rd-skill-patterns.md，檢閱的上游版本為 Hao0321/claude-skill-code-cleanup@3e049468，文件記載靜態安檢退出碼 0、2 項需人工核對。2026-12-28，主代理於本次複審版本的工作樹執行 `python -B -X utf8 tools/verify_inbox.py`，退出碼 0。所附直接輸出列有 350 篇筆記、356 項任務，末行為 `[PASS] 契約驗證通過！`。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 35 則，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：不影響原結論。
- 作者回 留言者：網址直接給 Claude Code 或 Codex 就可以安裝
- 原先未讀的 兩位留言者的回覆串已展開：僅為「燒一堆 token 的總結」與安裝方式，無反例或實測數據
- 留言者 稱已用很久、「燒 token 好用」（筆記已記）
- 以上留言內容為個人說法，未另行查證。
