---
id: "2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval"
title: "InfoQ／Anthropic《Claude Managed Agents 動態工作流》一手文件查證：程式化編排、completed 隱性失敗陷阱與本地 run-workflow 對照"
source_url: "https://www.infoq.cn/article/8La5gsJVOOF5BvFiLAUF"
primary_source_url: "https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration"
secondary_doc_url: "https://platform.claude.com/docs/en/managed-agents/workflow-runs"
source_platform: "infoq.cn（林绮蓓 / 蔡芳芳）＋ platform.claude.com 一手官方文件"
author: "林绮蓓（InfoQ）；技術發表 CJ Avilla, Harrison Stall (Anthropic)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 2
source_replies: 0
source_review_note: "2026-12-06 已完整讀取 InfoQ 文章全文與 __NUXT_DATA__ 中繼資料（2026-10-13T17:41:43+08:00、11,882 閱讀、comment_count=0）、視覺判讀全部 2/2 張文章圖片（含現場 Watchlist scanner 投影片之 17:1 盲測、88% vs 52% 召回與 $33–$46 vs $7 實測成本數據），並已抓取核對 Anthropic 一手官方文件 multiagent-orchestration 與 workflow-runs 全文及本機 Antigravity run-workflow SKILL.md。"
status: done
cluster: 1
cluster_role: "程式化工作流編排"
short_title: "Anthropic動態工作流架構"
tags:
  - dynamic-workflows
  - managed-agents
  - multiagent-orchestration
  - run-workflow
  - dreaming
  - failure-handling
  - cost-control
---

# InfoQ／Anthropic《Claude Managed Agents 動態工作流》一手文件查證：程式化編排、completed 隱性失敗陷阱與本地 run-workflow 對照

- **來源連結**：[InfoQ《Claude 开始自己写程序管理 Agent 了：Anthropic 披露动态工作流架构》](https://www.infoq.cn/article/8La5gsJVOOF5BvFiLAUF)（`2026-10-13`，作者：`林绮蓓`，編輯：`蔡芳芳`，`11,882` 閱讀，`0` 則留言）
- **一手官方文件核對（`2026-12-06`）**：
  - [`Multiagent orchestration — Claude Platform Docs`](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration)（`managed-agents-2026-04-01` / `multiagent_20261001`）
  - [`Workflow runs — Claude Platform Docs`](https://platform.claude.com/docs/en/managed-agents/workflow-runs)
  - 現場演講來源參考（文章附連結）：[`latent.space/p/claude-dynamic-workflows`](https://www.latent.space/p/claude-dynamic-workflows)（`2026-10-12` AI Engineer New York 2026 工作坊，CJ Avilla & Harrison Stall）
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark.md`](./2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark.md)（前期對 `Dynamic workflows` 283 子代理實測觀察）
  - [`notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md`](./2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md)（單迴圈 vs 顯式圖編排之邊界對照）
  - 本機既有技能：`~/.gemini/antigravity/builtin/skills/run-workflow/SKILL.md`

---

## 0. 原始資料盤點（正文、2 張現場圖片投影片數據與一手文件補齊）

- **文章與留言盤點（`0` 則留言）**：
  - 報導 2026-10-09 上線 Beta 的 Claude Managed Agents **Dynamic Workflows**（動態工作流），以及 10-12 AI Engineer NY 工作坊由 CJ Avilla、Harrison Stall 揭露的設計邊界、成本控制、Dreaming 記憶整理與失敗語意限制；InfoQ NUXT 中繼資料確認 `comment_count: 0`。
- **圖片逐張盤點（`2/2` 張，視覺判讀補出 InfoQ 正文略去的量化基準）**：
  1. **圖 1**：AI Engineer New York 講台現場照（CJ Avilla 與 Harrison Stall）。
  2. **圖 2（`Watchlist scanner reviews every ticker, flagged or not` 現場投影片）**：展示 `Tickers → Scan → Review every ticker（失敗打回重做再審）→ Write → Report` 流水線，底部揭露三項核心對照數字（屬 Anthropic 工作坊單一案例數據）：
     - **盲測勝率**：深掃工作流 vs 最強單 Agent 為 **`17 比 1`**（`in blind judging`）；
     - **真實事件召回**：Workflow **`88%`** vs 單 Agent **`52%`**；
     - **25 檔股票單次掃描費用（10-07 實測）**：Workflow **`$33–$46`** vs 單 Agent **`$7`**（初始簡化設定約 `$4`）——明確印證多 Agent 動態工作流**不是更省錢，而是用約 5–6.5 倍成本換取更高召回與複核品質**。
- **一手官方文件驗證細節（`platform.claude.com/docs/en/managed-agents/`）**：
  1. **與傳統 Subagents 的架構切換**：傳統 Subagents 上限每個 session 最多 `25` 個子執行緒（含閒置），由主 Agent 逐輪讀結果並可追加訊息；Dynamic Workflows 則是主 Agent 寫出編排程式交由伺服器背景執行（最多並行 **`64`** 執行緒、單次累計最多 **`1,000`** 個 Agent、最長預設 **`24` 小時**），子執行緒無法追加對話並在結束後歸檔，中間資料留在程式變數與共享沙箱檔案系統，讓主 Agent 上下文不被中間雜訊塞滿。
  2. **`completed` 不等於業務成功**：依官方 `workflow-runs` 文件，某個子執行緒失敗時伺服器通常會在新執行緒自動重試 1 次；若編排程式接住（handle）失敗或覆蓋不完整，整體執行仍會回傳 `workflow_run.status_ended {"type": "completed"}`，只有未處理異常才回 `program_error`！且**無內建啟動前人工核准步驟**（Agent 寫完即啟動，須靠系統提示強制先印計畫等待批准）。
  3. **預算控制非即時硬切**：達會話預算上限只阻止發出「新模型請求」並切為 `idle` 暫停（注意執行壽命 lifetime 計時器在暫停期間**照樣倒數**），已併發出去的請求仍會算錢結算，導致實際消費可能微幅超過上限。
  4. **預定義 vs 行內代理白名單**：`workflows.predefined_agents` 與 `workflows.inline_agents` 兩套獨立設定；生產環境可關閉 `inline_agents` 強制只允許調用事前定義好工具與權限的專用代理（如安全審查代理）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who / What**：Anthropic 工程團隊公開 Claude Managed Agents `multiagent_20261001` 架構——讓模型在執行期以程式（而非自然語言清單）編排大量子 Agent 的階段化 fan-out、條件重試與彙總。
- **Why**：單純讓主 Agent 直接調度大量子 Agent 時，所有中間產出回灌主對話會引發上下文膨脹（Context Rot）；把迴圈、資料傳遞與重試寫進外部程式可徹底釋放主執行緒。
- **How（雙向比較）**：

```text
[傳統 Subagents]                 [Managed Agents Dynamic Workflows]         [本機 Antigravity run-workflow]
主 Agent 逐輪閱讀並派工           Claude 寫程式交由伺服器背景執行              寫 Python 腳本跑 parallel/pipeline
  ├── 上限 25 子執行緒              ├── 64 並發 / 1,000 累計 / 24h 上限         ├── await agent(..., schema)
  ├── 可多輪追加對話                ├── phase 階段化 / 結束即歸檔不可續聊       ├── workspace="share|branch" 隔離
  └── 中間結果進主對話              └── catch 失敗後仍可能回 completed          └── parallel 任一失敗即取消其餘
```

- **When & Where**：適合批次稽核（Audits）、程式碼遷移（Migrations）、多源深度研究（Deep Research）與交叉核對（Cross-checking）；不適合需自由群聊辯論或步步人工介入對話的探索。
- **Key Metrics / Numbers**：單次工作流 `64` 並發／`1,000` 累計代理／`24h` 生命週期上限；傳統 Subagent 上限 `25` 執行緒；工作坊 Watchlist 實測召回 `88% vs 52%`、盲測 `17:1`、費用 `$33–$46 vs $7`。

---

## 2. 落差核對與適用性評估

- **對照本機既有工作流體系（`run-workflow` 與 `agent-relay`）**：
  - 本機 Antigravity 內建之 `~/.gemini/antigravity/builtin/skills/run-workflow/SKILL.md`（`run-workflow`）事實上已採用與 Anthropic Dynamic Workflows 高度同構的範式（主代理寫 Python 編排 `phase`、`agent`、`parallel`、`pipeline`、`trajectory` 並強制結構化 `schema` 回傳）。
  - 但透過對照 Anthropic 官方 `workflow-runs` 文件，仍可明確識別出本機尚須寫入工程契約的四項防呆：
    1. **靜默缺漏驗收閘門（`completed != all_succeeded`）**：即使工具腳本未崩潰，若程式用 `try/except` 吃掉部分分片失敗或寫出部分空報告，呼叫端只看 status 就會誤當全部完成——必須強制輸出 `{expected, succeeded, failed, skipped}` 覆蓋帳本。
    2. **寫入冪等與檔案隔離邊界**：Anthropic 官方明確指出「上下文隔離不等於檔案系統隔離（`All agents share the same sandbox, filesystem`）」；這正好驗證維護者先前在本機全域規則與 `run-workflow` 中要求並行改檔必須切 `workspace="share"` 或 `"branch"` 的必要性，並須補齊重試外部寫入工具的冪等鍵要求。
    3. **花費倍增風險與啟動前批准閘門**：$33–$46 vs $7 的實測對照證明 Dynamic Workflow 是「用高倍成本買高覆蓋」，高費用／多代理批次任務不應自動無確認開跑（應先列階段計畫、預估代理數量或只限定專用低費模型層如 `flash` / `flash_lite`）。
    4. **記憶整合與工作流修改分離（`Dreaming` vs Workflow）**：如實務所示，歷史經驗應先產出獨立可審查的記憶摘要草案，不可讓未經評測的工作流直接自我改寫核心編排與提示詞。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261206-04`**｜**[優先級：中]** 對照 Anthropic Dynamic Workflows 與 Loop/Graph 選型實務，建立程式化工作流可靠性、Edge 契約與預算防呆規格 `docs/dynamic-workflow-orchestration-spec.md`（承接原 `T-20261206-05` 合併範圍）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\dynamic-workflow-orchestration-spec.md`（收錄於集群 1；僅產出跨代理／`run-workflow` 編排選型與執行規格，不改動 Antigravity 內建 builtin skill 原檔）
  - **具體做法**：
    1. 建立「單 Loop vs Graph 編排（含 Context Rot／真獨立驗證／無相依並行三大瓶頸決策樹，要求切換 Graph 前須留單 Loop 失敗證據）」與「對話式 Subagent vs 程式化 Workflow vs 單代理 Advisor」選型表，明列各自上限、上下文隔離與成本放大係數（`88% vs 52%` 召回、`~5–6.5x` 費用實測邊界）。
    2. 針對程式化編排建立五大防呆契約：(a) 禁止只看終態 `completed`，強制聚合階段回傳結構化覆蓋帳本 `{expected, succeeded, failed, skipped, unresolved}`；(b) 並行寫檔強制 `workspace="share"|"branch"`（解決共享沙箱覆蓋衝突）；(c) 外部寫入工具重試冪等性（idempotency key）；(d) 明確代理數上限、分層模型預設（fan-out 用輕量模型）與高成本啟動前核准條件；(e) `Dreaming` 式經驗摘要草稿須經人工或獨立審查才合入正式知識庫，禁止無 eval 自我改寫編排邏輯。
    3. （2026-12-06 併入原 `T-20261206-05`，見 `notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md`）納入 **Edge 契約與雙圖追蹤樣板**：明確區分「Agent Node vs 確定性程式碼 Node vs 人類審批 Node」、檢查執行序與真實資料依賴圖防止假線性等待、定義 `{required_fields, owner, validation_gate, fallback_target, checkpoint_key}` 邊契約欄位，並設定故障注入、證據追溯、局部重跑與淨 ROI 檢核標準。
    4. 附上對接本機 `run-workflow`（`phase` / `parallel` / `pipeline` / `schema`）與 `agent-relay` 派工驗收流程之標準樣板。
  - **驗收標準（DoD）**：`docs/dynamic-workflow-orchestration-spec.md` 建立完成，涵蓋 Loop/Graph 決策樹與選型矩陣、五大防呆契約（含覆蓋帳本 JSON 範例與共享沙箱隔離條款）、Node 分派原則與 Edge 契約範本（含四項反膨脹驗收基準）及本機實務樣板，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/dynamic-workflow-orchestration-spec.md；涵蓋決策樹、選型矩陣、五大防呆契約（含覆蓋帳本JSON）、Edge契約與四項驗收、本機樣板；成本倍數4.7-6.6x、64並發不保證、program_error 說明已寫對；未實測，僅唯讀檢閱官方文件與審查報告
