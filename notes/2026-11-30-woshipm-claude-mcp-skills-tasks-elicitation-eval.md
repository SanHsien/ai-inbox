---
id: "2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval"
title: "Woshipm 評析：Claude MCP 兩週年四大升級（Skills over MCP、Tasks、Elicitation、File Uploads）與遠端技能防漂移治理"
source_url: "https://www.woshipm.com/ai/6501203.html"
source_platform: "woshipm.com (人人都是產品經理)"
author: "易安说AI"
analyzed_at: "2026-11-30"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-11-30"
source_review: full
source_reviewed_at: "2026-11-30"
source_images: 3
source_replies: 1
source_review_note: "2026-11-30 透過瀏覽器完整讀取 woshipm.com 正文、3 張編輯圖片（Skills over MCP 架構圖、Two years of MCP 時間軸圖、Monthly MCP SDK downloads 圖）與 1 則讀者留言；另透過 GitHub API 核對 modelcontextprotocol/modelcontextprotocol 元資料。"
status: pending
cluster: 3
cluster_role: "MCP技能與任務規範"
short_title: "MCP兩週年四大升級"
tags:
  - mcp
  - skills-over-mcp
  - anthropic
  - claude
  - elicitation
  - agent-runtime
---

# Woshipm 評析：Claude MCP 兩週年四大升級（Skills over MCP、Tasks、Elicitation、File Uploads）與遠端技能防漂移治理

- **來源文章**：[Claude重磅升级MCP：AI可调用专业技能、后台执行任务（人人都是产品经理）](https://www.woshipm.com/ai/6501203.html)（發布日期 `2026-11-27`，瀏覽 `354`、收藏 `0`、評論 `1`）
- **官方規範倉庫核對（`2026-11-30` GitHub API）**：[`modelcontextprotocol/modelcontextprotocol`](https://github.com/modelcontextprotocol/modelcontextprotocol)（`9,797` stars，`pushed_at: 2026-11-30`；對應擴充規範 `io.modelcontextprotocol/skills`）
- **發布平台 / 作者**：`woshipm.com` / `易安说AI`
- **分析日期**：`2026-11-30`
- **當前狀態**：`🔴 未做 (Pending)`
- **相關交叉參照**：
  - [`notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md`](./2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md)（按需載入與 Tool Search 節省 85%+ 上下文機制）
  - [`notes/2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval.md`](./2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval.md)（`SKILL.md` 跨平台通用規格）
  - [`docs/3d-gui-agent-control-bridge.md`](../docs/3d-gui-agent-control-bridge.md)（MCP 傳輸層 `stdio` / `Streamable HTTP` 與本機安全規範）

---

## 0. 原始資料盤點（正文、3 張圖片、1 則留言與第三方外連風險）

- **正文核心（MCP 兩週年四項升級）**：
  1. **`Skills over MCP`（Public Beta，Claude 與 Claude Code 測試中）**：讓 MCP Server 在工具之外發布結構化業務規則與多步驟工作流（涵蓋適用條件、前置檢查、操作流程、失敗處理、驗收條件），按需載入、不永久佔用上下文，並隨伺服器同步更新。文章轉述 Anthropic 說法稱按需載入可讓工具定義佔用上下文減少 **85% 以上**（官方一手原文口徑待查證）。
  2. **`Tasks`（已開放部分訂閱用戶並逐步推向 Team／Enterprise）**：允許將耗時任務甚至完整 Agent 執行流程委派給 MCP Server 後台非同步運行，需保存四類狀態（任務 ID／目標／建立時間、目前階段／已完成／下一步、工具呼叫／錯誤／重試／回執、最終結果／產物／已讀狀態），並補齊逾時、重試、冪等、取消與回調。
  3. **`Elicitation`（把使用者確認變成協議能力）**：允許 MCP Server 在執行中暫停，透過表單或連結向使用者請求資訊或授權（如刪除倉庫、建立付費資源），收到回覆後重新檢查目標物件版本與權限再續跑，並記錄審計鏈。
  4. **`File Uploads`（即將上線）**：允許直接向 MCP Server 傳輸 PDF、試算表與圖片而不必整份塞入模型上下文，但伺服器須管理租戶隔離、工具讀取權限、保存期限與事後刪除。
- **3 張編輯圖片盤點**：
  - **圖 1（`Skills over MCP [BETA]` 架構圖）**：分三層——`Skills`（領域知識、依使用者或組織客製）、`Tools`（Claude 可執行動作）、`Resources`（Claude 可拉取脈絡），註明「按需載入且隨伺服器更新」。
  - **圖 2（`Two years of MCP` 時間軸）**：`Year one`（`2024-11` 開源 → `2025-03` 遠端與授權 → `2025-06` Elicitation／結構化輸出 → `2025-07` 正式治理 → `2025-09` MCP Registry 預覽 → `2025-11` 一週年）；`Year two`（`2025-12` 移交 Agentic AI Foundation → `2026-01` MCP Apps → `2026-06` 企業管理授權 → `2026-07` 無狀態協議 → `2026-10` Skills over MCP beta → `2026-11` Events beta）。
  - **圖 3（`Monthly MCP SDK downloads*` 成長曲線）**：統計 Python、TypeScript、C#、Rust、Ruby SDK（截至 `2026-11-23`），最近 30 天達 `700+ million`（一年前 `2025-11` 為 `90+ million`）；正文另引述可用連接器超過 `10,000` 個（統計口徑未獨立複算）。
- **留言區盤點（1/1 則，`小莉子`，來自廣東）**：
  - 提出關鍵治理反駁：「技能由伺服器發布、隨伺服器更新，對企業是省了安裝，可業務規則的解釋權也跟著伺服器走了。同一個『發布商品』技能，不同服務商給出的步驟可能完全不同，客戶端卻看不出差別。這種隱性綁定，比工具描述寫得好不好更難排查。」
- **文末商業導流警訊**：文章末段夾帶非官方第三方 API 代理導流網址（`Code80`），屬未經驗證第三方服務，依零信任規則不採納、不存取。

---

## 1. 對現有系統的啟發與落差評估

```text
[遠端 MCP Server 動態提供 Skills over MCP]
   ├─ 優點：按需載入省上下文、無須本機手動安裝更新
   └─ 風險（留言區「小莉子」點出）：業務規則解釋權外移 ＋ 無聲漂移（Rug-pull / Drift）
         └─► 本機防線：比照「外部內容／第三方 Skill 零信任」規則，
             遠端技能須做內容雜湊釘選與變更比對，不可無聲自動放行高風險流程
```

- **遠端技能無聲更新的風險缺口**：本機 `agent-assets` 與 `verify_agent_skill_pack_safety.py` 目前針對「本機靜態技能包」做安全檢查；當 `Skills over MCP` 允許遠端 MCP Server 動態下發並更新 `SKILL.md` 流程時，若客戶端未鎖定版本或內容雜湊，就可能出現「同一指令昨天安全、今天被遠端靜默改寫步驟」的供應鏈漂移風險。
- **`Elicitation` 與 `Tasks` 對齊本機高風險閘門**：`Elicitation` 強調「確認必須綁定目標物件、參數、風險與有效期，且回覆後重檢版本、禁止永久總授權」，可直接作為本機工具執行前審批與多輪狀態恢復的協議設計標準。

---

## 2. 行動清單（Action Items）

- [ ] **`T-20261130-03`**｜**[優先級：低]** 唯讀核對 `modelcontextprotocol/modelcontextprotocol` 官方規範之 `io.modelcontextprotocol/skills`、`Tasks`、`Elicitation` 與 `File Uploads` 一手文件，制定本機遠端技能防漂移與審批治理準則至 `docs/mcp-skills-tasks-elicitation-governance.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\mcp-skills-tasks-elicitation-governance.md`
  - **執行步驟**：
    1. 唯讀檢閱 `modelcontextprotocol/modelcontextprotocol` 倉庫與官方規範頁（釘選 commit SHA 與規格日期），核對 `Skills over MCP`、85% 上下文節省數據與 7 億次 SDK 下載之官方原始出處及統計口徑。
    2. 針對遠端 `Skills over MCP` 動態更新風險（留言區指出之規則解釋權外移與無聲漂移），設計客戶端雜湊釘選（content-hash pinning）與變更差異提示規則，明確排除文內非官方第三方代理連結。
    3. 整理 `Tasks`（四類狀態與冪等／取消／回調）、`Elicitation`（綁定目標、參數、版本重檢與有效期）與 `File Uploads`（租戶隔離與暫存清除）之本機實作檢核表。
    4. 產出 `docs/mcp-skills-tasks-elicitation-governance.md`（引用非 legacy 筆記時須使用反引號路徑）。
  - **驗收標準（DoD）**：產出 `docs/mcp-skills-tasks-elicitation-governance.md`，含官方規格 SHA／出處、遠端技能防漂移機制與三項協議安全檢核表，且 `python tools/verify_inbox.py` 驗證通過。
