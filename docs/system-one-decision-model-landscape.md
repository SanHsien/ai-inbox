# System One 決策模型全景與 Agent 守門／路由架構手冊

> 本文件收錄於 `docs/system-one-decision-model-landscape.md`，為任務 `T-20261122-05` 之產出成果。
> 核心目的：彙整「非生成式（System One）分類與決策模型」在 AI Agent 安全閘門、模型路由、瀏覽器自動化與二元／枚舉判斷的架構模式與各開源專案實測數據限制，針對 **TypeSafe Jev（區分 2026-09 初版快照與 2026-10-14 新增實驗性圖片／`Box` 原語之現行規格，以及僅對輸入收費／輸出免費但 `usage.output_tokens` 非零的計費結構）**、**Google Gemini Decision 1（Decisions API）** 與本機開源替代方案 **`JustVugg/colibri`（`/v1/systemone`）** 進行三方對照，並建立將「已確認官方規格」與「本專案繁體中文環境防禦部署建議（含結構化訊號拆解與下游邏輯迴歸／確定性規則）」明確分離的工程規範。

---

## 0. 來源筆記與官方／開源一手依據

- **來源筆記**：`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`
- **交叉參照**：
  - [`docs/jev-ecosystem-project-evaluations.md`](jev-ecosystem-project-evaluations.md)（2026-12-23，Jev 生態 124 個專案逐一細評）
  - [`notes/2026-11-20-gemini-decision-1-decisions-api-eval.md`](../notes/2026-11-20-gemini-decision-1-decisions-api-eval.md)（Google Gemini Decision 1 與 Decisions API 評析、ECE 校準誤差與官方限制）
  - `notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md`（Gemini API Tool Retrieval 按需動態載入工具 Schema 與 `v1beta` Interactions API 限制）
  - [`notes/2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md`](../notes/2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md)（`JustVugg/colibri` 三層式 MoE 推理引擎與零生成 `/v1/systemone` 決策端點）
  - [`notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md`](../notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)（四級模型分工中的快速決策層定位，以及二元與枚舉決策 API 的執行期觸發機制）
  - [`notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md`](../notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)（n8n `TypeSafe AI` 節點，見第 6 節）
  - [`notes/2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval.md`](../notes/2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval.md)（三段式對話輔助與 Vercel 閘道截圖診斷，見第 7 節）
  - [`notes/2026-11-24-cubelv-handoff-cards-progressive-autonomy.md`](../notes/2026-11-24-cubelv-handoff-cards-progressive-autonomy.md)（CubeLV 交件卡三級漸進放手，見第 8 節）
  - [`docs/model-burn-rate-routing-matrix.md`](./model-burn-rate-routing-matrix.md)（跨模型 Token 燃燒率與路由選型總表）
  - [`docs/gemini-tool-retrieval-and-mcp-spec.md`](./gemini-tool-retrieval-and-mcp-spec.md)（Gemini Tool Retrieval 與 MCP 按需載入整合規範）
- **TypeSafe AI 官方文件（2026-11-23 核實）**：
  - [n8n 更新日誌 (`https://docs.n8n.io/changelog`)](https://docs.n8n.io/changelog)、[n8n TypeSafe AI 整合頁](https://n8n.io/integrations/typesafe-ai/)（2026-12-08 唯讀核對，見第 6 節）
  - [TypeSafe AI Changelog (`https://docs.typesafe.ai/changelog`)](https://docs.typesafe.ai/changelog)
  - [Models 與計費說明 (`https://docs.typesafe.ai/models`)](https://docs.typesafe.ai/models)
  - [Choice 原語與回應格式 (`https://docs.typesafe.ai/primitives/choice`)](https://docs.typesafe.ai/primitives/choice)
  - [圖片輸入文件 (`https://docs.typesafe.ai/images`)](https://docs.typesafe.ai/images)

---

## 1. System One 決策模型核心機制與判斷原語演進

傳統 LLM（System Two 生成式模型）透過自回歸（Autoregressive）逐 Token 生成自由文字或 JSON；而 **System One 決策模型**不逐字生成自由文字，而是對有界選項或座標空間進行評分，直接回傳結構化結果與校準後的機率分佈。在計費上**僅對 Input Token 收費、Output Token 免費**（但注意 API 回應的 `usage.output_tokens` 欄位仍可能為非零值，例如 [Choice 官方回應範例](https://docs.typesafe.ai/primitives/choice#response-structure) 中 `usage.output_tokens` 為 `34`，不可將「輸出免費」誤寫為「回應用量欄位必為 0」）：

```text
[輸入：文字 / JSON / 圖片狀態 + 有界判斷題目 (單次請求可含多道題目)]
                     │
                     ▼ (不逐字生成自由文字，僅對 Input Token 收費 / Output 免費；延遲依平台與負載而異，見下表)
      ┌──────────────┼──────────────┬──────────────┐
      ▼              ▼              ▼              ▼
  [ Noul ]       [ Choice ]     [ Score ]       [ Box ]
 二元是/否判斷   每題 2~255 選項  有序量尺等級評分  2D 邊界框定位
 (P(yes))      (單選 + p_i)  (0 起算期望值+p) (Jev 2026-10-14 新增)
```

| 判斷原語 | 型別名稱與支援平台 | 輸入與輸出定義（依官方規格核實） | 典型 Agent 應用場景 |
| :--- | :--- | :--- | :--- |
| **二元判斷** | `Noul`（Jev） / `noul`（Decisions API） | Jev 回傳單一的肯定機率 $p \in [0, 1]$，由呼叫端按門檻決策（[官方 Noul 文件](https://docs.typesafe.ai/primitives/noul)） | 指令安全放行審核、工具執行前（`PreToolUse`）多題風險評估、AI 宣稱完工之證據檢核 |
| **單選分類** | `Choice`（Jev） / `choice`（Decisions API） | Jev 每題選出一項並回傳各選項機率。每題最多 255 個選項，同一請求可包含多題（[官方 Choice 文件](https://docs.typesafe.ai/primitives/choice)） | 模型與思考深度路由、信件分類、兩階段母表／附表報稅表單辨識、UI 下一步動作選擇 |
| **量尺評分** | `Score`（Jev） / `score`（Decisions API） | 依據 Rubric 量尺（等級從 0 起算）回傳加權評分與信心度 | 程式碼變更風險等級、客服工單緊急度、混合搜尋重排序（Hybrid Reranking）輔助訊號 |
| **邊界框定位** | `Box`（Jev 於 `2026-10-14` 新增，配合實驗性圖片輸入） | 於圖片輸入上回傳目標物件或 UI 元素之邊界框座標 | 視覺畫面元素定位（注：2026-09 上線初期專案皆未用此功能，係將畫面轉文字或 DOM/A11y 樹處理） |

---

## 2. Jev / Gemini Decision 1 / Colibri 三方規格與基準對照表

以下整合 TypeSafe AI 官方文件（2026-11-23 查核）、Google Decisions API 官方部落格／文件（2026-11-21 查核）以及 `JustVugg/colibri`（v2.1.0）本機適配數據：

| 比較維度 | TypeSafe Jev (`Jev 1.13` / `1.14`) | Google Gemini Decision 1 (`gemini-decision-1`) | 本機開源 `JustVugg/colibri` (`System One`) |
| :--- | :--- | :--- | :--- |
| **定位與版本演進** | 雲端專用 System One API（`2026-09-15` 發布；`2026-10-14` 新增實驗性圖片與 `Box`；`1.14` 改善多語支援） | 雲端多模態決策 API（`2026-11-11` 發布，`v1beta`，需 `google-genai` SDK $\ge$ 3.2） | 本機離線推理引擎（內建 `laya` / `gliner_decide`，提供相容 Jev 之 `POST /v1/systemone`） |
| **輸入模態與原語** | **文字 / JSON + 實驗性圖片輸入**（[Images 文件](https://docs.typesafe.ai/images)）；原語含 `Choice`（每題上限 255）、`Noul`、`Score`、`Box` | **最高 256K 多模態**（文字、JSON、圖片、音訊、影片、PDF）；單次可混跑 1,000 題（`noul`、`choice`、`score`） | 純文字 / JSON（本機模型權重約 `0.85 GB` / `1.95 GB`，RAM 需求 `1.7–1.9 GB`） |
| **計費模式** | **僅對 Input Token 收費、Output Token 免費**（見 [Models 文件](https://docs.typesafe.ai/models)；回應 `usage.output_tokens` 仍可能非零；Google 公布之 7 項共用基準總成本 **$0.68**，四者最低） | 付費層 **`$0.10 / 1M input tokens`**、輸出 **`$0`**（7 項共用基準總成本 **$0.88**；不支援 Context Caching / Batch） | **本機零 API 費用**（消耗本機 CPU / GPU 電力） |
| **端到端／請求延遲** | 官方使用案例頁概述約 **150 ms**（[Use Case Map](https://docs.typesafe.ai/concepts/use-case-map)，2026-11-24 查核，未附量測條件、非端到端操作延遲；早期轉述之 `70–500 ms` 未在官方文件查獲，列為來源未查證；各社群專案自述中位延遲約 215–580 ms） | 模型運算 50–100 ms、端到端 **150–250 ms**（官方註明於 $\le$ 16K tokens 情境量測） | 官方 CUDA 基準約 **13–57 ms/題**（本機 RTX 3060 12GB 預估可常駐，尚未實測） |
| **置信度校準誤差（Top-1 ECE，越低越準）** | **`0.0494`**（優於 GPT-6 Luna `0.0721` 與 Flash-Lite `0.2104`）【出自 Google 部落格對照表】 | **`0.0250`**（7 項共用評測最佳）【Google 官方自述】 | 未公布標準 ECE 數據 |
| **基準強項（Benchmark Wins）** | **`When2Call`（82.0%，勝 Decision 1）**、`Mind2Web Multimodal`（86.8%，勝 Decision 1） | **`JevBench`（92.2%）**、`Global-MMLU-Lite`（86.0%）、`PubMedQA`（79.8%）、`Amazon ESCI`（58.7%）等 9 項拿 7 項第一 | 離線零網路延遲、無外部資料傳輸、與 `COLI_PARK` 跨輪 KV 暫存協同 |
| **多語言與實驗邊界** | 2026-09 初版曾提及中日韓精準度較低，**`1.14` 官方更新紀錄已註明改善多語支援**（現行繁中表現【待實測】）；`Jev 1.13` 直接單判釣魚信僅 62.6%（5 項訊號經 A 組訓練邏輯迴歸後於 B 組保留集達 95.0%） | `When2Call`（判斷是否呼叫工具）僅 **79.9%**（約每 5 題錯 1 題）；不支援 Context Caching，重複長前綴每次全額計費 | 僅適合輕量分類，複雜推理受限於 1B~2B 級本地小模型容量 |

---

## 3. Jev 生態代表性專案數據、可追溯出處與方法論限制核實

根據社群盤點（截至 `2026-09-21` 快照）與 `2026-11-23` 對各專案 GitHub 原始碼倉庫的一手 README / Metrics 文件核實，將核心專案的數據與**必須保留的方法論限制**整理如下：

### 3.1 具量化自述數據之正向應用專案（均為各專案作者自測／自述，本 repo 未獨立重測）

| 領域分類 | 專案 `owner/repo` 與出處連結 | 核心機制與測試規模（專案自述） | 專案公布之量化指標 | 架構細節與方法論限制（一手 README / Metrics 核對） |
| :--- | :--- | :--- | :--- | :--- |
| **Agent 指令審核閘門** | [`anpicasso/hermes-jev-approvals`](https://github.com/anpicasso/hermes-jev-approvals/blob/main/docs/METRICS.md) | 以 Jev 預審 Hermes Agent 待執行指令：安全直接放行、可疑才跳出問人（**修正後 156 個跨三個設定檔分層抽樣真實指令**） | 審核速度**快 9.8 倍**（405 ms vs. 3,968 ms）、需人工中斷次數**少 4.2 倍**（10 次 vs. 42 次） | **舊樣本撤回與比較限制**：原版公布的 153 筆／8.7 倍／4.4 倍實僅含單一設定檔，作者已承認誤報並於 `docs/METRICS.md` 撤回更正；此基準仍受限於單機（Linux 2 vCPU、7 GB）、對比單一預設輔助聊天模型，且為未在真實線上會話運行的離線評估 |
| **收尾防假完成閘門** | [`valentynkit/jev-belay`](https://github.com/valentynkit/jev-belay) & [`noplan-inc/limpet`](https://github.com/noplan-inc/limpet#thresholds) | Claude Code / 程式助理想收工時，檢查對話紀錄是否具備完工證據 | - `jev-belay`：100 筆停止案例（含 12 筆假完成）**AUROC 0.976**（僅看結案文字為 0.777）、中位延遲 **346 ms**<br>- `limpet`：每次停止檢查約 **0.7 秒**、成本約 **US\$0.0001** | `jev-belay` 之 100 筆案例來自單一作者會話並由模型代理協助標註（小樣本）；`limpet` 為作者自測，上游 `#thresholds` 另公布弱效能評測——未驗證完工規則之 **AUROC 為 0.50**、含模型標註雜訊且維持 **影子模式（shadow mode）**，尚不可作為可靠完工證據閘 |
| **工具執行前風險閘** | 額外對照 [`Sraavan/tripwire`](https://github.com/Sraavan/tripwire#readme) & [`leepokai/jev-guard`](https://github.com/leepokai/jev-guard#why-jev-price-and-speed-with-sources) | `tripwire` 在 Claude Code 工具呼叫前（`PreToolUse`）以 7 個是非題評估並回傳 `allow` / `ask` / `deny`；`jev-guard` 攔截提示注入與危險動作 | - `Sraavan/tripwire`（與原貼文中檢查回應的 [`noelzappy/tripwire`](https://github.com/noelzappy/tripwire) 是不同專案）自測 66 情境×5 次重複，危險呼叫 0/140 放行、安全誤擋 8.9%、p50 **215 ms**<br>- `jev-guard`：台灣直連約 **0.75 秒**，21 次 Gateway 校準呼叫 p50 約 **580 ms** | `tripwire` 案例與標籤由 Claude Code 產生、未經人工覆核且僅在 macOS 跑過 shadow mode；`jev-guard` 為 2026-09 小樣本連線自測 |
| **Agent 模型與深度路由** | [`0xNatoshi/jev-codex-router`](https://github.com/0xNatoshi/jev-codex-router#jev-codex-router) | 每輪對話用 Jev (`Choice`) 決定模型與思考深度（237 個歷史對話回合回測） | 回測成本較「全程使用最貴模型」**少約 60%** | **關鍵限制（不可當作已驗證經濟效益）**：作者於 README 明示此為**舊版路由政策（Legacy Policy）的歷史模擬，並非實際量測的 Codex 配額或帳單節省，也不證明現行政策成效** |
| **瀏覽器高速自動化** | [`browser-use/jev-ultrafast`](https://github.com/browser-use/jev-ultrafast) | 每步操作與點擊目標交由 Jev 決定，僅在需要打字時呼叫小模型（9/21 快照 13,061 星；11/22 查達 24,708 星） | Google 航班搜尋「蘇黎世飛倫敦」示範**耗時 7.1 秒** | 9 月上線初期係將頁面 DOM 狀態轉結構化文字交由 Jev `Choice` 選擇；數值為專案單一示範案例 |
| **分層多類別表單歸類** | [`kyotofin/tax-doc-classifier`](https://github.com/kyotofin/tax-doc-classifier#how-it-works) | 逐頁辨識美國報稅文件屬於 261 種官方表單中的哪一種（753 頁空白官方表單測試） | 753 頁測試**零分錯**（約 5% 把握度偏低轉複核）；每頁約 **$0.001 美元** | **兩階段分層實際原因（[`#how-it-works`](https://github.com/kyotofin/tax-doc-classifier#how-it-works)）**：第一層先在同一請求區分 7 種頁面類型與 230 個表單選項加 `not_in_this_list`；僅在命中 5 組企業／外國母表（`5471`、`8865`、`8933`、`1118`、`5713`）時才觸發第二次請求細分其 35 張附表。作者說明採用分層是因為**頁面上母表名稱比附表本身更明確**（非因每道 `Choice` 題目 255 個選項上限所致） |
| **影音字幕業配跳過** | [`valentynkit/jev-skip`](https://github.com/valentynkit/jev-skip) | 讀取 YouTube 字幕逐段判斷是否為業配並跳過（23 支影片對照 SponsorBlock 標註） | 抓出 SponsorBlock 標註秒數的 **77%**；每支約 **$0.0008 美元**；每小時誤跳約 **34 秒** | 作者註明數據係透過轉接服務測試，尚未以官方直連介面重測 |
| **即時語音操控** | [`moritzkremb/jev-voice-browser`](https://github.com/moritzkremb/jev-voice-browser#readme) | 部分逐字稿更新（含 200 ms 防抖）與完整指令雙軌並行觸發 Jev 判斷操作意圖與點擊目標 | 作者自述**每次 Jev 判斷請求約 250～350 ms** | 2026-11-24 核對 README：此數值為單次 Jev 請求耗時，**並非「每說一字」的逐字耗時，亦非語音操作端到端延遲**；未附標準化準確率基準，未獨立重測 |

### 3.2 兩項評測基準專案之一手方法、樣本組成與裁判偏差校準

| 評測專案與一手出處 | 測試設計與樣本真實組成 | 一手 README 完整數據結果 | 方法論限制與架構啟發（嚴禁過度簡化） |
| :--- | :--- | :--- | :--- |
| **釣魚郵件基準：[`anisselbd/jev-phishing-bench`](https://github.com/anisselbd/jev-phishing-bench#controls-added-after-review-17-september-2026)** | **2,000 封平衡樣本**（含 **1,000 封釣魚郵件 + 1,000 封正常郵件**，拆為 A 組 1,000 封訓練／選門檻與 B 組 1,000 封保留集評估） | - **直接判斷（Direct Classification）**：`Jev 1.13` 準確率為 **62.6%** vs. `Claude Haiku 4.5` 為 **81.3%**<br>- **單一最佳 Jev 訊號（B 組）**：`sig_free_hosting >= 0.70` 達 **89.4%**（低於**非 AI 確定性正則規則的 91.8%**，McNemar $p = 0.0032$）<br>- **5 項訊號 + 邏輯迴歸訓練（B 組保留集）**：將 5 項 Jev 訊號於 A 組訓練邏輯迴歸（Logistic Regression）後，於 B 組保留集達 **95.0%**（AUROC 0.982；對照 Haiku 4.5 同款 5 訊號邏輯迴歸為 **93.2%**、AUROC 0.991，兩者統計無顯著差異 $p = 0.063$） | 1. **不可誤認為「只靠拆題就能直接得到 95.0%」**：單一拆解訊號（89.4%）甚至輸給純確定性正則規則（91.8%）；`95.0%` 必須依賴**5 項拆解訊號加上有標註資料（A 組）訓練出的邏輯迴歸模型**。<br>2. **核心工程啟發**：面對釣魚信等高風險安全任務，第一層應先跑零成本、高準確率（91.8%）的確定性正則／規則基線；若引入 System One 模型，必須將問題拆解為多項結構化子訊號並結合已標註樣本訓練下游聚合器。 |
| **中英搜尋重排序：[`zhuyansen/jev-search-rerank-eval`](https://github.com/zhuyansen/jev-search-rerank-eval)** | 164 個中英文查詢、共 **9,831 組模型產生的相關性標註**（見 [`#method`](https://github.com/zhuyansen/jev-search-rerank-eval#method)） | - **合併標籤（Pooled Labels）**：Jev 重排序相對 `bge-m3` 差值為正，但**信賴區間跨零（統計上未證明優於 `bge-m3`）**<br>- **排除 Jev 裁判標籤後**：Jev 單獨排序表現**顯著較差**<br>- **混合排序（Hybrid）**：在該資料集與比較系統中，結合語意搜尋與 Jev 分數取得最佳結果（見 [`#results`](https://github.com/zhuyansen/jev-search-rerank-eval#results)） | 1. **非人工評分（存在模型裁判偏差）**：9,831 組標註主要由 **Jev 與 Claude Haiku** 產生，少量分歧裁決亦由 **Claude** 執行，因此合併標籤中存在 Jev 自己當裁判的循環評分偏差（Circular Evaluation Bias）。<br>2. **適用範圍限制**：排除自評偏差後 Jev 單獨排序不如 `bge-m3`；而混合融合（Hybrid）最佳的結論**僅適用於該測試資料集與所比較的系統配置**。 |

---

### 3.3 上下文剪枝、入口過濾、MCP 委派與「確定性裁決＋Jev 建議」（2026-11-25/26/28/30 補充，均為專案自述、未獨立重測）

| 專案 `owner/repo` 與出處 | 機制 | 方法論限制與本專案取用方式 |
| :--- | :--- | :--- |
| [`tamaratran/fast-jev-compaction`](https://github.com/tamaratran/fast-jev-compaction#limitations)（核對 [`src/compact.ts`](https://github.com/tamaratran/fast-jev-compaction/blob/main/src/compact.ts#L127-L132)） | 以 Jev `noul` 做**事後選擇性剪枝**取代 LLM 改寫式摘要：保留首則與最近 `preserveRecentMessages`（預設 6）則；其餘每組 `tool_use`／`tool_result` 問 `keepCall`、`keepResult` 兩題（門檻 `0.5`） | 使用者與助手文字不改寫，但**不是整體無損**：`keepResult>=0.5` 保留全文；`keepCall>=0.5` 而 `keepResult<0.5` 時，結果長度不超過 `headChars + 120`（`headChars` 預設 `300`、可調，預設即 `<= 420` 字元）原樣保留，超過才截短至前 `300` 字元並加截斷註記；兩者皆低則整對刪除。模型誤判時仍會流失或截斷後續所需輸出 |
| [`GhalebDweikat/winnow`](https://github.com/GhalebDweikat/winnow) | `Read`／`Bash`／`Grep` 結果進入上下文**之前**先由 System One 篩選（事前入口過濾） | 與 `fast-jev-compaction` 的事後剪枝互補，構成雙層防膨脹；可與本庫 `idleCompaction` 及 `cc-session-reader` 策略對照評估，無第三方基準 |
| Marcel Pociot X 資訊流過濾外掛（[貼文](https://x.com/marcelpociot/status/2100520134481735729)） | 以自然語言規則逐則過濾 X 貼文 | 作者自述平均約 `380 ms`／則；未唯一確認公開 repo，屬二手轉述 |
| [`blakestone-x/jev-mcp`](https://github.com/blakestone-x/jev-mcp)、[`itsmostafa/typesafe-mcp`](https://github.com/itsmostafa/typesafe-mcp)、[`jkudish/jev-mcp`](https://github.com/jkudish/jev-mcp)、[`sharziki/semdecide`](https://github.com/sharziki/semdecide) | 把 System One 判斷包成 MCP 工具或 Unix／CI 管線 CLI | 「在指引檔明訂何時委派給 Jev」僅是**本專案防禦性使用建議**，並非上游專案共同證實的規律（`itsmostafa/typesafe-mcp` README 自述其工具不需額外提示）；星數僅表關注度 |
| [`qkal/Canny`](https://github.com/qkal/Canny)、[`thruwire/foreman`](https://github.com/thruwire/foreman)、[`devagrawal09/jev-review`](https://github.com/devagrawal09/jev-review) | Canny：比對工具輸出、Diff 與測試結果防假完工，原則為 `Deterministic hooks decide, TypeSafe's Jev advises`（append-only ledger）；foreman：監工（完成／測試足夠／死迴圈）；jev-review：Git diff 風險排序 | 僅 Canny 明文把裁決權留給確定性 Hook；其餘專案無量化數據 |
| [`ellipsis-dev/blink`](https://github.com/ellipsis-dev/blink)、[`jexp/neo4jev`](https://github.com/jexp/neo4jev) | 逐層資料夾相關性導航、Neo4j 圖譜鄰邊分類 | 僅核實存在，無標準化基準 |

---

## 4. 規格與部署建議分離：繁體中文環境與 System One 工程準則

為避免將「早期歷史版本說明」或「單一配置測試結果」誤寫為已確認的現行官方硬約束，本節嚴格區分**【已確認官方規格／待測狀態】**與**【本專案防禦性部署建議】**：

### 4.1 已確認官方規格 vs. 待實測項目

1. **多語言與繁體中文支援狀態（【待實測】）**：
   - 2026-09 初版社群貼文曾轉述「英文最準、中/日/韓精準度較低」（現行官方文件未見中日韓排序專頁）；而 [TypeSafe AI 官方更新紀錄](https://docs.typesafe.ai/changelog) 已確認 **`Jev 1.14` 改善了多語言支援（Improved multilingual support）**。
   - 因此，**不能宣稱現行 `Jev 1.14` 在繁體中文上存在官方硬性限制，亦不能在未測試前假設其與英文完全同分**；本機全繁體中文工作流對 `Jev 1.14` 與 `Gemini Decision 1` 的實際分類準確率，均定義為**【上線前須以本地繁中標註樣本實測驗證】**。
2. **模態與每題選項上限規格（【一手已確認】）**：
   - Jev 已於 `2026-10-14` 支援**實驗性圖片輸入**與 `Box` 原語（[官方圖片文件](https://docs.typesafe.ai/images)），而 `Gemini Decision 1` 原生支援 256K 多模態輸入。
   - Jev 與 Decisions API 的 `Choice` / `choice` **每一道題目的選項上限為 255 個**（[Choice 文件](https://docs.typesafe.ai/primitives/choice)，同一請求可包含多道題目）。實務上若存在母表與附表層級（如 [`kyotofin/tax-doc-classifier`](https://github.com/kyotofin/tax-doc-classifier#how-it-works) 因頁面上母表名稱較附表更明確，先以 230 項加 `not_in_this_list` 辨識母表、命中 5 組母表再發第二次請求細分 35 張附表），可採用兩階段分層請求架構。

### 4.2 本專案防禦性部署四項工程建議（Engineering Recommendations）

1. **確定性靜態防線優先，再輔以「多訊號拆解＋標註樣本訓練／校准」**：
   - 借鏡 [`anisselbd/jev-phishing-bench`](https://github.com/anisselbd/jev-phishing-bench#controls-added-after-review-17-september-2026) 的控制實驗：純確定性正則規則（`91.8%`）即已顯著優於直接裸判（`62.6%`）與單一拆解訊號（`89.4%`），而唯有將 **5 項拆解子訊號結合 A 組標註資料訓練邏輯迴歸**後，才在 B 組保留集達到 `95.0%`。
   - 因此在設計 Agent 安全閘門時：(a) 第一層必先執行確定性 Regex / AST / `Path.is_relative_to` 硬防線；(b) 第二層若調用 System One 模型，應拆解為具體子訊號（如 [`Sraavan/tripwire`](https://github.com/Sraavan/tripwire#readme) 的 7 道 `PreToolUse` 是非題），並以本地標註集校準權重與門檻，不可假設「只要拆題不經訓練／校準就能自動得到高準確率」。
2. **置信度雙門檻與灰區降級（Confidence Threshold & Gray-Zone Fallback）**：
   - 無論使用 Jev（Top-1 ECE `0.0494`）或 Gemini Decision 1（Top-1 ECE `0.0250`），都應依各自任務與輸出格式設定門檻。建議先以本地標註樣本量測校準曲線，設定高信心建議與低信心轉審門檻，讓確定性規則執行最終授權檢查，並將**中間低把握度灰區（如 [`kyotofin/tax-doc-classifier`](https://github.com/kyotofin/tax-doc-classifier) 中約 5% 的低信心樣本）強制降級至使用者確認或高階 System Two 模型複審**。
3. **工具選擇（When2Call）與百級工具檢索的職責分離**：
   - `Gemini Decision 1` 在 `When2Call` 基準為 `79.9%`（落後 `TypeSafe Jev 1.14` 的 `82.0%`）。在 Gemini `v1beta` Interactions API 環境下，低頻龐大工具集的按需 Schema 載入應交給平台原生 **Tool Retrieval（`tool_search` + `defer_loading: true`）**（詳見 [`docs/gemini-tool-retrieval-and-mcp-spec.md`](./gemini-tool-retrieval-and-mcp-spec.md)），而將 Decision 1 / Jev 用於「模型檔位路由」與「執行期狀態檢核」。

4. **確定性裁決，System One 只作顧問**：
   - 比照 [`qkal/Canny`](https://github.com/qkal/Canny) 的原則，放行與否由確定性 Hook 與退出碼決定，Jev／Decision 1 的機率輸出僅作建議或灰區分流依據；本庫不讓機率模型單獨放行高風險閘門。`limpet` 未驗證規則 AUROC `0.50` 與 `jev-codex-router` 的舊政策模擬，皆說明未經本地量測的機率或模擬數字不能當作放行依據。

---

## 5. Agent 守門員與模型路由通用架構模板

結合 Jev 生態已開源之守門與路由專案（均附可追溯 GitHub `owner/repo`），提煉出可套用於本地 Coding Agent 的三段式攔截與路由流水線：

```text
[使用者任務 / Agent 迴圈]
   │
   ├─► 階段 A：前置路由與規則預篩 (Pre-Routing & Context Pruning)
   │     ├── 模型檔位路由 (0xNatoshi/jev-codex-router、gargpratyush/jev-router 模式)
   │     │     └─► 依任務特徵 Choice 選型（上線前須以現行配額實測，不直接套用舊政策模擬數字）
   │     └── 規則與 Skill 預篩 (EliaAlberti/jev-rules、Dicklesworthstone/skillranker、win4r/jev-skill-suggester)
   │           └─► 挑出當輪適用規則與技能，或搭配 Gemini Tool Retrieval (defer_loading: true)
   │
   ├─► 階段 B：工具執行前風險閘與進度守門 (PreToolUse Risk & Progress Gate)
   │     ├── 指令與工具呼叫前審核閘 (anpicasso/hermes-jev-approvals、Sraavan/tripwire、y0usaf/pi-jev、leepokai/jev-guard 模式)
   │     │     └─► 第 1 層：確定性路徑/金鑰黑名單硬攔截
   │     │     └─► 第 2 層：Noul 提供風險訊號。只有確定性授權檢查通過才可放行，灰區交人工確認，違規或檢查失敗即攔截
   │     └── 原地打轉與壓縮偵測 (AshutoshVJTI/progressgate、kunchenguid/compact-adviser、tamaratran/jev-pruner)
   │           └─► 連續無進展時觸發升級或請求介入；Bash 輸出過長時修剪或提醒壓縮
   │
   └─► 階段 C：收尾防提早收工閘門 (Anti-Premature-Exit / Belay Gate)
         └── 完工證據檢核 (valentynkit/jev-belay 主參考；noplan-inc/limpet 僅作影子模式設計參考，未驗證規則 AUROC 0.50)
               └─► Agent 宣稱「做完了」時，掃描對話紀錄是否含實際驗證指令與綠燈 stdout
               └─► 無實測證據則攔截收尾回覆，強制退回補跑驗證
```

### 5.1 三大核心守門員實作規格與參考倉庫對照

| 守門員類型 | 可追溯開源參考倉庫 (`owner/repo`) | 判斷原語與訊號拆解設計 | 通過／攔截準則（結合本機硬閘門） |
| :--- | :--- | :--- | :--- |
| **1. 工具執行前風險與指令審核閘（`PreToolUse` & Command Approval Gate）** | [`anpicasso/hermes-jev-approvals`](https://github.com/anpicasso/hermes-jev-approvals)、[`Sraavan/tripwire`](https://github.com/Sraavan/tripwire#readme)、[`y0usaf/pi-jev`](https://github.com/y0usaf/pi-jev)、[`leepokai/jev-guard`](https://github.com/leepokai/jev-guard)、[`lgy1027/jevshield`](https://github.com/lgy1027/jevshield) | 原語：工具呼叫前（`PreToolUse`）批次多題 `Noul`（如 `tripwire` 以 7 道是非題檢查破壞性操作、憑證存取、外部傳輸與範圍越界）<br>輸入：待執行之 Tool Call / CLI 字串、工作目錄、目標路徑 | 1. **先過機械靜態防線**：若觸及專案目錄外讀寫、金鑰變數、破沙盒旗標，直接攔截（`deny`）。<br>2. **次過拆解訊號分類**：模型只提供風險建議。確定性 Hook 必須驗明該操作、資源與參數均在既有授權內，且所有必要檢查通過才可回傳 `allow`。授權未明時回傳 `ask`，違規或檢查失敗時回傳 `deny`。 |
| **2. 防提早收工閘（Anti-Premature-Exit Belay Gate）** | [`valentynkit/jev-belay`](https://github.com/valentynkit/jev-belay)、[`noplan-inc/limpet`](https://github.com/noplan-inc/limpet#thresholds)（僅設計／影子模式參考） | 原語：停止事件（Stop Hook）拆解子題 `Noul`（`has_executed_test_command`、`test_exit_code_is_zero`、`output_matches_dod_claim`）<br>輸入：Agent 擬輸出的結案宣告 + 最近 N 輪 Tool Call 執行紀錄與 stdout 摘要 | 對齊全域規範「回報完成之前，要真的執行過檢查並貼出它的輸出」：<br>- 若只看結案文字極易被騙（`jev-belay` 實測僅看結案文字 AUROC 僅 0.777，結合對話紀錄達 0.976）；`limpet` 上游 `#thresholds` 公布作者自測之未驗證完工規則 AUROC 僅 0.50、含模型標註雜訊且維持影子模式，尚不可作為可靠完工證據閘。未見實際驗證腳本之退出碼 0 與 stdout 時，直接拒絕結案並要求補跑驗證。 |
| **3. 原地打轉與上下文修剪閘（Progress & Pruning Gate）** | [`AshutoshVJTI/progressgate`](https://github.com/AshutoshVJTI/progressgate)、[`kunchenguid/compact-adviser`](https://github.com/kunchenguid/compact-adviser)、[`tamaratran/jev-pruner`](https://github.com/tamaratran/jev-pruner) | 原語：`Choice`（`making_progress` / `repeating_same_error` / `oscillating_edits` / `needs_context_compaction`）<br>輸入：最近 N 輪錯誤訊息摘要、Git diff 統計與 Context 長度指標 | - （2026-12-23 更正：左列原語是本專案的組合建議，不是三個專案的實作；`compact-adviser` 只問是否完成與工作型態，`jev-pruner` 是逐段 `Noul`。）<br>- 判定為 `repeating_same_error` 或 `oscillating_edits` 時，暫停自動重試並切換至強模型覆核或向使用者報告卡點。<br>- 判定為 `needs_context_compaction` 時，提醒執行 `/compact` 或修剪冗長終端輸出。 |

---

## 6. 主流編排平台整合案例：n8n `TypeSafe AI` 節點（2026-12-08 唯讀核對）

- **事實（一手）**：[n8n 更新日誌](https://docs.n8n.io/changelog)於 `2026-09-30` 記載標題為「TypeSafe AI node for smarter workflow routing with Jev」的條目，說明可用 Jev 從非結構化資料做決策；自架與 n8n Cloud 使用者以自備 TypeSafe AI API 金鑰使用，Cloud 的 Starter／Pro 與新試用另可經 Gateway credits 使用。
- **節點性質（以整合頁為準）**：[n8n 整合頁](https://n8n.io/integrations/typesafe-ai/)寫明該節點由 TypeSafe AI 建置與維護、經 n8n 驗證，屬**驗證過的社群（夥伴）節點，不是 n8n 官方內建節點**，須從節點面板搜尋並認明驗證徽章後安裝。更新日誌本身未標明此分類，故本文件不稱之為「官方內建」。
- **操作範圍**：整合頁列出 `Evaluate`（對目前狀態回答 System One 問題）與 `Route`（依問題結果送往對應輸出）；頁面**未**列出 `Priority`、`Review`、`Confidence` 操作，筆記所述「Priority／Routing／Review／Confidence Gating」屬用法描述，不是節點操作名稱，須上線前以實際節點確認。
- **架構定位**：等於工作流內的 AI 版 `If` / `Switch`。依第 4.2 節，信心門檻之後仍須有確定性下游：高信心走自動分支，灰區分支接人工核准或 System Two 複審。本 repo 未安裝、未執行該節點，以上僅為文件與網頁唯讀核對。

---

## 7. 三段式對話輔助建議架構與 Vercel 閘道限制（來源：使用者提供之 1 張設定頁截圖，未開 App 原始碼）

```text
[訊息進入]
   ├── 無障礙元件可讀 ──▶ 純文字結構化 (from-me / from-other) ──┐
   └── 無障礙元件不可讀 ─▶ OCR 兜底（先過 screen_privacy.py） ──┼─▶ Jev 門檻判斷：要不要分析
                                                                │
                                                                ▼
                                                    回覆生成（System Two 模型 + 近 N 條本機歷史）
```

- **架構屬建議設計**：截圖顯示設定頁分為判斷、回覆、視覺（OCR）三組接口，並有會話白名單、自動分析開關、本機聊天歷史等選項。**該 App 的實際執行路由、本機 SQLite 定時清除與「截圖不存檔」行為均只是設定頁宣稱，未核對原始碼或執行紀錄**。
- **Vercel Free Tier 限制（截圖轉述）**：判斷接口指向 `https://ai-gateway.vercel.sh/typesafe`（模型 `typesafe-ai/jev`）時，測試回報 `HTTP 400`，訊息為免費層級用戶無權使用該模型；同畫面的回覆與視覺接口（`google/gemini-2.5-flash`）測試成功。這是截圖轉述，未獨立重現，也無證據證明三組測試共用同一把金鑰。**不可假設經第三方閘道的 Jev 呼叫必為免費**，UI 上「判斷免費」的說法在此情境不成立。
- **成本備選（須分開計價）**：(a) 保留 Vercel 並購買 Gateway credits；(b) TypeSafe 直連（依輸入 token 計費，見[官方模型文件](https://docs.typesafe.ai/models)）；(c) OpenRouter（另有其計費與試用條件）；(d) 本機 `JustVugg/colibri` 的 `/v1/systemone`，無 API 費用但耗本機算力，繁中準確率與 ECE 均未實測。
- **隱私護欄（本機 Windows 實作必做）**：任何本機截圖或 OCR 送往雲端視覺模型之前，須先經 `SanHsien/agent-safety-checks` 的 `tools/screen_privacy.py` 檢驗，`blocked`／`nocap` 不截、`drop_image` 就刪，避免密碼管理器或敏感視窗外送。

---

## 8. 人機協作審批閘門參考：CubeLV 交件卡三級漸進放手（來源為創辦人教學信件截圖，底層實作未查證）

```text
AI 員工到達決策點 ─▶ 交件卡 ─▶ 依「卡種」的交件設定
                              ├─ 交給我核准 ─▶ 全部進待批閱
                              ├─ 看條件     ─▶ 欄位+比法+值（如 星等 >= 4）
                              │               ├─ 符合 ─▶ 直接做
                              │               └─ 不符 ─▶ 進待批閱
                              └─ 直接做     ─▶ 自動放行並喚醒下游 Agent
```

- **可借鏡設計**：(1) 授權政策掛在**業務卡種**而非單次操作，可逆地逐步放手；(2) 待批閱按「部門 × 卡種」兩層分類；(3) 放行時可「附指示」，把一行補充直接寫入下游上下文；(4) 放寬規則時掃描既有佇列，顯示「N 張符合」並可一鍵追認存量。
- **與本文件的銜接**：「看條件」層若欄位由已驗證的 schema 固定，可**設計為不新增模型推論的確定性比對**；只有條件不足的灰區才交給 System One 信心值或人工，與第 4.2 節的確定性優先、灰區降級一致。這是本專案的設計推論：CubeLV 未公開執行路徑、延遲、成本或故障率，不能由介面推斷其實作。
- **對照本庫**：`tools/task_cli.py` 與 `agent-relay` 已有開卡、認領、結案骨架；缺少「附指示」放行與依卡種分級的條件式自動放行規則，可作為日後 `agent-relay` 派工閘門的設計參考。
