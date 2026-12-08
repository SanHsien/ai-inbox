---
id: "2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval"
title: "TechOrange／Sierra 一手查證：Meta 與 Sierra 推出 Personal Agent Protocol（Poppy）與七大 Agent 協議分層圖譜"
source_url: "https://techorange.com/2026/10/07/personal-agent-protocol-pap-ai-agent/"
primary_source_url: "https://sierra.ai/uk/blog/introducing-personal-agent-protocol"
secondary_doc_url: "https://sierra.ai/blog/poppy"
source_platform: "TechOrange 科技報橘 (廖紹伶) ＋ Sierra 官方公告"
author: "廖紹伶（TechOrange）；Bret Taylor, Clay Bavor (Sierra)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 1
source_replies: 0
source_review_note: "2026-12-06 已完整讀取 TechOrange 全文（2026-10-07，無留言區）與 1/1 張記事首圖（Sierra PAP 架構圖，視覺判讀其 5 層結構與 8 家創始夥伴），並抓取核對 Sierra 10/6 發布公告與 10/9 Poppy 草案更新原文（新增 35 家設計夥伴含 OpenAI、Visa、Cloudflare、Okta 等，並詳述 /.well-known/poppy.json 五大組件）。"
status: done
cluster: 3
cluster_role: "Agent協議與PAP"
short_title: "Meta+Sierra PAP協議與協議棧"
tags:
  - personal-agent-protocol
  - poppy
  - agent-protocols
  - mcp
  - a2a
  - ucp
  - ap2
  - tap
  - oauth
---

# TechOrange／Sierra 一手查證：Meta 與 Sierra 推出 Personal Agent Protocol（Poppy）與七大 Agent 協議分層圖譜

- **來源連結**：[TechOrange《Meta 再推 AI Agent 新標準 PAP，為什麼 Agent 協議越來越多？》](https://techorange.com/2026/10/07/personal-agent-protocol-pap-ai-agent/)（`2026-10-07`，作者：`廖紹伶`，無留言區）
- **一手官方公告核對（`2026-12-06`）**：
  - [Introducing Personal Agent Protocol — Sierra](https://sierra.ai/uk/blog/introducing-personal-agent-protocol)（`2026-10-06`，Bret Taylor & Clay Bavor）
  - [Sharing a draft of Personal Agent Protocol（代號 **Poppy**）— Sierra](https://sierra.ai/blog/poppy)（`2026-10-09`，公布協議草案並新增 `35` 家設計夥伴）
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-19-crossroad-a2a-agent-mail-relay.md`](./2026-10-19-crossroad-a2a-agent-mail-relay.md)（非同步 Agent 信箱中繼 vs Google A2A）
  - [`notes/2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval.md`](./2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval.md)（MCP 進階標準：Skills / Tasks / Elicitation）
  - [`notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md`](./2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md)（注意區分此處 OpenAI＋Stripe 的 `Agentic Commerce Protocol (ACP)` 與編輯器領域的 `Agent Client Protocol (ACP)` 為不同標準）

---

## 0. 原始資料盤點（報導梳理、1 張架構圖與 Sierra Poppy 草案五組件）

- **配圖盤點（`1/1` 張，視覺判讀）**：
  - 首圖上方列出創始 8 家夥伴（Meta、Sierra、Genesys、Instinct、Rocket、Shopify、Stripe、Walmart），中間繪製四層漏斗：`Personal agent (x3)` → `Personal Agent Protocol (Discovery and sign-in through one front door)` → `Your rules, across every channel (One session for each customer)` → `Website / APIs / Company agent` → `Your brand`。
- **一手補充（`2026-10-09` Sierra `Poppy` 草案公告，TechOrange 10/7 文尚未涵蓋）**：
  1. **生態擴容**：於創始夥伴外新增 **`35` 家設計夥伴**，包含 **OpenAI、Visa、PayPal、Stripe、Mastercard、Cloudflare、Okta、1Password、Zapier、Zendesk、Notion、Bank of America、United Airlines、Target、Nordstrom** 等金融、反機器人、資安與零售基礎設施廠商。
  2. **技術草案五大組件（代號 `Poppy`）**：
     - **Discovery**：企業於網域標準路徑發布 `/.well-known/poppy.json`，宣告互動入口、登入方式與允許權限範圍。
     - **Sessions**：個人 Agent 先以訪客模式發起帶身份宣告的 Session（如查庫存、問退換貨政策）。
     - **Sign-in**：涉及個人帳務或訂單修改時，用戶透過企業頁面 **OAuth** 授權登入，核發具明確唯讀／寫入權限範圍的 Session Token。
     - **One session across every channel**：同一顆 Token 與 Session 狀態跨網站頁面、API 與企業 Agent 對話持續流轉，不因切換通道而斷裂。
     - **Getting the job done**：企業自主決定開放 **Website**（帶權限瀏覽網站）、**APIs**（透過 **OpenAPI** 或 **MCP**）、或 **Company Agent**（對話式處理理賠／換貨／預審等長對話且支援串流與非同步掛起等待通知）。
  3. **底層依賴與互補定位**：Poppy 建基於既有網際網路標準（`OAuth`、`JWTs`、`HTTPS`、`OpenAPI`、`MCP`），並明言與 **UCP** 互補——UCP 專注商品搜尋／購物車／結帳，PAP（Poppy）解決個人 Agent 跨越任意產業任務（如買毛衣到 Rocket 房貸預審）的身分識別、授權與跨通道會話延續。

---

## 1. 七大 Agent 協議分層圖譜（文章重點 + 一手邊界校正）

```text
使用者／個人 AI Agent（例如 Meta Muse 等）
   │
   ├─► [1. 身分驗證／信任閘道]
   │     ├── TAP (Visa Trusted Agent Protocol)：密碼學數位簽章，幫商家區分合法 Agent 與惡意 bot／爬蟲
   │     └── PAP / Poppy (Meta + Sierra)：/.well-known/poppy.json 發現 + OAuth 授權範圍 + 跨 Website/API/Agent 單一會話
   │
   ├─► [2. 工具／API 與 Agent 協作層]
   │     ├── MCP (Anthropic Model Context Protocol)：Agent 連接外部工具、資源與資料（Agent-to-Tool）
   │     ├── A2A (Google Agent2Agent)：跨框架企業 Agent 彼此發現能力、溝通與委派任務（Agent-to-Agent）
   │     └── （另註）UI 層另有 Google 文中提及之 A2UI / AG-UI；編輯器介接另有 Agent Client Protocol (ACP)
   │
   └─► [3. 商務流程與支付授權層]
         ├── UCP (Google + Shopify Universal Commerce Protocol)：商品探索、購物車、結帳與訂單全流程
         ├── ACP (OpenAI + Stripe Agentic Commerce Protocol)：買家、Agent 與商家的共通結帳介面（商家保留既有後端）
         └── AP2 (Google Agent Payments Protocol)：可驗證之支付授權紀錄（限定可用商家、金額上限與交易內容）
```

- **為什麼急需 PAP（現實痛點）**：傳統 CAPTCHA 與「點擊驗證是真人」機制會直接卡死善意個人 Agent（文中提及 Amazon 封鎖 Meta Muse，Walmart 雖合作但部分用戶仍卡在點擊按鈕驗證），企業迫切需要「看得見 Agent 代表誰、並用 OAuth 控管唯讀或下單權限」的前門標準。
- **尚未成熟之處（限制）**：PAP／Poppy 截至 `2026-10-09` 僅發布早期草案（draft），並待設計工作坊與參考實作完善；企業面對 UCP vs ACP（商務）與 TAP vs PAP（信任與授權）仍存在跨協議重疊與整合成本。

---

## 2. 與本專案現有架構的對照與啟發

1. **避免同縮寫 `ACP` 混淆**：本庫先前筆記（如 `2026-12-02` Antigravity ToS）討論的 `ACP` 指 **Agent Client Protocol**（IDE／第三方 UI 包裝本地 Coding Agent），而商務協議棧中的 `ACP` 指 OpenAI＋Stripe 的 **Agentic Commerce Protocol**；需在專屬協議對照文件明確區分，防止未來筆記與技能誤用。
2. **「統一前門＋既有認證複用（`/.well-known/` + OAuth Scope）」模式對本機與服務開發的啟發**：
   - 未來若為自有網站或本地個人助理設計開放介面，不應再讓瀏覽器 Agent 硬模擬人類去點表單與繞過驗證，而應優先提供受 OAuth Scope 限制（先訪客唯讀、敏感異動需明確授權）的 `OpenAPI` / `MCP` 端點；同時在評估外部電商／服務整合時，留意 `UCP`／`AP2`／`PAP (Poppy)` 規格走向。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261206-07`**｜**[優先級：低]** 唯讀追蹤 Sierra `Personal Agent Protocol (Poppy)` 草案細節，並彙整七大 Agent 協議分層對照表至 `docs/agent-protocol-stack-comparison.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\agent-protocol-stack-comparison.md`（收錄於集群 3；僅產出唯讀協議比較與架構選型文件，不實作任何商務金流串接）
  - **具體做法**：
    1. 整理 `MCP`、`A2A`、`UCP`、`ACP`（明註區分 `Agentic Commerce Protocol` 與 `Agent Client Protocol`）、`AP2`、`TAP`、`PAP (Poppy)` 的層級定位、主導方、底層標準（`OAuth`/`JWT`/`HTTPS`/`OpenAPI`/`MCP`）與適用邊界。
    2. 記錄 `Poppy` 五大組件（`/.well-known/poppy.json` 發現、訪客會話、OAuth 權限授權、跨通道單一會話、Website／API／Company Agent 三軌交付）與企業導入前檢查項目。
  - **驗收標準（DoD）**：完成 `docs/agent-protocol-stack-comparison.md` 撰寫，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/agent-protocol-stack-comparison.md；verify_inbox PASS
