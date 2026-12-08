# 程式化工作流編排規格：選型、五大防呆契約與 Edge 契約

> 來源任務：`T-20261206-04`（併入原 `T-20261206-05` 範圍）。
> 依據：[InfoQ／Anthropic 動態工作流查證筆記](../notes/2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md)、[Loop × Graph 三文評估](../notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md)。
> 一手官方文件（2026-12-06 查證，beta `managed-agents-2026-04-01` / `multiagent_20261001`）：
> [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration)、[Workflow runs](https://platform.claude.com/docs/en/managed-agents/workflow-runs)。
> 本文只規範跨代理／`run-workflow` 的編排選型與執行契約，不改動任何 Agent 的 builtin skill 原檔。
> 未實測聲明：本文未安裝或執行任何 Managed Agents 或第三方程式，所有平台數字皆來自唯讀檢閱官方文件與工作坊投影片。

---

## 1. 單 Loop vs Graph 決策樹

預設用單 Loop。要改成多節點 Graph，必須先留下「單 Loop 為何失敗」的證據（失敗日誌、token 曲線或複核失真案例）。

```text
任務是否簡單、或步驟強耦合、或尚無評測標準？
 ├─ 是 ──▶ 維持單 Loop（先補評測與停損，再談 Graph）
 └─ 否 ──▶ 是否已有單 Loop 失敗證據？
            ├─ 否 ──▶ 先跑單 Loop 並記錄，不得直接上 Graph
            └─ 是 ──▶ 命中哪個瓶頸？
                       ├─ A. Context Rot：長對話被中間產物塞爆、後段品質下降
                       ├─ B. 同環自檢失真：審查者沿用同上下文或同摘要，等於回音室
                       └─ C. 無相依並行：存在彼此無資料依賴、可同時跑的步驟
                              └─ A/B/C 任一成立 ──▶ 可升級 Graph，進入第 3 節 Edge 契約
```

要點：
- 「執行順序」不等於「資料相依」。自然語言先後順序常被誤寫成串行，`A→B→C→D` 串行約耗 4 倍牆上時間；拆掉無資料依賴的箭頭後，A、B、C 並行再合併給 D。
- 真獨立驗證不是多開一個同名 Agent。審查節點只能吃原始來源或待審 diff 加驗證清單，不得吃產出者的摘要草稿。
- 確定性程式碼能做的（格式轉換、數字校驗、去重、權限判斷）不做成 Agent Node。

## 2. 選型矩陣：Subagent／程式化 Workflow／單代理 Advisor

| 面向 | 對話式 Subagent | 程式化 Workflow（Managed Agents Dynamic Workflows） | 單代理 Advisor（單 Loop 加顧問） |
|---|---|---|---|
| 編排者 | 主 Agent 逐輪讀結果、決定下一步 | 主 Agent 寫編排程式，伺服器背景執行 | 同一個 Agent 自己迴圈，必要時諮詢另一模型 |
| 上限（官方） | 每 session 最多 25 個 child threads（含閒置） | 同時約 64 threads（官方註明 API 不保證此數字，規格不得當成保證值）；單次 run 累計最多 1,000 個 agent；lifetime 預設 24 小時，可自訂 | 無多執行緒；受單一上下文長度限制 |
| 後續互動 | 可追加訊息給 subagent | threads 不能追加訊息，run 結束前由伺服器歸檔 | 同一對話內任意追問 |
| 上下文 | 子結果回灌主對話，可能膨脹 | 中間資料留在程式變數與共享沙箱檔案，主對話較乾淨 | 全部在同一上下文，Context Rot 風險最高 |
| 檔案系統 | 共享 | 共享：上下文隔離不等於檔案系統隔離（官方：All agents share the same sandbox, filesystem） | 單一 |
| 失敗語意 | 主 Agent 當輪可見 | 失敗 thread 通常在新 thread 重試 1 次；程式接住失敗時 run 仍可能以 `completed` 結束，`completed` 不代表工作通過 | 單點，失敗直接可見 |
| 適用 | 需多輪互動、探索式、需追加指示 | 批次稽核、遷移、多源深度研究、交叉核對 | 簡單任務、強耦合步驟、無評測標準時 |
| 成本放大 | 中 | 高（見下） | 低 |

成本與品質邊界（單一案例，非通則）：
- 數據來源是 Anthropic 2026-10-12 工作坊的 Watchlist scanner 投影片（InfoQ 內文圖判讀）。同一案例中，workflow 對最強單 agent 盲測 17:1、真實事件召回 88% vs 52%、25 檔股票單次掃描 2026-10-07 實測 $33–$46 vs $7（初始簡化設定約 $4）。
- 成本倍數換算：33/7 約 4.7、46/7 約 6.6，因此寫「約 4.7–6.6 倍」。投影片未明寫 $7 是哪種配置，「單 agent」為依上下文的推定。
- 結論是用約 4.7–6.6 倍成本換更高召回與複核品質，不是省錢手段。規格使用此係數時須標明「單一案例、可能不可外推」。
- 官方 `program_error` 並不只出現於未處理異常，而是程式碼失敗、違反 workflow 規則、或讓 thread 失敗而結束 run 的情況；另有 `timeout_error`、`stopped` 等其他終態。因此不得把「沒有 `program_error`」當作成功。

## 3. 五大防呆契約

### 契約 (a)：禁止只看終態，強制覆蓋帳本

任何聚合階段必須回傳結構化覆蓋帳本；呼叫端以帳本判成敗，不以 run 終態判成敗。

```json
{
  "stage": "scan",
  "expected": 25,
  "succeeded": 22,
  "failed": ["TICK_07", "TICK_19"],
  "skipped": ["TICK_11"],
  "unresolved": [],
  "invariant": "succeeded + len(failed) + len(skipped) + len(unresolved) == expected"
}
```

- 驗收：`failed`、`skipped`、`unresolved` 任一非空，整體狀態只能標 `partial`，不得標 `done`，且須列出處置（重跑、放棄並說明、轉人工）。
- `try/except` 吞掉失敗時，必須同時把該分片寫進 `failed`，禁止靜默吞。

### 契約 (b)：並行寫檔強制隔離

- 並行 agent 若會改檔，必須使用 `workspace="share"` 或 `"branch"`（本機 `run-workflow` 的 `inherit|branch|share` 設定）：能分支隔離就用 `branch`；只讀或寫入路徑互斥才用 `share`，並在計畫列出各 agent 的寫入路徑，互斥才可並行。
- 平台層共享沙箱與檔案系統是官方事實，不可假設 thread 之間檔案互相隔離。
- 彙整檔由單一收斂節點寫入，子節點只回傳結構化結果。

### 契約 (c)：外部寫入重試冪等

- 平台會自動重試失敗 thread（通常新 thread 重跑 1 次），因此任何有外部副作用的工具（發訊息、寫 DB、開 PR、扣款）都可能被執行兩次。
- 每次外部寫入帶 idempotency key：`<run_id>:<shard_id>:<action>`；工具端重複 key 回傳前次結果而不重做。
- 做不到冪等的動作，不放進會自動重試的 fan-out 內，改為收斂後由單一節點、經人工核准執行。

### 契約 (d)：代理數上限、分層模型與啟動前核准

- 啟動前必印計畫：階段、預估 agent 數、模型分層、預估成本區間（以 4.7–6.6 倍為保守基準，另加一倍緩衝）、預算上限、停損條件。官方 run 開始前沒有內建核准步驟，須靠系統提示強制「先描述計畫、等核准」。
- 代理數上限必須明寫並小於平台上限（1,000 累計、64 並發不保證）；不要把平台上限當設計目標。
- fan-out 層用輕量模型；只有收斂、複核、少量高風險判斷才用強模型。
- 預算非即時硬切：達上限後只阻止新的模型請求並暫停（session `idle`），已發出的請求仍會結算，實際花費可能略高於上限；暫停期間 lifetime 計時照樣倒數。因此預算上限要留餘裕，且暫停後需有人決定續跑或收尾。
- 生產環境建議關閉 `inline_agents`，只允許 `workflows.predefined_agents` 內事先定義好權限與工具的專用代理（官方兩者為獨立設定，且與 `subagents.predefined_agents` 也是獨立清單）。
- 高成本或多代理批次未經核准不得自動開跑。

### 契約 (e)：記憶整理與編排修改分離

- Dreaming 式經驗摘要（官方為 research preview，會產出另一個 memory store 供審閱）只能產出「草稿」，進正式知識庫前須人工或獨立審查。
- 禁止未經 eval 就讓 agent 自我改寫編排程式、提示詞或驗證閘門。修改編排須先有對照評測（至少含第 5 節故障注入案例），通過才合入。

## 4. Node 分派原則與 Edge 契約

### 4.1 三種 Node

| Node 類型 | 用在 | 不用在 |
|---|---|---|
| Agent Node | 開放式判斷、摘要、研究、需語意理解 | 格式轉換、數字校驗、去重、權限判斷 |
| 確定性程式碼 Node | 格式轉換、schema 驗證、去重、數字對帳、權限檢查、覆蓋帳本計算 | 需要語意判斷的內容 |
| 人類審批 Node | 高風險寫入、花費超限、不可逆操作、合入正式知識庫 | 可由確定性規則判定的檢查 |

分派原則：能用確定性程式碼的不用 Agent；高危動作前必有人類 Node；審查 Node 必須與產出 Node 隔離上下文。

### 4.2 Edge 契約範本

每條邊都要有契約，缺任一欄即視為未完成：

```json
{
  "edge": "scan -> review",
  "required_fields": ["ticker", "claims[]", "source_url", "source_version"],
  "owner": "scan-stage-lead",
  "validation_gate": "schema_check + required_fields_nonempty (deterministic)",
  "fallback_target": "scan",
  "checkpoint_key": "run123:scan:TICK_07"
}
```

- `required_fields`：必交欄位，缺欄位即退回，不傳給下游（解決「A 傳給 B 時欄位缺失、格式未對齊」的隱性交接成本）。
- `owner`：誰可讀寫與否決。
- `validation_gate`：驗證方式，優先確定性程式碼。
- `fallback_target`：哪種錯誤退回哪個節點。
- `checkpoint_key`：局部失敗時據此只重跑該分片，不重頭來。

### 4.3 雙圖追蹤

- 控制圖：誰在何時做什麼、何種條件分支。
- 知識圖：事實、證據與來源版本；以決策軌跡連回控制圖的節點。
- 另畫「實際資料依賴圖」與「執行序圖」對照，兩者不一致處就是假線性等待或遺漏依賴。

### 4.4 四項反膨脹驗收基準

1. 故障注入：刻意塞入錯誤來源或缺欄位資料，核查節點必須攔下，否則 Graph 不算比單 Loop 可靠。
2. 證據可追溯：每條結論可回溯到原始來源與版本。
3. 局部重跑：單分片失敗時可依 `checkpoint_key` 只重跑該片。
4. 淨 ROI：扣除額外 token 稅與邊契約維護成本後，收益仍為正；否則退回單 Loop。

## 5. 本機實務樣板

### 5.1 `run-workflow` 樣板（Antigravity 內建技能的概念對照）

本機 `run-workflow` 與 Anthropic 動態工作流同構：主代理寫 Python 編排，使用 `phase`、`agent`、`parallel`、`pipeline`、`trajectory`，且 `schema` 為必填（結構化回傳）；`workspace` 可設 `inherit|branch|share`。其 `parallel` 語意為任一失敗即取消其餘，與平台「失敗重試加 completed」語意不同，規格設計不得混用。以下為概念偽碼，非可執行程式，也未在本機實測：

```python
# 概念偽碼，不是可直接執行的程式
phase("plan")      # 先印計畫與預估成本，等人類 Node 核准（契約 d）
phase("fan-out")
results = parallel([
    agent(task=shard, schema=SHARD_SCHEMA, workspace="branch")  # 契約 b
    for shard in shards
])
ledger = build_ledger(expected=shards, results=results)         # 確定性 Node（契約 a）
assert_invariant(ledger)
phase("review")
review = agent(task="只依原始來源與 diff 複核", inputs=sources_only,  # 真獨立（第 1 節）
               schema=REVIEW_SCHEMA)
phase("report")
report(ledger, review)   # 非 done 即標 partial，列出 failed/skipped/unresolved
```

### 5.2 `agent-relay` 派工驗收流程

```text
派工單（目標、DoD、模型分層、預算上限、代理數上限）
  ──▶ 人類或主控核准（契約 d）
  ──▶ 工人在隔離 worktree 施工（契約 b）
  ──▶ 工人回報含覆蓋帳本（契約 a）
  ──▶ 驗收者（fresh context）只讀原始產出與 diff，執行確定性驗證器
  ──▶ 帳本全綠才合併；否則依 fallback_target 退回並只重跑失敗分片
```

- 本庫的 `tools/verify_inbox.py` 與 `tools/build_index.py` 是「確定性 Node 取代人工檢查表」的現成例子；迴圈 TTL 與停損可參考 [`docs/agent-autoloop-event-sourcing-and-ttl-spec.md`](./agent-autoloop-event-sourcing-and-ttl-spec.md)。

## 6. 限制與已知未驗證項

- Managed Agents 為 beta，上限與狀態語意可能變動；引用前請重讀官方文件。
- 17:1、88% vs 52%、$33–$46 vs $7 皆為單一工作坊案例的投影片數字，二手轉述自 InfoQ 圖片判讀，非可重現實驗。
- 本文未實測任何平台功能或第三方程式，只做唯讀文件與投影片檢閱。
