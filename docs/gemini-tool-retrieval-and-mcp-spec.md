# Gemini API Tool Retrieval 與 MCP 工具按需延遲載入架構規範

> 本文件收錄於 `docs/gemini-tool-retrieval-and-mcp-spec.md`，為任務 `T-20261122-04` 之產出成果。
> 核心目的：基於 [Gemini API Tool Retrieval 官方文件](https://aistudio.google.com/docs/tool-retrieval)、[官方快取文件](https://aistudio.google.com/docs/caching)（2026-11-22 查核；Tool Retrieval 文件於 2026-12-01 複核）與 Will 保哥（黃保翕）之社群技術評析，解構預覽版 **`v1beta` Interactions API** 專屬的 **Tool Retrieval 雙模式**——預設的**伺服器端檢索（`tool_search` + `defer_loading: true`，含遠端 MCP 延遲載入與 `total_tool_use_tokens` 搜尋額外呼叫計費邊界）**與**客戶端檢索（`execution: "client"`，由應用程式自執行檢索並每次搜尋多一次往返）**——並釐清 6 款官方支援模型、靜態載入成本反轉條件、隱式快取（Implicit Caching）規範與工具分層掛載準則。

---

## 0. 來源筆記與官方依據

- **來源筆記**：`notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md`
- **交叉參照**：
  - [`notes/2026-11-21-aiposthub-fastmcp-python-mcp-framework-eval.md`](../notes/2026-11-21-aiposthub-fastmcp-python-mcp-framework-eval.md)（FastMCP Python MCP 框架與工具治理）
  - [`notes/2026-11-20-gemini-decision-1-decisions-api-eval.md`](../notes/2026-11-20-gemini-decision-1-decisions-api-eval.md)（Gemini Decision 1 在 `When2Call` 79.9% 的邊界與前置路由分工）
  - [`docs/system-one-decision-model-landscape.md`](./system-one-decision-model-landscape.md)（System One 決策模型與 Tool Retrieval 的職責分工）
  - [`docs/model-burn-rate-routing-matrix.md`](./model-burn-rate-routing-matrix.md)（多模型選型、快取折扣與 Token 燃燒率控制）
- **官方文件查證網址（2026-11-22 核實）**：
  - [Gemini API Tool Retrieval 機制與教學](https://aistudio.google.com/docs/tool-retrieval)
  - [Tool Retrieval 支援模型清單 (`#supported-models`)](https://aistudio.google.com/docs/tool-retrieval#supported-models)
  - [Tool Retrieval 計費說明 (`#pricing`)](https://aistudio.google.com/docs/tool-retrieval#pricing)
  - [Tool Retrieval 限制說明 (`#limitations`)](https://aistudio.google.com/docs/tool-retrieval#limitations)
  - [Gemini API Caching 快取機制文件](https://aistudio.google.com/docs/caching)

---

## 1. 傳統靜態全量注入（Static Tool Loading）之設計取捨

在多工具 Agent 系統中，傳統做法是在每次 API 請求中將所有工具的完整 JSON Parameter Schema 一併傳入。當掛載的工具數量龐大且多數工具在單輪對話中不會被觸發時，容易面臨三個設計取捨（依貼文評析與官方設計背景）：

1. **未用工具 Schema 的重複輸入消耗**：
   - 每個工具的完整參數定義（含巢狀屬性、型別與說明）在每一輪請求都會計入 Input Tokens；當工具集很龐大但單輪僅使用極少數工具時，未觸發工具的 Schema 會持續佔用上下文與輸入成本。
2. **動態增減工具對前綴穩定度的影響**：
   - 若客戶端為節省 Token 而自行在每輪動態拼接不同的工具子集，會改變請求前綴，進而影響快取命中機會。
3. **候選工具過多的干擾風險**：
   - 當大量功能相近的工具 Schema 同時出現時，設計上較容易增加模型挑選工具與填入參數時的干擾（惟具體延遲與正確率差異仍取決於實際模型、工具集與查詢集，需以對照基準實測評估）。

---

## 2. Gemini API Tool Retrieval 運作機制（雙模式）與官方硬限制

Gemini API Tool Retrieval 僅支援預覽版 **`v1beta` Interactions API**，並依工具註冊表位置與延遲預算區分為**兩種檢索模式**（見[模式選擇指南](https://aistudio.google.com/docs/tool-retrieval#choosing-a-mode)，**同一請求不可混用兩種模式**）：

1. **伺服器端檢索（Server-side retrieval，預設）**：在 `tools` 加入 `{"type": "tool_search"}`（不設 `name`、`description`、`parameters`），並於預先宣告的函式或遠端 MCP Server 加上 `defer_loading: true`。初始僅提供工具名稱與摘要，由 Google 伺服器端在**單次 API 請求內**按需檢索並載入完整 Schema；適合大型已知工具庫、遠端 MCP Server 與對延遲敏感的應用。
2. **客戶端檢索（Client-side retrieval，`execution: "client"`）**：在 `tool_search` 設定 `execution: "client"`（須附 `name`、`description`，`parameters` 選填），將搜尋、排序與過濾邏輯完全委派給應用程式。候選工具**無須在初始 `tools` 陣列預先宣告**，待模型呼叫搜尋工具後，再由應用程式透過 `function_result.result` 動態注入匹配的完整函式定義；適合動態工具庫、命名空間或依使用者客製的工具。**`defer_loading` 不適用於此模式**，且**每次搜尋多一次往返（extra round trip）**。

```text
【傳統靜態全量載入 (Static tool loading，支援 generateContent / Interactions API)】
User Prompt ──► [ System Prompt + 全部工具的完整 JSON Parameter Schema ] ──► Gemini (單次模型呼叫；建議 < 20 個穩定工具)

【Gemini API Tool Retrieval — 伺服器端檢索（預設，僅限預覽版 v1beta Interactions API）】
User Prompt ──► [ System Prompt + 待命清單 (defer_loading: true，僅名稱與摘要) + {"type": "tool_search"} ]
                                              │
                      (1. 若模型依對話語意判定需檢索待命工具)
                                              ▼ (同次請求內觸發額外模型呼叫，計入 total_tool_use_tokens)
                       [ Google 伺服器端託管 tool_search 檢索 ]
                                              │
                      (2. 動態拉取命中工具之完整 Schema；無額外客戶端往返)
                                              ▼
                       [ 模型填入參數並回傳 Function Call ]

【Gemini API Tool Retrieval — 客戶端檢索（execution: "client"，僅限預覽版 v1beta Interactions API）】
User Prompt ──► [ System Prompt + client-side tool_search（無 defer_loading；無須預告候選工具） ]
                                              │
                      (Turn 1：模型呼叫應用程式定義之搜尋工具)
                                              ▼ (回傳 function_call)
                       [ 應用程式自執行搜尋、排序與過濾邏輯 ]
                                              │
                      (Turn 2：多一次網路往返，以 function_result.result 回傳匹配之完整 Schema)
                                              ▼
                       [ 模型呼叫目標工具並回傳 Function Call ]
※ 互斥規則：同一請求不可混用伺服器端與客戶端檢索；任一模式載入後的工具皆留存於該段對話後續上下文且無法卸載。
```

### 2.1 官方介面限制、支援型號、計費與快取規格表（2026-11-22 核實；2026-12-01 複核 Tool Retrieval 文件）

| 規格維度 | 官方一手規範與限制內容 | 工程實作注意事項 |
| :--- | :--- | :--- |
| **1. API 端點、預覽狀態與模式互斥** | **僅限預覽版（Preview）`v1beta` Interactions API 支援**；**傳統 `generateContent` 方法不支援**；且**伺服器端與客戶端檢索不可在同一請求中混用**（[官方限制](https://aistudio.google.com/docs/tool-retrieval#limitations)） | 既有使用 `generateContent` 的應用程式無法只加 `tool_search` 就直接使用，須先遷移至 `v1beta` Interactions API；`execution: "client"` 亦同受此端點限制。 |
| **2. 官方支援模型清單（共 6 款）** | 依 [官方支援型號表](https://aistudio.google.com/docs/tool-retrieval#supported-models)（2026-11-22），僅明確列出 6 款型號：<br>- `gemini-4-carbon`<br>- `gemini-4-neon`<br>- `gemini-4-hydrogen`<br>- `gemini-4-argon`<br>- `gemini-3.8-flash`<br>- `gemini-3.6-flash` | **嚴禁以「Gemini 3.6 以上皆支援」做版本號萬用字元推論**；路由設定必須嚴格核對這 6 個明確型號字串。 |
| **3. 延遲載入、摘要截短、遠端 MCP 與跨模式差異** | - **伺服器端檢索（預設）**：單一 `function` 或整台**遠端 MCP Server**（`mcp_server`）可設定 `defer_loading: true`（[官方說明](https://aistudio.google.com/docs/tool-retrieval#mcp)）；依[計費規則](https://aistudio.google.com/docs/tool-retrieval#pricing)，初始上下文僅計入待命工具的 `name` 與 **`short_description`（若未設定 `short_description`，則僅取 `description` 的第一句話；`short_description` 僅於 `defer_loading: true` 時有效）**。<br>- **客戶端檢索（`execution: "client"`）**：**`defer_loading` 不適用**（不可搭配使用），遠端 MCP 亦為**不適用（`Not applicable`）**，候選工具無須預先宣告，改由應用程式於 `function_result.result` 動態回傳完整函式定義。 | 伺服器端待命工具的名稱與單句摘要仍會隨工具數累加進入初始請求（非恆定常數）；且無論採何種檢索模式，依[官方限制](https://aistudio.google.com/docs/tool-retrieval#limitations)，**已被載入的工具 Schema 會保留在該段對話後續回合中且無法卸載**。 |
| **4. 計費模型、往返延遲與成本反轉邊界** | 依 [官方計費說明](https://aistudio.google.com/docs/tool-retrieval#pricing) 與[模式選擇表](https://aistudio.google.com/docs/tool-retrieval#choosing-a-mode)：<br>1. 兩種模式均無獨立檢索服務費，按標準 Input / Cached / Output 費率計價。<br>2. **僅限伺服器端檢索**：每次伺服器端搜尋會在請求內部**觸發一次額外模型呼叫**，搜尋時的完整對話上下文與載入之 Schema Token 會計入 `total_tool_use_tokens` 並按 Input 費率計價（搜尋在單次請求完成，無額外網路往返）。<br>3. **客戶端檢索（`execution: "client"`）**：搜尋於應用程式端執行，不觸發伺服器端內部搜尋額外模型呼叫，但**每次搜尋多一次網路往返（one extra round trip per search）**，由應用程式在下一次請求的 `function_result.result` 回傳匹配的函式宣告。 | **並非「掛載工具越多就必然越省」**。官方明確提示：若工具集較小、或對話上下文很長且每輪頻繁觸發搜尋，**傳統靜態載入反而可能更便宜**；對延遲敏感的應用建議採伺服器端檢索（單次 API 呼叫完成）。 |
| **5. 快取機制（僅隱式快取）** | 依 [官方快取文件](https://aistudio.google.com/docs/caching?generate-content=true) 與 [Tool Retrieval 計費說明](https://aistudio.google.com/docs/tool-retrieval#pricing)，**Interactions API 不支援顯式快取（Explicit Caching），僅相容隱式快取（Implicit Caching）**（註：即使在 `generateContent` 下，顯式快取亦僅適用於支援它的 Gemini 3 / 2.5 模型，**Gemini 4 模型同樣僅支援隱式快取**）。檢索載入的 Schema 採對話內附加而不改動提示前綴，但延後過多工具可能縮短初始提示、使中等提示低於最低可快取門檻。 | 隱式快取需滿足最低 Token 長度門檻與自動命中條件；前綴穩定不代表保證命中或保證低延遲，實務上必須檢查 API 回應的 `usage.total_cached_tokens` 確認實際快取效益。 |

---

## 3. 多工具與 MCP Server 整合之損益評估與分層架構

結合官方計費模型（伺服器端 `total_tool_use_tokens` 額外呼叫成本 vs. 客戶端額外往返成本）與端點／模式互斥限制，在 `v1beta` Interactions API 下整合大量工具與 MCP Server 時，應依工具註冊表特性選擇對應路徑：

```text
[Interactions API 工具箱配置與分流架構（伺服器端與客戶端模式不可同請求混用）]
  ├── 路徑 A：已知大型工具庫 / 遠端 MCP Server / 延遲敏感 ──► 採用「伺服器端檢索（預設）」
  │     ├── Tier 0：高頻核心工具 (Static Loading / 不設 defer_loading)
  │     │     └── 條件：幾乎每輪對話都會用到的基礎工具（勿將 system instructions 點名的工具延後）
  │     │     └── 理由：直接靜態載入可省去伺服器端 tool_search 的額外模型呼叫與長上下文計入 total_tool_use_tokens
  │     │
  │     ├── Tier 1：低頻大型工具集與遠端 MCP Server (Server-Side Deferred Standby / defer_loading: true)
  │     │     └── 條件：工具數量龐大、Schema 複雜，但單輪觸發機率低的外掛或遠端 MCP 工具集
  │     │     └── 機制：搭配 {"type": "tool_search"} 與 defer_loading: true，平時不載入完整 Schema
  │     │
  │     └── Tier 2：高危與外部未信任 MCP 隔離閘 (Zero-Trust Security Gate)
  │           └── 結合 Decisions API / Jev 前置審核與本地沙盒白名單，禁止未審批自動執行
  │
  └── 路徑 B：動態工具庫 / 命名空間 / 依使用者客製工具 ──► 改採「客戶端檢索（execution: "client"）」
        └── 條件：工具清單無法在初始 tools 陣列預先固定、且可接受每次搜尋多一次往返
        └── 限制：不設 defer_loading、不適用遠端 MCP 延後載入；須自寫搜尋與過濾邏輯，仍須通過 Tier 2 安全審核閘門
```

### 3.1 開發與配置四大設計準則

1. **依檢索模式區分「工具使用頻率」與「新搜尋觸發頻率」（Cost Break-Even Check）**：
   - 依 [官方限制說明](https://aistudio.google.com/docs/tool-retrieval#limitations)，**已載入的工具會留在該段對話後續上下文中，且無法卸載**。**本文件推論（尚未實測）**：因已載入的 Schema 仍留在上下文內，同一對話後續再次呼叫同一個工具時通常不必為了該工具再搜尋。
   - **伺服器端檢索（預設）**：基於上述推論，**「工具使用頻率」未必等於「新搜尋觸發頻率」**（仍待實測驗證），不宜未經實測就將高頻呼叫一概視為每輪重複搜尋計費。設靜態全量 Schema 為 $S_{\text{full}}$、待命短摘要為 $S_{\text{stub}}$、觸發新搜尋時的對話上下文為 $C$：每次**新觸發**伺服器端搜尋會在請求內產生約 $C + S_{\text{loaded}}$ 的 `total_tool_use_tokens`。對於幾乎每段新對話都會用到的核心工具（或系統指令直接點名的工具），維持靜態載入（不設 `defer_loading`）可省去首次搜尋的額外模型呼叫；而對於單次對話中極少動用的大型外掛或遠端 MCP 工具集，則設定 `defer_loading: true`，並依實際 `usage.total_tool_use_tokens` 數據評估成本。
   - **客戶端檢索（`execution: "client"`）**：不適用 `defer_loading` 與伺服器端 `total_tool_use_tokens` 內部搜尋呼叫，但**每次觸發搜尋會多一次網路往返**，由應用程式在下一次請求的 `function_result.result` 回傳匹配的函式宣告（官方亦指出已載入工具會留在該段對話後續上下文中且無法卸載）。應評估額外往返延遲與動態注入帶來的上下文縮減是否划算，並留意不可在同一請求混用兩種模式。
2. **依檢索模式優化工具描述與搜尋回傳格式**：
   - **伺服器端檢索（`defer_loading: true`）**：依 [官方計費與機制說明](https://aistudio.google.com/docs/tool-retrieval#pricing)，在待命階段，系統初始僅計入並檢索工具的 `name` 與 **`short_description`；若未提供 `short_description`，則僅截取 `description` 的第一句話**（`short_description` 僅於 `defer_loading: true` 時有效）。務必明確填寫 `short_description`（或將「核心動作 + 領域實體 + 適用條件」濃縮在 `description` 第一句內）；依[官方最佳實踐](https://aistudio.google.com/docs/tool-retrieval#best-practices)，名稱相似的工具應以服務名作前綴（例如 `billing_get_customer` 與 `crm_get_customer`），並於 `short_description` 開頭標明該服務名稱。
   - **客戶端檢索（`execution: "client"`）**：依 [官方最佳實踐](https://aistudio.google.com/docs/tool-retrieval#best-practices)，應在 `tool_search` 的 `description` 列出可搜尋的命名空間，`function_result.result` 須回傳函式定義物件陣列（而非 JSON 字串），若搜尋無結果應回傳列出可用分類的簡短訊息。
3. **監控 `total_tool_use_tokens`、`total_cached_tokens` 與往返延遲**：
   - 在生產環境或基準測試中，不可僅憑理論推算宣稱省費或加速；伺服器端檢索必須記錄 API 回應的 `usage.total_tool_use_tokens`（評估內部搜尋模型呼叫開銷）與 `usage.total_cached_tokens`（確認隱式快取是否命中，並留意延後過多工具可能使提示低於可快取門檻），客戶端檢索則另須量測每次搜尋的額外網路往返延遲。
4. **MCP 與動態載入工具之安全零信任防線不豁免**：
   - 無論是伺服器端 `tool_search` 載入遠端 MCP 工具或客戶端 `execution: "client"` 動態注入函式，**按需載入僅管理 Schema 可見性，不代表該工具已獲安全授權**。所有第三方 MCP Server 或外部工具在接入前仍須通過本機靜態安全檢驗（`verify_agent_skill_pack_safety.py --pack`），且涉及外部寫入或高危操作之呼叫仍須遵守沙盒邊界與審批閘門。
