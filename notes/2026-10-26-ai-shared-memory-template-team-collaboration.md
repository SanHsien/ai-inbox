---
id: 2026-10-26-ai-shared-memory-template-team-collaboration
title: "AI 共用記憶系統全景分析：從 Going Li 三 Agent 同腦架構、社團留言實踐到 Leoceeport 工程範本"
source_url: "https://github.com/Leoceeport/ai-memory-template"
source_platform: "Facebook (Claude Taiwan) / GitHub (Leoceeport/ai-memory-template)"
author: "Going Li / Leoceeport / 社團社群"
written_by: "codex/gpt-6.2-sol@01a281ea-1172-7c23-9f97-9699a6410cff"
revised_at: 2026-12-17
analyzed_at: 2026-10-26
analyzed_by: "Antigravity"
status: done
cluster: "1"
cluster_role: "記憶繼承與共用大腦"
short_title: "AI 共用記憶與三 Agent 全景"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 4
source_replies: 32
tags:
  - shared-memory
  - git-workflow
  - context-optimization
  - correction-queue
  - multi-agent
  - handoff-protocol
  - index-health
  - secret-scanning
---

# AI 共用記憶系統全景分析：從 Going Li 三 Agent 同腦架構、社團留言實踐到 Leoceeport 工程範本

- **社群討論來源**：[Facebook 社團貼文討論串 (Claude Taiwan)](https://www.facebook.com/groups/1224997379198346/permalink/1423729639325118)
- **官方開源倉庫**：[`Leoceeport/ai-memory-template`](https://github.com/Leoceeport/ai-memory-template)
- **分析主題**：跨 Agent「住進同一顆大腦」實戰、SSOT 資料夾架構、非同步交接帳本（`HANDOFF.md`）、滾動視窗 Hook、三跳查詢防線（3-Hop Query Protocol）、動詞寫入契約與糾正審核佇列
- **分析日期**：`2026-10-26`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-19-ai-shared-brain-multi-agent-architecture.md`](./2026-10-19-ai-shared-brain-multi-agent-architecture.md)（多 Agent 共同大腦與跨環境同步）
  - [`notes/2026-10-26-github-trending-agent-skills-benchmark.md`](./2026-10-26-github-trending-agent-skills-benchmark.md)（熱門技能評估與上下文預算工程）
  - [`notes/2026-10-26-codync-open-source-agent-relay-fallback.md`](./2026-10-26-codync-open-source-agent-relay-fallback.md)（開源中繼與多代理協同）

---

## 0. 原始資料盤點

> 2026-11-16 重審：未登入瀏覽器讀 Facebook 社團貼文（文字、2 張作者圖、可見留言 26 則／貼文顯示共 32 則）與 `Leoceeport/ai-memory-template`（README 無圖、issue 0 則）。
>
> 2026-11-17 登入補讀：把留言篩選從「最相關」切到「所有留言」與「由新到舊」，展開所有回覆串，32／32 則全部讀完；留言附圖 2 張也看了。改標 `full`（圖片數含 2 張作者圖與 2 張留言附圖）。

- **作者圖片**：
  - 圖 1「從記憶分裂到三個 AI 共用一顆大腦」：左欄是過去三種工具各自失憶的情形；右欄把母體分成 L1 全域工程紀律（`CLAUDE.md`）、L2 專屬技能庫（78 支 Skill）、L3 長期經驗記憶（`MEMORY.md` 索引加 14 類分流、300 多則踩坑）與共用 Hooks 四塊。三個 Agent 的掛載方式各不同：Claude Code 原生直接讀寫；Antigravity 靠自建的 `going-claude-bridge` 以外部引用加 symlink 掛載；Hermes 用 `SOUL.md` 加 `agent-handoff` 帳本，圖上標的預設模型是 Gemini 3.5 Flash，Copilot 的 GPT-4o／Sonnet 是備援。
  - 圖 2「三個 AI 員工怎麼交接班」：四步流程（`agent-handoff status` 先讀禁區與交接簿 → PreToolUse Hook `guard-dangerous-rm.py` 擋危險刪除 → `agent-handoff checkpoint` 寫入帳本並 commit → Stop Hook `sync-claude-experience.py` 把經驗同步回 Obsidian）；附 `HANDOFF.md` 樣貌（目前狀態、已完成項目、給下一位的注意事項）與三條防呆規則：同一專案同一時間只有一個主動寫入者（要平行就各開 git worktree）、記憶只有一個寫入正本、拿不出驗證證據就不能寫「完成」。
- **作者留言補充**：Going Li 回覆顏志吉時說這套做法「也是聽別人說的、還不成熟」；回覆 Max DDuan「用什麼機制讓三者溝通」時說自己是門外漢，做法是把需求丟給三個 AI、請它們提幾個解法再挑。作者沒有在留言區放 repo 或腳本，`going-claude-bridge`、`agent-handoff` 都沒有公開連結。
- **網友留言重點**：
  - 白曄回答 Max DDuan：以 Claude 為主 session，用 subagent 呼叫 Codex CLI 與 Antigravity 給意見、審查、做事並設迴圈；審查不過就改，但主 session 可以反駁，由第三方 AI 或人裁決。
  - 陳冠維提到 Orca 與 HERDR、TK Lin 推薦 navide.dev（都只有名稱或連結，沒有說明）。
  - 楊育勳回報自己的 Agent 仍常失憶，目前只用 GitHub 當留言板、正在試 Obsidian。
  - **`Leo Lee` 在留言串貼出 `Leoceeport/ai-memory-template` 的連結**，自述「分享一下我的記憶系統」；有人回報連結打不開，他回覆原本貼錯、已更新連結。除此之外他沒有與 Going Li 往返討論。（2026-11-17 補讀確認；上次未登入看不到這則。）
  - `Paul Chiu` 分享另一種分工並附一張架構圖「一個主力做到尾，一個獨立覆核」：Codex 當主力（設計、撰寫、測試、修正），Claude Code 用較便宜的訂閱做獨立覆核（審差異、找風險、核對證據），兩者之間來回「交件與測試證據／問題清單與修正要求」；工單與工作歷程放 Paperclip，討論、交件通知與互相喚醒走 Slack；覆核通過後依授權部署，圖上註明「覆核通過不等於自動部署」。
  - `Max DDuan` 追問後表示，他原以為作者把三個 AI 的討論過程自動化了（實際上是人工挑解法）。
  - 手機版 Claude 對話截圖（開工讀取量由約 13.1k 降到 5.5k tokens）是 `楊育勳` 在自己那串回覆裡貼的。他另外提到正在把散落的專案重構成一個大記憶，並擔心之後的硬體與雲端成本。
  - `Po Chang Lin` 問用 Open WebUI 加 OpenRouter 能不能解決，無人回答；維護者本人也在串內貼了 `SanHsien/agent-relay`；其餘是道謝與稱讚。
- **對分析的影響**：
  - 1.1 補上圖片才有的資訊（記憶三層、Hook 檔名、三條防呆規則、Hermes 預設模型）。
  - 1.2 第 2 點原本把「檔案中繼／即時通訊」寫得像討論串內容，實際是本筆記自己的拆解；已改成先寫作者與白曄的實際回答，再標明後段是本筆記的整理。
  - 1.2 第 3 點「Leoceeport 在留言串釋出範本」：2026-11-16 未登入時查不到，2026-11-17 登入後已查證屬實（留言者顯示名稱是 `Leo Lee`），未查證的註記已拿掉；但他只貼了連結，第 1 節開頭「深度技術交鋒」的說法過頭，已改。
  - 不新增任務：圖 2 的三條防呆規則，維護者現有規則（單一寫入者、完成必附證據）已涵蓋。
  - **2026-11-17 補讀結果**：`Paul Chiu` 的「主力＋獨立覆核、覆核通過不等於自動部署」與維護者現行做法（驗證不自驗、對外動作另外授權）同方向，不新增任務。

---

## 1. 核心內容摘要與討論串全景剖析（Key Insights）

本次調研源自 Facebook **Claude Taiwan** 社團熱門討論串，由開發者 Going Li 分享其實戰配置，並引發社群成員（顏志吉、Max DDuan、白曄、Paul Chiu 等）分享各自做法；開源作者 Leoceeport（留言者 `Leo Lee`）則在串內貼出自己的範本連結，沒有與作者往返討論（2026-11-17 補讀更正）。

### 1.1 Going Li 主貼文核心：三 Agent 住進同一顆大腦

- **痛點根源（記憶分裂）**：
  同時使用多個 AI 開發工具時，最大瓶頸不是模型智商差異，而是「記憶與規則分裂」——在主力 AI 身上踩過的 300 多條工程坑、定好的開發規矩、積累的 78 支 Skill，換到另一個工具全部歸零，換手接力時痛苦不堪。
- **解法架構（不搬家、不複製檔案，以 Claude Code 目錄為 SSOT 母體）**：
  1. **Claude Code（主力工程師）**：負責深度架構與主力代碼開發，直接掌管單一真實資料來源（SSOT）：全域規矩（`CLAUDE.md`）、長期記憶（`MEMORY.md`）與 78 支 Skill。
  2. **Antigravity（架構師與第二主力）**：撰寫本機橋接外掛，以外部引用將 Claude 全域規則與記憶索引動態掛載進來；利用系統 symlink 映射 78 支 Skill；共用危險指令攔截 Hook（禁止危險 `rm`），並在對話結束時透過腳本自動把記憶回寫至 Obsidian 知識庫。
  3. **Hermes Agent（調度與接力手）**：負責反應迅速的輕量任務，背後調用 GitHub Copilot 的 GPT-4o / Sonnet 模型（實現零額外 API 成本備援）；專屬配置 `agent-handoff` CLI，統一管理專案根目錄的 `HANDOFF.md` 交接帳本。
- **圖片補充（貼文文字沒寫）**：母體分 L1 工程紀律／L2 技能庫／L3 長期記憶（索引加 14 類分流）三層；Hermes 的預設模型是 Gemini 3.5 Flash，Copilot 模型只是備援；另有三條防呆規則——同一專案同時只有一個主動寫入者（平行就開 git worktree）、記憶只有一個寫入正本、沒有驗證證據不能寫「完成」。
- **成熟度**：作者在留言自述是門外漢、做法是聽來後請 AI 實作，尚不成熟；橋接外掛與 `agent-handoff` 都沒有公開原始碼，無法查證實作細節。
- **無縫接力工作流**：
  各 Agent 開工第一步均讀取專案禁區與 `HANDOFF.md`；任務切片完成或即將抵達 Token/Rate Limit 上限前，執行 `agent-handoff checkpoint` 記錄 Git commit 與下一步待辦，下一個 Agent 立即無痛接棒。
- **核心哲學**：個人 AI 工作台的真正護城河不是綁定頂級訂閱，而是長期沉澱的**記憶結構、防呆護欄與跨 AI 交接協定**。

### 1.2 留言串關鍵互動與各家流派交鋒

1. **顏志吉的實踐（Hook 自動載入最新 10 份 Summary 流派）**：
   - **實作方式**：在 Session 啟動的 Hook 中強制規定 AI 必須先讀取專案的 `memory`、規格書與「最新 10 份 summary」。
   - **優缺點剖析**：屬於「滑動視窗（Sliding Window）」策略。優點是配置簡單、能確保接手者掌握近期脈絡；但缺點是缺乏層級索引，當專案規模擴大或歷史踩坑分散時，載入 10 份文件會快速膨脹 Context 預算，且容易漏掉關鍵的長期歷史架構決策。
2. **Max DDuan 的核心疑問（跨 Agent 溝通機制）**：
   - **提問關鍵**：「你是用什麼機制讓三者可以互相溝通？」
   - **實際得到的回答**：作者說自己是門外漢，是把需求交給三個 AI 提方案再挑，沒有說明機制；白曄則分享自己的做法——Claude 當主 session，用 subagent 呼叫 Codex CLI 與 Antigravity 審查並設迴圈，意見不合時由第三方 AI 或人裁決。
   - **本筆記的拆解（非留言內容）**：跨 Agent 協同本質上有兩種路徑：
     - **檔案非同步中繼（File-based Handoff）**：Going Li 採用的 `HANDOFF.md` + Git commit。無行程相依、跨機器相容性最強、最不易因連線中斷丟失狀態。
     - **即時行程通訊（RPC / Relay / ACP）**：透過語言伺服器 API、Socket 或 Message Relay（如 Codync / Nostr Relay）進行即時推播，適合需要秒級自動派工的自動化管線。
3. **Leoceeport 的回饋（泛用型工程範本 `ai-memory-template`）**：
   - （2026-11-17 登入補讀已查證：`Leo Lee` 在留言串貼出本 repo 連結。）作者在留言串中釋出開源專案，將 Going Li 的單人跨 Agent 特化架構進一步抽象為**團隊多工程師協作的標準模板**，補足了「三跳查詢防線（3-Hop Query）」與「Git 機械健檢防線」。

---

## 2. 深入技術拆解與架構原理（Deep Dive）

### 2.1 四大記憶流派對比

| 維度 | Going Li（三 Agent 同腦） | 顏志吉（滾動視窗 Hook） | Leoceeport（ai-memory-template） | 現有 `SanHsien/agent-assets`（私有） 體系 |
| :--- | :--- | :--- | :--- | :--- |
| **核心定位** | 單人多 Agent 跨工具無縫切換 | 單人輕量級快速無痛接手 | 多人團隊/跨 Agent 標準記憶庫 | 跨 AI 助理全域 SSOT 知識資產 |
| **記憶儲存體** | Claude Code 目錄 + Obsidian | 本機專案目錄 + Summary | 獨立 Git 倉庫 (Markdown + jsonl) | `C:\GitHub\agent-assets`（私有） (Git) |
| **讀取策略** | `HANDOFF.md` + 動態符號連結 | Hook 讀取最新 10 份 Summary | 三跳查詢協議（嚴禁整包讀取） | 按需 JIT 讀取（入口 + 領域檔） |
| **寫入防線** | `agent-handoff checkpoint` | 手動/自動撰寫 Summary 檔案 | 動詞寫入契約 + 糾正審核佇列 | 規範強制要求、主表集中收斂 |
| **跨工具溝通** | 檔案帳本（`HANDOFF.md`） | 檔案帳本（專案文件） | Git Pull/Push Rebase 同步 | Git + Task CLI + 跨平台通訊 |
| **優缺點評估** | 靈活高產，但仰賴個人環境配置 | 直覺易用，但缺乏防腐蝕機制 | 規範嚴密、防呆健全，適合團隊 | 跨專案泛用，兼顧規範與自動化 |

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                    AI 共用記憶系統三跳查詢拓撲                          │
└─────────────────────────────────────────────────────────────────────────┘

  [ 每次開工注入 ]
        │
        ▼ 查詢跳轉 1
 ┌──────────────────────────────────────────────────┐
 │ MEMORY.md (入口索引)                             │
 │ ・一行一條指針，不放任何具體內容                 │
 │ ・指向組織側寫、規則主表、主題總索引與糾正佇列   │
 └──────┬───────────────────────────────────────────┘
        │
        ▼ 查詢跳轉 2 (按需定位，嚴禁整包讀取)
 ┌──────────────────────────────────────────────────┐
 │ domains/<主題>/_index.md (主題索引)              │
 │ ・收錄具體檔案指針 (people / projects / lessons) │
 │ ・門檻限制：單一索引超過 60 條即報警要求歸檔拆分 │
 └──────┬───────────────────────────────────────────┘
        │
        ▼ 查詢跳轉 3
 ┌──────────────────────────────────────────────────┐
 │ domains/<主題>/<具體檔案>.md                     │
 │ ・檔頭：name / description / type / kind / date  │
 │ ・動詞開頭：implemented / fixed / decided        │
 └──────────────────────────────────────────────────┘
```

### 2.2 記憶讀寫的三大核心鐵律（Leoceeport 範本核心）

1. **三跳查詢協議（The 3-Hop Query Protocol）**：
   - 傳統記憶系統最常犯的錯誤是將全部背景資料打包一股腦塞入 System Prompt，造成 Context 嚴重浪費與注意力稀釋。
   - 本範本嚴格規定：**「入口索引 $\to$ 主題索引 $\to$ 具體檔，最多三次查詢，嚴禁整包讀取」**。模型只讀取當前任務絕對需要的上下文片段。
2. **動詞寫入契約（Action-Verb Writing Contract）**：
   - 記錄必須由強動詞開頭（`implemented`、`fixed`、`decided`、`discovered`、`flagged`、`reversed`、`deferred`）。
   - 必須帶日期檔名或日期段落，直寫對應主題資料夾，並同時更新該資料夾的 `_index.md`。不具持久參考價值的事情「不寫就不寫」，防止記憶庫長出冗餘雜草。
3. **糾正審核佇列（Correction Queue & Single Gatekeeper）**：
   - 為防止多位成員或不同 Agent 隨意破壞最核心的規則主表（`domains/rules/rules_summary.md`），任何日常的糾正與教訓**嚴禁直接修改主表**。
   - 所有改動先追加至 `domains/lessons/correction-queue.jsonl`，由管理員或主負責人定期審核後才正式合入主表，實現規則的單一寫入權威。

### 2.3 四大機械腳本防線（Scripts & Hooks）

專案之所以能長期維持健康而不腐爛，關鍵在於將管理紀律交給自動化腳本：
- **收工安全同步（`scripts/memory_commit.sh`）**：
  自動執行 `git add -A` $\to$ 產生具備時間戳與使用者的 Commit $\to$ `git pull --rebase` $\to$ `git push`。若與遠端衝突，**立即執行 `git rebase --abort` 自動退回乾淨狀態並明講錯誤**，絕不將半成品的 Git 衝突標記留在工作區。
- **索引健檢防腐爛（`scripts/check_index.sh`）**：
  機械化掃描四類缺陷：(1) 未編入索引的檔案、(2) 索引指向不存在檔案的壞連結、(3) 入口 `MEMORY.md` 壞指針、(4) 索引行數超過 60 條的肥大警告。檢查失敗回傳非零；範本未附 CI 設定，須自行接入才能攔截自動檢查流程。檔頭欄位與 CI 邊界見[工程規範第 0、3.2 節](../docs/ai-shared-memory-engineering-spec.md)及[上游倉庫](https://github.com/Leoceeport/ai-memory-template)；範本沒有 `status` 欄位。
- **金鑰防護（`scripts/scan_secrets.sh`）**：
  掛載於 `pre-commit` 鉤子，以正規表示式嚴密阻擋 AWS 金鑰、GitHub PAT、OpenAI/Anthropic sk- 憑證與私鑰，防範意外洩漏。
- **週期性維護清單（`docs/monthly_consolidation.md`）**：
  建立每月定檢制度，歸檔已結案的過期項目，重整索引樹。

---

## 3. 本地化評估與採用決策（Adoption Decision）

- **與現有體系（`SanHsien/agent-assets`（私有） 與 `ai-inbox`）的對照**：
  - 我們目前在 `C:\GitHub\agent-assets`（私有） 建立了跨 AI 共用規則與記憶庫，並透過 `CLAUDE.md` / `AGENTS.md` 達成單一事實來源（SSOT）。
  - Going Li 的「Claude Code + Antigravity + Hermes」三位一體分工與 `HANDOFF.md` 切片交接，印證了我們在本地多 Agent 分工上的可行性。
  - 顏志吉的 Hook 載入經驗提醒我們：**不能單靠無腦讀取最新 N 份紀錄**，必須搭配三跳索引協議，否則隨著專案疊代，Context 膨脹將吞噬有限預算。
  - Leoceeport 的 `ai-memory-template` 則提供了最關鍵的「防腐蝕檢查」與「糾正審查佇列」，能直接強化我們的協作穩定度。

- **採納與落地行動**：
  1. **跨平台記憶索引檢查工具（移植至 Python）**：
     - 原範本的 `check_index.sh` 依賴 bash/grep/sed，在 Windows 原生環境執行不便。
     - 以 Python 3.11+ 實作跨平台的 check_memory_index.py（2026-11-02 起在 [`SanHsien/claude-context-audit`](https://github.com/SanHsien/claude-context-audit)），支援掃描壞連結、未登錄檔案與索引過長門檻（>60 條）。
  2. **暫不在 `SanHsien/agent-assets`（私有） 引入「糾正審查佇列（`correction-queue.jsonl`）」**：
     - [已完成評估](../docs/correction-queue-evaluation.md)決定維持現有審核流程，未實際導入佇列：倉庫內佇列與 SSOT 寫入規則衝突，缺少多人覆寫問題的證據，且已有等效審核流程。僅保留倉庫外本機私有佇列作為替代方案。第 7 節建議的重評條件為：同日多 Agent 寫入發生衝突或覆蓋、教訓更新每週逾約 10 次或檔案逾約 100 KB、審核後發現 Agent 專屬內容或個資、改為多人維護。這些門檻是評估建議，不代表已授權導入。
  3. **吸收三跳查詢協議至全域指引**：
     - 在 `SanHsien/agent-assets`（私有） 明訂索引指針與具體文檔的分層邊界，杜絕一次性載入全文造成的 Token 浪費。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261026-23`**｜**[優先級：高]** 撰寫「多 Agent 團隊共用記憶系統工程規範」收錄於 `docs/ai-shared-memory-engineering-spec.md`
  - **目標範圍**：`docs/ai-shared-memory-engineering-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 詳解三跳查詢協議（MEMORY.md $\to$ 主題索引 $\to$ 具體文檔）的 Context 預算控制原理。
    2. 定義動詞寫入契約、糾正審核佇列（`correction-queue.jsonl`）與單一權威審核機制。
    3. 規範索引防腐蝕門檻（超過 60 條拆分/歸檔）與 Git 原子同步退回機制。
  - **驗收標準（DoD）**：產出 `docs/ai-shared-memory-engineering-spec.md`，內含三跳架構拓撲、目錄結構範例與 Git 防線說明；以 `Test-Path docs/ai-shared-memory-engineering-spec.md` 驗證存在。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：docs/ai-shared-memory-engineering-spec.md（290 行）：三跳架構拓撲、目錄結構範例、Git 防線說明。獨立驗收（fresh-context 審查員，2026-10-26）通過：範本 repo 1 star、license null 核對相符。

- [x] **`T-20261026-24`**｜**[優先級：中]** 實作 `tools/check_memory_index.py` 跨平台記憶索引健檢工具與單元測試
  - **目標範圍**：`tools/check_memory_index.py` 與 `tests/test_check_memory_index.py`
  - **具體做法**：
    1. 以純 Python 3.11+ 實作索引健全性檢查器，完美相容 Windows 11 原生環境。
    2. 自動驗證：(1) 索引指向不存在檔案的壞連結、(2) 未編入索引的同層文檔、(3) 索引行數超過 60 條的過長警示。
    3. 撰寫單元測試覆蓋正常索引、壞連結、漏編檔案與過長條目。
  - **驗收標準（DoD）**：產出 tools/check_memory_index.py 與 tests/test_check_memory_index.py，通過 `python -m unittest discover -s tests -p "test_check_memory_index.py"`。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：tools/check_memory_index.py＋tests/test_check_memory_index.py：22 tests OK，含 60 條上限邊界、壞連結、漏編索引、CRLF／BOM。獨立驗收（fresh-context 審查員，2026-10-26）通過。**搬移註記（2026-11-02）**：工具與測試已移至 [`SanHsien/claude-context-audit`](https://github.com/SanHsien/claude-context-audit)（保留 git 歷史）。

- [x] **`T-20261026-25`**｜**[優先級：低]** 在 `C:\GitHub\agent-assets`（私有） 評估引進「糾正審查佇列（`correction-queue.jsonl`）」架構
  - **目標範圍**：`C:\GitHub\agent-assets\knowledge\`（私有） 與擴充評估文檔
  - **具體做法**：
    1. 評估各 Agent 在會話糾正時將教訓先寫入 `correction-queue.jsonl`，再由主 Session 審核合入 `lessons.md` 的操作流。
    2. 撰寫評估報告與資料綱要定義。
  - **驗收標準（DoD）**：產出評估紀錄收錄於 `SanHsien/agent-assets`（私有） 或 `ai-inbox` 文檔。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：docs/correction-queue-evaluation.md（137 行）：評估結論、與現有 SSOT 的衝突表、jsonl 綱要、觸發條件；唯讀查證 SanHsien/agent-assets（私有），未在該 repo 實際寫入（文件第 8 節已列）。獨立驗收（fresh-context 審查員，2026-10-26）通過。

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **多 Agent 共同大腦與跨環境同步**：
  - [AI 共同大腦跨環境實踐](./2026-10-19-ai-shared-brain-multi-agent-architecture.md) ｜ 關聯任務：`T-20261019-07`、`T-20261019-08`
- **上下文預算與技能工程**：
  - [GitHub 必裝 Skill 實測](./2026-10-26-github-trending-agent-skills-benchmark.md) ｜ 關聯任務：`T-20261026-17`、`T-20261026-18`
- **開源中繼與多代理協同**：
  - [Codync 開源 Agent 中繼](./2026-10-26-codync-open-source-agent-relay-fallback.md) ｜ 關聯任務：`T-20261026-20`
