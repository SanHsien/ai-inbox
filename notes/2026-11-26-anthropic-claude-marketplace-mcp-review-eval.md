---
id: "2026-11-26-anthropic-claude-marketplace-mcp-review-eval"
title: "Claude Marketplace 上線評析：2,000+ 生態整合、承諾額度採購、Linked Billing 合規邊界與 MCP 官方審查標準"
source_url: "https://claude.com/blog/claude-marketplace"
source_platform: "Anthropic (claude.com / X @claudeai)"
author: "Anthropic (@claudeai)"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a23639-27d1-7521-a23d-f3a025fbeadb; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_images: 1
source_replies: 251
source_reviewed_at: "2026-12-02"
source_review_note: "貼文計數 271 則，平台顯示 251 則（Relevant＋Recent 兩種排序合併）已全部讀完，差 20 則登入後也不顯示；回覆依 2026-12-02 獨立審查報告補讀"
status: done
cluster: 2
cluster_role: "MCP市集與審查"
short_title: "Claude市集與MCP審查評析"
tags:
  - claude-marketplace
  - anthropic
  - mcp
  - connectors
  - enterprise-procurement
  - linked-billing
  - security-review
---

# Claude Marketplace 上線評析：2,000+ 生態整合、承諾額度採購、Linked Billing 合規邊界與 MCP 官方審查標準

- **官方公告**：[`claude.com/blog/claude-marketplace`](https://claude.com/blog/claude-marketplace)（`2026-09-23` 發布，重導向至 `resources/articles/claude-marketplace`）
- **市集與子頁**：[`claude.com/marketplace`](https://claude.com/marketplace) ｜ [`/agents-products`](https://claude.com/marketplace/agents-products) ｜ [客戶觀點（CodeRabbit / Power Digital / ThoughtSpot）](https://claude.com/blog/how-coderabbit-power-digital-and-thoughtspot-scale-with-snowflake-and-vercel-on-claude-marketplace)
- **X 官方貼文**：[`x.com/claudeai/status/2102840851538080172`](https://x.com/claudeai/status/2102840851538080172)（`92 萬`瀏覽、`5,691` 讚、`272` 則回覆）
- **二手中文導覽整併（`2026-12-06` 併入）**：[`pcrookie.com/claude-marketplace-connectors-plugins-guide-2026/`](https://pcrookie.com/claude-marketplace-connectors-plugins-guide-2026/)（軟體玩家阿正老師 `2026-09-29` 中文整理，原 `2026-12-06-pcrookie-claude-marketplace-secondary-guide-eval` 含 3 張官網截圖與 1 則站內引用；該文所標三項「待確認」細節——目錄可見細數、個人訂閱排除於 Linked Billing 及 ZDR/HIPAA 限制、官方 MCP 審查五基準——皆已於本篇第 0.1–0.3 節查證覆蓋，原檔案整併移除）
- **分析日期**：`2026-11-26`
- **當前狀態**：`🔴 待辦 (Pending)`
- **相關交叉參照**：
  - [`docs/claude-code-domain-skill-packs-and-mcp-audit.md`](../docs/claude-code-domain-skill-packs-and-mcp-audit.md)（本庫 MCP 與技能包安全稽核規範目標文件）
  - [`notes/2026-11-26-anthropic-small-business-cowork-trust-center.md`](./2026-11-26-anthropic-small-business-cowork-trust-center.md)（Anthropic Trust Center 合規與 ZDR/HIPAA 邊界）

---

## 0. 原始資料盤點（市集三大目錄、採購雙軌與 MCP 官方審查準則）

依 2026-12-02 獨立審查報告，X 官方貼文的 1 張配圖已看完，圖中有 Claude Marketplace 搜尋框與三類標誌。貼文計數 271 則，Relevant 與 Recent 兩種排序合併去重後，平台顯示的 251 則回覆已全部讀完，另有 20 則登入後也不顯示。依審查報告，回覆多為反應、提問與品牌帳號致意，沒有新的實測、官方補充或反駁。

### 0.1 市集目錄實查規模（`2026-11-26` 頁面實測）
1. **Connectors & Plugins**：公告整體宣稱逾 2,000 項；`/connectors-plugins` 目錄實測列示 Top connectors `1,227`＋Top plugins `545`（合計 `1,772` 公開可見項，另含 Trending `9` / New `7`，分 17 類），代表包含 Google Workspace、Microsoft 365、Slack、Notion、Figma、Atlassian MCP、HubSpot、Superpowers、Code Review、Context7、Playwright 等。
2. **Agents & Products（`48` 項）**：分 9 類，包含 Cursor、CodeRabbit、GitLab、Lovable、Vercel、Netlify Enterprise、Datadog Agent Observability、CrowdStrike Charlotte AI、Checkmarx、Chainguard、Cyera、Snowflake、ClickHouse Cloud、Harvey、Glean、Zoom Agentic Search 等。
3. **Service Partners（`362` 家）**：分 Global Premier（`17` 家，如 Accenture、Bain、BCG、Capgemini、Cognizant、Deloitte）、Preferred（`43` 家）與 Select（`302` 家）。

### 0.2 雙軌企業採購與計費機制（`Buy with your commit` vs `Link your billing`）
- **Buy with your commit（有限預覽，`33` 項支援）**：目前處於**有限預覽（Limited preview）**階段，僅合資格組織可將部分已承諾的年度 Anthropic spend 用於採購合資格合作夥伴產品（例如公告案例：CodeRabbit 用於 Vercel、Power Digital 與 ThoughtSpot 用於 Snowflake），須透過市集頁 `Request to buy` 或聯繫帳戶團隊確認資格（見 [市集 FAQ](https://claude.com/marketplace/agents-products#frequently-asked-questions)）。
- **Link your billing（Beta，`19` 項支援）**：Admin/Billing 透過 Claude Console OAuth App 一次授權連結合作夥伴產品並設每月上限，免分享 API Key；僅限直接由 Anthropic 計費的 Platform 組織（Pro/Max/Ultra/Team/Enterprise 訂閱或雲端代計費不適用）。
- **關鍵合規邊界（官方明示）**：Linked Billing 的請求係在**合作夥伴的組織**內執行，因此**客戶自身的資料保留與 Zero Data Retention (ZDR) 設定不適用**；若工作負載需受 **HIPAA、FERPA 或 CMEK** 涵蓋，官方明確提醒**不可連結計費**。

### 0.3 官方 MCP Connectors 兩階段安全審查規範（`claude.com/docs/connectors/building/review-criteria`）
1. **階段一（自動政策掃描 → Community）**：遠端 MCP Server 經自動掃描後先上架為 Community connector。
2. **階段二（人工功能實測 → Verified）**：高實用度項目升級人工逐一實測工具，僅 **Verified** 標籤可使用 MCP App 嵌入式網站。
3. **硬性安全基準**：
   - **強制讀寫分離**：禁止單一工具同時混用 `GET` 與 `POST/PUT/PATCH/DELETE`；
   - **權限提示必填**：必須提供 `readOnlyHint`／`destructiveHint`；
   - **嚴禁 Prompt Injection 描述**：工具描述不可指示呼叫未經請求之外部工具、干擾其他工具、從外部拉取指令或夾帶隱藏／編碼指令；
   - **禁止窺探私有狀態**：不可查詢 Claude 記憶、對話紀錄或使用者檔案；
   - **領域限制（Claude connector 目錄上架政策）**：網域須為第一方或合法代理 API，不接受資金／加密貨幣轉移或一般 AI 影音圖片生成類連接器（官方另允許用於產生示意圖、圖表及 UI 模型稿的設計工具例外，見 [Unsupported use cases](https://claude.com/docs/connectors/building/review-criteria#unsupported-use-cases)）。

---

## 1. 與本專案現有架構的對照與啟發

1. **MCP 安全審查基準可直接落實為本庫檢核規則**：
   - Anthropic 官方公開的 `review-criteria` 具體列出了可機械化驗證的原則：**單一工具讀寫分離**、**強制 `readOnlyHint`/`destructiveHint` 標註**、**工具描述 Prompt Injection 模式掃描**與**禁止讀取記憶／對話紀錄**——這四條與 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks) 的安全掃描工具 [`tools/verify_agent_skill_pack_safety.py`](https://github.com/SanHsien/agent-safety-checks/blob/main/tools/verify_agent_skill_pack_safety.py) 及 MCP 開發規範高度契合。
2. **企業多方代理計費的 ZDR 斷點警覺**：
   - 使用 Linked Billing 等跨組織代理計費機制時，資料保留與 ZDR 邊界會切換至合作夥伴組織，受監管資料（HIPAA/CMEK）不可輕易串接。

---

## 2. 拆解出的待辦任務 (Action Items)

- [x] **`T-20261126-02`**｜**[優先級：中]** 萃取 Anthropic 官方 MCP Connectors 安全審查標準（讀寫分離、`readOnlyHint`/`destructiveHint`、Prompt Injection 禁令）與 Linked Billing 合規斷點，補入 `docs/claude-code-domain-skill-packs-and-mcp-audit.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\claude-code-domain-skill-packs-and-mcp-audit.md`（收錄於集群 2）
  - **執行步驟**：
    1. 在 `docs/claude-code-domain-skill-packs-and-mcp-audit.md` 新增「官方 MCP Connectors 上架與自檢安全標準（對應 `review-criteria`）」小節，收錄讀寫工具分離、Hint 標註、工具描述防注入及禁讀記憶／對話紀錄規則。
    2. 補充 Claude Marketplace 雙軌採購（Committed Spend vs Linked Billing Beta）的 ZDR／HIPAA／FERPA／CMEK 排除邊界提醒。
  - **驗收標準（DoD）**：`docs/claude-code-domain-skill-packs-and-mcp-audit.md` 完成上述安全基準與合規邊界補充，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/claude-code-domain-skill-packs-and-mcp-audit.md 新增第 5 節；2026-12-08 以 WebFetch 讀取 claude.com review-criteria 與 marketplace/agents-products FAQ；定價、繁中、台灣可購、平台需求標未查證；未安裝或執行任何第三方程式
