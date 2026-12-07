# Ambient Quality Agent (AQuA) 唯讀邊車品質稽核參考規格

> **對應任務**：`T-20261125-01`（含 2026-11-29 併入之 `T-20261125-02`）
> **來源筆記**：`notes/2026-11-25-google-aqua-adk-recipes-ambient-quality-eval.md`
> **開源參考**：[`google/adk-recipes`](https://github.com/google/adk-recipes)（`Apache-2.0`，2026-12-07 唯讀檢閱 `main` commit `14e4d8e3f5c1a1a11de3348204e1682cd84645b0`）
> **交叉參照**：`docs/external-judge-audit.md`、`docs/irrefutable-evidence-and-invalid-patterns-spec.md`、`docs/agent-skills-curation-and-context-budget-spec.md`

---

## 1. 規格目的與邊車架構邊界

傳統基礎設施監控（延遲、HTTP 5xx、崩潰率）無法偵測 AI Agent 的**靜默品質回歸（silent quality regressions）**，例如跳過必要工具呼叫卻回傳成功回應、或在多代理交接時遺失使用者偏好。本規格萃取 Google `ambient-quality-agent`（AQuA）架構，作為本機多 Agent 離線品質稽核之設計參考。

### 1.1 唯讀邊車邊界（`not in the request path, never writes back`）

```text
[Users] <──▶ [Production / Task Agent]
                   │ (async)              │ (at each deploy)
                   ▼                      ▼
          [Session Telemetry]    [Immutable Source Snapshot]
          (BigQuery / _AllSpans /         │
           Cloud Logging / ATIF)          │
                   │                      │
                   └──────────┬───────────┘
                              ▼  (read-only, out-of-band)
                    [AQuA Sidecar Agent]
                    - Not in request path
                    - Never writes back to prod
                    - Never auto-edits code or opens PRs
                              │
                              ▼
                  [Insights Store (BigQuery)]
```

核心邊界契約：
1. **不在請求鏈路內**：零線上延遲開銷，不阻塞主代理回覆。
2. **永不回寫與不自動改碼**：只輸出附帶佐證之診斷 Insight，**禁止自動修改程式碼、自動套用補丁或建立 PR**。
3. **支援四類遙測來源**（依 `core/python/ambient-quality-agent/README.md`）：`big_query`（BigQuery Agent Analytics plugin）、`cloud_ops`（Cloud Telemetry `_AllSpans`）、`cloud_logging`（`agents-cli` 預設日誌），以及 `atif_files`（雲端或本機目錄之 ATIF 軌跡檔，最貼近本機離線分析情境）。

---

## 2. 五階段離線分析管線與問題狀態機

AQuA 可由排程、部署後鉤子或按需指令（`agents-cli aqua schedule-investigation`）觸發，單次調查採樣上限預設為 **1,000 條近期會話**：

| 階段 | 執行內容 | 關鍵防假陽性設計 |
| :--- | :--- | :--- |
| **1. 採樣（Sampling）** | 從指定遙測來源抽取近期或自訂切面之會話紀錄（上限 1,000 條） | 支援依部署版本／時間視窗切分 |
| **2. 審查（Session Review）** | 採雙軌評分：(a) LLM 對照開發者目標檔 `goal.md` 與設定審查；(b) 確定性 Python 自訂指標（`agents-cli aqua metrics publish`） | 以確定性程式碼指標對齊硬規則，不單靠 LLM 主觀評分 |
| **3. 聚類發現（Clustering）** | 將單次會話之異常觀測歸納為候選問題聚類（Candidate Clusters） | 避免零碎個案淹沒維護者 |
| **4. 候選核驗（Verification）** | 針對每個候選聚類**最多抽查 3 份完整會話紀錄**逐字核對，剔除無法證實之假陽性 | 實測中將 9 個候選聚類核驗剔除 3 個，僅保留 6 個確證問題 |
| **5. 問題追蹤（Issue Tracking）** | 跨調查週期維護生命週期狀態機 | 區分新缺陷、復發與已消退問題 |

### 2.1 問題生命週期狀態機

```text
[新確證缺陷] ──▶ NEW ──(後續調查再次復現)──▶ RECURRING
                  │                               │
                  └───(連續 14 天未復現)───────────┴──▶ RESOLVED (14d)
```

- **`NEW`**：首次通過第 4 階段完整會話核驗之缺陷。
- **`RECURRING`**：跨視窗／跨部署持續或再次出現之缺陷，應優先排入修復。
- **`RESOLVED`**：連續 **14 天**在調查視窗內無復現即自動轉為已解決，降低人工關閉負擔。

---

## 3. 佐證溯源契約（取代自報置信分數）

依 AQuA 設計原則：「有效結論靠的是佐證溯源，而不是自報的置信分數（evidence provenance over self-reported confidence）」，與本庫 `docs/irrefutable-evidence-and-invalid-patterns-spec.md` 一致。診斷歸因強制區分兩類情境：

| 根因分類 | 必要佐證內容 | 禁止事項 |
| :--- | :--- | :--- |
| **自身程式碼／提示詞問題** | 必須同時引用**追蹤鏈路（Trace / Span）**與**已部署不可變源碼快照中之有效檔案路徑及行號範圍** | 禁止引用不存在之行號或未對齊部署版本的本機工作樹 |
| **外部依賴／代理交接／檢索資料問題** | 歸因至**相關追蹤步驟（Trace Step）**與上下游工具回傳證據 | **禁止強行提出程式碼差異（code diff）**或臆測修復補丁 |

---

## 4. 實驗數據限制與採樣邊界（必讀）

引用 AQuA 官方部落格多智慧體出行應用實測數據時，必須保留以下兩項限制，不得誇大為真實線上流量證明：
1. **受控腳本重放而非真實線上流量**：首輪與修正後皆為對四組腳本化旅客旅程執行 **32 次受控重放會話**（1,583 個 OpenTelemetry spans → 42 條觀測 → 9 個候選聚類 → 核驗後 6 個確證問題；修正提示詞後重放同批 32 次會話：繞過座位校驗 `15 → 2`、遺漏飲食偏好 `7 → 0`、全部校驗通過 `5 → 13`）。重放未必能完整重現真實外部服務狀態與長尾輸入。
2. **採樣上限盲區**：單次最多採樣 1,000 條會話，低頻罕見故障（< 0.1%）可能漏檢。

---

## 5. 與本庫 `review_pipeline.py` 及 `docs/external-judge-audit.md` 對照

| 機制 | AQuA 做法 | 本庫現況（`review_pipeline.py` / `external-judge-audit.md`） | 適用於本機多 Agent 日誌事後診斷之借鏡 |
| :--- | :--- | :--- | :--- |
| **獨立唯讀審查** | 請求鏈路外邊車，不改碼不開 PR | 獨立 `Codex` 審查線只寫報告與帳本，由另一角色退修 | 已對齊；若擴展至本機 session 日誌稽核，沿用唯讀輸入（ATIF／JSONL 副本） |
| **雙軌審查** | `goal.md` LLM 審查 ＋ 確定性 Python 指標 | `verify_inbox.py`（確定性）＋ `Codex` 語意審查 | 建議為本機 session 稽核先寫確定性規則腳本（工具失敗率、跳步偵測），再交 LLM 聚類 |
| **二次全文核驗** | 每候選聚類抽查最多 3 份完整會話剔除假陽性 | 單篇筆記直接審查，尚無跨會話聚類二次核驗 | **高度可採納**：未來分析大量 session 紀錄時，先寬鬆標記候選，再對完整紀錄逐行驗證，禁止直接採信摘要與自報置信分數 |
| **狀態機追蹤** | `NEW` / `RECURRING` / `14 天自動 RESOLVED` | 依筆記 hash 追蹤 `pass` / `needs_fix` | 可用於追蹤反覆發生的工具誤用或 hook 誤報模式 |

---

## 6. 附錄：`google/adk-recipes` 唯讀檢閱與可採納清單（併入原 `T-20261125-02`）

**檢閱條件**：2026-12-07 透過 `gh api` 唯讀檢閱 `google/adk-recipes`（commit `14e4d8e3f5c1a1a11de3348204e1682cd84645b0`），**未 clone、未安裝、未執行任何外部腳本**。

### 6.1 檢閱檔案清單
- `.agents/skills/github-pr-review/SKILL.md`
- `.agents/skills/github-pr-review/scripts/check_house_rules.py`（78,048 bytes / 2,145 lines）
- `.agents/skills/github-pr-review/scripts/verify_findings.py`（23,806 bytes / 665 lines）
- `.agents/skills/generate-python-runnability-test/SKILL.md`
- `.agents/skills/repo-oracle/SKILL.md`
- `core/python/long-horizon-harness/README.md`
- `core/python/safety-plugins/README.md`

### 6.2 可採納設計模式（純設計借鏡，自行實作）
1. **規則漂移測試（`check_house_rules.py` + `test_house_rules_drift.py`）**：要求文件（`.github/review-rules.md`）中每條可回報規則，必須要麼在確定性腳本中實作、要麼明確登記於 `MODEL_JUDGED` 例外清單，並以單元測試防堵「規則寫了文件卻無人檢查」。可直接借鏡用於驗證本庫 `verify_inbox.py` 與規範文件同步。
2. **審查發現機器核驗（`verify_findings.py` 四重檢查）**：在審查意見輸出前，以純確定性腳本強制檢查：(1) Window vs file（引述程式碼片段與真實檔案不符直接 `REJECTED`，不降級）；(2) Addressability（行號是否在 diff hunk 內）；(3) `verify_steps` 門檻（含「assuming / trace / consider the case where」等推測語句降級為 `not_cheap`）；(4) Schema 完整性。與本庫防幻覺審查高度契合。
3. **Repo skills vs User plugins 嚴格邊界**：以 `AGENTS.md` 隔離維護倉庫用之 `.agents/skills/` 與終端交付用之 `plugins/`，並禁止混在同一 PR。
4. **嚴格唯讀治理問答技能（`repo-oracle`）**：將倉庫 CI、門檻、政策問答封裝為明確宣告 `STRICTLY READ-ONLY` 之技能，拒絕代改檔案，只引出處與指引。
5. **防會話記憶投毒（`safety-plugins`）**：即使初始 LLM 已正確識別並拒絕惡意輸入，安全外掛仍禁止將該惡意內容寫入 session memory，防止後續輪次遭已存檔惡意上下文利用。
6. **AST 輕量可執行性冒煙測試（`generate-python-runnability-test`）**：以 `ast` 解析模組判斷最小 mock 與環境變數需求，自動生成最小 import 冒煙測試。

### 6.3 不採納項目與原因
1. **直接安裝 `google/adk-recipes` 任一 `.agents/skills/`**：全部針對 `google/adk-samples`／ADK recipe 結構硬編碼，且未經本機安全掃描套件（`verify_agent_skill_pack_safety.py`）與授權引入。
2. **`long-horizon-harness` 背景自動學習／做夢（`It dreams`）機制**：在無嚴格保留驗證集與人工 diff 審查前，不在本機啟用背景自動改寫記憶與技巧之機制，避免跨會話記憶漂移或規則污染。
3. **雲端限定依賴（BigQuery / Model Armor API / Vertex AI Memory Bank）**：本機開發環境為 Windows 11 原生本機優先架構，不引入 GCP 專屬後端依賴。
