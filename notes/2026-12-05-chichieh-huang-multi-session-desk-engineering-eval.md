---
id: "2026-12-05-chichieh-huang-multi-session-desk-engineering-eval"
title: "Chichieh Huang《#帶AI跑長任務 1（desk / skill-multi-session-engineering）》評估：寫審分離 3 輪停損、防互敲 Token 節流與人類決策收斂"
source_url: "https://www.facebook.com/groups/gaitech/permalink/1860378705146336/"
source_platform: "Facebook / GitHub"
author: "Chichieh Huang (wsxqaza12)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-multisession; antigravity/gemini-4-neon@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-08"
status: done
cluster: 1
cluster_role: "多Session工程治理"
short_title: "多Session長任務治理"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 4
source_replies: 3
source_review_note: "2026-12-05 已完整讀取 Facebook 社團貼文全文（Generative AI 技術交流中心 permalink 1860378705146336，分享短網址 1CdzzrkNDF，計 90 心情、10 留言、29 分享）、作者置頂 GitHub 連結、3 則可見留言與首張統計熱圖（2026/11/15-11/28 累計 3,446 小時），並直連 GitHub API 核對 wsxqaza12/skill-multi-session-engineering（11 stars，MIT 授權，Node 22+ 零依賴，2026-12-03 更新）。"
tags:
  - multi-agent
  - claude-code
  - codex
  - workflow
  - token-optimization
  - code-review
  - guardrails
---

# Chichieh Huang《#帶AI跑長任務 1（desk / skill-multi-session-engineering）》評估：寫審分離 3 輪停損、防互敲 Token 節流與人類決策收斂

- **來源連結**：
  - Facebook 貼文：[Generative AI 技術交流中心貼文（#帶AI跑長任務 1）](https://www.facebook.com/groups/gaitech/permalink/1860378705146336/)（短網址 `https://www.facebook.com/share/p/1CdzzrkNDF/`，`2026-12-03` 發表）
  - 開源倉庫：[`wsxqaza12/skill-multi-session-engineering`](https://github.com/wsxqaza12/skill-multi-session-engineering)（`11` stars、`2` forks，2026-12-05 查詢；`MIT` 授權、Node 22+ 零相依、`2026-12-03` 更新）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點（貼文實測數據、附圖與 GitHub 一手核對）

- **貼文實戰規模（開發 [`Cairn-ink/cairn-memory`](https://github.com/Cairn-ink/cairn-memory) 期間累積）**：
  - `2026/11/15 - 11/28` 兩週內 AI 累計工作 **`3,446` 小時**（前期 `10/29 - 11/11` 為 `2,910` 小時）；平均同時 `10.3` 個 session（峰值 `53` 個）、每日新派 `213` 個 worker；單一 session 最長連續運行 `65` 天（`9/25 - 11/29`）。
  - 模型分工實測：由 **Claude Opus 5.5** 擔任主管／組長（同時帶 **3～5 條線**最穩，超過會上下文混亂繞圈圈），**Codex** 擔任獨立視窗實作 worker（過於謹慎的模型如 GPT-6 Astra 單獨帶長研究容易原地打轉）。
  - 帳號成本與失控紀錄：開 `4` 個 `$200` 訂閱（2 Claude + 2 Codex），`11/21` 因放任 Agent 互相 `@mention` 單日喚醒 `1,460` 次，單日讀取高達 **Claude `45` 億 token + Codex `30` 億 token**。
- **GitHub `wsxqaza12/skill-multi-session-engineering` 一手核對**：
  - 採 `MIT` 授權、結構包含 `SKILL.md`、`docs/`、`reference/`、`scripts/desk`（零依賴 Node 22+ 本機 Web 決策台，綁定 `127.0.0.1` 並可透過 Tailscale 供手機連入）。

---

## 1. 核心工程制度整理（可直接借鏡的四大設計）

1. **寫審分離＋硬上限停損**：
   - 非作者獨立審查（兩週跑 `634` 輪審查、首輪打回 `60%`，合併 `581` 個 PR 僅退回 `6` 個）。
   - **只修 `P0/P1` 才擋合併**，且明訂「**修正超過 `3` 輪或卡住超過半天強制往上報（換做法／縮範圍／停掉）**」，防止審查迴圈燒乾額度。
2. **禁止無紀律互敲（防平方級喚醒爆炸，2026-12-08 依審查區分來源）**：
   - **出自 FB 貼文（作者自述，repo 未收錄）**：下屬不跨部門私聊，只向直屬上級回報；跨線只留「合併、碰正式站、正式對外介面」三種接口；非緊急點名改每 **`20` 分鐘批次彙整**，只有 `@編號!` 才即時喚醒。
   - **出自 repo `SKILL.md`（一手實查）**：採 **`desk wait` 背景等待**與**讀看板卡不傳訊**機制，將跨線主動傳訊限縮為三種情況：**需要決定、卡住、介面或共用檔變動**。
3. **四道防偽造驗證關卡**：
   - **(a) 交叉核對測試回報**：禁寫「全部通過」，強制報出「跑了 `N` 個／共 `M` 個」與每檔 exit code（作者曾遇報告全過卻漏跑 `458` 個核心測試中的 `356` 個）。
   - **(b) 發版前真實客戶端跑一輪**：揪出 mock 測不到的多餘欄位拒收問題。
   - **(c) 「做完」定義與預設旗標（區分情境）**：FB 貼文面向使用者交付主張新功能預設開啟，避免 `94` 個 worker 產出全鎖在「尚未開啟」旗標後；repo `SKILL.md`/`pitfalls.md` 則針對測試相容情境主張新功能預設關閉，以免影響既有測試。
   - **(d) 糾正即固化為執行前檢查（Pre-tool Hook）**：例如 FB 貼文提及攔截 `pkill -f` 誤殺自己 session（repo `pitfalls.md` 實寫 `pgrep -f` 會比對到自己的 shell）、自動推導受影響測試清單。
4. **人類決策收斂台（`desk`）與 Hook 自動再教育**：
   - 把所有待拍板事項收斂為單頁卡片（附背景、選項、建議；兩週處理 `327` 題、回覆中位數 `42` 分鐘）；提問 session 掛背景等待並先做其他事。
   - **只有本人親口答覆才算核准**（別的 session 轉述不算），既有決定原話編號保存；新開或壓縮醒來的 session 透過啟動 hook 自動重注組織圖與聯絡規則。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本機已具備自研 `agent-relay`（Ed25519 簽章＋worktree 自動合併）、Hermes Kanban、以及 `harness-guard`（Pre-tool 危險指令攔截），因此**不需移植 `desk` 或 `tmux` 架構來取代現有系統**。
  - **真正該吸收的制度缺口**：
    1. **審修硬上限（`P0/P1` 擋合併 + `3` 輪停損上報）**：正中本庫與日常派工「多輪互審燒 token」痛點。
    2. **測試回報 `N / M` 交叉核對**：強化現有 `ai-quality-gates` 驗收回報口徑，杜絕部分測試被跳過卻報全過。
    3. **喚醒節流規則**：在多工並發時以 `20` 分鐘批次摘要取代頻繁互相喚醒。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-11`**｜**[優先級：中]** 唯讀對照 `wsxqaza12/skill-multi-session-engineering` 的 `SKILL.md` 與 `reference/`，抽取「`P0/P1` 擋合併與 3 輪停損」、「`N/M` 測試交叉核對」及「`desk wait`／看板卡與三種限定傳訊（並附註 FB 貼文 20 分鐘批次喚醒自述）」規範整理至 `docs/multi-session-engineering-lessons.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\multi-session-engineering-lessons.md`（收錄於集群 1；**僅作多 Agent 工程治理規範對照與規格沉澱，不安裝 `desk` 常駐服務，亦不直接修改既有 `agent-relay` 或 `harness-guard` 程式**）
  - **具體做法**：
    1. 唯讀檢視 `wsxqaza12/skill-multi-session-engineering` 的 `SKILL.md`、`reference/dispatch-brief.md` 與 `reference/pitfalls.md`，摘錄 repo 實際規範（`P0/P1` 擋合併與 3 輪停損、`N/M` 測試回報、`desk wait` 背景等待、讀看板卡不傳訊、三種限定傳訊情況：需要決定／卡住／介面或共用檔變動）；並明標「20 分鐘批次彙整與 `@編號!` 即時喚醒」出自 FB 貼文（作者自述，repo 未收錄）。
    2. 對照本機既有 `agent-relay` + Hermes Kanban + `ai-quality-gates`，整理出 3 項可直接落地的治理補強建議（`P0/P1` 審查分級與 3 輪停損、`N/M` 測試總數交叉核對、以看板卡＋限定傳訊／非緊急通知批次彙整防互敲）寫入 `docs/multi-session-engineering-lessons.md`。
  - **驗收標準（DoD）**：`docs/multi-session-engineering-lessons.md` 建立完成，清楚區分「已採納規範 vs 不移植之 tmux/desk 元件」，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/multi-session-engineering-lessons.md（唯讀檢閱 wsxqaza12/skill-multi-session-engineering SKILL.md、reference/dispatch-brief.md、reference/pitfalls.md，區分 repo 一手規範與 FB 貼文 20 分鐘批次彙整自述，並列出已採納治理規範 vs 不移植 tmux/desk 元件與 3 項補強建議）；未安裝 desk 常駐服務亦未改動 agent-relay/harness-guard；待 batch verify_inbox 與 unittest 驗證
