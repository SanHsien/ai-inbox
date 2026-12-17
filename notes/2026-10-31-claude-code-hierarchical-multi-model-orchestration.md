---
id: 2026-10-31-claude-code-hierarchical-multi-model-orchestration
title: "Claude Code 四級模型分工架構解構：Opus 主線規劃、Sonnet 執行實作、Fable 驗收打分與 JEV 快速決策的 Token 經濟學實踐"
source_url: "https://www.threads.com/@0xalpha.ai/post/DeO8nihElfh"
source_platform: "Threads (@0xalpha.ai)"
author: "0xalpha.ai (@0xalpha.ai)"
analyzed_at: 2026-10-31
analyzed_by: "Antigravity"
written_by: "legacy/unknown@pre-review; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; codex/gpt-6.2-sol@01a28185-7dcd-7691-bb84-caf97b4e6290"
revised_at: 2026-12-17
status: archived
cluster: "1"
cluster_role: "模型路由與配額分流"
short_title: "Claude Code四級模型分工架構"
source_review: unavailable
source_reviewed_at: 2026-11-16
source_review_note: "2026-11-16 重審時貼文網址被 Threads 導回首頁並回 invalid_post（已刪除或失效），作者個人頁未登入會被導到登入頁；圖片與留言都看不到"
tags:
  - claude-code
  - hierarchical-orchestration
  - model-selection
  - opus-sonnet-fable-jev
  - token-economics
  - agent-dispatch
  - multi-tier-agent
---

# Claude Code 四級模型分工架構解構：Opus 主線規劃、Sonnet 執行實作、Fable 驗收打分與 JEV 快速決策的 Token 經濟學實踐

- **來源連結**：[Threads 原文分享 (@0xalpha.ai)](https://www.threads.com/@0xalpha.ai/post/DeO8nihElfh) ｜ [同作者執行期規則後續貼文 (`2026-11-01` 整併)](https://www.threads.com/@0xalpha.ai/post/DeQTEQwE7Gz)
- **核心作者**：0xalpha.ai（@0xalpha.ai，AI 前沿工具與工程化架構探索者）
- **分析主題**：解構 `@0xalpha.ai` 雙則 Claude Code 四級模型分工（`Opus` 主線規劃 + `Sonnet` 規格驅動實作 + `Fable` 里程碑檢查點 + `JEV` 是／否／選哪個決策 API）與「強模型不要拿去做雜事」的 Token 經濟學及動態調用狀態機實戰（已整併原 `2026-11-01-claude-code-four-role-dispatch-runtime-rules` 筆記）。
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - [`2026-10-31-microsoft-tokeneconomizer-experience-driven-cost-control.md`](https://github.com/SanHsien/claude-context-audit/blob/main/notes/2026-10-31-microsoft-tokeneconomizer-experience-driven-cost-control.md)（微軟 TokenEconomizer 黑盒成本控制）
  - [`notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md`](./2026-10-18-multi-agent-factory-magpie-herdr-routing.md)（Magpie + Herdr 多 Agent 網關與智慧路由）
  - [`notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md`](./2026-10-26-llm-burn-rate-cache-routing-benchmark.md)（LLM 燒錢率、Cache 命中率與智慧路由 Benchmark）
  - [`notes/2026-10-28-karpathy-claude-md-four-rules-engineering-hardening.md`](./2026-10-28-karpathy-claude-md-four-rules-engineering-hardening.md)（Karpathy 專案規範四大硬閘門）
  - [`notes/2026-10-17-cross-cli-subagent-orchestration-space-bunny.md`](./2026-10-17-cross-cli-subagent-orchestration-space-bunny.md)（跨 CLI 子代理編排與路由分發）

---

## 0. 原始資料盤點

> 2026-11-16 重審：原貼文已讀不到。開 `https://www.threads.com/@0xalpha.ai/post/DeO8nihElfh` 兩次都被導回 Threads 首頁（網址帶 `error=invalid_post`），作者個人頁未登入會被導到登入頁。

- **作者圖片**：看不到。原貼文講的是「這個 Claude Code 設定」，很可能附了設定截圖或連結，但本筆記當初沒有記錄，現在也無法補看。
- **作者留言補充**：看不到。
- **網友留言重點**：看不到。
- **對分析的影響**：本篇唯一的原始依據是分析主題欄引用的那一句貼文文字。以下內容沒有原文可核對，閱讀時請當成本 repo 的推演，不是作者的說法：
  1. 「JEV」是什麼（模型、規則引擎或某個工具的名稱）原貼文沒有解釋，第 2 節把它當成「輕量模型或規則式引擎」是推測。
  2. 第 2.2 節的成本降幅（60%～75%）、單次任務金額與 Opus 上下文維持在 8,000～15,000 token，都沒有出處，是當初分析時的估計，未經實測。
  3. 四層的 L1～L4 編號、Task Packet、DoD 驗收等細節是本 repo 套用既有派工慣例的延伸。
  - 三項任務先前已標為不做，本次重審沒有新資訊足以改變這個判斷。

---

## 1. 核心內容摘要：單一大模型陷阱與四級分工階層架構（Executive Summary）

在 AI Coding Agent 的演進歷程中，多數開發者習慣於將整場 Session 綁定在單一頂尖模型（如 Claude Opus 5.5 / GPT-5 等）。工程工作同時包含架構判斷與檔案讀取、測試等操作，因此可考慮按任務分工。本筆記未提供工作分類、樣本或量測，不能把固定比例當成普遍統計或節費前提。

```text
+---------------------------------------------------------------------------------------------------+
|                     Claude Code 四級模型分工架構整體拓撲與訊息流轉圖                              |
+---------------------------------------------------------------------------------------------------+
                                      [ 使用者需求 / Issue ]
                                                 │
                                                 ▼
               ┌─────────────────────────────────────────────────────────────────┐
               │              L1：主線規劃層 (Opus 5.5 / Frontier)               │
               │   • 系統架構設計、長程規劃、多檔案拆解、關鍵邊界決策            │
               │   • 不碰日常雜事與高頻終端執行，保持 Context 核心高訊噪比       │
               └─────────────────┬─────────────────────────────▲─────────────────┘
                                 │ 派發工單 (Task Packet)       │ 聚合回報 (Evidence)
                                 ▼                             │
               ┌─────────────────────────────────┐             │
               │  L2：執行實作層 (Sonnet / Pro)  │             │
               │  • 具體代碼實作、函式編寫       │             │
               │  • 檔案編輯、單元測試執行       │             │
               │  • 速度快、性價比高、代碼精準   │             │
               └─────────┬───────────────────────┘             │
                         │ 產物送審 (Artifacts)                │
                         ▼                                     │
               ┌─────────────────────────────────┐             │
               │  L3：驗收打分層 (Fable / Judge) │─────────────┘
               │  • 獨立 Definition of Done 驗收 │  DoD 達標綠燈才放行結案
               │  • 代碼異動爆破半徑審查         │  (避免生成者自我判定偏差)
               │  • 計算進度百分比與質量打分     │
               └─────────────────────────────────┘
                                 ▲
                                 │ 快速狀態與路徑決策
               ┌─────────────────┴───────────────────────────────┐
               │       L4：快速反射層 (JEV / Fast Reflex)        │
               │  • 模型判斷、語意分類；不同於程式規則         │
               │  • 回傳型別化答案與機率；程式另做閘門    │
               └─────────────────────────────────────────────────┘
```

`@0xalpha.ai` 所提出的四級模型分工架構，本質上將人類軟體團隊中的「**首席架構師（Architect）**」、「**核心工程師（Implementer）**」、「**品質驗收裁判（QA / Reviewer）**」與「**快速決策模型**」分派為不同角色；這是筆記保存的社群架構摘要，成本及成功率效益尚未實測。若 JEV 指 [TypeSafe Jev](https://docs.typesafe.ai/introduction)，其介面接收狀態與型別化問題，回傳型別化答案與機率，不能等同確定性腳本；原貼文是否指同一產品尚未核實。

---

## 2. 深入技術架構剖析：四級模型的分工矩陣與邊界定義

### 2.1 四級模型職責與規格對照表

```text
+-------------------+----------------------+---------------------------------+----------------------+
| 分工層級          | 代表模型             | 核心核心職責與邊界              | 成本與性能特徵       |
+-------------------+----------------------+---------------------------------+----------------------+
| L1：主線規劃層    | Claude Opus 5.5      | 專注架構設計、重大重構、規格擬  | 成本最高、推理最深、 |
| (Architecture)    |                      | 定，不執行瑣碎 Tool Call        | Context 必須維持精簡 |
+-------------------+----------------------+---------------------------------+----------------------+
| L2：執行實作層    | Claude Sonnet 5      | 具體功能實作、測試撰寫、檔案更  | 速度快、性價比極高、 |
| (Implementation)  |                      | 改，執行高頻編輯與除錯循環      | 代碼語法與邏輯精準   |
+-------------------+----------------------+---------------------------------+----------------------+
| L3：驗收打分層    | Claude Fable / Judge | 獨立驗證產物是否符合 DoD，執行  | 零代碼修改權限、     |
| (Evaluation)      |                      | 爆破半徑與回歸檢查，打分放行    | 專注客觀驗收與審查   |
+-------------------+----------------------+---------------------------------+----------------------+
| L4：快速反射層    | JEV / Flash Reflex   | 負責語意分類、工具路由、死循環  | 毫秒級延遲、極低成本 |
| (Fast Decision)   |                      | 偵測、快速退出與開關狀態判斷    | 模型判斷，須另驗證     |
+-------------------+----------------------+---------------------------------+----------------------+
```

1. **L1 主線規劃（Opus 5.5）**：
   - 負責大局觀掌控。只在任務開始時建立計畫（Plan）、在重大技術阻礙時重新評估（Rethink）、在最終階段聚合各方證據。
   - 嚴禁讓 Opus 直接執行 `ls`、`grep` 或逐行修改配置文件，避免寶貴的旗艦推理配額被非結構化終端日誌淹沒。
2. **L2 執行實作（Sonnet）**：
   - 接收 Opus 產出的高內聚工單（Task Packet），包含明確的輸入檔案、期望修改點與驗收測試指令。
   - Sonnet 專注於執行代碼生成與單元測試閉環，即使進行多次重試，其每百萬 Token 成本也僅為 Opus 的幾分之一。
3. **L3 驗收打分（Fable）**：
   - 破除傳統 Agent「自我生成、自我審查」的盲點（Self-Evaluation Bias）。
   - Fable 作為無狀態的外部裁判（Blind Reviewer），只依據預先定義的驗收標準（DoD）與真實測試輸出，評定本輪任務的得分與完成度，未達標準直接打回重修。
4. **L4 快速反射（JEV）**：
   - 可用模型做語意分類或路由建議；權限、狀態碼與熔斷條件仍須由明確程式規則執行，不能把模型判斷當成授權依據。
   - Jev 模型與規則引擎是不同元件；前者輸出需驗證，後者負責確定性條件與執行閘門。

---

### 2.2 Token 經濟學效益與注意力訊噪比提升

1. **成本下降 60%~75%**：
   在一個涉及 30 次工具調用、包含 5 個檔案修改的完整修復任務中，若全程採用 Opus 5.5，總花費通常在 \$2.50 ~ \$4.00 美元；改用「Opus 規劃 (10%) + Sonnet 實作 (70%) + Fable 驗收 (15%) + JEV 決策 (5%)」的階層組合後，整體成本可壓縮至 \$0.80 ~ \$1.20 美元。
2. **降低無關上下文的待驗證假說**：
   只傳遞必要證據可能減少主線的無關上下文，但不能保證避免遺忘。[Lost in the Middle 原論文](https://arxiv.org/abs/2307.03172)研究資訊位置與任務表現，未驗證本四級架構，也未建立 8,000～15,000 token 的保證區間；效益須按指定模型與任務實測。

---

## 3. 本地多 Agent 工程落地的整合方案

在本地開發環境（如本庫的 Antigravity、Claude Code、Codex）中，該四級分工架構可透過以下機制落地：
- **子代理宣告（Subagent Dispatch）**：
  主會話固定設定為 `pro`（Opus 等級）擔任調度者；實作委派給 `advisor-flash-implementer`（Sonnet 等級）；審查委派給 `advisor-pro-reviewer`（Fable 等級）；前置檢查與 Hook 走確定性腳本，與 Jev 模型判斷分開；這些角色名稱是本筆記的整合提案，不代表已部署。
- **網關層智慧轉發（配合 Magpie / TokenEconomizer）**：
  在本地利用 Magpie（`127.0.0.1:3425`）建立虛擬路由組（`group/architect` -> Opus, `group/coder` -> Sonnet, `group/judge` -> Fable, `group/reflex` -> Flash），Agent 透過虛擬模型標籤無縫銜接。

---

## 4. 具體待辦任務與落地拆解（Action Items）

為將四級模型分工架構落地為標準化規範與自動化調度工具，規劃以下 3 項工程任務：

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [ ] **`T-20261031-49`**｜**[優先級：高]** 撰寫「Claude Code 與多 Agent 四級模型分工架構指南：Opus 主線、Sonnet 執行、Fable 裁判與 JEV 決策之職責劃分與設定手冊」收錄於 `docs/hierarchical-multi-model-orchestration-spec.md`
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`docs/hierarchical-multi-model-orchestration-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 詳盡剖析四級模型分工架構的設計原理、階層通訊契約（Hand-off Packet）與職責防火牆。
    2. 提供 Claude Code、Codex、Antigravity 的設定檔配置指南（包含模型別名映射與子代理派工模板）。
    3. 規範各層級的 Token 預算上限、逾時熔斷條件與獨立裁判評分矩陣。
  - **驗收標準（DoD）**：產出 `docs/hierarchical-multi-model-orchestration-spec.md`，具備標準 Markdown 結構與四級職責對照表；以 `Test-Path docs/hierarchical-multi-model-orchestration-spec.md` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261031-50`**｜**[優先級：中]** 實作「多級模型分工調度模擬器與任務複雜度路由器」於 `tools/verify_hierarchical_model_router.py` 與單元測試
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`tools/verify_hierarchical_model_router.py` 與 `tests/test_verify_hierarchical_model_router.py`
  - **具體做法**：
    1. 實作任務複雜度分析與多級路由模擬器，輸入開發任務需求與檔案清單。
    2. 自動評估任務難度並輸出推薦的模型分工工單（Opus 規劃、Sonnet 實作、Fable 審查、JEV 決策）。
    3. 計算相較於「單一頂級模型跑到底」的預估 Token 節省率與成本降幅。
    4. 實作單元測試驗證分工路由準確率、邊界任務升降級邏輯與報告輸出格式。
  - **驗收標準（DoD）**：產出 `tools/verify_hierarchical_model_router.py` 與對應測試；執行 `python -m unittest tests/test_verify_hierarchical_model_router.py` 全綠通過。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261031-51`**｜**[優先級：低]** 產出標準化「Claude Code / Codex 多級模型環境配置與權限隔離範本」收錄於 `templates/claude-code-multi-model-tiers.json`
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`templates/claude-code-multi-model-tiers.json`
  - **具體做法**：
    1. 提供支援 Claude Code、Codex 的標準多級模型配置文件範本（JSON/YAML）。
    2. 內建 Opus 5.5 主線、Sonnet 執行、Fable 驗收與 JEV 快速過濾之環境變數與安全權限配置。
  - **驗收標準（DoD）**：產出 `templates/claude-code-multi-model-tiers.json`，具備標準格式範例；以 `Test-Path templates/claude-code-multi-model-tiers.json` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

### 4.1 執行期動態調用四準則與合併任務（原 `2026-11-01-claude-code-four-role-dispatch-runtime-rules` 整併）

> 原後續筆記 `2026-11-01-claude-code-four-role-dispatch-runtime-rules`（來源：[`@0xalpha.ai/post/DeQTEQwE7Gz`](https://www.threads.com/@0xalpha.ai/post/DeQTEQwE7Gz)，2026-11-16 重審同為 `invalid_post` / `unavailable`）已整併至此，原檔案移除並登記於 `reviews/removed.json`。

- **動態調用四準則原文摘要**：「Opus 主 session 規劃、拆工作、最後拍板；Sonnet 拿到明確規格就開工實作；Fable 關鍵時刻的檢查點，不是每步都叫；Jev 只回答『是／否、選哪個』的決策 API。核心觀念：強模型不要拿去做雜事。」（原筆記所述 `85% First-Pass`、`<200ms` 與「免疫幻覺」經 `2026-11-16` 重審標記無原文出處，不應當作實測基準。）
- **本庫對應**：主代理拍板 + `advisor-flash-implementer` 規格驅動 + `advisor-pro-reviewer` 里程碑終審 + 確定性腳本閘門（`verify_inbox.py` / `task_cli.py`）。

- [ ] **`T-20261101-01`**｜**[優先級：高]** 撰寫「Claude Code 與多 Agent 四角色動態派工與執行期調用手冊：主 Session 拍板、里程碑檢查點與二元決策 API 規範」收錄於 `docs/agent-role-dispatch-runtime-spec.md`
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`docs/agent-role-dispatch-runtime-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 深入定義四角色的執行期狀態機（Runtime State Machine）與狀態躍遷條件。
    2. 制定「里程碑檢查點（Milestone Checkpoint）」的三大硬性觸發時機與豁免條件，防止過度審查引發延遲爆炸。
    3. 規範 JEV 決策 API 的輸入輸出 Schema（限定 Boolean 與 Enum 嚴格結構化輸出）。
  - **驗收標準（DoD）**：產出 `docs/agent-role-dispatch-runtime-spec.md`，具備標準 Markdown 結構與狀態機流程圖；以 `Test-Path docs/agent-role-dispatch-runtime-spec.md` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261101-02`**｜**[優先級：中]** 實作「四角色調用閘門控制器與二元/枚舉決策 API 輕量客戶端」於 `tools/verify_agent_dispatch_gate.py` 與單元測試
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`tools/verify_agent_dispatch_gate.py` 與 `tests/test_verify_agent_dispatch_gate.py`
  - **具體做法**：
    1. 實作輕量閘門控制 CLI，評估傳入任務的規格完整度（是否允許 Sonnet 開工）。
    2. 提供里程碑檢查點判定演算法（依據異動檔案數、關鍵字與測試狀態決定是否喚醒 Fable）。
    3. 實作 JEV 決策結構化輸出模擬器（強制驗證只回傳 `{"decision": true|false}` 或指定枚舉）。
    4. 撰寫單元測試覆蓋多種邊界條件並產出結構化排程決策報告。
  - **驗收標準（DoD）**：產出 `tools/verify_agent_dispatch_gate.py` 與對應測試；執行 `python -m unittest tests/test_verify_agent_dispatch_gate.py` 全綠通過。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261101-03`**｜**[優先級：低]** 產出標準化「多 Agent 里程碑檢查點觸發條件與二元決策 Prompt 範本」收錄於 `templates/agent-dispatch-milestone-prompts.md`
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`templates/agent-dispatch-milestone-prompts.md`
  - **具體做法**：
    1. 提供 Fable 里程碑驗收 Prompt 範本（強調只看 DoD 與爆破半徑，不做無謂細節挑剔）。
    2. 提供 JEV 嚴格二元決策 Prompt 範本（強制約束只輸出 single token 或 JSON boolean）。
  - **驗收標準（DoD）**：產出 `templates/agent-dispatch-milestone-prompts.md`，具備完整範例；以 `Test-Path templates/agent-dispatch-milestone-prompts.md` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

AI Coding Agent 的競賽已經從「單一模型的智商評測」轉向「多模型團隊的工程組織學」。0xalpha.ai 提出的四級分工架構清晰證明：**將最強的模型花在刀口上，把重複的體力活與固定的邊界判斷下放給性價比更高的模型與規則**，才是讓自主編程代理人走向規模化、工業化量產的必經之路。
