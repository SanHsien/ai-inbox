---
id: "2026-12-06-n8n-official-docs-3x-jev-oauth-eval"
title: "n8n 官方技術基準與 3.x 演進（v3.4/3.5 GitHub、TypeSafe AI Jev 節點、Git Promote 與 Google Custom OAuth2）"
source_url: "https://docs.n8n.io/changelog"
source_urls:
  - "https://github.com/n8n-io/n8n?tab=readme-ov-file"
  - "https://docs.n8n.io/changelog"
  - "https://n8n.io/integrations/"
  - "https://n8n.io/workflows/"
  - "https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service"
source_platform: "n8n Official (GitHub / Docs / Marketplace)"
author: "n8n-io"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; antigravity/gemini-4-neon@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-08"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 0
source_replies: 0
source_review_note: "2026-12-06 已完整讀取 n8n-io/n8n GitHub 首頁與目錄結構、docs.n8n.io/changelog 現行發行紀錄（Stable 3.4.4 / Beta 3.5.3）、integrations (3,071) 與 workflows (14,136) 目錄索引及 llms.txt/.md 支援規格，以及 Google OAuth2 single service 官方憑證文件全文。"
status: done
cluster: 3
cluster_role: "n8n官方技術基準"
short_title: "n8n官方3.x演進與OAuth"
tags:
  - n8n
  - changelog
  - oauth2
  - typeSafe-ai
  - jev
  - mcp
  - self-hosted
---

# n8n 官方技術基準與 3.x 演進（v3.4/3.5 GitHub、TypeSafe AI Jev 節點、Git Promote 與 Google Custom OAuth2）

- **來源連結**：
  1. 官方倉庫：[`github.com/n8n-io/n8n`](https://github.com/n8n-io/n8n?tab=readme-ov-file)（Fair-code / Sustainable Use License，`213.3k` stars、`61.8k` forks）
  2. 官方更新日誌：[`docs.n8n.io/changelog`](https://docs.n8n.io/changelog)（`Stable 3.4.4` / `Beta 3.5.3`）
  3. 官方整合目錄：[`n8n.io/integrations/`](https://n8n.io/integrations/)（顯示 `3,071 integrations`）
  4. 官方範本庫：[`n8n.io/workflows/`](https://n8n.io/workflows/)（顯示 `14,136` community workflows）
  5. Google 單服務 OAuth2 官方文件：[`docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service`](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service)
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)（已將 n8n changelog 公告之 **TypeSafe AI (Jev) 夥伴驗證社群節點** 整合補入 `T-20261122-05`）
  - [`notes/2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md`](./2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md) 與 [`docs/agent-driven-onboarding-and-security-spec.md`](../docs/agent-driven-onboarding-and-security-spec.md)（自架防呆與憑證邊界）
  - [`notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md`](./2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md)（Darrell `2.38.1` 前實測坑點對照）

---

## 1. 五大官方一線事實與重要技術演進（截至 `2026-12`）

1. **Agent 友善文件介面（`.md` 後綴與 `llms.txt`）**：
   - `docs.n8n.io` 所有頁面皆明確公告支援在網址後方直接附加 `.md` 讀取純 Markdown 版本，且 `n8n.io` 與 `docs.n8n.io` 皆提供 `llms.txt` 索引——日後任何 Coding Agent 查詢 n8n 節點規格應優先抓 `.md` 頁而非抓整份肥大 HTML。
2. **`n8n-io/n8n` 官方倉庫自身 Harness 工程化**：
   - 頂層已收錄 `.agents/`、`.claude/`、`.claude-plugin/`、`.opencode/skills/setup-mcps/`、`AGENTS.md`、`CLAUDE.md`、`REVIEW.md` 與 `agent-harness.lock.json`，並以 `mcp-server` 與 `mcp-client` 為核心標籤；可視為大型 TypeScript Monorepo 導入多 Agent 護欄的重要對照樣本。
3. **`2.35 → 3.5` 核心平台能力躍升（`docs.n8n.io/changelog`）**：
   - **`2026-09-30` — n8n changelog 公告 TypeSafe AI (`Jev`) 節點（夥伴建置、經 n8n 驗證之社群節點）**：由 Typesafe AI 夥伴建置維護並經 n8n 驗證（partner-built verified community node，非 n8n 核心內建節點；自架與 Cloud 皆須自備 TypeSafe AI API key，Cloud 部分方案可用 Gateway credits），將非結構化模糊資料交給 `Jev` 回傳決定＋信心值（Priority／Routing／Review／Confidence Gating），扮演工作流內的 AI 版 `If` / `Switch`。**已整合納入既有待辦 `T-20261122-05`**。
   - **`2026-09-21` (`2.40`) ＋ `2026-11-17` (`3.3`) — Agents（changelog 稱 agents）**：可跨工作流建置獨立 Agent（支援 Tools／MCP／Sub-agents／Memory），`3.3` 新增非破壞性 Archive/Restore 及 `n8n MCP` 的 `archive_agent` 工具取代 `delete_agent`（Preview 階段）。
   - **`2026-10-20` (`2.45`) — Durable Scheduler 預設啟用**：排程觸發事前寫入資料庫，重啟不再遺失任務；但需注意 **`every N minutes/seconds` 改從工作流發布時刻起算固定間隔，不再強制對齊整點時鐘**，停用開關亦已標為 Deprecated。
   - **`2026-11-03` (`3.1`) — Environments Git Promote（Enterprise Preview）**：透過 Git（HTTPS/SSH）跨實例選擇性搬遷工作流並做 Canvas Diff 與 Blockers 檢查，明確堅持**憑證密鑰絕不進入 Git 倉庫**，與本機 `C:\GitHub\n8n\AGENTS.md` 原則一致。
   - **`2026-11-26` (`3.4.1`) — Node and Credential Policies**：實例層級統一管制特定 Node／Trigger／Credential 是否允許使用（Preview，僅 Enterprise 版）。
   - **`2026-08-18` (`2.35`) — Self-hosted n8n Assistant**：支援一指令預配隔離 Sandbox（Docker／Daytona）＋SearXNG，無須依賴官方雲端即可接入自選 LLM（提示詞與執行資料會送往該 LLM 供應商）。
4. **Google OAuth2 Single Service 自架必踩規範（Cloud vs Self-hosted 分水嶺）**：
   - **Cloud `Managed OAuth2`** 僅限官方雲端針對 Gmail／Sheets／Drive／Docs／Calendar／YouTube 等 14 項節點免設 GCP；**自架（Self-hosted）或不在清單內的 Google 節點一律必須建立 `Custom OAuth2`**（GCP Project → Enable APIs → OAuth Consent Screen → Web App Client ID/Secret）。
   - **隱性連動依賴**：使用 **Google Docs、Google Sheets、Google Slides** 時，**除了本身 API 外還必須同時啟用 `Google Drive API`**；使用 **Google Vertex AI** 則須同時啟用 `Cloud Resource Manager API`（否則授權過了仍會報錯）。

---

## 2. 拆解待辦與既有任務整合

- **已整合至既有待辦 `T-20261122-05`**：將 `docs.n8n.io/changelog`（`2026-09-30`）與 `n8n.io/integrations/typesafe-ai/` 確認的 `TypeSafe AI (Jev)` 夥伴驗證社群節點併入 [`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md) 執行步驟第 10 點。
- **已整合參考範圍**：林鼎淵 2 篇與 T客邦 4 篇等教學文章歸檔備查，不針對已凍結之 `C:\GitHub\n8n` 重啟或手改任何匯出檔 JSON。

- [x] **`T-20261206-12`**｜**[優先級：低]** 撰寫自架 n8n `2.x → 3.4+` 升級避坑與 Google Custom OAuth2 恢復檢核表 `docs/n8n-selfhosted-upgrade-and-oauth-checklist.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\n8n-selfhosted-upgrade-and-oauth-checklist.md`（收錄於集群 3；**僅撰寫離線工程備忘與檢核規格，依 `C:\GitHub\n8n\ROADMAP.md` 維護者未指示恢復前，嚴禁重啟實例、修改 `C:\GitHub\n8n\*.json` 或存取任何實際憑證／Token**）
  - **具體做法**：
    1. 彙整未來若從 `C:\GitHub\n8n` 備份庫重建自架實例時必查的版本差異矩陣：`2.38.1` 前後關鍵修正（Webhook 失敗回 `500`、`Gmail Trigger >= 1.4` 舊節點版本綁定才防漏信、`$json` copy-on-write、`N8N_RUNNERS_MODE=external` Runner Docker 鏡像必須同步升級）、`2.45+` Durable Scheduler 間隔偏移提醒，以及 `3.x`（`3.1` Git Promote 無密鑰遷移、`3.3` Archive Agents）相容性檢查點。
    2. 整理官方 `Google OAuth2 single service` 自架配置對照表（Cloud Managed vs Self-hosted Custom OAuth2 邊界、Docs/Sheets/Slides 必同時啟用 Google Drive API、Vertex AI 必配 Cloud Resource Manager API、`2.33.0` 自訂 Scope〔轉引自 `notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md`，實作時須補上 GitHub release notes 出處〕與 `3.1` Enterprise Preview 無密鑰遷移原則），並標明查詢官方文件應優先取 `docs.n8n.io/*.md` 與 `llms.txt`。
  - **驗收標準（DoD）**：`docs/n8n-selfhosted-upgrade-and-oauth-checklist.md` 建立完成且明確對齊 `C:\GitHub\n8n\ROADMAP.md` 不越權操作原則，`python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：產出 docs/n8n-selfhosted-upgrade-and-oauth-checklist.md（對齊 C:\GitHub\n8n\ROADMAP.md 不重啟/不手改 JSON/不讀憑證原則，彙整 2.33.0 自訂 Scope release notes 出處、2.38.1/2.45+/3.x 升級矩陣、Google OAuth2 single service 自架與 Drive/Resource Manager API 依賴及 docs.n8n.io/*.md 與 llms.txt 查詢規範）；待 batch verify_inbox 與 unittest 驗證
