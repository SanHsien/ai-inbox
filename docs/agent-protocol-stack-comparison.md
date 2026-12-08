# Agent 協議分層對照：MCP／A2A／UCP／ACP／AP2／TAP／PAP（Poppy）

- 建立日期：`2026-12-08`；對應任務：`T-20261206-07`（來源筆記 [`notes/2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval.md`](../notes/2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval.md)）
- 性質：唯讀的協議比較與選型參考，不涉及任何商務金流實作。
- 查證原則：每項事實附官方一手出處；官方頁面沒寫的標「**未查證**」，不用推測補齊。「層級定位」欄是本文件自行整理的分類，不是任何官方定義。
- 查證日期：`2026-12-08`（協議皆在演進中，引用前請回看出處）。

---

## 1. 重要消歧：兩個同名的 `ACP`

| 項目 | Agentic Commerce Protocol（商務） | Agent Client Protocol（編輯器） |
|---|---|---|
| 解決的問題 | 買家、其 AI Agent 與商家完成購買的共通介面 | 程式碼編輯器／IDE 與 coding agent 之間的通訊 |
| 維護者 | OpenAI 與 Stripe 為 Founding Maintainers，共同治理規格；專案稱未來朝中立基金會託管發展 | 官方介紹頁**未說明**創建者（**未查證**） |
| 技術形態 | OpenAPI（HTTP API）、JSON Schema；含 Checkout API 與 Delegate Payment 規格；日期快照版本，最新穩定版 `2026-04-17`；Apache 2.0；狀態 Beta | 本地 Agent 作為編輯器子行程，以 JSON-RPC over stdio 通訊；遠端 Agent 走 HTTP 或 WebSocket（遠端支援仍在進行中）；沿用部分 MCP 的 JSON 資料表示 |
| 出處 | <https://github.com/agentic-commerce-protocol/agentic-commerce-protocol> | <https://agentclientprotocol.com/overview/introduction> |

寫作約定：本庫文件提到 `ACP` 時一律帶全名或前綴，例如「Agentic Commerce Protocol (ACP)」、「Agent Client Protocol (ACP)」；筆記 `2026-12-02` 的 Antigravity ToS 討論指的是後者。

---

## 2. 七個協議對照表

層級定位為本文件整理，用「這個協議在解決哪一段問題」分類。

| 協議 | 層級定位（整理） | 主導／維護方（官方頁所載） | 官方頁所載的底層標準 | 適用邊界 |
|---|---|---|---|---|
| **MCP** Model Context Protocol | Agent 連到外部系統（資料、工具、工作流） | 官方文件未寫主導方；Anthropic 於 2025-12-09 宣布將 MCP 捐給 Agentic AI Foundation（Linux Foundation 旗下 directed fund），治理上維護者仍透過 SEP 流程決策 | 官方介紹頁未列底層標準（JSON-RPC 等**未查證**） | 工具／資料接入；不管跨 Agent 協作、身分或支付 |
| **A2A** Agent2Agent | Agent 對 Agent 的發現與協作 | 官方頁未寫創建者；Google 於 2025-06 將其捐給 Linux Foundation（媒體報導）；官方頁稱屬 Linux Foundation 中立治理並已加入 Agentic AI Foundation（AAIF） | 官方首頁未列傳輸標準（**未查證**）；Apache 2.0 | 跨框架 Agent 互通；官方稱與 MCP 互補：「MCP 連工具、A2A 連其他 Agent」 |
| **UCP** Universal Commerce Protocol | 商務全流程（探索、購物車、身分連結、結帳、訂單） | 官方頁列 Google、Shopify、Etsy、Wayfair、Target、Walmart、Amazon、Microsoft、Meta、Salesforce、Stripe 等為共同開發者；**未說明誰主導**，也未描述正式治理機構 | REST 與 JSON-RPC 傳輸；支援 A2A、MCP；以 AP2 處理支付；OAuth 2.0 做帳號連結；Apache 2.0 | 購物與訂單；Poppy 公告自述 UCP 專注購物，PAP 是互補 |
| **ACP**（Agentic Commerce Protocol） | 買家／Agent／商家的結帳與委派付款介面 | OpenAI 與 Stripe（見第 1 節） | OpenAPI、JSON Schema | 結帳與付款委派；Beta |
| **AP2** Agent Payments Protocol | 支付授權的可驗證紀錄 | 官方 repo 位於 `google-agentic-commerce` 組織，**頁面未明寫創建者**；文件頁連到 Google 部落格與 FIDO Alliance 捐贈（細節**未查證**） | 以「可驗證數位憑證（VDC）」為基礎：Checkout Mandate（交給商家）與 Payment Mandate（交給憑證提供者、網路與商家支付處理方），可為 open 或 closed，串成稽核軌跡；文件稱其為 A2A 與 MCP 的非專有開放延伸 | 支付授權與稽核；不含商品探索 |
| **TAP** Trusted Agent Protocol | Agent 身分／信任（讓商家辨別合法 Agent 與匿名 bot） | Visa | 官方 repo 的 CDN Proxy 元件實作 RFC 9421（HTTP Message Signatures）；Visa 新聞稿稱建立在 HTTP Message Signature 並與 Web Bot Auth 對齊（repo 頁本身未提 Web Bot Auth） | 簽章帶時間戳、session ID、金鑰與演算法識別以防重放；簽章綁定商家網域與操作（瀏覽或付款）；repo 為範例實作，頁面無 release |
| **PAP**（Poppy 草案） | 個人 Agent 與企業之間的發現、身分、授權與跨通道會話 | Meta 與 Sierra 共同開發，並有產業夥伴；官方稱為開放標準（Sierra 公告） | OAuth、JWT、HTTPS、OpenAPI、MCP | 任意任務類型（不限購物）；2026-10-09 為 draft，見第 3 節 |

### 2.1 分層示意（本文件整理，非官方定義）

```text
個人 AI Agent
   │
   ├─ 信任／身分／授權：TAP（簽章辨識 Agent）、PAP（發現＋OAuth 授權＋跨通道會話）
   ├─ 工具與協作　　　：MCP（Agent→工具）、A2A（Agent→Agent）
   ├─ 商務流程　　　　：UCP（探索到訂單）、Agentic Commerce Protocol（結帳）
   └─ 支付授權　　　　：AP2（Mandate／可驗證憑證）
編輯器側另有：Agent Client Protocol（編輯器 ↔ coding agent，與上列商務協議無關）
```

層與層之間有重疊（例如 UCP 自述支援 MCP、A2A、AP2；AP2 自述是 A2A／MCP 的延伸），所以這張圖是「主要職責」而非互斥分類。

---

## 3. PAP（Poppy）詳述

### 3.1 時間線與狀態

| 日期 | 事件 | 出處 |
|---|---|---|
| 2026-10-06 | Sierra 發布〈Introducing Personal Agent Protocol〉，作者 Bret Taylor、Clay Bavor；Meta 與 Sierra 共同開發；稱「open for anyone to implement」。公告提及計畫中的擴充：更細的權限、推播通知（如航班延誤）、不外洩卡號的付款 | <https://sierra.ai/uk/blog/introducing-personal-agent-protocol> |
| 2026-10-09 | Sierra 發布 Poppy 草案（官方用語為 "known as Poppy"，即「又稱 Poppy」，非代號），並公布新增 35 家設計夥伴 | <https://sierra.ai/blog/poppy> |
| 當時計畫 | 草案是「起點」；預告未來一個月內辦設計工作坊並發布參考實作；10/6 公告另預告 v0.1 規格。這些後續是否已兌現：**未查證**（本次未找到後續公告） | 同上兩篇 |

### 3.2 五大組件（官方原文為 five building blocks）

1. **Discovery**：企業在標準路徑發布單一檔案 `/.well-known/poppy.json`，說明如何與該企業互動、客戶如何登入、Agent 能做什麼。
2. **Sessions**：個人 Agent 為其客戶開啟 session，可先以訪客身分開始；Agent 要表明自己的身分，讓企業知道它代表客戶行動。
3. **Sign-in**：任務需要帳號時，客戶在企業頁面以 OAuth 登入；企業可允許 Agent 持 token 登入，token 只含客戶核准的存取範圍。
4. **One session across every channel**：同一 token 可用於企業的 API、網站與其自家 Agent，使一次造訪不被切成互不相連的片段。
5. **Getting the job done**：企業自選通道：網站、API（10/6 公告舉 MCP 與 OpenAPI 為例）或自家 Agent（例：保固理賠的對話式任務）。

出處：<https://sierra.ai/blog/poppy>、<https://sierra.ai/uk/blog/introducing-personal-agent-protocol>

### 3.3 夥伴名單（寫對的版本）

- **10/6 公告本文列出的產業夥伴**：Genesys、Instinct、Rocket、Shopify、Stripe、Walmart（另有 Meta 與 Sierra 為開發者）。
- **10/9 Poppy 公告重述的創始夥伴**：Meta、Genesys、Instinct、**NiCE**、Rocket、Shopify、Stripe、Walmart；NiCE 不在 10/6 公告本文名單，兩篇出入處以此標註。
- **35 家新增設計夥伴（逐字照官方列表；不含 Stripe，Stripe 是創始夥伴）**：Adyen、Atomic、Bank of America、BBVA、Chime、Cigna、Cloudflare、Comcast、DIRECTV、ElevenLabs、FOX、Gap Inc.、GEICO、Hertz、Insurify、Klaviyo、Liberty Mutual、Mastercard、Nordstrom、Notion、Okta、OneSignal、OpenAI、PayPal、Plaid、SiriusXM、Synchrony、Target、United Airlines、Venmo、Visa、Wells Fargo、Zapier、Zendesk、1Password。

出處：<https://sierra.ai/blog/poppy>

### 3.4 與其他協議的關係

- 與 UCP：Poppy 公告稱 UCP 聚焦購物（找商品到結帳與訂單管理），PAP 為「complementary」，涵蓋 Agent 身分識別、客戶授權、以及跨任何任務類型與企業合作。
- 與 TAP：兩份 Sierra 公告**沒有提及 TAP**；兩者在「Agent 身分」上有概念重疊，但機制不同（TAP 為簽章，PAP 為發現檔＋OAuth session）。這個比較是本文件的觀察，非官方說法。
- 與 MCP／OpenAPI：作為企業開放 API 通道可用的標準，而非取代。

### 3.5 企業導入前檢查項目（本文件整理，非官方清單）

在官方只釋出 draft 的前提下，若要評估導入，建議先確認：

1. 規格成熟度：是否已有 v0.1 以上正式規格與參考實作（目前**未查證**）。
2. 現有 OAuth／身分系統能否簽發「僅含使用者核准範圍」的 token，及權限粒度（官方預告更細權限屬後續擴充）。
3. 要開放的通道：網站、OpenAPI／MCP API、自家 Agent，各自的權限與稽核方式。
4. `/.well-known/poppy.json` 的內容治理：誰維護、如何版本化、是否暴露過多內部能力。
5. 訪客 session 的濫用防護與速率限制（官方允許先以訪客開始）。
6. 與既有商務協議（UCP、Agentic Commerce Protocol、AP2）及 Agent 簽章（TAP）的分工，避免重複實作。
7. 付款：官方標示付款為後續擴充，現階段不應假設已涵蓋。

---

## 4. 未查證項目彙總

- MCP 底層傳輸／協議標準（官方介紹頁未列）。
- A2A 的創建者與傳輸標準（官方首頁未寫；Google 捐贈出自媒體報導）。
- UCP 的主導方與正式治理結構（官方頁未寫）。
- AP2 的創建者（repo 頁與文件頁都未明寫）。
- Agent Client Protocol 的創建者。
- Poppy v0.1 規格、工作坊與參考實作是否已發布。
- TechOrange 轉述的「Walmart 部分用戶仍卡在點擊驗證」與 Amazon 封鎖 Meta Muse 為媒體說法，本文件未引用。

## 5. 出處清單

- Sierra：<https://sierra.ai/uk/blog/introducing-personal-agent-protocol>、<https://sierra.ai/blog/poppy>
- MCP：<https://modelcontextprotocol.io/docs/getting-started/intro>；捐贈 AAIF：<https://anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation>
- A2A：<https://a2a-protocol.org/latest/>
- UCP：<https://ucp.dev>
- Agentic Commerce Protocol：<https://github.com/agentic-commerce-protocol/agentic-commerce-protocol>
- AP2：<https://github.com/google-agentic-commerce/AP2>
- TAP：<https://github.com/visa/trusted-agent-protocol>；Visa 新聞稿：<https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-unveils-trusted-agent-protocol-for-ai-commerce.html>
- Agent Client Protocol：<https://agentclientprotocol.com/overview/introduction>
