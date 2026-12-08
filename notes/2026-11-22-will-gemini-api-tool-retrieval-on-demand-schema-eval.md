---
id: "2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval"
title: "社群技術評析：Will 保哥評釋 Gemini API Tool Retrieval——按需動態載入工具 Schema、Interactions API 限制與計費／快取邊界核實"
source_url: "https://www.facebook.com/share/19pihZf2MT/"
source_platform: "facebook.com (Will 保哥的技術交流中心)"
author: "Will 保哥 (黃保翕)"
analyzed_at: "2026-11-22"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-pro@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; claude/opus-5.5@e7344aab-d6b6-4fcb-961e-1304a5af6031; antigravity/gemini-4-argon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; codex/gpt-6.1-sol@01a2125a-4d1e-73b1-86ee-52ace903a7f4; antigravity/gemini-4-hydrogen-tiered-high@5c652a45-969e-40af-a73b-4f897dc7957d; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_images: 1
source_replies: 0
source_reviewed_at: "2026-11-25"
source_review_note: "full 與 1 張連結預覽卡、0 則留言依 2026-11-30 Chrome audit 報告（2026-11-30-10-audit-claude.md）維持，本次未重新開啟 Facebook 原貼文；本次於 2026-12-01 直接重讀官方 Tool Retrieval 文件（https://aistudio.google.com/docs/tool-retrieval）並依審查報告修正預覽狀態歸類、伺服器端／客戶端檢索模式區分與第 3 節第 2 點敘述。"
status: done
cluster: 3
cluster_role: "Gemini工具檢索"
short_title: "Gemini工具按需檢索評估"
tags:
  - gemini-api
  - tool-retrieval
  - tool-calling
  - mcp
  - prefix-caching
  - agent-architecture
  - google-ai-studio
---

# 社群技術評析：Will 保哥評釋 Gemini API Tool Retrieval——按需動態載入工具 Schema、Interactions API 限制與計費／快取邊界核實

- **來源文章**：[Will 保哥的技術交流中心 Facebook 貼文](https://www.facebook.com/share/19pihZf2MT/)（規範網址：`https://www.facebook.com/will.fans/posts/1606150151539068/`，發布於 `2026-11-20T16:05:40+08:00`，依貼文頁面資料 `creation_time=1795161940` 與時間戳懸停提示「2026年11月20日 星期五下午4:05」核實）
- **官方參考源**：[Google AI Studio on X: "Introducing Tool Retrieval in the Gemini API"](https://x.com/GoogleAIStudio/status/2123489911684866251)、[Gemini API Tool Retrieval 官方文件](https://aistudio.google.com/docs/tool-retrieval)（2026-11-22 查核；2026-12-01 重讀複核）、[Gemini API Caching 官方文件](https://aistudio.google.com/docs/caching)（2026-11-22 查核）
- **發布平台 / 作者**：`facebook.com` / `Will 保哥 (黃保翕)`（姓名依[多奇數位講師介紹](https://www.duotify.com/Training/Detail/32)核實）
- **分析日期**：`2026-11-22`
- **當前狀態**：`🔴 待辦 (Pending)`
- **相關交叉參照**：
  - [`notes/2026-11-21-aiposthub-fastmcp-python-mcp-framework-eval.md`](./2026-11-21-aiposthub-fastmcp-python-mcp-framework-eval.md)（FastMCP 框架與 MCP 工具鏈治理）
  - [`notes/2026-11-20-antigravity-gemini4-neon-12-prompts-eval.md`](./2026-11-20-antigravity-gemini4-neon-12-prompts-eval.md)（Gemini 4 Neon 與 Antigravity SWE-Sweep Harness）
  - [`notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md`](./2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md)（Google AI Studio 與 Antigravity 生態）
  - [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md)（跨模型與 Token 消耗路由矩陣）

---

## 0. 原始資料盤點（貼文轉述重點與官方一手文件對照核實）

微軟 MVP 與技術教育者 Will 保哥（黃保翕）於 2026-11-20 針對 Google AI Studio 釋出的預覽功能「Gemini API Tool Retrieval」發表技術評析。以下逐點列出貼文觀點（二手評析）並對照 Google 官方文件（一手來源，2026-11-22 查核；Tool Retrieval 文件於 2026-12-01 複核）補齊介面、檢索模式、計費、快取與型號限制：

- **隨文附圖**：1 張：X 文章連結預覽卡（Google AI Studio 主視覺橫幅），不是作者另行上傳的圖片。依 [2026-11-30 Chrome audit 報告](../reviews/reports/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval/2026-11-30-10-audit-claude.md) 與先前（2026-11-25）直連 [X 公開原圖](https://pbs.twimg.com/media/HXgZfNKW4AIwKHG?format=jpg&name=orig) 之確認紀錄；本次未重新開啟 Facebook 與 X 頁面。
- **留言計數**：依同份 [2026-11-30 Chrome audit 報告](../reviews/reports/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval/2026-11-30-10-audit-claude.md)，貼文計數 0、讀到 0，頁面顯示尚無留言；本次未自行重讀 Facebook。
- **本次修正影響**：依 2026-11-30 強模型覆核報告（[2026-11-30-10-audit-claude.md](../reviews/reports/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval/2026-11-30-10-audit-claude.md)）與 2026-12-01 重讀官方 Tool Retrieval 文件修正三處：(1) 釐清貼文已提及預覽階段，貼文未提的官方硬限制為僅限 `v1beta` Interactions API 與不支援 `generateContent`；(2) 將既有 Tool Retrieval 敘述、流程圖、比較表與任務說明限定為預設的「伺服器端檢索（server-side retrieval）」，並補上「客戶端檢索（`execution: "client"`）」模式、差異與互斥限制（`defer_loading` 與 `total_tool_use_tokens` 額外模型呼叫計費僅適用伺服器端檢索），同步更新產出檔 `docs/gemini-tool-retrieval-and-mcp-spec.md`；(3) 刪除第 3 節第 2 點無出處的「目前多數既有 Gemini SDK 串接仍基於 `generateContent`」，改為條件假設句。任務 `T-20261122-04` 維持未勾選待驗收。
- **貼文重點與官方規格核實**：
  1. **解決傳統 Tool Calling 痛點（貼文觀點）**：貼文指出當 Agent 掛載大量工具時，每次請求全量傳遞完整參數 Schema 會帶來三大問題——Token 消耗加快、推論延遲增加、候選工具過多使模型容易挑錯。
  2. **待命區（Standby Pool）設計與摘要截短規則（僅適用伺服器端檢索模式）**：在預設的**伺服器端檢索**下，透過於預先宣告的工具定義加上 `defer_loading: true`，初始請求暫不載入完整參數 Schema（`defer_loading: true` 出自 [官方文件](https://aistudio.google.com/docs/tool-retrieval) 與官方 X 文章，貼文僅提及 `tool_search`；依 [官方限制說明](https://aistudio.google.com/docs/tool-retrieval#limitations)，**`defer_loading` 僅適用於伺服器端檢索，客戶端檢索不支援此欄位且無須預先宣告候選工具**）。**官方截短規則（[`#pricing`](https://aistudio.google.com/docs/tool-retrieval#pricing)）**：伺服器端延後載入工具在初始請求僅向模型提供並計入名稱（`name`）與 **`short_description`；若未設定 `short_description`，則僅擷取 `description` 的第一句話**（並非將整段完整 `description` 都放進初始上下文；`short_description` 亦僅於 `defer_loading: true` 時有效）。
  3. **按需即時加載與 API 端點硬限制（`v1beta` Interactions API 限定）**：貼文描述的是預設的**伺服器端檢索**流程——當模型判定需要特定工具時，由伺服器端透過 `tool_search` 動態檢索並載入完整參數定義（另有下述由應用程式自行搜尋的客戶端檢索模式）。貼文第一句已提到此功能目前處於**預覽（Preview）階段**；**貼文未提的官方硬限制**（見 [官方限制說明](https://aistudio.google.com/docs/tool-retrieval#limitations)）則是：**僅限 `v1beta` 的 `Interactions API` 支援，傳統的 `generateContent` 方法並不支援**，既有基於 `generateContent` 的程式碼無法僅靠加一個 `tool_search` 參數直接套用。
  4. **兩種檢索模式：伺服器端檢索（預設）與客戶端檢索（`execution: "client"`）**：依 [官方模式選擇指南](https://aistudio.google.com/docs/tool-retrieval#choosing-a-mode) 與 [官方限制說明](https://aistudio.google.com/docs/tool-retrieval#limitations)，Tool Retrieval 支援兩種模式，且**同一請求不能混用伺服器端與客戶端檢索**：
     - **伺服器端檢索（Server-side retrieval，預設）**：在 `tools` 加入 `{"type": "tool_search"}`（不設 `name`/`description`/`parameters`）並於待命工具或遠端 MCP Server 加上 `defer_loading: true`，由 Google 伺服器端在**單次 API 請求內**完成搜尋與載入完整 Schema，開發者不需自寫檢索程式碼，適合大型已知工具庫、遠端 MCP Server 與延遲敏感應用。
     - **客戶端檢索（Client-side retrieval，`execution: "client"`）**：在 `tool_search` 設定 `execution: "client"`（須附 `name`、`description`，`parameters` 選填），將搜尋、排序與過濾邏輯委派給應用程式；候選工具**無須在初始 `tools` 陣列預先宣告**，待模型呼叫該搜尋工具後，再由應用程式透過 `function_result.result` 動態回傳匹配的完整函式定義，適合動態工具庫、命名空間或依使用者客製的工具。代價是**每次搜尋多一次網路往返（extra round trip）**，且不可使用 `defer_loading`。
  5. **遠端 MCP 工具集整批延遲載入（僅適用伺服器端檢索）**：依 [官方 MCP 說明](https://aistudio.google.com/docs/tool-retrieval#mcp) 與模式比較表，在**伺服器端檢索**模式下，支援將遠端 Model Context Protocol (MCP) Server 的 `mcp_server` 項目整批設定 `defer_loading: true` 搭配伺服器端 `tool_search` 按需載入；**客戶端檢索不適用遠端 MCP 延遲載入（`Not applicable`）**。
  6. **快取機制邊界（僅支援隱式快取 Implicit Caching）**：貼文稱「也相容 prefix caching，快取不會被破壞」。依 [官方快取文件](https://aistudio.google.com/docs/caching) 與 [Tool Retrieval 計費說明](https://aistudio.google.com/docs/tool-retrieval#pricing)，**Interactions API 目前不支援顯式快取（Explicit Context Caching），僅相容隱式快取（Implicit Caching）**；檢索載入的 Schema 會接續於對話中而不改動提示前綴，因此達最低可快取長度門檻時隱式快取仍可運作（但伺服器端延後過多工具可能縮短初始提示、使中等長度提示低於門檻），保持前綴穩定不等於保證命中、折扣或低延遲，實際是否命中須由回應的 `usage.total_cached_tokens` 確認。
  7. **計費結構與成本反轉邊界（伺服器端搜尋會產生額外模型呼叫）**：貼文寫「計費方式沒有額外收費」與「工具越多，省得越明顯」。依 [官方計費說明](https://aistudio.google.com/docs/tool-retrieval#pricing)，兩種檢索模式皆沒有獨立的檢索服務費（均按標準 Input / Cached / Output 費率計價）。在**伺服器端檢索**下，**每次伺服器端搜尋會在該次請求內部觸發一次額外的模型呼叫，且搜尋時傳入的完整對話上下文與載入之 Schema Token 會計入 `total_tool_use_tokens` 並按輸入費率計費**；官方明確指出：當工具數量較少、或對話上下文很長且每輪頻繁觸發搜尋時，**傳統靜態全量載入反而可能比 Tool Retrieval 更便宜**，並非工具越多就必然越省。而在**客戶端檢索（`execution: "client"`）**下，搜尋由應用程式自行執行、不適用 `defer_loading` 與上述伺服器端內部搜尋額外呼叫，但每次搜尋多一次往返請求，由應用程式在下一次請求的 `function_result.result` 回傳匹配的函式宣告。
  8. **支援模型精確清單（官方列舉 6 款型號）**：貼文與官方 X 推文概括寫「支援 Gemini 3.6 以上、包含所有 Gemini 4 模型」；但依 [官方支援型號清單](https://aistudio.google.com/docs/tool-retrieval#supported-models)（2026-11-22 查核），官方採明確型號列舉，目前僅列出 6 款：**`gemini-4-carbon`、`gemini-4-neon`、`gemini-4-hydrogen`、`gemini-4-argon`、`gemini-3.8-flash`、`gemini-3.6-flash`**，不能推論任何版本號較新的模型皆自動支援。

---

## 2. 架構機理對比：傳統靜態載入 vs. Gemini API Tool Retrieval（雙模式）

```text
【傳統靜態全量載入 (Static tool loading，可用於 generateContent / Interactions API)】
User Query ──► [ System Prompt + 全部工具的完整 Parameter Schema ] ──► Gemini (單次模型呼叫)
                 └── 特性：每輪固定傳送全量 Schema；無額外搜尋呼叫或往返，適合少於 20 個穩定工具

【Gemini API Tool Retrieval — 伺服器端檢索（預設，僅限預覽版 v1beta Interactions API）】
User Query ──► [ System Prompt + 待命工具清單 (defer_loading: true，僅名稱與摘要) + {"type": "tool_search"} ] ──► Gemini
                                              │
                      (若語意判定需查工具)     ▼ (同次請求內觸發額外模型呼叫，計入 total_tool_use_tokens)
                               [ Google 伺服器端託管 tool_search ]
                                              │
                                              ▼ (拉取命中工具之完整 Schema；無額外客戶端往返)
                                     [ 執行 Function Calling ]

【Gemini API Tool Retrieval — 客戶端檢索（execution: "client"，僅限預覽版 v1beta Interactions API）】
User Query ──► [ System Prompt + client-side tool_search（無 defer_loading；無須預告候選工具） ] ──► Gemini
                                              │
                      (Turn 1：呼叫搜尋工具)   ▼ (回傳 function_call)
                       [ 應用程式自執行搜尋、排序與過濾邏輯 ]
                                              │
                      (Turn 2：多一次網路往返) ▼ (透過 function_result.result 注入匹配之完整 Schema)
                                     [ Gemini 呼叫目標工具 ]
※ 限制：同一請求不可混用伺服器端與客戶端檢索；任一模式載入後的工具皆會留在該段對話後續上下文中（無法卸載）。
```

| 比較維度 | 傳統靜態全量載入 | 伺服器端檢索（預設，`v1beta` Interactions API） | 客戶端檢索（`execution: "client"`，`v1beta` Interactions API） |
| :--- | :--- | :--- | :--- |
| **支援 API 端點** | `generateContent` 與 `Interactions API` 皆支援 | **僅限 `v1beta` Interactions API（預覽版）**，`generateContent` 不支援 | **僅限 `v1beta` Interactions API（預覽版）**，`generateContent` 不支援；**不可與伺服器端模式同請求混用** |
| **工具宣告與初始 Context 負擔** | 初始即傳送全部工具完整 Schema，隨工具數與複雜度線性增加 | 需預先宣告並標記 `defer_loading: true`；初始僅含工具 `name` 與 **`short_description`（未設定時僅取 `description` 第一句）**，總量仍隨待命工具數線性增加 | **無須在初始 `tools` 陣列預先宣告候選工具**；初始僅含 `client` 版 `tool_search` 定義，**不適用 `defer_loading` 與 `short_description`** |
| **呼叫次數與往返延遲** | 單輪無須額外檢索呼叫或網路往返，但初始預填充 Token 較多（官方建議少於 20 個穩定工具） | 搜尋在**單次 API 請求內**完成，無額外客戶端往返（官方建議用於延遲敏感應用）；但**觸發搜尋會在請求內增加一次伺服器端搜尋模型呼叫**（端到端延遲尚無公開基準實測） | **每次搜尋多一次 API 請求往返（One extra round trip per search）**，由應用程式執行查詢後再回傳結果（端到端延遲尚待基準實測） |
| **工具選擇與搜尋實作** | 無搜尋程式；模型直接從全量 Schema 中挑選（貼文指出工具極多時易受干擾） | 無須自寫檢索程式；由 Google 伺服器端自動搜尋並載入候選 Schema（準確率尚待基準實測） | **需由應用程式自寫搜尋、排序與過濾邏輯**，透過 `function_result.result` 動態注入 Schema；適合動態工具庫、命名空間或個人化工具 |
| **遠端 MCP 支援度** | 需將所有啟用的 MCP 工具完整 Schema 放入請求 | 支援將遠端 MCP Server（`mcp_server`）整批標記 `defer_loading: true` 按需載入 | **不適用（官方文件標示 `Not applicable`）** |
| **快取支援（Caching）** | `generateContent` 支援隱式快取，並於**支援顯式快取的 Gemini 3 / 2.5 模型**支援顯式快取（**Gemini 4 不支援顯式快取**，見[官方快取文件](https://aistudio.google.com/docs/caching?generate-content=true)） | Interactions API **不支援顯式快取，僅相容隱式快取**；載入的 Schema 接續於對話中不改動前綴，但延後過多工具可能使中等提示低於最低可快取門檻（須視 `usage.total_cached_tokens` 確認） | Interactions API **不支援顯式快取，僅相容隱式快取**（須視長度門檻與 `usage.total_cached_tokens` 確認是否命中） |
| **計費與成本結構** | 按單次請求之全量 Input / Output Token 計費 | 無獨立檢索服務費；**每次伺服器端搜尋會在請求內觸發額外模型呼叫，將完整上下文與載入之 Schema 計入 `total_tool_use_tokens` 按輸入費率計費**；小工具庫或長上下文每輪搜尋時靜態載入可能更省 | 無獨立檢索服務費，按標準 Input / Cached / Output 費率計費（不適用 `defer_loading` 與伺服器端內部搜尋額外呼叫，但每次搜尋多一次往返請求，由應用程式在下一次請求的 `function_result.result` 回傳匹配的函式宣告） |

---

## 3. 對多代理架構與本機 Agent 治理之實務啟發

1. **工具載入需區分「使用頻率」與「新搜尋觸發頻率」（已載入工具跨輪保留）**：
   在預設的**伺服器端檢索**模式下，Tool Retrieval 提供了平台端託管的 `defer_loading` 機制，且每次伺服器端搜尋會在請求內產生包含完整上下文與載入 Schema 的額外模型呼叫（`total_tool_use_tokens`）。依[官方限制說明](https://aistudio.google.com/docs/tool-retrieval#limitations)，**已載入的工具會留在該段對話後續上下文中，且無法卸載**。**本筆記推論（尚未實測）**：因已載入的 Schema 仍留在上下文中，同一對話後續再次呼叫同一個工具時通常不必為了該工具再搜尋；據此推論，「工具使用頻率」未必等於「新搜尋頻率」，較不宜未經實測就將高頻呼叫一概視為每輪重複搜尋計費。工程上若採伺服器端檢索，建議將幾乎每段對話必用的核心工具維持靜態載入（不設 `defer_loading`，省去首次搜尋呼叫），將低頻龐大外掛／遠端 MCP 工具設為 `defer_loading: true`，並依實際對話的 `usage.total_tool_use_tokens` 評估成本；若需要動態或依使用者隔離的工具註冊表且可接受每次搜尋多一次往返，則評估改採客戶端檢索（`execution: "client"`，注意同一請求不可混用兩種模式）。
2. **遷移評估須認明 `Interactions API` 端點限制**：
   若既有串接使用 `generateContent`，導入官方 Tool Retrieval 前必須先評估遷移至 `v1beta` Interactions API 及放棄顯式快取（改依賴隱式快取）的架構成本（因 `generateContent` 不支援任何模式的 Tool Retrieval）。

---

## 4. 行動清單（Action Items）

- [x] **`T-20261122-04`**｜**[優先級：中]** 評估 Gemini API Tool Retrieval（`v1beta` Interactions API、伺服器端 `defer_loading`／客戶端 `execution: "client"` 雙模式、計費與隱式快取邊界）在多工具 Agent 之整合規範，並納入 `docs/gemini-tool-retrieval-and-mcp-spec.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\gemini-tool-retrieval-and-mcp-spec.md`（收錄於集群 3）
  - **執行步驟**：
    1. 梳理傳統靜態全量傳遞 Schema 與 Gemini API Tool Retrieval（區分預設伺服器端檢索 `defer_loading: true` + `tool_search` 與客戶端檢索 `execution: "client"`，以及同一請求不可混用兩模式、`defer_loading` 僅限伺服器端等限制）的架構差異，明列預覽版 `v1beta` Interactions API 限制（`generateContent` 不支援）與官方支援的 6 款模型型號清單。
    2. 根據官方計費與快取文件，完整說明伺服器端搜尋的 `total_tool_use_tokens` 額外模型呼叫成本（含靜態載入反而更便宜的反轉條件）、客戶端檢索的額外往返成本，以及 Interactions API 僅支援隱式快取（需查核 `usage.total_cached_tokens`）的邊界。
    3. 整合遠端 MCP Server 按需延遲載入（僅適用伺服器端檢索）與冷熱工具分層架構，產出規格文件。
  - **驗收標準（DoD）**：產出 `docs/gemini-tool-retrieval-and-mcp-spec.md`，完整涵蓋 `v1beta` Interactions API 限制、伺服器端／客戶端雙檢索模式差異與互斥限制、官方 6 款支援型號、伺服器端 `total_tool_use_tokens` 計費損益邊界與隱式快取規範，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/gemini-tool-retrieval-and-mcp-spec.md；對照官方 tool-retrieval 文件 2026-12-08 唯讀檢閱；未實測（無 API 呼叫）
