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
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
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
revised_at: "2026-12-31"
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

---

## 3. 補充案例：時間花在哪裡（2026-12-31 併入）

- **來源**：[Facebook Claude Taiwan 社團貼文](https://www.facebook.com/groups/1224997379198346/permalink/1493696172328464/)（1 張手機版 Orca 截圖，21 則留言全部讀完）
- **為何併入**：同一個工具，也同樣在談 token 與協調成本。這篇補上具體的時間紀錄。

貼文作者用 Orca 指揮多個模型，任務常要跑兩三個小時。請「總管」檢查原因後，得到以下紀錄：

| 項目 | 作者貼出的紀錄 |
| --- | --- |
| 整套測試 | 跑一次 23 分鐘，原本還要連跑 3 次 |
| 修改測試 | 約 1 小時；故意放回 25 種錯誤，確認仍抓得到 |
| 獨立審查 | 約 40 分鐘 |
| 不必要的叫醒 | 130 次中有 72 次來自派工產生的系統通知 |

這些數字由作者的 agent 自行回報，沒有附原始紀錄。

```text
每次小改動
   |
   +-- 每次都跑整套測試 --> 改一次等 23 分鐘
   |
   +-- 先跑相關測試 --> 最後才跑整套 --> 等待時間較短，仍保留完整檢查
```

**可借鏡處**：

1. 先記錄時間花在哪裡，再決定換模型或減少 agent。這個案例的瓶頸主要是測試與等待。
2. 開發時先跑相關測試，合併前再跑整套。只有懷疑測試時好時壞時，才需要連跑多次。
3. 通知要合併，沒有新工作就不要叫醒總管。
4. 能獨立分開的工作才平行處理；互相等待的工作由一個主 agent 完成即可。
5. 雜事改用較省的模型。作者已照此調整，但貼文沒有提供改善後的數據。

**未採用的說法**：

- 有人說 Orca 比原本多耗 15–20% token，沒有附量測方法。
- 有人建議以 ChatGPT Dot 透過 MCP 接力，並附上[實驗 repo](https://github.com/xdxd-lab/Intelligent_Agent_Tusita)。該 repo 沒有標示授權，README 也寫明雲端部署尚未驗證；「不吃用量」則未查證，因此不採用。

**處置**：維持歸檔，不新增任務。分級測試、合併通知與依風險派工，既有工作規則都已涵蓋。
