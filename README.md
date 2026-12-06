# AI Inbox — 任務總管與情報分析庫

> 🌐 *Notice: Personal AI intelligence & task tracker in Traditional Chinese, publicly shared for workflow reference.*

> 💡 **宣告與定位**：本倉庫為**個人專用（Personal Use）**之 AI 情報分析庫與任務總管。所有收集之文獻、文章與社群貼文均來自**個人日常技術閱讀與學習歷程**，透過 Agent 拆解為具體可落地的待辦事項。**公開本儲存庫旨在提供社群與其他開發者自由參考其架構、Agent 協作協定與技術分析脈絡。**

> 集中收納網路與社群平台上的 AI 文章分析、拆解出的可執行待辦事項（Action Items），並提供各 Agent（Claude Code / Codex / Antigravity / Hermes）統一查閱與回寫實作狀態的總控台。

**快速跳轉**：[📋 待辦佇列](#-待辦任務總表依實作情形區分) ｜ [🕸️ 四大主題知識圖譜](#️-核心知識圖譜與四大主題集群knowledge-clusters) ｜ [🧰 工具與產出物導覽](#-全庫工具與產出物導覽tools-docs-templates--assets) ｜ [📚 文章分析索引](#-文章分析索引notes-index) ｜ [🤖 Agent 操作指南](#-agent-操作快速指南)

## 架構與工作流

```text
[網路/社群 AI 文章]
        │
        ▼ (交給 Agent 分析)
┌───────────────────────────────────────────┐
│ notes/YYYY-MM-DD-<slug>.md                │
│  ├─ 1. 來源與核心摘要                      │
│  ├─ 2. 對現有系統的啟發 / 落差分析          │
│  └─ 3. 拆解出的待辦任務 (T-YYYYMMDD-XX)    │
└─────────────────┬─────────────────────────┘
                  │ 同步登錄與更新狀態
                  ▼
┌───────────────────────────────────────────┐
│ README.md (本總表)                        │
│  ├─ 🔴 未做 (Pending) / 🟡 進行中 (WIP)   │
│  └─ 🟢 已做 (Done) + 實作 commit / 證據   │
└─────────────────┬─────────────────────────┘
                  │
                  ▼
      [各專案 Agent 認領、實作、回寫]
```

---

## 📋 待辦任務總表（依實作情形區分）

> ⚙️ 以下兩張表與文章索引由 `python tools/build_index.py` 從 `notes/` 自動產生，**請勿手改**；要改狀態就改對應筆記，再重跑腳本。

<!-- BEGIN GENERATED: tasks -->
> 共 331 項任務：🔴 未做 58／🟡 進行中 0／🟢 已做 181／⚪ 不做 92
> 💡 **快速派工／認領**：執行 `python tools/task_cli.py next` 查看推薦待辦、`claim <ID>` 認領、`complete <ID> --evidence "..."` 結案。

### 🔴 待辦與進行中（Active Queue — 依進行中與優先級排序）

| 任務 ID | 狀態 | 優先級 | 待辦事項摘要 | 目標專案 / 範圍 | 來源分析文章 | 建立日期 |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| `T-20261125-06` | 🔴 未做 | 高 | 建立 Windows XAMPP 架站安全加固與 PHP2Shell（`CVE-2026-109618` / `109619`）應變檢核表 `docs/xampp-php2shell-hardening-checklist.md` | `C:\GitHub\ai-inbox\docs\xampp-php2shell-hardening-checklist.md`（收錄於集群 2） | [2026-11-25-openai-php2shell-checker-xampp-hardening](./notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md) | 2026-11-25 |
| `T-20261122-04` | 🔴 未做 | 中 | 評估 Gemini API Tool Retrieval（`v1beta` Interactions API、伺服器端 `defer_loading`／客戶端 `execution: "client"` 雙模式、計費與隱式快取邊界）在多工具 Agent 之整合規範，並納入 `docs/gemini-tool-retrieval-and-mcp-spec.md` | `C:\GitHub\ai-inbox\docs\gemini-tool-retrieval-and-mcp-spec.md`（收錄於集群 3） | [2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval](./notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md) | 2026-11-22 |
| `T-20261122-05` | 🔴 未做 | 中 | 將 Jev by TypeSafe AI 生態中與 Agent 安全閘門（`anpicasso/hermes-jev-approvals`、`valentynkit/jev-belay`、`noplan-inc/limpet`、`AshutoshVJTI/progressgate`、`Sraavan/tripwire`）與模型路由（`0xNatoshi/jev-codex-router`、`gargpratyush/jev-router`）相關的專案架構與數據限制，對照 Google Decisions API / Colibri 整理至 `docs/system-one-decision-model-landscape.md` | `C:\GitHub\ai-inbox\docs\system-one-decision-model-landscape.md`（收錄於集群 3） | [2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog](./notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md) | 2026-11-22 |
| `T-20261125-01` | 🔴 未做 | 中 | 萃取 Google AQuA（`ambient-quality-agent`）之「唯讀邊車架構、五階段聚類核驗與 `NEW/RECURRING/RESOLVED(14d)` 狀態機」撰寫為離線品質稽核參考規格 `docs/ambient-quality-agent-sidecar-spec.md` | `C:\GitHub\ai-inbox\docs\ambient-quality-agent-sidecar-spec.md`（收錄於集群 3） | [2026-11-25-google-aqua-adk-recipes-ambient-quality-eval](./notes/2026-11-25-google-aqua-adk-recipes-ambient-quality-eval.md) | 2026-11-25 |
| `T-20261125-07` | 🔴 未做 | 中 | 評估將「運行期版本與標頭暴露檢查（參考 `openai/php2shell-checker`）」納入 `docs/production-smoke-security-checklist.md` | `C:\GitHub\ai-inbox\docs\production-smoke-security-checklist.md`（收錄於集群 2） | [2026-11-25-openai-php2shell-checker-xampp-hardening](./notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md) | 2026-11-25 |
| `T-20261126-02` | 🔴 未做 | 中 | 萃取 Anthropic 官方 MCP Connectors 安全審查標準（讀寫分離、`readOnlyHint`/`destructiveHint`、Prompt Injection 禁令）與 Linked Billing 合規斷點，補入 `docs/claude-code-domain-skill-packs-and-mcp-audit.md` | `C:\GitHub\ai-inbox\docs\claude-code-domain-skill-packs-and-mcp-audit.md`（收錄於集群 2） | [2026-11-26-anthropic-claude-marketplace-mcp-review-eval](./notes/2026-11-26-anthropic-claude-marketplace-mcp-review-eval.md) | 2026-11-26 |
| `T-20261129-01` | 🔴 未做 | 中 | 唯讀檢閱 `scottpuppylu/cld-DIRECTOR-WORKER` 與 `agy-DIRECTOR-WORKER` 之單行程 `PostToolUse` 分派器與安全設定，整理可採納項目至 `docs/director-work-hooks-eval.md` | `C:\GitHub\ai-inbox\docs\director-work-hooks-eval.md` | [2026-11-29-casper-lu-director-work-claude-hooks-eval](./notes/2026-11-29-casper-lu-director-work-claude-hooks-eval.md) | 2026-11-29 |
| `T-20261129-03` | 🔴 未做 | 中 | 唯讀檢閱 `browser-use/video-use`（MIT）、`VoltAgent/awesome-design-md`（MIT）與 `alchaincyf/huashu-design`（MIT），評估導入 `code-as-video-studio` 與 `DESIGN.md`／品牌資產協議範本並產出 `docs/video-use-and-design-md-eval.md`（承接原 `T-20261129-06` 合併範圍） | `C:\GitHub\ai-inbox\docs\video-use-and-design-md-eval.md` | [2026-11-29-agent-video-edit-and-design-md-eval](./notes/2026-11-29-agent-video-edit-and-design-md-eval.md) | 2026-11-29 |
| `T-20261201-01` | 🔴 未做 | 中 | 唯讀檢閱 `itsthecsguy/ratchet`（`v0.1.2`，MIT）原始碼與 `docs/GUIDE.md`，評估靜態規則 Linter（`W102`–`W108`）、`fail_closed: true` 與 Windows 11 原生編譯可行性，產出 `docs/ratchet-rule-linter-and-hook-eval.md` | `C:\GitHub\ai-inbox\docs\ratchet-rule-linter-and-hook-eval.md` | [2026-12-01-aiposthub-ratchet-agents-md-hooks-eval](./notes/2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md) | 2026-12-01 |
| `T-20261202-01` | 🔴 未做 | 中 | 唯讀檢閱並安檢 `eliseorobles/claude-research-guard`（MIT），評估「規則／記憶限制衝突掃描」、「退出碼 0 亂碼偵測」與「跨模型異常轉派」於 Windows 11 之適用性，產出 `docs/silent-sabotage-and-cross-model-guard-eval.md` | `C:\GitHub\ai-inbox\docs\silent-sabotage-and-cross-model-guard-eval.md` | [2026-12-02-schirano-donotsabotage-claude-research-guard-eval](./notes/2026-12-02-schirano-donotsabotage-claude-research-guard-eval.md) | 2026-12-02 |
| `T-20261202-02` | 🔴 未做 | 中 | 查證 Antigravity 官方服務條款第 6 條最新原文與 Varun Mohan `2026-12-01` 公告，更新 `docs/multi-agent-parallel-dispatch-spec.md` 以區分「官方紅線（禁 OAuth 抽離／raw proxy）」與「合法放行（`agy -p`／跨 harness 呼叫）」 | `C:\GitHub\ai-inbox\docs\multi-agent-parallel-dispatch-spec.md` | [2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval](./notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md) | 2026-12-02 |
| `T-20261204-03` | 🔴 未做 | 中 | 補充全端部署後「授權黑箱防禦驗證」檢核規格 `docs/blackbox-defense-verification-spec.md`（銜接 `production-smoke-security-checklist.md` 與 `T-20261125-07`） | `C:\GitHub\ai-inbox\docs\blackbox-defense-verification-spec.md`（收錄於集群 4；僅定義針對維護者自有 `localhost`／Staging 授權環境之防禦性驗收流程，**嚴禁產出針對第三方網站之攻擊腳本，且實測結果與架構圖禁止外傳外部雲端模型**） | [2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval](./notes/2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval.md) | 2026-12-04 |
| `T-20261205-07` | 🔴 未做 | 中 | 實測 Google 官方 `googlecolab/google-colab-cli` 於 Windows 11 申請 Colab GPU、遠端執行（`colab exec`）與零 Token 有界重試腳本，產出 `docs/google-colab-cli-gpu-workflow.md` | `C:\GitHub\ai-inbox\docs\google-colab-cli-gpu-workflow.md`（收錄於集群 3；**嚴禁使用多帳號繞過限制或無上限暴力輪詢，並明確區分免費版與 Colab Pro／Compute Units 之 ToS 合規邊界**） | [2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval](./notes/2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md) | 2026-12-05 |
| `T-20261205-11` | 🔴 未做 | 中 | 唯讀對照 `wsxqaza12/skill-multi-session-engineering` 的 `SKILL.md` 與 `reference/`，抽取「`P0/P1` 擋合併與 3 輪停損」、「`N/M` 測試交叉核對」及「防互敲喚醒節流」規範整理至 `docs/multi-session-engineering-lessons.md` | `C:\GitHub\ai-inbox\docs\multi-session-engineering-lessons.md`（收錄於集群 1；**僅作多 Agent 工程治理規範對照與規格沉澱，不安裝 `desk` 常駐服務，亦不直接修改既有 `agent-relay` 或 `harness-guard` 程式**） | [2026-12-05-chichieh-huang-multi-session-desk-engineering-eval](./notes/2026-12-05-chichieh-huang-multi-session-desk-engineering-eval.md) | 2026-12-05 |
| `T-20261206-03` | 🔴 未做 | 中 | 對照 Anthropic 審查收斂與基線隔離實務，補強 `docs/claude-code-review-and-verification-patterns.md` 並評估導入 `review-pipeline-plan.md` | `C:\GitHub\ai-inbox\docs\claude-code-review-and-verification-patterns.md`（收錄於集群 1；僅作架構規範與評估比較，不得引入文內出現之未驗證第三方中轉 API `code.ai80.vip`） | [2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval](./notes/2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md) | 2026-12-06 |
| `T-20261206-04` | 🔴 未做 | 中 | 對照 Anthropic Dynamic Workflows 與本機 `run-workflow` 實務，建立程式化工作流可靠性與預算防呆規格 `docs/dynamic-workflow-orchestration-spec.md` | `C:\GitHub\ai-inbox\docs\dynamic-workflow-orchestration-spec.md`（收錄於集群 1；僅產出跨代理／`run-workflow` 編排規格，不改動 Antigravity 內建 builtin skill 原檔） | [2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval](./notes/2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md) | 2026-12-06 |
| `T-20261206-08` | 🔴 未做 | 中 | 唯讀檢閱並安檢 `nexu-io/open-design`（`Apache-2.0`，111k stars），萃取 `DESIGN.md + tokens.css` 契約、問卷前置收斂與 `HyperFrames` GSAP→MP4 管線評估至 `docs/open-design-readonly-eval.md` | `C:\GitHub\ai-inbox\docs\open-design-readonly-eval.md`（收錄於集群 2；僅以 `-c core.hooksPath=NUL -c core.symlinks=false` 唯讀 clone 至隔離沙盒目錄檢閱並執行 `verify_agent_skill_pack_safety.py --pack`，**嚴禁執行 `curl\|sh`、`pnpm dev`、桌面安裝檔或 `od mcp install`**） | [2026-12-06-kocpc-open-design-claude-design-oss-eval](./notes/2026-12-06-kocpc-open-design-claude-design-oss-eval.md) | 2026-12-06 |
| `T-20261122-03` | 🔴 未做 | 低 | 將 Google AI Pro 跨產品 AI 點數制度（Flow 點數、Antigravity 基本配額與溢出點數開關）與 8 大工具能力邊界梳理至 `docs/google-ai-pro-ecosystem-and-credit-routing.md` | `C:\GitHub\ai-inbox\docs\google-ai-pro-ecosystem-and-credit-routing.md`（收錄於集群 3） | [2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval](./notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md) | 2026-11-22 |
| `T-20261125-04` | 🔴 未做 | 低 | 將 Google `Procedural Graphs`（`arXiv:2609.09153`）之「`(procedure, relation, procedure)` 2-hop 局部導引、Validation Gating 與 Rejection Memory」模式補入 `docs/harness2-recursive-agent-harnessing-spec.md` | `C:\GitHub\ai-inbox\docs\harness2-recursive-agent-harnessing-spec.md`（收錄於集群 1） | [2026-11-25-google-procedural-graphs-self-evolving-agents](./notes/2026-11-25-google-procedural-graphs-self-evolving-agents.md) | 2026-11-25 |
| `T-20261126-01` | 🔴 未做 | 低 | 將 Anthropic Trust Center 揭露之 `CVE-2026-22561`（Windows 安裝程式 DLL 劫持）與商業方案資料保留／BAA 排除邊界補入 `docs/claude-security-guidance-windows-setup.md` | `C:\GitHub\ai-inbox\docs\claude-security-guidance-windows-setup.md`（收錄於集群 2） | [2026-11-26-anthropic-small-business-cowork-trust-center](./notes/2026-11-26-anthropic-small-business-cowork-trust-center.md) | 2026-11-26 |
| `T-20261128-01` | 🔴 未做 | 低 | 將 OpenAI《Rethinking skills and prompts for GPT-6 Astra》之觸發詞精簡、漸進揭露、情境式 `AGENTS.md` 原則，與跨平台 `SKILL.md` 首句定錨／防跳步語法一併納入 `docs/cross-platform-skill-spec.md`（已併入 `T-20261122-01`） | `C:\GitHub\ai-inbox\docs\cross-platform-skill-spec.md`（收錄於集群 3） | [2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra](./notes/2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra.md) | 2026-11-28 |
| `T-20261128-03` | 🔴 未做 | 低 | 唯讀檢閱 `anthropics/claude-code-playground` 與 `anthropics/launch-your-agent`，整理可借鏡之 Hook／權限邊界與 DoD 評分工作流至 `docs/claude-code-playground-and-cma-review.md` | `C:\GitHub\ai-inbox\docs\claude-code-playground-and-cma-review.md`（收錄於集群 1；僅透過 GitHub API／唯讀讀取檢閱，嚴禁直接安裝執行其 hooks 或複製 `settings.json` `allow` 清單） | [2026-11-28-ai-chill-anthropic-five-official-repos-eval](./notes/2026-11-28-ai-chill-anthropic-five-official-repos-eval.md) | 2026-11-28 |
| `T-20261128-04` | 🔴 未做 | 低 | 批次增補 `docs/agent-memory-and-prompting-best-practices.md`：唯讀檢閱 `DietrichGebert/ponytail`（MIT，v5.3.3）並彙整記憶策略、單代理五要素、PR 意圖漂移、`papercuts.md` 與前置 DoD 模式（已併入 `T-20261122-02`、`T-20261124-03`、`T-20261126-04`、`T-20261126-05`、`T-20261128-02`） | `C:\GitHub\ai-inbox\docs\agent-memory-and-prompting-best-practices.md`（收錄於集群 1；僅透過 GitHub API 唯讀檢閱規則與實作，不執行 `npm`／安裝腳本） | [2026-11-28-shuhao-chang-four-claude-plugins-skillspector](./notes/2026-11-28-shuhao-chang-four-claude-plugins-skillspector.md) | 2026-11-28 |
| `T-20261129-02` | 🔴 未做 | 低 | 評估並導入交接「開卷檢核題（Open-book Quiz）」與狀態檔位元組上限至 `agent-handoff` Skill | `~/.gemini/config/skills/agent-handoff/SKILL.md` | [2026-11-29-casper-lu-director-work-claude-hooks-eval](./notes/2026-11-29-casper-lu-director-work-claude-hooks-eval.md) | 2026-11-29 |
| `T-20261129-04` | 🔴 未做 | 低 | 唯讀檢閱 `MemPalace/mempalace`（MIT）AAAK 壓縮機制與 `notoriouslab/browser-mcp-lite`（MIT）權限邊界，產出 `docs/mempalace-and-browser-mcp-lite-eval.md` | `C:\GitHub\ai-inbox\docs\mempalace-and-browser-mcp-lite-eval.md` | [2026-11-29-local-agent-memory-mempalace-honcho-eval](./notes/2026-11-29-local-agent-memory-mempalace-honcho-eval.md) | 2026-11-29 |
| `T-20261129-05` | 🔴 未做 | 低 | 唯讀檢閱 `JuliusBrussee/caveman`（Apache-2.0）工具輸出壓縮實作與 `affaan-m/ECC`（MIT）MCP 上下文治理設計，產出 `docs/caveman-and-ecc-token-eval.md` | `C:\GitHub\ai-inbox\docs\caveman-and-ecc-token-eval.md` | [2026-11-29-agent-output-compression-and-ecc-ecosystem-eval](./notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md) | 2026-11-29 |
| `T-20261130-01` | 🔴 未做 | 低 | 唯讀檢閱並安檢 `Hao0321/claude-skill-social-post`（`v2.6.1`，MIT），萃取 `social_ask_gate`、雙雜湊 `intake` 紀錄與 `SUBMIT_CLAIM` 瀏覽器防重送帳本模式至 `docs/social-post-skill-and-actuator-patterns.md` | `C:\GitHub\ai-inbox\docs\social-post-skill-and-actuator-patterns.md` | [2026-11-30-hao0321-editkin-social-post-integration-eval](./notes/2026-11-30-hao0321-editkin-social-post-integration-eval.md) | 2026-11-30 |
| `T-20261130-02` | 🔴 未做 | 低 | 唯讀核對 JioHotstar 原文數據，評估 Sourcebot（依版本及功能核對授權）、CocoIndex Code（Apache-2.0）與 Graphify（Apache-2.0）在本機 Coding Agent 檢索分流的適用邊界，產出 `docs/coding-agent-retrieval-routing.md` | `C:\GitHub\ai-inbox\docs\coding-agent-retrieval-routing.md` | [2026-11-30-infoq-jiohotstar-coding-agent-kb-eval](./notes/2026-11-30-infoq-jiohotstar-coding-agent-kb-eval.md) | 2026-11-30 |
| `T-20261130-03` | 🔴 未做 | 低 | 唯讀核對 `modelcontextprotocol/modelcontextprotocol` 官方規範之 `io.modelcontextprotocol/skills`、`Tasks`、`Elicitation` 與 `File Uploads` 一手文件，制定本機遠端技能防漂移與審批治理準則至 `docs/mcp-skills-tasks-elicitation-governance.md` | `C:\GitHub\ai-inbox\docs\mcp-skills-tasks-elicitation-governance.md` | [2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval](./notes/2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval.md) | 2026-11-30 |
| `T-20261201-02` | 🔴 未做 | 低 | 將 Prompt Caching 四項前綴／斷點觀測候選指標與單一 agent / `/swarm` / `/teamwork` 官方用途及高耗額提醒補入 `docs/model-burn-rate-routing-matrix.md` | `C:\GitHub\ai-inbox\docs\model-burn-rate-routing-matrix.md` | [2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval](./notes/2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval.md) | 2026-12-01 |
| `T-20261201-03` | 🔴 未做 | 低 | 將三段式對話輔助建議架構（無障礙抽出／必要時 OCR 兜底 → Jev 門檻判斷 → 回覆生成）與 Vercel AI Gateway Free Tier `HTTP 400` 截圖診斷補入 `docs/system-one-decision-model-landscape.md` | `C:\GitHub\ai-inbox\docs\system-one-decision-model-landscape.md` | [2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval](./notes/2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval.md) | 2026-12-01 |
| `T-20261203-01` | 🔴 未做 | 低 | 唯讀核對 Anthropic 原文《Lessons from Building Claude Code: How We Use Skills》與 Claude／Codex 官方文件，將「九類職責對照與混雜拆分準則」、「觸發式 `description` 寫法」與「`Gotchas`／目錄清理準則」補入 `docs/agent-skills-curation-and-context-budget-spec.md` | `C:\GitHub\ai-inbox\docs\agent-skills-curation-and-context-budget-spec.md` | [2026-12-03-yangmicky-anthropic-9-skill-categories-eval](./notes/2026-12-03-yangmicky-anthropic-9-skill-categories-eval.md) | 2026-12-03 |
| `T-20261204-01` | 🔴 未做 | 低 | 產出 Windows 11 OpenSSH 後量子加密（PQC）遷移評估與不改機檢核規格 `docs/windows-ssh-pqc-assessment.md`（對照系統 `9.5p2`、Git `10.6p1` 與 `Win32-OpenSSH 10.4 Preview` 三方案） | `C:\GitHub\ai-inbox\docs\windows-ssh-pqc-assessment.md`（收錄於集群 3；**僅做唯讀排查分析與撰寫決策文件，嚴禁未經維護者明確同意擅自執行 `winget install`、修改系統 `PATH` 或變動 `C:\ProgramData\ssh`**） | [2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval](./notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md) | 2026-12-04 |
| `T-20261204-02` | 🔴 未做 | 低 | 盤點跨 Agent（Claude Code / Codex / Antigravity）MCP Server 設定差異並產出唯讀對等檢查規格 `docs/cross-agent-mcp-parity-spec.md` | `C:\GitHub\ai-inbox\docs\cross-agent-mcp-parity-spec.md`（收錄於集群 1；對照 `C:\GitHub\agent-assets\docs\DECISIONS.md`，**嚴禁讀取、印出或寫入任何 API Key、Token、Header 憑證內容，且不得未經核准同步安裝或啟用新 MCP**） | [2026-12-04-raymondhouch-claude-code-codex-migration-eval](./notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md) | 2026-12-04 |
| `T-20261205-01` | 🔴 未做 | 低 | 在隔離測試目錄實測 `open-slide`（`@open-slide/cli`）於 Windows 11 的中文簡報製作與 HTML／PDF／PPTX 匯出品質，產出 `docs/open-slide-windows-export-eval.md` | `C:\GitHub\ai-inbox\docs\open-slide-windows-export-eval.md`（收錄於集群 2；測試工作區僅限暫存隔離目錄，**不全域安裝 `open-slide` skills 至本機設定目錄，亦不把測試專案提交進本 repo**） | [2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval](./notes/2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md) | 2026-12-05 |
| `T-20261205-02` | 🔴 未做 | 低 | 評估「網頁版 AI（Gemini/ChatGPT）透過 Streamable HTTP MCP 接棒本地工作區」的 Windows 最小安全邊界與唯讀/沙盒設計，整合入 `docs/google-ai-pro-ecosystem-and-credit-routing.md`（銜接 `T-20261122-03`） | `C:\GitHub\ai-inbox\docs\google-ai-pro-ecosystem-and-credit-routing.md`（收錄於集群 3；**不直接安裝或於本機啟動 `729-chazi/web-ai-local-mcp`，亦不對外開放具 `run_command` 權限的公網隧道**） | [2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval](./notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md) | 2026-12-05 |
| `T-20261205-03` | 🔴 未做 | 低 | 在隔離測試環境實測 `chrome-devtools` 獨立 CLI 模式（含 `--no-usage-statistics --no-performance-crux`）於 Windows 11 的運作與除錯實用性，產出選型備忘 `docs/chrome-devtools-cli-eval.md` | `C:\GitHub\ai-inbox\docs\chrome-devtools-cli-eval.md`（收錄於集群 3；**不寫入全域 `~/.claude.json`／`~/.codex/config.toml` MCP 清單，測試時嚴禁連接含真實登入 Session 的個人 Chrome Profile**） | [2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval](./notes/2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval.md) | 2026-12-05 |
| `T-20261205-04` | 🔴 未做 | 低 | 靜態安檢並隔離實測 `escape9th/x-post-reader`（`scripts/xpost.py`）於 Windows 11 免 Cookie 讀取 X 推文、串文與回覆，評估作為 `agent-reach` Twitter 替代路由 | `C:\GitHub\ai-inbox\docs\x-post-reader-fxembed-eval.md`（收錄於集群 3；**先以 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 掃描通過後再於暫存目錄執行，不寫入全域 `~/.claude/skills/` 亦不啟用 MCP server**） | [2026-12-05-ryanchou0210-x-post-reader-fxembed-eval](./notes/2026-12-05-ryanchou0210-x-post-reader-fxembed-eval.md) | 2026-12-05 |
| `T-20261205-05` | 🔴 未做 | 低 | 比較 `thesysdev/openui`（OpenUI Lang）與 `vercel-labs/json-render` 的輸出 Token 實測差距與 `@openuidev/browser-bundle` 零構建嵌入可行性，產出選型備忘 `docs/openui-vs-json-render-eval.md` | `C:\GitHub\ai-inbox\docs\openui-vs-json-render-eval.md`（收錄於集群 2；僅做隔離環境實測與選型文件，**不接入 `@openuidev/observability-cloud` 雲端上報，亦不替換既有 `assets/` 單檔 HTML 展示規範**） | [2026-12-05-otto-scope-thesysdev-openui-genui-eval](./notes/2026-12-05-otto-scope-thesysdev-openui-genui-eval.md) | 2026-12-05 |
| `T-20261205-06` | 🔴 未做 | 低 | 在隔離暫存目錄實測 `npx -y forma-3d`（WASM CLI）於 Windows 11 的 3D 建模、`.glb`／4 視圖 PNG／SVG 匯出與 `lint` 檢驗，產出 `docs/forma-rust-3d-eval.md` | `C:\GitHub\ai-inbox\docs\forma-rust-3d-eval.md`（收錄於集群 2；**僅於系統暫存目錄以 `npx -y forma-3d` CLI 實測，不安裝全域 MCP Server，不內嵌 GPL-3.0 原始碼**） | [2026-12-05-cxuanai-wrong-nebula-forma-rust-3d-eval](./notes/2026-12-05-cxuanai-wrong-nebula-forma-rust-3d-eval.md) | 2026-12-05 |
| `T-20261205-08` | 🔴 未做 | 低 | 對 `Domush/antigravity-plugin-context-mode` 執行靜態安全掃描並評估其與本機 Context 壓縮規範的差異，同時整理 `modelcontextprotocol/ext-apps` 側欄開發邊界至 `docs/antigravity-context-mode-and-ext-apps-eval.md` | `C:\GitHub\ai-inbox\docs\antigravity-context-mode-and-ext-apps-eval.md`（收錄於集群 1；**先經 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 檢驗後才可評估，不直接安裝進 `~/.gemini/config/plugins/`，亦不以 `cospan` 取代既有 `agent-relay`**） | [2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval](./notes/2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval.md) | 2026-12-05 |
| `T-20261205-09` | 🔴 未做 | 低 | 驗證 `firecrawl-local` 在 Windows 11 的編譯／運行可行性、純離線不回退雲端設定與對照 `Scrapling` 分工，產出 `docs/firecrawl-local-windows-eval.md` | `C:\GitHub\ai-inbox\docs\firecrawl-local-windows-eval.md`（收錄於集群 3；**不直接寫入全域 `~/.claude.json`／Hermes 預設設定，對外測試僅抓少量公開靜態文件頁並設限速，避免被封本機 IP**） | [2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval](./notes/2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval.md) | 2026-12-05 |
| `T-20261205-10` | 🔴 未做 | 低 | 將台灣一人開發者跨國金流（Creem／Paddle／Polar／台灣在地金流）選型決策樹、Creem 審核前置檢核清單與海外所得邊界補入 `docs/ai-monetization-playbook-and-index.md` | `C:\GitHub\ai-inbox\docs\ai-monetization-playbook-and-index.md`（收錄於集群 4；僅作架構選型與合規檢核文件補充，**不提供避稅建議，台灣端稅務聲明明確標示須諮詢專業會計師**） | [2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval](./notes/2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval.md) | 2026-12-05 |
| `T-20261205-12` | 🔴 未做 | 低 | 唯讀審查 `sresarehumantoo/ARTEX-CC` 之 `egress governor`、憑證加密與 `Coverage Matrix` 設計，整理自有服務授權黑箱自測隔離規範至 `docs/artex-cc-authorized-pentest-eval.md` | `C:\GitHub\ai-inbox\docs\artex-cc-authorized-pentest-eval.md`（收錄於集群 3；**僅作唯讀原始碼審查與隔離規範設計，禁止對任何非本機／非自有授權目標執行測試，亦不得將 `artex-cc` 掛入全域 MCP 或安裝系統級 Proxy CA**） | [2026-12-05-skillsllm-artex-cc-autonomous-pentest-mcp-eval](./notes/2026-12-05-skillsllm-artex-cc-autonomous-pentest-mcp-eval.md) | 2026-12-05 |
| `T-20261205-13` | 🔴 未做 | 低 | 唯讀審查 `ninedter/llm-usage-tracker` 四家采集器（Claude / Codex / Grok / Antigravity）之憑證安全與 Windows 11 相容性，評估自架或借鏡 `collector.py` 架構至 `docs/llm-usage-tracker-windows-eval.md` | `C:\GitHub\ai-inbox\docs\llm-usage-tracker-windows-eval.md`（收錄於集群 1；**先做唯讀原始碼與安全檢查，不直接執行來路不明 Docker build 或安裝全域 IDE 擴充套件，亦不修改現有排程腳本**） | [2026-12-05-ninedter-llm-usage-tracker-v030-eval](./notes/2026-12-05-ninedter-llm-usage-tracker-v030-eval.md) | 2026-12-05 |
| `T-20261205-14` | 🔴 未做 | 低 | 對 `NiazMorshed2007/reanimate` 執行靜態安全掃描並評估 Windows 11 + Bun 1.1+ 相容性，整理「2–3 秒短動效 Frame-Diff 自驗證」與 Remotion／UI 整合規範至 `docs/reanimate-motion-skill-eval.md` | `C:\GitHub\ai-inbox\docs\reanimate-motion-skill-eval.md`（收錄於集群 2；**先經 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 檢驗後才可評估，不直接執行 `npx skills add -g` 寫入全域 skills，亦嚴禁複製商用受版權保護之完整產品動畫**） | [2026-12-05-nick-saraev-reanimate-motion-skill-eval](./notes/2026-12-05-nick-saraev-reanimate-motion-skill-eval.md) | 2026-12-05 |
| `T-20261205-15` | 🔴 未做 | 低 | 對 `JuneYaooo/rea-video` 執行靜態安全掃描並於隔離 venv 實測一支短片的 `VIDEO.md` 拆片流程，評估與 `code-as-video-studio` 整合邊界至 `docs/rea-video-windows-eval.md` | `C:\GitHub\ai-inbox\docs\rea-video-windows-eval.md`（收錄於集群 2；**先經 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 檢驗後才可於獨立 venv 試跑，不直接安裝進全域 Claude／Codex 外掛，亦須注意首次下載 ONNX 模型約 216–411 MB 之磁碟與來源安全性**） | [2026-12-05-robonuggets-rea-video-shot-forensics-eval](./notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md) | 2026-12-05 |
| `T-20261205-16` | 🔴 未做 | 低 | 彙整四層 PQC（`X25519MLKEM768` / OpenSSL 3.5 / Cloudflare Tunnel 回源 / IaC 政策）唯讀健檢清單至 `docs/production-smoke-security-checklist.md`（銜接 `T-20261204-01`） | `C:\GitHub\ai-inbox\docs\production-smoke-security-checklist.md`（收錄於集群 3；**僅增補唯讀健檢清單與風險分級規範，嚴禁擅自升級本機或遠端主機之 OpenSSL/OpenSSH、變更雲端 LB 設定或輸出任何金鑰內容**） | [2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval](./notes/2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval.md) | 2026-12-05 |
| `T-20261205-17` | 🔴 未做 | 低 | 唯讀審查 `steve19860004/live-subtitle-pc` 之指定 App 音訊擷取（`native/`）、`Breeze-ASR-26` 台語管線與 `GPL-3.0`／`CC-BY-NC` 授權邊界，記錄至 `docs/live-subtitle-pc-eval.md` | `C:\GitHub\ai-inbox\docs\live-subtitle-pc-eval.md`（收錄於集群 2；**先執行靜態安全檢視，不直接下載執行未簽章之 Release `.exe`，亦不將 `NLLB-200 (CC-BY-NC 4.0)` 用於商業產品流程**） | [2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval](./notes/2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md) | 2026-12-05 |
| `T-20261206-01` | 🔴 未做 | 低 | 補充 Colab 遠端 Web UI 隧道安全與 SSD／Drive 分層規範至 `docs/google-colab-cli-gpu-workflow.md`（銜接 `T-20261205-07`） | `C:\GitHub\ai-inbox\docs\google-colab-cli-gpu-workflow.md`（收錄於集群 3；與 `T-20261205-07` 同檔案分工，先確認或併同 `T-20261205-07` 完成；**禁止於規範中推薦在掛載完整 `MyDrive` 的 Colab VM 上使用無身分驗證之 `*.trycloudflare.com` + `--enable-cors-header` 公網暴露組合**） | [2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval](./notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md) | 2026-12-06 |
| `T-20261206-02` | 🔴 未做 | 低 | 撰寫確定性代理指標與只降不升 CI 效能門檻規格 `docs/ai-performance-ratchet-spec.md` | `C:\GitHub\ai-inbox\docs\ai-performance-ratchet-spec.md`（收錄於集群 1；僅產出通用效能方法論與本機可重現檢核規格，無須更動業務專案程式碼） | [2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval](./notes/2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval.md) | 2026-12-06 |
| `T-20261206-05` | 🔴 未做 | 低 | 建立《Agent Loop vs Graph 編排架構選型與 Edge 契約規範》`docs/loop-vs-graph-decision-guide.md`（銜接 `T-20261206-04`） | `C:\GitHub\ai-inbox\docs\loop-vs-graph-decision-guide.md`（收錄於集群 1；與 `T-20261206-04` 程式化編排規格互補，偏重架構選型門檻與邊界契約） | [2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval](./notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md) | 2026-12-06 |
| `T-20261206-06` | 🔴 未做 | 低 | 萃取 Anthropic OSS Scanner 之離線 `Dockerfile` 沙盒隔離、`.oss-scanner/threat_model.md` 威脅邊界契約與依賴過濾規範，產出 `docs/oss-scanner-threat-model-and-sandbox-patterns.md` | `C:\GitHub\ai-inbox\docs\oss-scanner-threat-model-and-sandbox-patterns.md`（收錄於集群 2；僅沉澱防禦性架構規格與 `threat_model.md` 範本設計，不報名外部服務亦不將本機私有專案提交至外部掃描器） | [2026-12-06-anthropic-oss-scanner-newmobilelife-eval](./notes/2026-12-06-anthropic-oss-scanner-newmobilelife-eval.md) | 2026-12-06 |
| `T-20261206-07` | 🔴 未做 | 低 | 唯讀追蹤 Sierra `Personal Agent Protocol (Poppy)` 草案細節，並彙整七大 Agent 協議分層對照表至 `docs/agent-protocol-stack-comparison.md` | `C:\GitHub\ai-inbox\docs\agent-protocol-stack-comparison.md`（收錄於集群 3；僅產出唯讀協議比較與架構選型文件，不實作任何商務金流串接） | [2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval](./notes/2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval.md) | 2026-12-06 |
| `T-20261206-09` | 🔴 未做 | 低 | 唯讀對照 `deancourse/git-worktree-demo` 之 `.agent/skills`（`git-worktree-design`／`git-smart-commit`／`git-pr-description`）與 `exec-worktree-spec.md`，補入多 Worktree SPEC、Commit 分群與 Review 友善 PR 契約至 `docs/multi-agent-parallel-dispatch-spec.md` | `C:\GitHub\ai-inbox\docs\multi-agent-parallel-dispatch-spec.md`（收錄於集群 1；僅透過 GitHub API／唯讀文字整理架構對照，不直接覆寫本機 `~/.gemini/config/skills/using-git-worktrees/` 或 Antigravity 全域工作流） | [2026-12-06-deanlin-git-worktree-agent-skills-collab-eval](./notes/2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md) | 2026-12-06 |
| `T-20261206-10` | 🔴 未做 | 低 | 萃取 MECE 分類工具箱與 Double Diamond 四階段產品企劃方法論（任務切分 Persona、Barrett 情緒粒度、CBT/ACT/EFT 三軌解法與可量化 Validation 假設），補入 `docs/ai-agency-delivery-playbook.md` | `C:\GitHub\ai-inbox\docs\ai-agency-delivery-playbook.md`（收錄於集群 4；因上游倉庫無 `LICENSE`，嚴禁直接複製 `product-planning-skill/SKILL.md` 原文或大量模板段落，須改寫為原創方法論檢核清單並標明來源出處） | [2026-12-06-mrpm-mece-and-product-planning-skill-eval](./notes/2026-12-06-mrpm-mece-and-product-planning-skill-eval.md) | 2026-12-06 |
| `T-20261206-11` | 🔴 未做 | 低 | 將「音訊優先降 Token」、「兩階段疑惑專有名詞先對齊」提示法與剪映文稿匹配錯位／隱私對比補入 `docs/video-transcript-howto.md` | `C:\GitHub\ai-inbox\docs\video-transcript-howto.md`（收錄於集群 2；僅增補流程實務技巧與比較註記，不更動 `tools/video_transcript.py` 程式邏輯） | [2026-12-06-raymondhouch-podcast-ai-transcription-subtitle-eval](./notes/2026-12-06-raymondhouch-podcast-ai-transcription-subtitle-eval.md) | 2026-12-06 |
| `T-20261206-12` | 🔴 未做 | 低 | 撰寫自架 n8n `2.x → 3.4+` 升級避坑與 Google Custom OAuth2 恢復檢核表 `docs/n8n-selfhosted-upgrade-and-oauth-checklist.md` | `C:\GitHub\ai-inbox\docs\n8n-selfhosted-upgrade-and-oauth-checklist.md`（收錄於集群 3；**僅撰寫離線工程備忘與檢核規格，依 `C:\GitHub\n8n\ROADMAP.md` 維護者未指示恢復前，嚴禁重啟實例、修改 `C:\GitHub\n8n\*.json` 或存取任何實際憑證／Token**） | [2026-12-06-n8n-official-docs-3x-jev-oauth-eval](./notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md) | 2026-12-06 |

### 🟢 已做（181 項）與 ⚪ 不做（92 項）歷史紀錄

> 為避免 `README.md` 過度膨脹（耗費 Agent 讀取 token），已完成與已關閉任務明細已拆分至 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)。
<!-- END GENERATED: tasks -->

---

## 📚 文章分析索引（Notes Index）

<!-- BEGIN GENERATED: index -->
> 顯示最近 30 篇（全庫共 273 篇，完整歷史索引見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。

| 日期 | 狀態 | 文章標題 / 主題 | 核心標籤 | 衍生任務（已做/有效） |
| :---: | :---: | :--- | :--- | :---: |
| 2026-12-06 | ⚪ | [人人都是產品經理雙文合併評估（花叔／數字生命卡茲克）：AI 逆向與 Clean-Room 風潮下「軟體護城河」的拆解與個人防線（歸檔備查）](./notes/2026-12-06-woshipm-rea-adobe-cleanroom-software-moats-eval.md) | `reverse-engineering`, `clean-room`, `rea` | 0 / 0 |
| 2026-12-06 | ⚪ | [人人都是產品經理（轉載騰訊技術工程 daryl）《Jev 工程實踐與 fast-jev-compaction》拆解評析（歸檔備查，銜接 T-20261122-05）](./notes/2026-12-06-woshipm-jev-fast-compaction-engineering-eval.md) | `jev`, `system-one`, `fast-jev-compaction` | 0 / 0 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[人人都是產品經理雙文合併評估（冲量AI／叶小钗）：Graph Engineering vs Agent Loop——五層工程棧、執行序非相依陷阱與何時該用 Graph](./notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md) | `graph-engineering`, `agent-loop`, `context-rot` | 0 / 1 |
| 2026-12-06 | ⚪ | [人人都是產品經理《Agent 時代產品經理的三重轉變》評估：意圖交互、能力編排與按任務成果定價（歸檔備查）](./notes/2026-12-06-woshipm-agent-era-pm-three-shifts-eval.md) | `product-management`, `ai-agent`, `business-model` | 0 / 0 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[TechOrange／Sierra 一手查證：Meta 與 Sierra 推出 Personal Agent Protocol（Poppy）與七大 Agent 協議分層圖譜](./notes/2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval.md) | `personal-agent-protocol`, `poppy`, `agent-protocols` | 0 / 1 |
| 2026-12-06 | ⚪ | [T客邦 n8n × LINE OA 四篇實作食譜合輯：RSS 推播、Google Drive 備份、Apify＋Gemini 美食代理與語音轉繁中（歸檔備查）](./notes/2026-12-06-techbang-n8n-line-oa-recipes-eval.md) | `n8n`, `line-messaging-api`, `gemini` | 0 / 0 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[雷蒙《Podcast 訪談精華稿 AI 寫作流 × Gemini AI Studio 字幕生成》（含 10 張文章配圖與 12 分鐘 YouTube 字幕教學核對）](./notes/2026-12-06-raymondhouch-podcast-ai-transcription-subtitle-eval.md) | `transcription`, `subtitles`, `srt` | 0 / 1 |
| 2026-12-06 | ⚪ | [雷蒙週報 #171《個人 AI 代理人開發實驗：三合一 IDE Symlink 與日常收集寫作迴圈》（含 4 張工作台截圖與讀者留言）歸檔備查](./notes/2026-12-06-raymondhouch-newsletter-171-agent-experiment-eval.md) | `personal-agent`, `obsidian`, `symlink` | 0 / 0 |
| 2026-12-06 | ⚪ | [電腦玩物（Esor）《ChatGPT 專案管理多個 AI 員工實戰流程》（含 22 張截圖、留言與 9 分鐘 YouTube 影片）歸檔備查](./notes/2026-12-06-playpcesor-chatgpt-ai-team-employees-workflow-eval.md) | `chatgpt-projects`, `multi-agent`, `context-isolation` | 0 / 0 |
| 2026-12-06 | ⚪ | [軟體玩家《Claude Marketplace 開張：2,000+ 連接器與外掛解析》歸檔備查（已由 2026-11-26 一手評析與實測覆蓋）](./notes/2026-12-06-pcrookie-claude-marketplace-secondary-guide-eval.md) | `claude-marketplace`, `mcp`, `connectors` | 0 / 0 |
| 2026-12-06 | ⚪ | [n8n 中文社群教學生態地圖：Darks 學習站／Portaly、Akashio 現代魔法與 Darrell 2.x 實測避坑紀錄（歸檔備查）](./notes/2026-12-06-n8n-zh-community-resources-map-eval.md) | `n8n`, `community-resources`, `changelog` | 0 / 0 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[n8n 官方技術基準與 3.x 演進（v3.4/3.5 GitHub、TypeSafe AI Jev 節點、Git Promote 與 Google Custom OAuth2）](./notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md) | `n8n`, `changelog`, `oauth2` | 0 / 1 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[Mr. PM 下午先生雙文＋22 分鐘 YouTube 實作合併評估：MECE 框架百寶箱與 product-planning-skill（Double Diamond × CBT/ACT/EFT）](./notes/2026-12-06-mrpm-mece-and-product-planning-skill-eval.md) | `mece`, `product-planning`, `double-diamond` | 0 / 1 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[電腦王阿達／GitHub 實查《Open Design（nexu-io/open-design）》：111K Stars 開源設計代理工作區、151 套 DESIGN.md 與 HyperFrames](./notes/2026-12-06-kocpc-open-design-claude-design-oss-eval.md) | `open-design`, `design-md`, `hyperframes` | 0 / 1 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[InfoQ／Anthropic《Claude Managed Agents 動態工作流》一手文件查證：程式化編排、completed 隱性失敗陷阱與本地 run-workflow 對照](./notes/2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md) | `dynamic-workflows`, `managed-agents`, `multiagent-orchestration` | 0 / 1 |
| 2026-12-06 | ⚪ | [林鼎淵×雷蒙三十《n8n 核心節點模式、SEO 關鍵字矩陣與客製群發實戰》（含 36 分鐘 YouTube 實作逐字稿與本機備份對照）歸檔備查](./notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md) | `n8n`, `loop-over-items`, `webhook` | 0 / 0 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[林鼎淵《Git Worktree 實戰×Agent Skills 協作體系》（含 31 分鐘 YouTube 實作影片逐字稿與技能原始碼核對）](./notes/2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md) | `git-worktree`, `agent-skills`, `pnpm` | 0 / 1 |
| 2026-12-06 | ⚪ | [關鍵應用《Loop Engineering 自我修正 AI 迴圈》評估：ReAct 四步、loopmaxxing 與 exec 沙盒風險（歸檔備查，銜接 T-20261206-05）](./notes/2026-12-06-chtouch-loop-engineering-self-correcting-eval.md) | `loop-engineering`, `react`, `self-correcting-loop` | 0 / 0 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[陳辰鈺《Google AI Pro 200 Colab 單元一鍵部署 ComfyUI ZIT V7》實碼稽核：SSD／Drive 分層、`uv` 防護與無驗證 Cloudflare 隧道風險](./notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md) | `google-colab`, `comfyui`, `google-ai-pro` | 0 / 1 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[數位時代／Anthropic《兩週讓 claude.ai 快 3 倍》一手查證：確定性代理指標、只降不升 CI 門檻與 V8／Chrome 實戰坑點](./notes/2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval.md) | `claude-code`, `performance`, `ci-ratchet` | 0 / 1 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[Anthropic OSS Scanner 開源免費漏洞掃描服務與一手文件查證：零人工分流、離線 Docker 沙盒與 threat_model.md 契約](./notes/2026-12-06-anthropic-oss-scanner-newmobilelife-eval.md) | `oss-scanner`, `anthropic`, `claude-mythos` | 0 / 1 |
| 2026-12-06 | 🔴 | ⏳ 待獨立審查｜[InfoQ／人人都是產品經理《Claude Code 團隊程式碼審查自動化》雙源與 Anthropic 原文查證：7 層防線、3 輪收斂機制與基線隔離對照](./notes/2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md) | `code-review`, `verification`, `review-pipeline` | 0 / 1 |
| 2026-12-06 | ⚪ | [X 與電腦王阿達雙源合併評估：Marcos Hernanz 60B-Token 極簡 AGENTS.md 與 OpenAI《GPT-6 Astra 規則瘦身》中文解析（歸檔備查，銜接 T-20261128-01／04）](./notes/2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md) | `agents-md`, `skills`, `gpt-6-astra` | 0 / 0 |
| 2026-12-05 | 🔴 | ⏳ 待獨立審查｜[yangmicky《Antigravity 4 外掛 + 2 自製側欄 Panel》評估：MCP Apps (ext-apps)、Context Mode 省額度與跨 AI 派工對照](./notes/2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval.md) | `antigravity`, `mcp-apps`, `context-mode` | 0 / 1 |
| 2026-12-05 | ⚪ | [Will 保哥《Muse Bot 邀請碼交換所（10 億 Tokens 活動）》評估：閉源雲端託管 Agent 定位與不導入決議](./notes/2026-12-05-will-muse-bot-invite-1b-tokens-eval.md) | `muse-bot`, `cloud-agent`, `promotion` | 0 / 0 |
| 2026-12-05 | 🔴 | ⏳ 待獨立審查｜[sw_ai_life《Firecrawl Local Rust 本機整站爬取》評估：單一執行檔架構、與 Scrapling 分工、本機 IP 封鎖風險及 Windows 編譯門檻](./notes/2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval.md) | `firecrawl`, `rust`, `web-crawling` | 0 / 1 |
| 2026-12-05 | ⚪ | [suki_bb22《Antigravity 操控瀏覽器做 AI 短劇（AI9app Skill）》評估：高 Token 消耗、閉源付費 SaaS 導流與歸檔決議](./notes/2026-12-05-suki-bb22-ai9app-browser-video-skill-eval.md) | `ai-video`, `browser-automation`, `antigravity` | 0 / 0 |
| 2026-12-05 | 🔴 | ⏳ 待獨立審查｜[吳秉承《即時繁中字幕（live-subtitle-pc）》評估：SenseVoice、聯發科 Breeze-ASR-26 台語辨識、指定 App 音訊與授權邊界](./notes/2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md) | `live-subtitle`, `sensevoice`, `taiwanese` | 0 / 1 |
| 2026-12-05 | 🔴 | ⏳ 待獨立審查｜[SkillsLLM《ARTEX-CC 自主滲透測試 MCP（71 工具＋雙圖探索）》評估：Coverage Matrix 借鏡、AGPL-3.0 與授權自測隔離邊界](./notes/2026-12-05-skillsllm-artex-cc-autonomous-pentest-mcp-eval.md) | `mcp`, `security`, `pentest` | 0 / 1 |
| 2026-12-05 | ⚪ | [sdrmsung《AI OS 四階段九大類 Agents 與 Antigravity 拓撲儀表板》評估：對照本機四層治理與現有系統覆蓋率](./notes/2026-12-05-sdrmsung-ai-os-4-stage-9-agents-eval.md) | `multi-agent`, `antigravity`, `agent-architecture` | 0 / 0 |
<!-- END GENERATED: index -->

---

## 🕸️ 核心知識圖譜與四大主題集群（Knowledge Clusters）

<!-- BEGIN GENERATED: clusters -->
全庫筆記圍繞「AI 程式開發工業化與多代理協同」形成四個互相引用的集群：

**集群 1：多 Agent 共同大腦、通訊與協同調度**
- 記憶繼承與共用大腦：[Idle Compaction 與 cc-session-reader](./notes/2026-10-17-claude-code-idle-compaction-cc-session-reader.md)、[Claude-Mem 跨 Session 記憶](./notes/2026-10-17-claude-mem-autocompact-context.md)、[AI 共同大腦全景規劃](./notes/2026-10-19-ai-shared-brain-multi-agent-architecture.md)、[AI 共用記憶與三 Agent 全景](./notes/2026-10-26-ai-shared-memory-template-team-collaboration.md)
- 模型路由與配額分流：[/model opusplan 與 /advisor 雙軌架構](./notes/2026-10-17-model-routing-opusplan-advisor.md)、[0x Alpha (GLM-5.3-Flash) 1M 模型](./notes/2026-10-21-0x-alpha-glm-5-3-flash-1m-context.md)、[Sol/Astra/Luna 燒額與快取觀察](./notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md)、[Claude Code四級模型分工架構](./notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)、[Magpie本地多Agent模型網關](./notes/2026-10-31-yetone-magpie-local-ai-gateway-smart-routing.md)、[Copilot Fusion 模型分派評估](./notes/2026-11-07-github-copilot-fusion-model-routing-cascade-critique.md)、[Claude原生/advisor指令評估](./notes/2026-11-08-claude-code-builtin-advisor-command-evaluation.md)、[colibri三層MoE推理與System One決策](./notes/2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md)
- 跨 CLI 與階層派工：[Opus 規劃顧問 + 多 Agent 降維外包](./notes/2026-10-17-cross-cli-subagent-orchestration-space-bunny.md)、[Herdr 終端復用 + Magpie 統一網關](./notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md)、[ChatGPT-6.1 全景實測與工具鏈映射](./notes/2026-10-26-chatgpt-6-1-gpt-work-codex-skills-practitioner-guide.md)、[Going Li 四 Agent 派工與五路工具流](./notes/2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md)、[Claude Code四角色動態調用原則](./notes/2026-11-01-claude-code-four-role-dispatch-runtime-rules.md)、[保哥Opus+Haiku動態工作流實測](./notes/2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark.md)
- A2A 通訊與協同工作區：[Crossroad A2A 跨機器寄信](./notes/2026-10-19-crossroad-a2a-agent-mail-relay.md)、[agent-relay Phase 4：工人擴充、跨機器回傳與驗收合併](./notes/2026-10-21-agent-relay-pipeline-phase4.md)、[feedback-desk 客戶工單與 AI 交接](./notes/2026-10-24-feedback-desk-client-ticket-ai-handoff.md)、[Block Buzz 協同工作區](./notes/2026-10-26-block-buzz-nostr-agent-workspace.md)、[Codync 開源 Agent 中繼](./notes/2026-10-26-codync-open-source-agent-relay-fallback.md)、[feedback-desk 開源 Agent 工單系統](./notes/2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff.md)、[OpenBot本地優先Agent工作台](./notes/2026-10-31-openbot-local-first-multi-agent-desktop-workspace.md)、[Agent-Autoloop事件溯源與掛起零消耗](./notes/2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend.md)
- 桌面操控與代理身分：[GitHub Apps S2S代理人身分認證](./notes/2026-10-31-github-apps-server-to-server-copilot-agent-workload-identity.md)、[Vercel Labs agent-desktop無障礙樹操作](./notes/2026-11-01-vercel-labs-agent-desktop-accessibility-tree-computer-use.md)
- 工程紀律與設計審查：[pstack 方法論與 TDD 驗證](./notes/2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md)、[AI 接案確定性與價值報價工程](./notes/2026-10-26-ai-freelance-certainty-pricing-and-dod-spec.md)、[Karpathy 四大原則工程加固](./notes/2026-10-28-karpathy-claude-md-four-rules-engineering-hardening.md)、[Thorsten Ball 15 條 Agent 實戰哲學](./notes/2026-10-28-thorsten-ball-how-i-work-with-agents-2026.md)、[Google大象金魚模型EGM軟體設計審查](./notes/2026-11-02-google-elephant-goldfish-model-software-design-review.md)、[麥克風給Agent的8條防過度設計規約](./notes/2026-11-02-microphone-anti-overengineering-eight-agent-rules.md)、[Google Harness²雙層遞迴優化](./notes/2026-11-08-google-research-harness2-recursive-agent-harnessing.md)
- 會話模式與節奏控制：[Claude-Work-Mode三態架構深挖](./notes/2026-11-08-dustin-gmat-danyuchn-claude-work-mode-session-modes.md)
- Agent安全與沙盒隔離：[OpenMausBot沙盒與架構深挖](./notes/2026-11-08-otto-scope-openmausbot-local-vm-agent-fleet.md)
- Agent排程與額度管理：[ClaudeCode五小時額度自喚醒](./notes/2026-11-10-darkschen-claude-code-5-hour-limit-self-wakeup-loop.md)
- Claude配額管理：[Duet申請送Resets](./notes/2026-11-12-austinlo49-claude-duet-resets-fable52.md)
- 簡報工作流：[Claude Artifacts簡報](./notes/2026-11-13-hujiaxi-claude-code-artifacts-slides-canva-killer.md)
- Terra額度路由：[Terra額度與Fast倍率核實](./notes/2026-11-14-gpt-6-1-terra-codex-work-quota-fast-mode-routing.md)
- 多session管理：[總PM與claude-inbox](./notes/2026-11-14-jackle-chen-claude-code-super-pm-and-claude-inbox.md)
- 一人接案Agency系統：[AI一人接案Agency](./notes/2026-11-15-ai-native-agency-retainer-and-org-playbook.md)
- Claude資安存取：[Mythos資安資格申請](./notes/2026-11-15-claude-mythos-cyber-verification-program.md)
- PR錄影證據交付：[跨Agent PR錄影交付](./notes/2026-11-15-cross-agent-pr-demo-video-delivery-workflow.md)
- 24x7常駐Agent：[24x7地端Agent架構](./notes/2026-11-15-hujiaxi-24x7-local-agent-cluster-architecture.md)
- 多模型省額角色路由：[多AI分權省額路由](./notes/2026-11-15-multi-ai-20-dollar-role-routing-anti-fake-green.md)
- 混合型Harness：[Pi混合型Harness](./notes/2026-11-15-pi-hybrid-harness-codex-claude-antigravity.md)
- 記憶交接與去噪對照：[不綁定單一AI本地系統](./notes/2026-11-16-isaac-wong-ai-agnostic-local-workflow-comments.md)
- 標題黨查核與Prompt：[Claude Council查核](./notes/2026-11-18-claude-ai-council-prompt-fact-check.md)
- Carbon模型路由：[Gemini4 Carbon評測](./notes/2026-11-18-gemini-4-carbon-argon-swarm-evals.md)
- 常駐Agent五原語：[Always-On架構指南](./notes/2026-11-19-anthropic-building-always-on-agents-blueprint.md)
- Swarm實戰與繁中包：[Antigravity蜂群與繁中](./notes/2026-11-19-atonny-shen-antigravity-swarm-tw-pack.md)
- 雙CLI協作生態全景：[Claude+Codex協作全景](./notes/2026-11-19-codex-claude-multi-agent-orchestration-landscape.md)
- 組織化Agent與驗收：[LobeHub與Acceptance](./notes/2026-11-19-lobehub-super-agent-and-acceptance-eval.md)
- 決策路由專用模型：[Gemini Decision 1](./notes/2026-11-20-gemini-decision-1-decisions-api-eval.md)
- GPT-6.2雙模型路由：[GPT-6.2雙模型與路由](./notes/2026-11-20-gpt-6-2-astra-sol-routing-eval.md)
- Sol高性價比路由：[Sol基準與Token效率](./notes/2026-11-20-gpt-6-2-sol-frontiercode-token-efficiency-eval.md)
- Harness記憶哲學：[寫下來Harness記憶](./notes/2026-11-21-ben-thompson-write-things-down-harness-memory.md)
- Neon+AGY效應：[Neon接入AGY三倍](./notes/2026-11-21-infoq-gemini4-neon-antigravity-swe-sweep-harness-eval.md)
- Claude記憶與提示：[Claude17招進階技巧](./notes/2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts.md)
- 交件卡漸進放手：[CubeLV交件卡漸進放手](./notes/2026-11-24-cubelv-handoff-cards-progressive-autonomy.md)
- 單代理四角色工作流：[李廠長4個AI員工工作流評析](./notes/2026-11-24-lichangzhang-4-ai-employees-workflow-patterns.md)
- 程序圖譜自我演化：[Google程序圖譜PG評析](./notes/2026-11-25-google-procedural-graphs-self-evolving-agents.md)
- PR意圖漂移稽核：[長對話PR意圖漂移稽核](./notes/2026-11-26-claude-long-thread-pr-intent-drift-prompt.md)
- 跨會話小問題日誌：[Papercuts跨會話踩坑日誌](./notes/2026-11-26-claude-md-global-papercuts-log-pattern.md)
- Codex額度自動喚醒：[Codex Plus額度自動喚醒](./notes/2026-11-26-codex-plus-quota-reset-auto-wake-tool.md)
- Astra成本與授權：[GPT-6 Astra工作流拆解](./notes/2026-11-26-guijilab-gpt-6-astra-computer-use-eval.md)
- Sol與Luna實測：[GPT-6 Sol與Luna實測](./notes/2026-11-26-nicekate-gpt-6-sol-luna-benchmark.md)
- 官方設定與技能包：[Anthropic五大開源倉庫](./notes/2026-11-28-ai-chill-anthropic-five-official-repos-eval.md)
- 權責邊界與夜班：[權責紅線與夜班治理](./notes/2026-11-29-agent-governance-hatakeyama-and-night-shift-patterns.md)
- 精簡輸出與生態系：[caveman與ECC生態系](./notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md)
- Hook防呆與交接：[DIRECTOR-WORK防呆](./notes/2026-11-29-casper-lu-director-work-claude-hooks-eval.md)
- 少寫程式決策序：[Ponytail六步決策序](./notes/2026-11-29-ponytail-yagni-decision-order-eval.md)
- 編排反模式省思：[UncleBob單Agent對比編排](./notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md)
- 精簡代理框架評估：[Webwright與AgentsSDK](./notes/2026-11-29-webwright-and-openai-agents-sandbox-eval.md)
- 程式代理知識庫評測：[JioHotstar知識庫評測](./notes/2026-11-30-infoq-jiohotstar-coding-agent-kb-eval.md)
- 規則轉Hook護欄：[Ratchet規則轉Hook](./notes/2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md)
- NeonPrompt快取：[Neon+teamwork快取](./notes/2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval.md)
- 18元件Harness：[18元件Harness評估](./notes/2026-12-02-charliehills-claude-code-18-part-harness-eval.md)
- AGY條款第6條更新：[AGY條款允許agy-p](./notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md)
- 防靜默破壞與轉派：[DoNotSabotage跨模型監控](./notes/2026-12-02-schirano-donotsabotage-claude-research-guard-eval.md)
- 跨Agent搬家評估：[雙棲搬家SSOT評估](./notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)
- 多Session工程治理：[多Session長任務治理](./notes/2026-12-05-chichieh-huang-multi-session-desk-engineering-eval.md)
- Agent架構節流規範：[Anthropic 8模式評估](./notes/2026-12-05-libknowsai-anthropic-8-agent-patterns-eval.md)
- 四家額度集中監控：[LLM Usage Tracker評估](./notes/2026-12-05-ninedter-llm-usage-tracker-v030-eval.md)
- 多Agent架構分類參考：[AI OS九類Agent評估](./notes/2026-12-05-sdrmsung-ai-os-4-stage-9-agents-eval.md)
- 雲端託管Agent動態：[Muse Bot邀請碼評估](./notes/2026-12-05-will-muse-bot-invite-1b-tokens-eval.md)
- AGY外掛與側欄UI：[AGY外掛與側欄評估](./notes/2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval.md)
- AGENTS極簡規約：[AGENTS.md瘦身與極簡範本](./notes/2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md)
- 審查收斂與風險分級：[ClaudeCode審查收斂架構](./notes/2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md)
- 效能代理門檻循環：[Anthropic 3倍效能衝刺](./notes/2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval.md)
- LoopEng對照歸檔：[Loop Engineering與loopmaxxing](./notes/2026-12-06-chtouch-loop-engineering-self-correcting-eval.md)
- Worktree協作：[Git Worktree×Skills協作](./notes/2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md)
- 程式化工作流編排：[Anthropic動態工作流架構](./notes/2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md)
- 個人代理週報實驗：[雷蒙週報171個人代理實驗](./notes/2026-12-06-raymondhouch-newsletter-171-agent-experiment-eval.md)
- Loop與Graph：[Loop與Graph工程分工](./notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md)

**集群 2：Code-as-Video、視覺動效與 Generative UI**
- 審美防線與字型排版：[Shipper 反 AI 罐頭設計](./notes/2026-10-17-shipper-epstein-md-anti-ai-slop.md)、[TasteSkill v2](./notes/2026-10-17-tasteskill-v2-anti-slop-frontend.md)
- 視覺工件與互動 UI：[靶心人故事編輯器](./notes/2026-10-18-target-story-generative-ui-editor.md)、[answer-me-with-html 視覺工件](./notes/2026-10-26-answer-me-with-html-visual-agent-artifacts.md)、[保哥 answer-me-with-html 繁中 Fork 評估](./notes/2026-11-07-willh-doggy8088-answer-me-with-html-zhtw-fork.md)
- WebGL與3D重建：[3D Model Anything](./notes/2026-10-26-3d-model-anything-iphone-lidar-threejs.md)、[DVK Lab 70款WebGL Shader組件](./notes/2026-10-31-dvk-lab-70-webgl-shader-hero-sections.md)
- 開源剪輯與動效提示庫：[Reelbird 開源螢幕錄影](./notes/2026-10-17-reelbird-open-source-screen-recorder.md)、[Awesome Opus 5.5 Videos](./notes/2026-10-18-awesome-opus5-5-videos-prompt-zoo.md)、[OpenCut開源視訊編輯器與AI Agents](./notes/2026-11-02-opencut-open-source-capcut-alternative-video-editor.md)
- 提示詞工程與上下文：[Claude垂直領域Skill與MCP生態盤點](./notes/2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md)
- 前端動態與提示詞工程：[Motion-Library網頁動效庫](./notes/2026-11-08-darkthread-kittenjam-motion-library-frontend-animation-prompts.md)
- 提示詞工程與自媒體：[YouTube八大提示詞vsAgentSkill對照](./notes/2026-11-08-jackiechin073-claude-youtube-8-prompts-vs-agent-skills.md)
- 垂直工作流技能包：[GitHub週榜五大ClaudeSkills](./notes/2026-11-09-goodjobai-five-trending-claude-skills.md)
- AI工具整合：[Meta Astryx設計系統](./notes/2026-11-11-aiposthub-meta-astryx-open-source-design-system-agent-ready.md)
- AI影片剪輯：[Editkin免費AI剪輯](./notes/2026-11-13-hao0321-editkin-free-ai-video-editor-windows.md)
- 綠幕合成廣告管線：[Audio-First綠幕廣告管線](./notes/2026-11-15-audio-first-greenscreen-ai-commercial-pipeline.md)
- 前端WebGPU修圖：[WebGPU修圖Prompt評估](./notes/2026-11-15-browser-webgpu-photo-video-editor-prompt-eval.md)
- HiggsMCP覆盤：[HiggsfieldMCP影片覆盤](./notes/2026-11-15-higgsfield-mcp-opus55-video-review-report.md)
- 16格關鍵幀舞步：[16格舞步表轉影片Prompt](./notes/2026-11-15-keyframe-grid-sheet-dance-video-prompt.md)
- Colab驅動LoRA：[Colab驅動LoRA訓練Skill](./notes/2026-11-15-minimax-h3-lora-colab-skill-eval.md)
- 證據導向視覺Skill：[PhotoRisoPoster海報Skill](./notes/2026-11-15-photo-riso-poster-evidence-abstraction-skill.md)
- 向量幾何Logo與MCP：[Rikyū幾何Logo與MCP](./notes/2026-11-15-rikyu-geometric-vector-logo-mcp.md)
- MCP圖資與程式化動畫：[RunwayMCP拼貼動畫Prompt](./notes/2026-11-15-runway-mcp-collage-motion-graphics-prompt.md)
- 網站六技能與驗證閘：[建站六技能與驗證討論](./notes/2026-11-19-omar-six-skills-web-ai-build-and-verification-gate.md)
- 代碼影片創意分鏡：[Opus5.5影片十案例](./notes/2026-11-20-nicekate-opus-5-5-code-as-video-10-cases.md)
- 3D智慧家庭儀表板：[3D智慧家庭數位孿生](./notes/2026-11-24-gonzalomelov-polycam-threejs-home-assistant-3d-dashboard.md)
- 純Rust逆向重建：[Craft Anything評析](./notes/2026-11-25-aiposthub-craft-anything-rust-cleanroom-rebuild.md)
- 工具桌面化權限：[Claude桌面App權限評析](./notes/2026-11-25-kocpc-claude-install-as-app-artifacts-desktop.md)
- XAMPP架站安全：[PHP2Shell與XAMPP加固](./notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md)
- MCP市集與審查：[Claude市集與MCP審查評析](./notes/2026-11-26-anthropic-claude-marketplace-mcp-review-eval.md)
- Claude企業合規：[Claude中小企與合規評析](./notes/2026-11-26-anthropic-small-business-cowork-trust-center.md)
- Image2.5實測：[GPT Image 2.5八大實測](./notes/2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md)
- Image2.5手繪編修：[AI實戰派Image2.5實測](./notes/2026-11-27-ai-practitioners-gpt-image-2-5-eight-workflows.md)
- Blender灰盒控片：[Claude+Blender控片教學](./notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md)
- 四框架動畫對比：[Claude四框架動畫對比](./notes/2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md)
- 影音與設計規格：[video-use與DESIGN.md](./notes/2026-11-29-agent-video-edit-and-design-md-eval.md)
- 圖像五玩法：[Images2.5 五玩法實測](./notes/2026-11-29-dannie-tech-chatgpt-images-2-5-five-workflows.md)
- AI 接案商業實測：[Claude+Higgsfield接案實測](./notes/2026-11-29-darkschen-claude-higgsfield-7day-agency-eval.md)
- 設計Skill與API：[Huashu與notebooklm](./notes/2026-11-29-huashu-design-and-notebooklm-py-eval.md)
- 生圖實測與限制：[AJ實測Images2.5限制](./notes/2026-11-29-ohthataj-gpt-image-2-5-capabilities-and-limits-restored.md)
- 自動剪輯與發布：[Editkin整合發布](./notes/2026-11-30-hao0321-editkin-social-post-integration-eval.md)
- Threads海巡風險：[Threads海巡與封號風險](./notes/2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md)
- Agent原生簡報框架：[open-slide簡報框架](./notes/2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md)
- Agent3D建模引擎：[Forma純Rust3D評估](./notes/2026-12-05-cxuanai-wrong-nebula-forma-rust-3d-eval.md)
- 動效描述詞彙速查：[368動態元素展示牆](./notes/2026-12-05-cz88422-368-motion-prompt-wall-eval.md)
- 零樣本語音合成參考：[IndexTTS語音合成評估](./notes/2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md)
- GPU影片修復工具：[Jasna影片修復評估](./notes/2026-12-05-kruk2-jasna-video-mosaic-restoration-eval.md)
- 長片轉短片工具棧核實：[長片轉短片8工具核實](./notes/2026-12-05-laeshaai-8-repos-long-video-to-shorts-eval.md)
- GPT動畫外掛參考：[CapyFrame影片外掛評估](./notes/2026-12-05-momo-wong-hk-capyframe-chatgpt-video-plugin-eval.md)
- 動效逐幀逆向Skill：[Reanimate動效Skill評估](./notes/2026-12-05-nick-saraev-reanimate-motion-skill-eval.md)
- 生成式UI語言：[OpenUI生成式UI評估](./notes/2026-12-05-otto-scope-thesysdev-openui-genui-eval.md)
- 商業UI模板導流：[Oversight UI資源評估](./notes/2026-12-05-oversightstudio-supply-ui-templates-eval.md)
- 逐鏡頭影片拆解：[REA Video拆片評估](./notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md)
- 本機即時繁中台語字幕：[即時繁中台語字幕評估](./notes/2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md)
- SaaS瀏覽器操作：[AI9app瀏覽器Skill評估](./notes/2026-12-05-suki-bb22-ai9app-browser-video-skill-eval.md)
- 開源AI漏洞掃描：[Anthropic OSS Scanner評估](./notes/2026-12-06-anthropic-oss-scanner-newmobilelife-eval.md)
- 開源設計代理平台：[OpenDesign開源設計工作區](./notes/2026-12-06-kocpc-open-design-claude-design-oss-eval.md)
- 市集二手導覽歸檔：[Claude市集二手解析歸檔](./notes/2026-12-06-pcrookie-claude-marketplace-secondary-guide-eval.md)
- 音訊轉寫字幕流：[Podcast轉寫與AI字幕流](./notes/2026-12-06-raymondhouch-podcast-ai-transcription-subtitle-eval.md)

**集群 3：Agent 原生工具鏈、環境感知與擴充生態**
- 跨網情報與知識檢索：[Agent-Reach](./notes/2026-10-17-agent-reach-social-intelligence.md)、[XERJ Corpus Hub](./notes/2026-10-17-xerj-corpus-hub.md)、[Public APIs 免費 API 資源庫](./notes/2026-10-20-public-apis-free-open-resources.md)、[Gemini Notebook MCP 預覽評估](./notes/2026-11-07-gemini-notebook-official-api-mcp-preview.md)
- 外掛生態與設定治理：[Claude Code 官方插件目錄](./notes/2026-10-17-claude-plugins-official-directory.md)、[Claude Code Mods](./notes/2026-10-18-claude-code-mods-self-extending-runtime.md)、[Google Android 官方 Agent Skills](./notes/2026-10-19-android-official-skills-google-coding-agent.md)、[GitHub 必裝 Skill 實測](./notes/2026-10-26-github-trending-agent-skills-benchmark.md)、[TOML v1.1 規格與設定檔工程](./notes/2026-10-26-toml-v11-specification-and-config-engineering.md)
- 逆向工程與軟體封裝：[CLI-Anything](./notes/2026-10-18-cli-anything-agent-native-computer-use.md)、[REA 逆向工程 MCP Server](./notes/2026-10-19-rea-reverse-engineer-anything-agent.md)、[WebToApp 網站轉 Android App](./notes/2026-10-23-web-to-app-android-packaging.md)、[IDA接AI逆向貼文評估](./notes/2026-11-06-fengxue-ida-pro-ai-mcp-reverse-engineering-concern.md)
- 螢幕感知與瀏覽器代理：[desktop-sense 本機螢幕上下文](./notes/2026-10-18-desktop-sense-local-screen-context.md)、[clearcam開源智慧NVR與VLM摘要](./notes/2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md)、[Cloudflare Agents與Browser驗證閉環](./notes/2026-10-31-cloudflare-agents-sdk-browser-run-verification-loop.md)、[Frigate開源本地AI監視器NVR](./notes/2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera.md)、[Frigate實測踩雷與RCE漏洞防護](./notes/2026-11-08-takyhill-frigate-tapo-c200-openvino-pitfalls.md)
- 語音轉錄與生成式媒體：[AI 網紅限動：ChatGPT＋HeyGen＋ElevenLabs](./notes/2026-10-24-ai-influencer-ig-story-chatgpt-heygen-elevenlabs.md)、[NVIDIA Nemotron 3.5語音轉錄大模型](./notes/2026-10-31-nvidia-nemotron-3-5-transcribe-prompt-guided-asr.md)、[VoiceStudio本地語音克隆管線](./notes/2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md)
- 端點資安與雲端基建：[Strata 12GB 顯卡運行 125B 大模型](./notes/2026-10-21-strata-consumer-gpu-large-llm-inference.md)、[security-guidance 三層左移資安外掛](./notes/2026-10-23-claude-plugin-security-guidance.md)、[Zeabur 十月資安事件與憑證輪替](./notes/2026-10-23-zeabur-october-2026-security-incident.md)、[Grok OAuth 訂閱轉 API 鑑權破綻解構](./notes/2026-10-28-grok-oauth-subscription-proxy-api-bypass.md)、[Zeabur開源PaaS架構與資安反思](./notes/2026-10-31-zeabur-open-source-paas-architecture-analysis.md)、[Zeabur OSS開源與Installer自建](./notes/2026-10-31-zeabur-oss-installer-self-hosted-paas.md)、[Zero-Breach-Toolkit間諜軟體鑑識](./notes/2026-10-31-zero-breach-toolkit-mercenary-spyware-forensics.md)、[假Claude Code釣魚與Vertex AI盜刷鑑別診斷](./notes/2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking.md)
- 高槓桿思維與工作流：[AI 野心四維框架與深度四問](./notes/2026-10-24-felix-rieseberg-how-to-be-more-ambitious.md)、[Dan Koe數位匠人與經驗時代架構](./notes/2026-10-31-dan-koe-digital-artisan-body-of-work-framework.md)
- 免費算力整合：[Muse指揮10免費工具](./notes/2026-11-13-soveryai9319-muse-free-ai-studio-10-tools.md)
- 人生指南Skill：[台灣版人生指南](./notes/2026-11-14-will-baoge-howtolivebetter-taiwan-edition-life-guide-restored.md)
- Dots權限規則評估：[ChatGPT Dots權限評估](./notes/2026-11-15-chatgpt-dots-custom-permissions-eval.md)
- 專案配置推薦外掛：[claude-code-setup外掛](./notes/2026-11-15-claude-code-setup-official-plugin.md)
- Opus5.5遷移與稽核：[Opus5.5稽核與遷移](./notes/2026-11-15-claude-opus-5-5-prompt-audit-and-api-migration.md)
- 資安稽核Harness：[Cloudflare資安稽核Skill](./notes/2026-11-15-cloudflare-security-audit-skill.md)
- 台灣個資遮罩Mod：[PII-Guard個資遮罩Mod](./notes/2026-11-15-danyuchn-pii-guard-claude-mod-eval.md)
- DocHUB閉源查證：[DocHUB離線工具查證](./notes/2026-11-15-dochub-offline-toolkit-security-eval-restored.md)
- Codex插件協作：[CodexPluginCC雙AI協作](./notes/2026-11-15-openai-codex-plugin-cc-collaboration.md)
- PAPAYA入門教材：[PAPAYA零基礎做App](./notes/2026-11-15-papaya-vibe-coding-claude-desktop-git-workflow.md)
- 繁中去AI味與資源評估：[說人話Skill與CC資源評估](./notes/2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md)
- 四種AI工作模式地圖：[叡一四種AI工作模式](./notes/2026-11-15-rei-four-ai-work-modes-claude-codex-eval.md)
- 一人公司AI變現：[一人公司AI產能月報](./notes/2026-11-16-chia-hsun301-ai-solo-operator-roi.md)
- 開源模型雲端冷備：[開源大模型Drive備份](./notes/2026-11-16-darkschen-open-weights-google-drive-backup.md)
- 重開機一鍵復原心得：[重開機一鍵復原心得](./notes/2026-11-16-jack-liu-windows-reboot-restore-vibe-coding.md)
- AI爬蟲MCP工具：[Scrapling爬蟲與MCP](./notes/2026-11-17-scrapling-python-mcp-crawler-eval.md)
- 本地會議筆記工具：[Yogurt本地會議筆記](./notes/2026-11-17-yogurt-local-ai-meeting-notes.md)
- 短影音提示詞Skill：[AI短片分鏡提示詞Skill](./notes/2026-11-19-ann-cheng-muse-ai-short-video-skill.md)
- 本地AI音樂工具：[ACE-Step1.5本地音樂](./notes/2026-11-19-eason13419-codex-ace-step-1-5-local-music.md)
- 開源資安Skill包：[Claude-BugHunter評估](./notes/2026-11-19-elementalsouls-claude-bughunter-eval.md)
- AGY與Neon實戰配置：[AGY十二配置與Neon](./notes/2026-11-20-antigravity-gemini4-neon-12-prompts-eval.md)
- 人機協作瀏覽器：[Ego Lite協作瀏覽器](./notes/2026-11-20-citrolabs-ego-lite-browser-handoff-eval.md)
- FastMCP框架：[FastMCP開源框架評估](./notes/2026-11-21-aiposthub-fastmcp-python-mcp-framework-eval.md)
- Gemini技能規格：[Gemini技能教學評估](./notes/2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval.md)
- Google八工具：[GoogleAIPro八工具評估](./notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md)
- Jev六天開源生態：[Jev六天開源生態盤點](./notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)
- Gemini工具檢索：[Gemini工具按需檢索評估](./notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md)
- 筆記短影音評析：[GeminiNotebook短影音實測](./notes/2026-11-24-cultiwise-gemini-notebook-shorts-video-eval.md)
- Opus5.5影音實測：[零度Opus5.5實測評析](./notes/2026-11-24-lingdu-claude-opus-5-5-demos-and-caveats.md)
- AQuA邊車品質稽核：[Google AQuA邊車稽核評析](./notes/2026-11-25-google-aqua-adk-recipes-ambient-quality-eval.md)
- Opus5.5實測評析：[NiceKate Opus5.5實測](./notes/2026-11-26-nicekate-opus-5-5-medium-effort-benchmark.md)
- UN統計MCP知識圖譜：[UN數據圖譜與MCP評析](./notes/2026-11-26-un-system-data-commons-google-mcp.md)
- 學術語料庫工作流：[GeminiNotebook學術指南](./notes/2026-11-26-vista-researcher-tw-gemini-notebook-academic-guide.md)
- 多平台IM框架：[AstrBot多平台IM框架評估](./notes/2026-11-27-aiposthub-astrbot-im-agent-framework-eval.md)
- 地端無審查模型選型：[六種地端模型十組量化實測](./notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md)
- Astra規則調優：[GPT-6 Astra規則優化指南](./notes/2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra.md)
- 四個外掛與安檢：[Claude四外掛與Skill安檢](./notes/2026-11-28-shuhao-chang-four-claude-plugins-skillspector.md)
- 三層記憶檢索法：[三層遞進記憶檢索](./notes/2026-11-29-claude-mem-three-tier-retrieval-and-nightly-cron.md)
- Pi課程體系拆解：[AI Agent自學網拆解](./notes/2026-11-29-darkschen-ai-agent-school-curriculum-eval.md)
- 本機記憶與瀏覽MCP：[MemPalace與瀏覽MCP](./notes/2026-11-29-local-agent-memory-mempalace-honcho-eval.md)
- Agent 原生文件設計：[Claude 原生文件架構思考](./notes/2026-11-29-pochiang-chao-claude-agent-native-docs-slides-sheets.md)
- MCP技能與任務規範：[MCP兩週年四大升級](./notes/2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval.md)
- Jev三段式路由：[Jev三段對話與Vercel限制](./notes/2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval.md)
- Skill裝前審查：[Skill裝前審查提示詞](./notes/2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)
- 9類Skill分類：[Anthropic9類Skill盤點](./notes/2026-12-03-yangmicky-anthropic-9-skill-categories-eval.md)
- SSH後量子加密：[Windows SSH PQC評估](./notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md)
- 瀏覽器除錯CLI：[ChromeDevToolsMCP評估](./notes/2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval.md)
- ColabGPU申請管線：[Colab GPU自動申請評估](./notes/2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md)
- 四層PQC加密健檢：[四層PQC健檢評估](./notes/2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval.md)
- 網頁AI本地MCP橋接：[web-ai-local-mcp評估](./notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md)
- 免Cookie讀X工具：[x-post-reader免Cookie讀X](./notes/2026-12-05-ryanchou0210-x-post-reader-fxembed-eval.md)
- 授權滲透MCP評估：[ARTEX-CC滲透MCP評估](./notes/2026-12-05-skillsllm-artex-cc-autonomous-pentest-mcp-eval.md)
- 本機高速爬蟲引擎：[Firecrawl Local評估](./notes/2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval.md)
- Colab生圖工作流：[Colab Pro ComfyUI評估](./notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md)
- n8n官方技術基準：[n8n官方3.x演進與OAuth](./notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)
- n8n中文社群地圖：[n8n中文社群生態與避坑](./notes/2026-12-06-n8n-zh-community-resources-map-eval.md)
- Agent協議與PAP：[Meta+Sierra PAP協議與協議棧](./notes/2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval.md)
- Jev上下文剪枝實作：[Jev快速剪枝工程實踐](./notes/2026-12-06-woshipm-jev-fast-compaction-engineering-eval.md)
- 逆向護城河反思：[AI逆向與軟體護城河](./notes/2026-12-06-woshipm-rea-adobe-cleanroom-software-moats-eval.md)

**集群 4：文獻研究、論文閱讀與全端工程實踐**
- 學術論文閱讀與視覺分割：[5W1H / CQR / KSU](./notes/2026-10-17-academic-reading-framework.md)、[Meta SAM 3.1 視訊分割](./notes/2026-10-17-meta-sam-3-1-video-segmentation.md)、[PaperRead 論文雙語對照](./notes/2026-10-17-moonlight-bilingual-paper-reader.md)
- 全端部署與自動化落地：[HanSun 全端建置部署手冊](./notes/2026-10-17-hansun-fullstack-agent-deployment-manual.md)、[LINE家庭群組Bot與Agent引導部署](./notes/2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md)、[陳鍾誠Cloudflare一鍵部署評估](./notes/2026-11-08-ccckmit-cloudflare-wrangler-deploy-serverless-stack.md)
- 開源教材與商業案例查核：[GitHub 開源 AI 工具矩陣](./notes/2026-10-17-github-open-source-ai-toolkit-matrix.md)、[海外一手副業案例與影音萃取管線](./notes/2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline.md)、[臉書發文收益宣稱查核](./notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md)、[AI Engineering from Scratch 教材評估](./notes/2026-11-07-rohitg00-ai-engineering-from-scratch-curriculum-evaluation.md)
- 社群動態與帳號合規：[Muse跨區註冊與邀請碼評析](./notes/2026-11-10-asha-muse-registration-vpn-referral-evaluation.md)
- AI漫劇話術查證：[AI漫劇教學話術查證](./notes/2026-11-15-ai-comic-drama-novel-adaptation-fact-check.md)
- 電商分潤真假查證：[亞馬遜與蝦皮分潤查證](./notes/2026-11-15-amazon-associates-shopee-affiliate-fact-check.md)
- ChatGPT分發紅利：[ChatGPT MCP分發紅利](./notes/2026-11-15-chatgpt-apps-mcp-proactive-discovery-and-dsh.md)
- Muse實測與限制：[MetaMuse十種玩法與限制](./notes/2026-11-24-brayden-chen-muse-ai-agent-10-use-cases.md)
- 開源資助與生態動態：[Codex for OSS第二輪](./notes/2026-11-26-charliermarsh-openai-codex-for-oss-round2.md)
- ComfyUI漫劇拆解：[ComfyUI漫劇工作流查證](./notes/2026-11-26-comfyui-seedance-ai-comic-drama-fact-check.md)
- AI變現實態調查：[AI自動賺錢實態討論](./notes/2026-11-28-mason276752-ai-automated-income-reality-check.md)
- 低價訂閱變現：[GoodJob低價訂閱評估](./notes/2026-12-01-goodjobai-claude-nt60-fb-subscription-eval-restored.md)
- 黑箱資安驗收：[黑箱紅軍資安評估](./notes/2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval.md)
- 台灣個人跨國金流：[台灣個人MoR金流選型](./notes/2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval.md)
- 核心節點與入門流：[n8n核心節點與實戰教學](./notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md)
- MECE產品企劃框架：[MECE×產品企劃Skill評估](./notes/2026-12-06-mrpm-mece-and-product-planning-skill-eval.md)
- ChatGPT團隊分工：[ChatGPT多員工團隊分工](./notes/2026-12-06-playpcesor-chatgpt-ai-team-employees-workflow-eval.md)
- T客邦LINE工作流：[T客邦n8n串接LINE四例](./notes/2026-12-06-techbang-n8n-line-oa-recipes-eval.md)
- Agent產品PM轉型：[Agent時代PM三重轉變](./notes/2026-12-06-woshipm-agent-era-pm-three-shifts-eval.md)
<!-- END GENERATED: clusters -->

---

### 🛠️ 多 Agent 派工與驗收閉環流水線（優先執行路線）

目標：各 Agent 能自動互傳訊息，由指揮者開新 Session 派工、驗收。從全庫任務挑出 9 項分三階段落地；每項的可復用 Repo 與驗收標準見 [AI 共同大腦全景規劃](./notes/2026-10-19-ai-shared-brain-multi-agent-architecture.md) 第 1.3 節。

實作集中在 **[SanHsien/agent-relay](https://github.com/SanHsien/agent-relay)**：協定規格（[SPEC.md](https://github.com/SanHsien/agent-relay/blob/main/SPEC.md)）、參考 CLI，以及全部 21 個相關 repo 的總目錄（各 repo README 也連回 agent-relay）。

```text
Phase 1 訊息通道   T-20261019-01  A2A 寄信協議與 CLI Mailbox
                   T-20261019-02  dropoff/pickup 跨機器門鈴
        │ 通道就緒
        ▼
Phase 2 派工契約   T-20261018-15  終端開新 Session（Windows 原生控制平面）
                   T-20261017-31  跨 CLI 子代理派工契約
                   T-20261019-08  交接單跨 Session 上下文同步
                   T-20261019-07  集中庫打卡與簽出鎖
                   T-20261018-16  額度感知分派與斷線續跑
        │ 施工完成回報
        ▼
Phase 3 驗收閉環   T-20261018-18  強制 TDD 與執行期驗證
                   T-20261017-32  雙軌回流升級除錯
        │ 前三階段已完成（2026-10-20）
        ▼
Phase 4 檢討補強   T-20261021-03  Hermes 接成派工 runtime
與補齊閉環         T-20261021-07  寄件者 SSH 簽章驗證＋senders 預設拒絕
                   T-20261021-08  指定施工起點＋結構化回信
                   T-20261021-05  結果分支回傳與指揮者驗收合併
                   T-20261021-04  Codex runtime 實際派工
                   T-20261021-09  並發／花費上限與防重跑
                   T-20261021-10  relay status 總覽與心跳
                   T-20261021-11  relay gc 清理
        │ Phase 4 已完成（2026-10-21）；真兩台實測與 MiniMax 實測經維護者決定不執行
```

Phase 4 的前三階段檢討、缺口盤點與 DoD（每項都附反例）見 [Phase 4 計畫](./notes/2026-10-21-agent-relay-pipeline-phase4.md)。

---

## 🤖 Agent 操作快速指南

各 Agent 在讀寫本 Repo 時，請嚴格遵守 [AGENTS.md](./AGENTS.md) 規範：

1. **查詢與認領待辦（推薦使用 CLI，零格式錯誤）**：
   ```bash
   python tools/task_cli.py next                  # 按「進行中 → 高 → 中 → 低」列出可認領任務與 DoD
   python tools/task_cli.py show T-YYYYMMDD-XX    # 查看單一任務完整步驟與 DoD
   python tools/task_cli.py claim T-YYYYMMDD-XX   # 認領任務（自動標記 🟡 進行中、同步筆記 status 與 README）
   ```
2. **完成或關閉任務回寫**：
   ```bash
   python tools/task_cli.py complete T-YYYYMMDD-XX --evidence "實作與驗證輸出摘要"
   python tools/task_cli.py close T-YYYYMMDD-XX --reason "關閉／不做理由"
   ```
3. **新增文章或影片分析時**：
   - 依 [templates/article-analysis.md](./templates/article-analysis.md) 格式，在 `notes/` 下建立 `YYYY-MM-DD-<slug>.md`（每個 `.md` 檔放一個分析任務結果）。
   - 若來源是 YouTube 等影片，先依 [docs/video-transcript-howto.md](./docs/video-transcript-howto.md) 執行 `python tools/video_transcript.py <URL> --out <暫存目錄>` 取得逐字稿（支援 RTX 3060 CUDA 加速）。
   - 將拆解出的待辦事項分配唯一編號 `T-YYYYMMDD-01`、`02`...（全庫唯一）。
4. **提交前驗證（必跑）**：
   ```bash
   python tools/build_index.py && python tools/verify_inbox.py && python -m unittest discover -s tests
   ```

---

## 🧰 全庫工具與產出物導覽（Tools, Docs, Templates & Assets）

### 0. 已獨立成新 repo 的成果（2026-10-25 起）
| Repo | 內容 | 原本在 ai-inbox 的位置 |
| :--- | :--- | :--- |
| [`SanHsien/health-bank-toolkit`](https://github.com/SanHsien/health-bank-toolkit) | 健保快易通「健康存摺」離線脫敏解析器、匯出格式規格、PDF 報告與互動儀表板提示詞 | `tools/health_bank_parser.py` 與相關 docs／templates／assets、筆記 `2026-10-18-health-bank-html-claude-artifact-dashboard` |
| [`SanHsien/code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio) | 節拍網格、網頁素材擷取、分鏡驗收閘門，與 Cinetic／Motion Prompt／cinematic-shot 動效與運鏡字典；2026-11-02 再移入動態設計影格審查工具與電影感 AI 影片提示詞 | `tools/beat_grid.py`、`video_asset_capture.py`、`verify_video_storyboard.py` 等與 6 篇影片相關筆記；2026-11-02：`tools/audit_motion_storyboard.py`、`docs/code-driven-motion-design-studio-spec.md`、`docs/cinematic-ai-video-prompt-guide.md`、`templates/motion-design-studio-skill.md`、`templates/cinematic-storyboard-template.md` 與 3 篇筆記 |
| [`SanHsien/sticker-forge`](https://github.com/SanHsien/sticker-forge)（2026-11-02 移入既有 repo） | LINE 16 宮格貼圖切圖與規格驗證、似顏繪 Prompt 規範與貼圖工廠 Skill 範本 | `tools/slice_line_stickers.py`、`docs/line-sticker-16-grid-prompt-spec.md`、`templates/avatar-sticker-factory-skill.md`、筆記 `2026-10-31-line-sticker-16-grid-ai-avatar-prompt-spec` |
| [`SanHsien/claude-context-audit`](https://github.com/SanHsien/claude-context-audit)（2026-11-02 新建） | Claude Code 本機 context／token 稽核：工具裁剪建議、記憶壓縮遺失率、長對話 token 哨兵 hook、記憶索引健檢 | `tools/audit_agent_tool_pruning.py`、`audit_session_memory_compression.py`、`verify_session_token_sentinel.py`、`check_memory_index.py` 與對應 docs／templates、3 篇筆記 |
| [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks)（2026-11-14 新建） | agent 本機安全檢查關卡：第三方 Skill／MCP 採納前靜態審計、工具呼叫防火牆與單次審批收據、雲端持久化與憑證外洩稽核、OAuth 憑證檔安全審查、截圖／OCR 隱私檢查與規範 | `tools/verify_agent_skill_pack_safety.py`、`verify_tool_call_firewall.py`、`verify_cloud_persistence_audit.py`、`audit_oauth_credentials.py`、`screen_privacy.py` 與對應測試、`docs/multimodal-screen-privacy-spec.md` |
| [`SanHsien/zhtw-vocab-guard`](https://github.com/SanHsien/zhtw-vocab-guard)（2026-11-19 新建） | 台灣繁體中文技術詞彙檢查器：大陸慣用技術詞與 OpenCC 二次退化詞的檢查／冪等修補，以及繁中 Fork 同步規範 | `tools/verify_zhtw_vocab.py`、`tests/test_verify_zhtw_vocab.py`、`docs/zhtw-fork-idempotent-sync-spec.md` |

這些 repo 都保留了搬移檔案原本的 git 歷史；搬走的筆記與任務不再列入本 repo 的任務總表。

<!-- BEGIN GENERATED: catalog -->
### 1. CLI 工具與驗證器（`tools/`，共 31 支）
| 腳本 | 用途 | 對應測試 |
| :--- | :--- | :--- |
| [`tools/task_cli.py`](./tools/task_cli.py) | AI 與維護者共用的任務佇列查詢、認領、結案與狀態同步 CLI | [`tests/test_inbox.py`](./tests/test_inbox.py) |
| [`tools/build_index.py`](./tools/build_index.py) | 從 notes/*.md（唯一資料來源）產生 README.md 內的任務總表、文章索引與知識圖譜 | [`tests/test_inbox.py`](./tests/test_inbox.py) |
| [`tools/verify_inbox.py`](./tools/verify_inbox.py) | 驗證 ai-inbox 的契約完整性（CI 與本地共用） | [`tests/test_inbox.py`](./tests/test_inbox.py) |
| [`tools/audit_fullstack_security.py`](./tools/audit_fullstack_security.py) | 全端商業網站上線前資安與架構自檢工具 | [`tests/test_audit_fullstack_security.py`](./tests/test_audit_fullstack_security.py) |
| [`tools/audit_skills_context_budget.py`](./tools/audit_skills_context_budget.py) | Agent Skills 上下文預算稽核工具 | [`tests/test_audit_skills_context_budget.py`](./tests/test_audit_skills_context_budget.py) |
| [`tools/audit_surgical_diff.py`](./tools/audit_surgical_diff.py) | 外科手術式修改（Surgical Changes）的 Git 變更範圍審查。唯讀，不改任何檔案、不改 git 狀態 | [`tests/test_audit_surgical_diff.py`](./tests/test_audit_surgical_diff.py) |
| [`tools/check_external_refs.py`](./tools/check_external_refs.py) | Manual GitHub/arXiv inspection. Exit 0: no errors (offline: not checked), | [`tests/test_check_external_refs.py`](./tests/test_check_external_refs.py) |
| [`tools/cli_to_skill.py`](./tools/cli_to_skill.py) | Agent-Native CLI to SKILL.md 自動轉換工具 | [`tests/test_cli_to_skill.py`](./tests/test_cli_to_skill.py) |
| [`tools/generate_dod_verifier.py`](./tools/generate_dod_verifier.py) | 從任務的 DoD（驗收標準）文字或 JSON 規格，產生一支獨立、可執行的驗收腳本 verify_delivery.py | [`tests/test_generate_dod_verifier.py`](./tests/test_generate_dod_verifier.py) |
| [`tools/public_apis_indexer.py`](./tools/public_apis_indexer.py) | Public APIs 本地離線索引與免金鑰 API 篩選工具 | [`tests/test_public_apis_indexer.py`](./tests/test_public_apis_indexer.py) |
| [`tools/render_artifact_html.py`](./tools/render_artifact_html.py) | 把「語意草稿（Draft）」確定性地編譯成單檔自包含 HTML（規格：docs/visual-agent-artifacts-engineering-spec.md） | [`tests/test_render_artifact_html.py`](./tests/test_render_artifact_html.py) |
| [`tools/review_ledger.py`](./tools/review_ledger.py) | 新筆記獨立審查紀錄（設計見 docs/review-pipeline-plan.md，審查標準見 docs/source-review-sop.md） | [`tests/test_review_ledger.py`](./tests/test_review_ledger.py) |
| [`tools/review_pipeline.py`](./tools/review_pipeline.py) | 新筆記獨立審查的派審與入帳（設計見 docs/review-pipeline-plan.md；審查清單的唯一來源是 docs/source-review-sop.md 第 6 節） | [`tests/test_review_pipeline.py`](./tests/test_review_pipeline.py) |
| [`tools/toml_validator.py`](./tools/toml_validator.py) | TOML 設定檔輕量校驗工具（只用標準庫 tomllib，需要 Python 3.11+） | [`tests/test_toml_validator.py`](./tests/test_toml_validator.py) |
| [`tools/verify_a11y_tree_snapshot.py`](./tools/verify_a11y_tree_snapshot.py) | Windows UI Automation (UIA) 與 OS 級無障礙樹快照與 Ref 點擊驗證工具 | [`tests/test_verify_a11y_tree_snapshot.py`](./tests/test_verify_a11y_tree_snapshot.py) |
| [`tools/verify_academic_and_latex_guard.py`](./tools/verify_academic_and_latex_guard.py) | 學術論文雙語翻譯「LaTeX 公式與引用零竄改保護」及「5W1H-CQR-KSU 結構」之外部裁判驗證器（純 Python stdlib） | [`tests/test_verify_academic_and_latex_guard.py`](./tests/test_verify_academic_and_latex_guard.py) |
| [`tools/verify_agent_lean_rules.py`](./tools/verify_agent_lean_rules.py) | Agent Lean Rules Auditor | [`tests/test_verify_agent_lean_rules.py`](./tests/test_verify_agent_lean_rules.py) |
| [`tools/verify_agent_reach_and_data_specs.py`](./tools/verify_agent_reach_and_data_specs.py) | Agent-Reach 16 平台路由範本、Public APIs 檢索技能之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_agent_reach_and_data_specs.py`](./tests/test_verify_agent_reach_and_data_specs.py) |
| [`tools/verify_autoloop_dispatch_guard.py`](./tools/verify_autoloop_dispatch_guard.py) | Agent Autoloop 事件溯源派工與四層安全防線驗證器 | [`tests/test_verify_autoloop_dispatch_guard.py`](./tests/test_verify_autoloop_dispatch_guard.py) |
| [`tools/verify_claude_security_config.py`](./tools/verify_claude_security_config.py) | Claude 資安審查與閒置壓縮設定之外部裁判機械驗證器 | [`tests/test_verify_claude_security_config.py`](./tests/test_verify_claude_security_config.py) |
| [`tools/verify_compliance_and_matrix_docs.py`](./tools/verify_compliance_and_matrix_docs.py) | 合規清單、宣稱查證與對照矩陣之「外部裁判」結構驗證器 | [`tests/test_verify_compliance_and_matrix_docs.py`](./tests/test_verify_compliance_and_matrix_docs.py) |
| [`tools/verify_feedback_desk_contract.py`](./tools/verify_feedback_desk_contract.py) | feedback-desk 工單合規與交接契約的外部裁判。唯讀，只用 Python 標準函式庫 | [`tests/test_verify_feedback_desk_contract.py`](./tests/test_verify_feedback_desk_contract.py) |
| [`tools/verify_generative_ui_assets.py`](./tools/verify_generative_ui_assets.py) | assets/ 全庫 4 個單檔 HTML Generative UI 互動展示之「外部裁判」結構與安全驗證器（純 Python stdlib） | [`tests/test_verify_generative_ui_assets.py`](./tests/test_verify_generative_ui_assets.py) |
| [`tools/verify_incident_and_workflow_specs.py`](./tools/verify_incident_and_workflow_specs.py) | 資安事件盤點與 WebToApp 接案規格之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_incident_and_workflow_specs.py`](./tests/test_verify_incident_and_workflow_specs.py) |
| [`tools/verify_no_slop.py`](./tools/verify_no_slop.py) | 靜態檢測 HTML / CSS 代碼中的典型 AI 罐頭設計特徵（Anti-AI-Slop Linter） | [`tests/test_verify_no_slop.py`](./tests/test_verify_no_slop.py) |
| [`tools/verify_pstack_and_fullstack_specs.py`](./tools/verify_pstack_and_fullstack_specs.py) | pstack 官方 Playbooks、Claude 官方外掛評測與全端商業建站規範之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_pstack_and_fullstack_specs.py`](./tests/test_verify_pstack_and_fullstack_specs.py) |
| [`tools/verify_re_and_android_specs.py`](./tools/verify_re_and_android_specs.py) | 逆向工程流水線（REA + CLI-Anything）與 Android 官方 Skills（2026-11-16 盤點為 37 個）防幻覺規範之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_re_and_android_specs.py`](./tests/test_verify_re_and_android_specs.py) |
| [`tools/verify_spatial_alignment.py`](./tools/verify_spatial_alignment.py) | 空間幾何契約校驗：量測 vs 模型、單位/軸向、物體與房間邊界、相機內參投影誤差 | [`tests/test_verify_spatial_alignment.py`](./tests/test_verify_spatial_alignment.py) |
| [`tools/verify_story_structure.py`](./tools/verify_story_structure.py) | 故事因果與三伏三冒檢驗器 | [`tests/test_verify_story_structure.py`](./tests/test_verify_story_structure.py) |
| [`tools/verify_tool_fallback_matrix.py`](./tools/verify_tool_fallback_matrix.py) | 檢查「產出導向工具流矩陣」設定檔（JSON）：五條產出路徑都要有主力與合格備援， | [`tests/test_verify_tool_fallback_matrix.py`](./tests/test_verify_tool_fallback_matrix.py) |
| [`tools/video_transcript.py`](./tools/video_transcript.py) | 影片逐字稿工具：yt-dlp 抓音訊 + faster-whisper 本機轉寫（支援 NVIDIA GPU 加速） | [`tests/test_video_transcript.py`](./tests/test_video_transcript.py) |

### 2. 技術規範與實測報告（`docs/`，共 97 份）
<details><summary>展開查看全部 97 份技術規範與實測報告</summary>

| 文件路徑 | 主題 |
| :--- | :--- |
| [`docs/3d-gui-agent-control-bridge.md`](./docs/3d-gui-agent-control-bridge.md) | AI Agent 操控 3D 與本機 GUI 軟體之雙軌橋接方案規格 |
| [`docs/academic-bilingual-paper-reader-guide.md`](./docs/academic-bilingual-paper-reader-guide.md) | 學術論文雙語排版與公式保護閱讀工具手冊：PaperRead、MinerU 與 Moonlight 對照 |
| [`docs/academic-reading-smoke-report.md`](./docs/academic-reading-smoke-report.md) | 學術論文 5W1H-CQR-KSU 實測報告：SWE-bench 基準測試論文解析 |
| [`docs/agent-assets-cross-machine-sync-assessment.md`](./docs/agent-assets-cross-machine-sync-assessment.md) | 共享資產跨機更新唯讀評估 |
| [`docs/agent-autoloop-event-sourcing-and-ttl-spec.md`](./docs/agent-autoloop-event-sourcing-and-ttl-spec.md) | Agent Autoloop 事件溯源內核、掛起零消耗與四層安全防線規格 |
| [`docs/agent-desktop-computer-use-spec.md`](./docs/agent-desktop-computer-use-spec.md) | OS 級 Computer Use 架構規格書：Accessibility Tree 無障礙樹、命名空間 Ref 與無像素匹配設計手冊 |
| [`docs/agent-dispatch.md`](./docs/agent-dispatch.md) | 跨 Agent 派工與完工回報 |
| [`docs/agent-driven-onboarding-and-security-spec.md`](./docs/agent-driven-onboarding-and-security-spec.md) | 面向非技術用戶的 Agent-Driven 開源專案安裝指引規範（AGENTS.md 最佳實踐與資安防線） |
| [`docs/agent-memory-and-prompting-best-practices.md`](./docs/agent-memory-and-prompting-best-practices.md) | Agent 記憶收斂與對話提示詞修正最佳實踐手冊 |
| [`docs/agent-skills-curation-and-context-budget-spec.md`](./docs/agent-skills-curation-and-context-budget-spec.md) | Agent Skills 評選矩陣與上下文預算工程規範 |
| [`docs/agents-knowledge-ab-test-protocol.md`](./docs/agents-knowledge-ab-test-protocol.md) | AGENTS.md 與 Skills 知識有效性 A/B 盲測實驗協議 |
| [`docs/agy-fast-io-and-codebase-memory-audit.md`](./docs/agy-fast-io-and-codebase-memory-audit.md) | agy-fast-io 與 codebase-memory-mcp 唯讀安全審查：都不跑安裝程式，各借鏡一部分 |
| [`docs/ai-agency-delivery-playbook.md`](./docs/ai-agency-delivery-playbook.md) | AI-Native 一人接案營運總綱（7 階段交付流水線與人工閘門規範） |
| [`docs/ai-influencer-claims-check.md`](./docs/ai-influencer-claims-check.md) | AI 網紅與數位人口播流程宣稱查證報告（Claims Verification） |
| [`docs/ai-monetization-playbook-and-index.md`](./docs/ai-monetization-playbook-and-index.md) | AI 變現（AI Monetization）筆記、任務與落地成果整合總覽 |
| [`docs/ai-persona-compliance-checklist.md`](./docs/ai-persona-compliance-checklist.md) | AI 生成人物與聲音使用合規檢查清單（AI Persona Compliance Checklist） |
| [`docs/ai-shared-memory-engineering-spec.md`](./docs/ai-shared-memory-engineering-spec.md) | 多 Agent 團隊共用記憶系統工程規範 |
| [`docs/always-on-relay-gap-check.md`](./docs/always-on-relay-gap-check.md) | agent-relay 對照常駐 Agent 五原語的缺口盤點 |
| [`docs/android-cli-plugin-windows-validation.md`](./docs/android-cli-plugin-windows-validation.md) | Android CLI Plugin 在 Windows 11 之安裝安全評估與整合驗證報告 |
| [`docs/android-official-skills-anti-hallucination.md`](./docs/android-official-skills-anti-hallucination.md) | Google Android 官方 Skills 深度盤點與現代 Android 開發防幻覺手冊 |
| [`docs/anti-ai-slop-frontend.md`](./docs/anti-ai-slop-frontend.md) | 反 AI 罐頭設計前端工程規範 (Anti-AI-Slop Frontend Guidelines) |
| [`docs/anti-overengineering-agent-rules-spec.md`](./docs/anti-overengineering-agent-rules-spec.md) | AI Coding Agent 防過度設計與防官僚化精實工程手冊（8 條白話規約與反模式清單） |
| [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md) | AI Inbox 全庫歷史索引與已結案任務（自動產生） |
| [`docs/blast-radius-code-review-guide.md`](./docs/blast-radius-code-review-guide.md) | 爆破半徑審查（Blast Radius Review）與核心 5 檔案門檻指南 |
| [`docs/buzz-nas-deployment-and-heartbeat-spec.md`](./docs/buzz-nas-deployment-and-heartbeat-spec.md) | Buzz 私有化 NAS 常駐部署、預算路由與額度心跳協議規格 |
| [`docs/buzz-nostr-agent-architecture.md`](./docs/buzz-nostr-agent-architecture.md) | Block Buzz 架構解析與 Nostr + ACP/MCP 代理人協同設計指引 |
| [`docs/ccc-mcp-architecture-review.md`](./docs/ccc-mcp-architecture-review.md) | ccc-mcp 架構唯讀檢閱：與 agent-relay、claim-guard 的對照 |
| [`docs/claude-advisor-cost-check.md`](./docs/claude-advisor-cost-check.md) | Claude Code 原生顧問（`/advisor`）計費與快取行為查證 |
| [`docs/claude-artifact-slides-export-test.md`](./docs/claude-artifact-slides-export-test.md) | Claude Artifact「Slides」簡報匯出實測 |
| [`docs/claude-bughunter-security-audit.md`](./docs/claude-bughunter-security-audit.md) | Claude-BugHunter 零信任安全審查：不安裝，只借鏡兩段純文字清單 |
| [`docs/claude-code-domain-skill-packs-and-mcp-audit.md`](./docs/claude-code-domain-skill-packs-and-mcp-audit.md) | Claude Code 垂直領域 Skill 與 MCP 生態系盤點及安全採納規範 |
| [`docs/claude-code-mods-windows-validation.md`](./docs/claude-code-mods-windows-validation.md) | Claude Code Mods 自體改造機制 Windows 11 本機二進位深度查驗與替代方案驗證報告 |
| [`docs/claude-idle-compaction-setup.md`](./docs/claude-idle-compaction-setup.md) | Claude Code 閒置壓縮（Idle Compaction）Windows 11 本地配置與實測指南 |
| [`docs/claude-plugins-official-review.md`](./docs/claude-plugins-official-review.md) | Anthropic 官方 Claude Code 外掛清單深度檢閱與工作流適配報告 |
| [`docs/claude-prompt-and-api-readonly-audit.md`](./docs/claude-prompt-and-api-readonly-audit.md) | Claude 提示檔與 API 相容性唯讀稽核 |
| [`docs/claude-security-guidance-windows-setup.md`](./docs/claude-security-guidance-windows-setup.md) | Claude Code security-guidance 外掛 Windows 11 安裝評估、配置驗證與三層防禦整合報告 |
| [`docs/cli-anything-to-skill-protocol.md`](./docs/cli-anything-to-skill-protocol.md) | Agent-Native CLI 封裝與自動生成 Skill 標準協議 (CLI-Anything to Skill Protocol) |
| [`docs/cloudflare-security-audit-readonly-review.md`](./docs/cloudflare-security-audit-readonly-review.md) | Cloudflare security-audit-skill 唯讀審查 |
| [`docs/code-as-video-creative-patterns.md`](./docs/code-as-video-creative-patterns.md) | Code-as-Video 代碼驅動動態視覺：10 大創意反差與精密科普分鏡規範手冊 |
| [`docs/codex-plugin-cc-readonly-assessment.md`](./docs/codex-plugin-cc-readonly-assessment.md) | codex-plugin-cc 唯讀評估：Windows 權限與 hook 邊界 |
| [`docs/codex-skills-agents-bootstrap-guide.md`](./docs/codex-skills-agents-bootstrap-guide.md) | Codex／Claude Code／Antigravity：AGENTS.md 起步與 Skill 預算控制手冊 |
| [`docs/codync-agent-fallback-and-mobile-relay-spec.md`](./docs/codync-agent-fallback-and-mobile-relay-spec.md) | Codync 解析：ACP 橋接、Agent 容錯降級與 E2EE 遠端審批規格 |
| [`docs/correction-queue-evaluation.md`](./docs/correction-queue-evaluation.md) | 評估：在共用 SSOT 倉庫引進「糾正審查佇列」（correction-queue.jsonl） |
| [`docs/cross-platform-skill-spec.md`](./docs/cross-platform-skill-spec.md) | SKILL.md 跨平台相容性檢查清單與提示詞定錨規範 |
| [`docs/deterministic-gtd-agent-harness-spec.md`](./docs/deterministic-gtd-agent-harness-spec.md) | 以 Markdown 為外部硬碟之確定性 GTD Agent Harness 與沙盒邊界規範 |
| [`docs/ego-lite-security-eval.md`](./docs/ego-lite-security-eval.md) | Ego Lite（citrolabs/ego-lite）唯讀安全審查：不安裝，只借鏡交接與清除範圍兩個設計 |
| [`docs/elephant-goldfish-model-spec.md`](./docs/elephant-goldfish-model-spec.md) | 大象-金魚模型（EGM）規格手冊：長上下文起草、零上下文審查與 CUJ 驅動設計流程 |
| [`docs/evidence/2026-10-26-buzz-windows-build.md`](./docs/evidence/2026-10-26-buzz-windows-build.md) | Buzz 在 Windows 11 的編譯檢查與 Job Object 驗證 |
| [`docs/evidence/external-refs-check-2026-11.md`](./docs/evidence/external-refs-check-2026-11.md) | T-20261108-06：2026-11 外部連結巡檢證據 |
| [`docs/evidence/windows-agent-ops-readonly-check.md`](./docs/evidence/windows-agent-ops-readonly-check.md) | Windows Agent 維運唯讀檢查證據 |
| [`docs/external-judge-audit.md`](./docs/external-judge-audit.md) | AI Inbox 任務 DoD 外部裁判（External Judge）稽核報告 |
| [`docs/fastmcp-scaffolding-eval.md`](./docs/fastmcp-scaffolding-eval.md) | PrefectHQ/fastmcp 本機 Python MCP Server 腳手架評估與安全邊界規範 |
| [`docs/feedback-desk-architecture-and-handoff-spec.md`](./docs/feedback-desk-architecture-and-handoff-spec.md) | feedback-desk 架構解構與跨 Agent 工單交接規範 |
| [`docs/feedback-desk-vs-agent-relay.md`](./docs/feedback-desk-vs-agent-relay.md) | feedback-desk 與 agent-relay 多 Agent 協作機制對照分析 |
| [`docs/feedback-desk-windows-eval.md`](./docs/feedback-desk-windows-eval.md) | feedback-desk Windows 11 原生環境評估報告 |
| [`docs/free-public-apis.md`](./docs/free-public-apis.md) | Public APIs 免金鑰與 CORS 支援精選手冊 |
| [`docs/freelance-contract-scope-and-prerequisites-spec.md`](./docs/freelance-contract-scope-and-prerequisites-spec.md) | AI 接案防失控合約與時程前提規範指南 |
| [`docs/gemini-tool-retrieval-and-mcp-spec.md`](./docs/gemini-tool-retrieval-and-mcp-spec.md) | Gemini API Tool Retrieval 與 MCP 工具按需延遲載入架構規範 |
| [`docs/github-apps-s2s-copilot-workload-identity-guide.md`](./docs/github-apps-s2s-copilot-workload-identity-guide.md) | GitHub Apps Server-to-Server 與 Copilot SDK 工作負載身分整合指南 |
| [`docs/google-ai-pro-ecosystem-and-credit-routing.md`](./docs/google-ai-pro-ecosystem-and-credit-routing.md) | Google AI Pro 八大工具分工、點數路由與 Antigravity 權限安全規範 |
| [`docs/grok-herdr-agents-bootstrap.md`](./docs/grok-herdr-agents-bootstrap.md) | Grok Bot + Herdr 統一工作目錄進入點與 AGENTS.md 起步驅動規範 |
| [`docs/harness2-recursive-agent-harnessing-spec.md`](./docs/harness2-recursive-agent-harnessing-spec.md) | Harness² 雙層遞迴與 8 大模組演進及防弊規範 |
| [`docs/irrefutable-evidence-and-invalid-patterns-spec.md`](./docs/irrefutable-evidence-and-invalid-patterns-spec.md) | 無可辯駁證據（Irrefutable Evidence）與無效證據黑名單規範 |
| [`docs/karpathy-rules-mechanical-hardening-spec.md`](./docs/karpathy-rules-mechanical-hardening-spec.md) | Karpathy 四原則工程加固指引：從 Prompt 到硬閘門 |
| [`docs/llmjacking-cloud-defense-spec.md`](./docs/llmjacking-cloud-defense-spec.md) | 雲端算力竊盜防禦：LLMJacking、AMOS 與延遲式自動停用 |
| [`docs/lobehub-acceptance-eval.md`](./docs/lobehub-acceptance-eval.md) | lobehub/acceptance 唯讀檢閱：驗收回合格式與本機 verification-protocol 的借鏡點 |
| [`docs/local-svg-logo-options-review.md`](./docs/local-svg-logo-options-review.md) | 本機 SVG Logo 方案唯讀比較 |
| [`docs/model-burn-rate-routing-matrix.md`](./docs/model-burn-rate-routing-matrix.md) | 長程並行開發：模型選型與配額消耗速查表（Sol 6.1／Terra 6.1／Astra 6／Luna 6） |
| [`docs/multi-agent-parallel-dispatch-spec.md`](./docs/multi-agent-parallel-dispatch-spec.md) | 四 Agent 平行派工協議與人類審核門檻規範 |
| [`docs/nvidia-nemotron-transcribe-pipeline-spec.md`](./docs/nvidia-nemotron-transcribe-pipeline-spec.md) | NVIDIA Nemotron 3.5 Transcribe 語音辨識模型技術規格與 Windows 本機語音輸入適用性評估 |
| [`docs/openai-plugin-submission-feasibility.md`](./docs/openai-plugin-submission-feasibility.md) | OpenAI Plugins（原 Apps SDK）上架可行性檢核表 |
| [`docs/photo-riso-poster-readonly-assessment.md`](./docs/photo-riso-poster-readonly-assessment.md) | photo-riso-poster 唯讀評估：構圖規則、授權與提示詞安全 |
| [`docs/pi-hybrid-harness-readonly-assessment.md`](./docs/pi-hybrid-harness-readonly-assessment.md) | Pi 混合型 Harness 唯讀評估 |
| [`docs/pii-guard-readonly-assessment.md`](./docs/pii-guard-readonly-assessment.md) | pii-guard 唯讀採納評估 |
| [`docs/production-smoke-security-checklist.md`](./docs/production-smoke-security-checklist.md) | 全端網站上線前 QA 與資安稽核檢核表 (Production Smoke & Security Checklist) |
| [`docs/pstack-agent-playbooks.md`](./docs/pstack-agent-playbooks.md) | pstack 技能庫與 Playbooks：官方結構與跨 Agent CLI 使用說明 |
| [`docs/pstack-governance-integration.md`](./docs/pstack-governance-integration.md) | pstack 工程防線與 agent-governance-toolkit 運行期政策檢查整合實踐 |
| [`docs/rea-sandbox-evaluation-evidence.md`](./docs/rea-sandbox-evaluation-evidence.md) | REA（Reverse Engineer Anything）沙盒環境實測報告 |
| [`docs/reverse-engineering-pipeline-spec.md`](./docs/reverse-engineering-pipeline-spec.md) | REA + CLI-Anything 逆向分析與功能重造流水線規格 (Reverse Engineering Pipeline Spec) |
| [`docs/review-pipeline-plan.md`](./docs/review-pipeline-plan.md) | 新筆記獨立審查管線：規劃 |
| [`docs/review-pipeline-postmortem.md`](./docs/review-pipeline-postmortem.md) | 獨立審查管線（2026-11-21～12-05）Token 消耗與 ROI 復盤 |
| [`docs/saas-subscription-and-api-defense-spec.md`](./docs/saas-subscription-and-api-defense-spec.md) | SaaS 訂閱與 API 鑑權防繞過架構設計規範 |
| [`docs/scan-to-threejs-spatial-agent-spec.md`](./docs/scan-to-threejs-spatial-agent-spec.md) | 空間運算 Agent 規範：LiDAR 測量、Three.js 程式化建模與相機內參比對閉環 |
| [`docs/scrapling-windows-eval.md`](./docs/scrapling-windows-eval.md) | Scrapling 在 Windows 11 的沙盒實測 |
| [`docs/source-review-sop.md`](./docs/source-review-sop.md) | 筆記原始資料重審 SOP |
| [`docs/speak-human-tw-assessment.md`](./docs/speak-human-tw-assessment.md) | speak-human-tw 唯讀評估 |
| [`docs/system-one-decision-model-landscape.md`](./docs/system-one-decision-model-landscape.md) | System One 決策模型全景與 Agent 守門／路由架構手冊 |
| [`docs/target-story-generative-ui-spec.md`](./docs/target-story-generative-ui-spec.md) | 靶心人故事編輯器 Generative UI 互動規格 (Target Story Generative UI Spec) |
| [`docs/toml-config-engineering-spec.md`](./docs/toml-config-engineering-spec.md) | TOML v1.0 vs v1.1 規格差異與 AI Agent 設定檔工程指引 |
| [`docs/video-transcript-howto.md`](./docs/video-transcript-howto.md) | 影片逐字稿 SOP：字幕取不到時，用 yt-dlp 抓音訊 + Whisper 本機 GPU 轉寫 |
| [`docs/visual-agent-artifacts-engineering-spec.md`](./docs/visual-agent-artifacts-engineering-spec.md) | AI Agent 視覺化工件輸出規範與 Token 節流工程指引 |
| [`docs/web-to-app-evaluation.md`](./docs/web-to-app-evaluation.md) | WebToApp（網站轉 Android App）技術評估與本機環境驗證報告 |
| [`docs/web-to-app-freelance-workflow.md`](./docs/web-to-app-freelance-workflow.md) | 網站轉 Android App 接案標準作業流程與風險防範規格 |
| [`docs/windows-24x7-agent-ops-spec.md`](./docs/windows-24x7-agent-ops-spec.md) | Windows 11 常駐 Agent 維運規格 |
| [`docs/xampp-php2shell-hardening-checklist.md`](./docs/xampp-php2shell-hardening-checklist.md) | Windows XAMPP 架站安全加固與 PHP2Shell 應變檢核表 (XAMPP & PHP2Shell Hardening Checklist) |
| [`docs/zeabur-incident-credential-audit.md`](./docs/zeabur-incident-credential-audit.md) | Zeabur 資安事件衝擊盤點與憑證安全稽核報告 |
| [`docs/zero-build-shader-hero-sections-spec.md`](./docs/zero-build-shader-hero-sections-spec.md) | Zero-Build WebGL/Shader Hero Section 架構規範與視覺資產手冊 |

</details>

### 3. 可重用 Prompt 與 Skill 範本（`templates/`，共 25 份）及互動展示（`assets/`，共 7 組）
- **範本（`templates/`）**：[學術閱讀與知識管理三層框架提示詞範本 (5W1H -> CQR -> KSU)](./templates/academic-reading-prompt.md) ｜ [建置導入＋月費維運（Retainer）雙階段提案與邊界範本](./templates/agency-retainer-proposal-template.md) ｜ [Agent 桌面操控指令集與 STALE_REF 安全重試 Prompt 模板](./templates/agent-desktop-skill-prompt.md) ｜ [Agent Reach — 互联网能力路由器](./templates/agent-reach/SKILL.md) ｜ [AI 野心升級檢查表（Ambition Prompt Checklist）](./templates/ambition-prompt-checklist.md) ｜ [8 條輕量治病 Agent 系統提示詞模組（適用 CLAUDE.md / AGENTS.md / GEMINI.md）](./templates/anti-overengineering-agent-prompt.md) ｜ [article-analysis 範本](./templates/article-analysis.md) ｜ [Claude Code security-guidance 自訂資安審查規範範本與三層防禦配置手冊](./templates/claude-security-guidance.md) ｜ [需求解壓縮與名詞規格化提示詞範本](./templates/client-requirement-decomposition-prompt.md) ｜ [EGM 工作流 Prompt 範本庫（Brainstorm／Draft／Review／Resolve／Drift-report）](./templates/egm-workflow-prompts.md) ｜ [feedback-desk 跨 Agent 工單認領與調整說明 Prompt 範本](./templates/feedback-desk-agent-prompt.md) ｜ [Fullstack Website Builder Agent Skill (全端商業建站技能規格)](./templates/fullstack-website-builder-skill.md) ｜ [GitHub App S2S 認證腳本與夜間 Agent 工作流範本](./templates/github-app-s2s-agent-workflow.md) ｜ [Karpathy 風格加固版 AGENTS.md 範本](./templates/karpathy-hardened-agents-md.md) ｜ [學術論文雙語解讀與翻譯：LaTeX 數學公式與引用保護提示詞範本](./templates/latex-citation-protection-prompt.md) ｜ [輕量化 Agent Skill 範本](./templates/lightweight-skill-template.md) ｜ [雲端 AI API 延遲式預算停用與安裝審查 Prompt](./templates/llmjacking-defense-checklist-prompt.md) ｜ [託管平台資安事件應變清單（Platform Breach Response Checklist）](./templates/platform-breach-response.md) ｜ [Public APIs 動態檢索 Skill / MCP 伺服器規格 (Public APIs Search Protocol)](./templates/public-apis-search-skill.md) ｜ [Single-File Creative Coding Skill 範本](./templates/single-file-creative-coding-skill.md) ｜ [一人公司 48 小時極速商業驗證與 Lean Canvas 評估範本](./templates/solopreneur-48h-validation-canvas.md) ｜ [主體資產盤點 (Subject Inventory) 與論證寫作前置提示詞範本](./templates/subject-inventory-argument-writing-prompt.md) ｜ [Team-Dispatch：先拆單、等「派」、再同時派工](./templates/team-dispatch-skill-template.md) ｜ [Coding Agent 上游端點容錯切換策略範本](./templates/upstream-proxy-fallback-policy.md) ｜ [Zero-Build Hero Section 快速注入技能 (Skill 範本)](./templates/zero-build-hero-injector-skill.md)
- **互動展示與擴充資產（`assets/`）**：[`anti-slop-demo`](./assets/anti-slop-demo/index.html) ｜ [`creative-coding-demo`](./assets/creative-coding-demo/threejs-particle-galaxy.html) ｜ [`inbox-band-mod`](./assets/inbox-band-mod/.claude-plugin/plugin.json) ｜ [`open-meteo-weather-chart`](./assets/open-meteo-weather-chart/index.html) ｜ [`shader-hero-demo`](./assets/shader-hero-demo/index.html) ｜ [`spatial-room-viewer`](./assets/spatial-room-viewer/index.html) ｜ [`target-story-editor`](./assets/target-story-editor/index.html)
<!-- END GENERATED: catalog -->

---

## 🛡️ 開源宣告與隱私防護聲明 (Open Source & Privacy)

1. **個人使用與公開參考**：本倉庫為**個人使用**之工作流儲存庫，所有資料皆源於個人日常閱讀之技術內容。在此公開是為了讓對 Agent 工作流、技術拆解與論文 CQR 檢驗感興趣的朋友能夠**自由參考、借鏡或 Fork**。因屬於個人專用之進度追蹤庫，目前不開放隨意提交個人未審核文章之 PR。
2. **隱私與安全隔離**：
   - 本倉庫嚴禁包含任何 API Key、Token、私鑰或私人敏感資料。
   - 若任務回寫涉及私有專案，僅記錄抽象驗收結論，不公開私有專案路徑或內部代碼。
3. **版權宣告**：所有分析筆記均遵循合理引用原則，載明原作者、原貼文連結與出處。筆記架構與分析文本以 [MIT License](./LICENSE) 開源。

---

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/SanHsien)
