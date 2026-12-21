---
id: "2026-12-21-gnimnek-wang-orca-orchestration-limits-eval"
title: "Gnimnek Wang《Orca 多 Agent 協作調度》評估：stablyai/orca 架構、記憶／調度／Token 三限制與協調者選型回饋"
source_url: "https://www.facebook.com/groups/1224997379198346/permalink/1477130667318348/"
source_urls:
  - "https://www.facebook.com/groups/1224997379198346/permalink/1477130667318348/"
  - "https://github.com/stablyai/orca"
source_platform: "Facebook (Claude Taiwan)"
author: "Gnimnek Wang"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 1
source_replies: 9
source_review_note: "2026-12-21 透過已登入瀏覽器完整讀取 Claude Taiwan 社團貼文（1477130667318348，2026-12-14 17:13，219 讚／13 留言／103 分享）、附圖《Orca：多 Agent 協作調度架構》與「所有留言」可見 7 則主留言與 2 則回覆；stablyai/orca 中繼資料已於同日稍早 W51 週榜筆記以 gh api 複核（199,834 stars、MIT）。"
status: archived
cluster: 3
cluster_role: "Orca協作調度評"
short_title: "Orca調度架構與Token限制"
tags:
  - orca
  - multi-agent
  - agent-orchestration
  - git-worktree
  - strata
  - token-cost
  - facebook
---

# Gnimnek Wang《Orca 多 Agent 協作調度》評估

- **來源貼文**：[Facebook Claude Taiwan — Gnimnek Wang（`1477130667318348`）](https://www.facebook.com/groups/1224997379198346/permalink/1477130667318348/)（`2026-12-14 17:13`，219 讚／13 留言／103 分享）
- **開源倉庫**：[`stablyai/orca`](https://github.com/stablyai/orca)（`2026-12-21` `gh api` 複核：**`199,834` stars、`MIT`**）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（補足 `stablyai/orca` 實務限制與協調者選型回饋，尚未 clone 掃描，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-21-hujiaxi-orca-ide-bots-vs-muse-herdr-eval.md`](2026-12-21-hujiaxi-orca-ide-bots-vs-muse-herdr-eval.md)（胡嘉璽 Orca IDE Bots 對比 Muse / Herdr 與信任邊界）
  - [`notes/2026-12-21-kevintsai-github-trending-w51-top6-eval.md`](2026-12-21-kevintsai-github-trending-w51-top6-eval.md)（`stablyai/orca` 與 `Niko1221/Strata` 2026-12-21 最新 `gh api` 複核）
  - [`notes/2026-10-21-strata-consumer-gpu-large-llm-inference.md`](2026-10-21-strata-consumer-gpu-large-llm-inference.md)（`Strata` 本機推論評估）

---

## 0. 貼文與附圖架構重點

- **典型分工情境**：由 Coordinator（協調者）負責需求分析、架構設計與拆解，透過 Orca Runtime（`Run` / `Task` / `Dispatch` / `Message` / `Decision Gate`）派給各獨立 `Git Worktree` 的 Worker（如 `Codex`、`Antigravity`、`OpenCode + Strata` 本機 LLM），底層靠 `AGENTS.md` / `Skills` / `MCP` / 共用文檔對齊。
- **作者點出官方文件／Issues 的 3 項現實限制**：
  1. **記憶不直接共享**：各 Agent 維持獨立 Session，僅靠任務描述、共用文檔與訊息傳遞共享 Context。
  2. **調度策略尚未自動最佳化**：如何依模型能力、難度與剩餘額度派工仍主要靠 Coordinator 人工／規則設計。
  3. **Token 消耗顯著**：即使 Coordinator（如 Codex）只負責派工不寫程式，仍會消耗大量 Token。

---

## 1. 社群留言實戰回饋

- **協調者選型**：`Yu Wai Piu` 指出 **`Codex` 不適合當 Coordinator，`Claude Opus` 表現明顯更好**（獲 `程可瑞` 認同）；`鍾岳倫` 亦認同 Claude 協調者在新專案好用。
- **配置不良極度燒 Token**：`Bryan Huang` 警示配置不當會嚴重耗損 Token，作者回覆確認 GitHub Issues 有大量同類回報，近期版本持續優化派工與上下文管理。
- **多機系統複雜度**：`Qing Cai` 分享同時跨 4 台電腦用 Orca 調度雙 Claude 帳號、Codex 與 `agy`（Antigravity），提醒建立完整系統相當複雜且需持續迭代；`Evelyn Chou` 提問 hook 機制（未獲回覆）。

---

## 2. 歸檔決議

- **維持 `archived`**：與本機既有 `agent-relay`／派工規範之核心結論一致——**多 Agent 協作的瓶頸在於交接契約、協調者成本與狀態對帳**，而非單純多開幾個介面。
