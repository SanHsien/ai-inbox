# AI Inbox 全庫工具與產出物導覽（自動產生）

> 本檔由 `python tools/build_index.py` 自動產生，禁止手改。`README.md` 只保留數量摘要與已獨立倉庫表以節省 Agent 讀取 token。

## 1. CLI 工具與驗證器（`tools/`，共 33 支）

| 腳本 | 用途 | 對應測試 |
| :--- | :--- | :--- |
| [`tools/task_cli.py`](../tools/task_cli.py) | AI 與維護者共用的任務佇列查詢、認領、結案與狀態同步 CLI | [`tests/test_inbox.py`](../tests/test_inbox.py) |
| [`tools/build_index.py`](../tools/build_index.py) | 從 notes/*.md（唯一資料來源）產生 README.md 內的任務總表、文章索引與知識圖譜 | [`tests/test_inbox.py`](../tests/test_inbox.py) |
| [`tools/verify_inbox.py`](../tools/verify_inbox.py) | 驗證 ai-inbox 的契約完整性（CI 與本地共用） | [`tests/test_inbox.py`](../tests/test_inbox.py) |
| [`tools/antigravity_lane.py`](../tools/antigravity_lane.py) | Antigravity 審查道：審查者身分只取自 relay 的派工紀錄與 Antigravity App 自己的對話紀錄，不靠審查者自報 | [`tests/test_antigravity_lane.py`](../tests/test_antigravity_lane.py) |
| [`tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py) | 全端商業網站上線前資安與架構自檢工具 | [`tests/test_audit_fullstack_security.py`](../tests/test_audit_fullstack_security.py) |
| [`tools/audit_skills_context_budget.py`](../tools/audit_skills_context_budget.py) | Agent Skills 上下文預算稽核工具 | [`tests/test_audit_skills_context_budget.py`](../tests/test_audit_skills_context_budget.py) |
| [`tools/audit_surgical_diff.py`](../tools/audit_surgical_diff.py) | 外科手術式修改（Surgical Changes）的 Git 變更範圍審查。唯讀，不改任何檔案、不改 git 狀態 | [`tests/test_audit_surgical_diff.py`](../tests/test_audit_surgical_diff.py) |
| [`tools/check_external_refs.py`](../tools/check_external_refs.py) | 巡檢 notes/*.md 引用的公開 GitHub 倉庫與 arXiv 論文連結有效性（預設唯讀呼叫 gh api，支援 --offline 與快照快取） | [`tests/test_check_external_refs.py`](../tests/test_check_external_refs.py) |
| [`tools/cli_to_skill.py`](../tools/cli_to_skill.py) | Agent-Native CLI to SKILL.md 自動轉換工具 | [`tests/test_cli_to_skill.py`](../tests/test_cli_to_skill.py) |
| [`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py) | 從任務的 DoD（驗收標準）文字或 JSON 規格，產生一支獨立、可執行的驗收腳本 verify_delivery.py | [`tests/test_generate_dod_verifier.py`](../tests/test_generate_dod_verifier.py) |
| [`tools/public_apis_indexer.py`](../tools/public_apis_indexer.py) | Public APIs 本地離線索引與免金鑰 API 篩選工具 | [`tests/test_public_apis_indexer.py`](../tests/test_public_apis_indexer.py) |
| [`tools/render_artifact_html.py`](../tools/render_artifact_html.py) | 把「語意草稿（Draft）」確定性地編譯成單檔自包含 HTML（規格：docs/visual-agent-artifacts-engineering-spec.md） | [`tests/test_render_artifact_html.py`](../tests/test_render_artifact_html.py) |
| [`tools/review_ledger.py`](../tools/review_ledger.py) | 新筆記獨立審查紀錄（設計見 docs/review-pipeline-plan.md，審查標準見 docs/source-review-sop.md） | [`tests/test_review_ledger.py`](../tests/test_review_ledger.py) |
| [`tools/review_pipeline.py`](../tools/review_pipeline.py) | 新筆記獨立審查的派審與入帳（設計見 docs/review-pipeline-plan.md；審查清單的唯一來源是 docs/source-review-sop.md 第 6 節） | [`tests/test_review_pipeline.py`](../tests/test_review_pipeline.py) |
| [`tools/toml_validator.py`](../tools/toml_validator.py) | TOML 設定檔輕量校驗工具（只用標準庫 tomllib，需要 Python 3.11+） | [`tests/test_toml_validator.py`](../tests/test_toml_validator.py) |
| [`tools/verify_a11y_tree_snapshot.py`](../tools/verify_a11y_tree_snapshot.py) | Windows UI Automation (UIA) 與 OS 級無障礙樹快照與 Ref 點擊驗證工具 | [`tests/test_verify_a11y_tree_snapshot.py`](../tests/test_verify_a11y_tree_snapshot.py) |
| [`tools/verify_academic_and_latex_guard.py`](../tools/verify_academic_and_latex_guard.py) | 學術論文雙語翻譯「LaTeX 公式與引用零竄改保護」及「5W1H-CQR-KSU 結構」之外部裁判驗證器（純 Python stdlib） | [`tests/test_verify_academic_and_latex_guard.py`](../tests/test_verify_academic_and_latex_guard.py) |
| [`tools/verify_agent_lean_rules.py`](../tools/verify_agent_lean_rules.py) | 麥克風 8 條防過度設計規約稽核器：檢查單次修改 300 行預算說明與規則檔淨零增長 | [`tests/test_verify_agent_lean_rules.py`](../tests/test_verify_agent_lean_rules.py) |
| [`tools/verify_agent_reach_and_data_specs.py`](../tools/verify_agent_reach_and_data_specs.py) | Agent-Reach 16 平台路由範本、Public APIs 檢索技能之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_agent_reach_and_data_specs.py`](../tests/test_verify_agent_reach_and_data_specs.py) |
| [`tools/verify_autoloop_dispatch_guard.py`](../tools/verify_autoloop_dispatch_guard.py) | Agent Autoloop 事件溯源派工與四層安全防線驗證器 | [`tests/test_verify_autoloop_dispatch_guard.py`](../tests/test_verify_autoloop_dispatch_guard.py) |
| [`tools/verify_claude_security_config.py`](../tools/verify_claude_security_config.py) | Claude 資安審查與閒置壓縮設定之外部裁判機械驗證器 | [`tests/test_verify_claude_security_config.py`](../tests/test_verify_claude_security_config.py) |
| [`tools/verify_compliance_and_matrix_docs.py`](../tools/verify_compliance_and_matrix_docs.py) | 合規清單、宣稱查證與對照矩陣之「外部裁判」結構驗證器 | [`tests/test_verify_compliance_and_matrix_docs.py`](../tests/test_verify_compliance_and_matrix_docs.py) |
| [`tools/verify_feedback_desk_contract.py`](../tools/verify_feedback_desk_contract.py) | feedback-desk 工單合規與交接契約的外部裁判。唯讀，只用 Python 標準函式庫 | [`tests/test_verify_feedback_desk_contract.py`](../tests/test_verify_feedback_desk_contract.py) |
| [`tools/verify_generative_ui_assets.py`](../tools/verify_generative_ui_assets.py) | assets/ 全庫 4 個單檔 HTML Generative UI 互動展示之「外部裁判」結構與安全驗證器（純 Python stdlib） | [`tests/test_verify_generative_ui_assets.py`](../tests/test_verify_generative_ui_assets.py) |
| [`tools/verify_incident_and_workflow_specs.py`](../tools/verify_incident_and_workflow_specs.py) | 資安事件盤點與 WebToApp 接案規格之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_incident_and_workflow_specs.py`](../tests/test_verify_incident_and_workflow_specs.py) |
| [`tools/verify_no_slop.py`](../tools/verify_no_slop.py) | 靜態檢測 HTML / CSS 代碼中的典型 AI 罐頭設計特徵（Anti-AI-Slop Linter） | [`tests/test_verify_no_slop.py`](../tests/test_verify_no_slop.py) |
| [`tools/verify_pstack_and_fullstack_specs.py`](../tools/verify_pstack_and_fullstack_specs.py) | pstack 官方 Playbooks、Claude 官方外掛評測與全端商業建站規範之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_pstack_and_fullstack_specs.py`](../tests/test_verify_pstack_and_fullstack_specs.py) |
| [`tools/verify_re_and_android_specs.py`](../tools/verify_re_and_android_specs.py) | 逆向工程流水線（REA + CLI-Anything）與 Android 官方 Skills（2026-11-16 盤點為 37 個）防幻覺規範之「外部裁判」結構驗證器（純 Python stdlib） | [`tests/test_verify_re_and_android_specs.py`](../tests/test_verify_re_and_android_specs.py) |
| [`tools/verify_spatial_alignment.py`](../tools/verify_spatial_alignment.py) | 空間幾何契約校驗：量測 vs 模型、單位/軸向、物體與房間邊界、相機內參投影誤差 | [`tests/test_verify_spatial_alignment.py`](../tests/test_verify_spatial_alignment.py) |
| [`tools/verify_story_structure.py`](../tools/verify_story_structure.py) | 故事因果與三伏三冒檢驗器 | [`tests/test_verify_story_structure.py`](../tests/test_verify_story_structure.py) |
| [`tools/verify_tool_fallback_matrix.py`](../tools/verify_tool_fallback_matrix.py) | 檢查「產出導向工具流矩陣」設定檔（JSON）：驗證五條產出路徑的主力／異質備援、數字白名單與外發人類確認旗標 | [`tests/test_verify_tool_fallback_matrix.py`](../tests/test_verify_tool_fallback_matrix.py) |
| [`tools/verify_visual_qa.py`](../tools/verify_visual_qa.py) | 零 API 金鑰「實渲染前端視覺 QA 閘門」（Rendered Frontend Visual QA Gate） | [`tests/test_inbox.py`](../tests/test_inbox.py) |
| [`tools/video_transcript.py`](../tools/video_transcript.py) | 影片逐字稿工具：yt-dlp 抓音訊 + faster-whisper 本機轉寫（支援 NVIDIA GPU 加速） | [`tests/test_video_transcript.py`](../tests/test_video_transcript.py) |

## 2. 技術規範與實測報告（`docs/`，共 151 份）

| 文件路徑 | 主題 |
| :--- | :--- |
| [`docs/3d-gui-agent-control-bridge.md`](./3d-gui-agent-control-bridge.md) | AI Agent 操控 3D 與本機 GUI 軟體之雙軌橋接方案規格 |
| [`docs/academic-bilingual-paper-reader-guide.md`](./academic-bilingual-paper-reader-guide.md) | 學術論文雙語排版與公式保護閱讀工具手冊：PaperRead、MinerU 與 Moonlight 對照 |
| [`docs/academic-reading-smoke-report.md`](./academic-reading-smoke-report.md) | 學術論文 5W1H-CQR-KSU 實測報告：SWE-bench 基準測試論文解析 |
| [`docs/agent-assets-cross-machine-sync-assessment.md`](./agent-assets-cross-machine-sync-assessment.md) | 共享資產跨機更新唯讀評估 |
| [`docs/agent-autoloop-event-sourcing-and-ttl-spec.md`](./agent-autoloop-event-sourcing-and-ttl-spec.md) | Agent Autoloop 事件溯源內核、掛起零消耗與四層安全防線規格 |
| [`docs/agent-desktop-computer-use-spec.md`](./agent-desktop-computer-use-spec.md) | OS 級 Computer Use 架構規格書：Accessibility Tree 無障礙樹、命名空間 Ref 與無像素匹配設計手冊 |
| [`docs/agent-dispatch.md`](./agent-dispatch.md) | 跨 Agent 派工與完工回報 |
| [`docs/agent-driven-onboarding-and-security-spec.md`](./agent-driven-onboarding-and-security-spec.md) | 面向非技術用戶的 Agent-Driven 開源專案安裝指引規範（AGENTS.md 最佳實踐與資安防線） |
| [`docs/agent-memory-and-prompting-best-practices.md`](./agent-memory-and-prompting-best-practices.md) | Agent 記憶收斂與對話提示詞修正最佳實踐手冊 |
| [`docs/agent-protocol-stack-comparison.md`](./agent-protocol-stack-comparison.md) | Agent 協議分層對照：MCP／A2A／UCP／ACP／AP2／TAP／PAP（Poppy） |
| [`docs/agent-skills-curation-and-context-budget-spec.md`](./agent-skills-curation-and-context-budget-spec.md) | Agent Skills 評選矩陣與上下文預算工程規範 |
| [`docs/agents-knowledge-ab-test-protocol.md`](./agents-knowledge-ab-test-protocol.md) | AGENTS.md 與 Skills 知識有效性 A/B 盲測實驗協議 |
| [`docs/agy-fast-io-and-codebase-memory-audit.md`](./agy-fast-io-and-codebase-memory-audit.md) | agy-fast-io 與 codebase-memory-mcp 唯讀安全審查：都不跑安裝程式，各借鏡一部分 |
| [`docs/ai-agency-delivery-playbook.md`](./ai-agency-delivery-playbook.md) | AI-Native 一人接案營運總綱（7 階段交付流水線與人工閘門規範） |
| [`docs/ai-influencer-claims-check.md`](./ai-influencer-claims-check.md) | AI 網紅與數位人口播流程宣稱查證報告（Claims Verification） |
| [`docs/ai-monetization-playbook-and-index.md`](./ai-monetization-playbook-and-index.md) | AI 變現（AI Monetization）筆記、任務與落地成果整合總覽 |
| [`docs/ai-performance-ratchet-spec.md`](./ai-performance-ratchet-spec.md) | AI 效能 Ratchet 規格：門檻只降不升 |
| [`docs/ai-persona-compliance-checklist.md`](./ai-persona-compliance-checklist.md) | AI 生成人物與聲音使用合規檢查清單（AI Persona Compliance Checklist） |
| [`docs/ai-shared-memory-engineering-spec.md`](./ai-shared-memory-engineering-spec.md) | 多 Agent 團隊共用記憶系統工程規範 |
| [`docs/always-on-relay-gap-check.md`](./always-on-relay-gap-check.md) | agent-relay 對照常駐 Agent 五原語的缺口盤點 |
| [`docs/ambient-quality-agent-sidecar-spec.md`](./ambient-quality-agent-sidecar-spec.md) | Ambient Quality Agent (AQuA) 唯讀邊車品質稽核參考規格 |
| [`docs/android-cli-plugin-windows-validation.md`](./android-cli-plugin-windows-validation.md) | Android CLI Plugin 在 Windows 11 之安裝安全評估與整合驗證報告 |
| [`docs/android-official-skills-anti-hallucination.md`](./android-official-skills-anti-hallucination.md) | Google Android 官方 Skills 深度盤點與現代 Android 開發防幻覺手冊 |
| [`docs/anti-ai-slop-frontend.md`](./anti-ai-slop-frontend.md) | 反 AI 罐頭設計前端工程規範 (Anti-AI-Slop Frontend Guidelines) |
| [`docs/anti-overengineering-agent-rules-spec.md`](./anti-overengineering-agent-rules-spec.md) | AI Coding Agent 防過度設計與防官僚化精實工程手冊（8 條白話規約與反模式清單） |
| [`docs/antigravity-context-mode-and-ext-apps-eval.md`](./antigravity-context-mode-and-ext-apps-eval.md) | `Domush/antigravity-plugin-context-mode` 靜態安檢與 `ext-apps` 側欄安全邊界評估 |
| [`docs/ARCHIVE_INDEX.md`](./ARCHIVE_INDEX.md) | AI Inbox 全庫歷史索引與已結案任務（自動產生） |
| [`docs/blackbox-defense-verification-spec.md`](./blackbox-defense-verification-spec.md) | 全端部署後授權黑箱防禦驗證與自有環境隔離覆蓋矩陣規格 |
| [`docs/blast-radius-code-review-guide.md`](./blast-radius-code-review-guide.md) | 爆破半徑審查（Blast Radius Review）與核心 5 檔案門檻指南 |
| [`docs/buzz-nas-deployment-and-heartbeat-spec.md`](./buzz-nas-deployment-and-heartbeat-spec.md) | Buzz 私有化 NAS 常駐部署、預算路由與額度心跳協議規格 |
| [`docs/buzz-nostr-agent-architecture.md`](./buzz-nostr-agent-architecture.md) | Block Buzz 架構解析與 Nostr + ACP/MCP 代理人協同設計指引 |
| [`docs/CATALOG.md`](./CATALOG.md) | AI Inbox 全庫工具與產出物導覽（自動產生） |
| [`docs/caveman-and-ecc-token-eval.md`](./caveman-and-ecc-token-eval.md) | `JuliusBrussee/caveman` 工具輸出壓縮與 `affaan-m/ECC` MCP 上下文治理唯讀評估 |
| [`docs/ccc-mcp-architecture-review.md`](./ccc-mcp-architecture-review.md) | ccc-mcp 架構唯讀檢閱：與 agent-relay、claim-guard 的對照 |
| [`docs/chrome-devtools-cli-eval.md`](./chrome-devtools-cli-eval.md) | Chrome DevTools CLI：唯讀選型備忘 |
| [`docs/cinematic-deck-3d-slides-eval.md`](./cinematic-deck-3d-slides-eval.md) | Cinematic Deck：3D 簡報工程模式唯讀評估 |
| [`docs/claude-advisor-cost-check.md`](./claude-advisor-cost-check.md) | Claude Code 原生顧問（`/advisor`）計費與快取行為查證 |
| [`docs/claude-artifact-slides-export-test.md`](./claude-artifact-slides-export-test.md) | Claude Artifact「Slides」簡報匯出實測 |
| [`docs/claude-bughunter-security-audit.md`](./claude-bughunter-security-audit.md) | Claude-BugHunter 零信任安全審查：不安裝，只借鏡兩段純文字清單 |
| [`docs/claude-code-domain-skill-packs-and-mcp-audit.md`](./claude-code-domain-skill-packs-and-mcp-audit.md) | Claude Code 垂直領域 Skill 與 MCP 生態系盤點及安全採納規範 |
| [`docs/claude-code-mods-windows-validation.md`](./claude-code-mods-windows-validation.md) | Claude Code Mods 自體改造機制 Windows 11 本機二進位深度查驗與替代方案驗證報告 |
| [`docs/claude-code-playground-and-cma-review.md`](./claude-code-playground-and-cma-review.md) | `anthropics/claude-code-playground` 與 `anthropics/launch-your-agent` 唯讀檢閱報告 |
| [`docs/claude-code-review-and-verification-patterns.md`](./claude-code-review-and-verification-patterns.md) | Claude Code 審查收斂與基線隔離實務：Anthropic 原文對照與 `review-pipeline-plan` 補強評估 |
| [`docs/claude-idle-compaction-setup.md`](./claude-idle-compaction-setup.md) | Claude Code 閒置壓縮（Idle Compaction）Windows 11 本地配置與實測指南 |
| [`docs/claude-plugins-official-review.md`](./claude-plugins-official-review.md) | Anthropic 官方 Claude Code 外掛清單深度檢閱與工作流適配報告 |
| [`docs/claude-prompt-and-api-readonly-audit.md`](./claude-prompt-and-api-readonly-audit.md) | Claude 提示檔與 API 相容性唯讀稽核 |
| [`docs/claude-security-guidance-windows-setup.md`](./claude-security-guidance-windows-setup.md) | Claude Code security-guidance 外掛 Windows 11 安裝評估、配置驗證與三層防禦整合報告 |
| [`docs/cli-anything-to-skill-protocol.md`](./cli-anything-to-skill-protocol.md) | Agent-Native CLI 封裝與自動生成 Skill 標準協議 (CLI-Anything to Skill Protocol) |
| [`docs/cloudflare-security-audit-readonly-review.md`](./cloudflare-security-audit-readonly-review.md) | Cloudflare security-audit-skill 唯讀審查 |
| [`docs/CLUSTERS.md`](./CLUSTERS.md) | AI Inbox 核心知識圖譜與四大主題集群（自動產生） |
| [`docs/code-as-video-creative-patterns.md`](./code-as-video-creative-patterns.md) | Code-as-Video 代碼驅動動態視覺：10 大創意反差與精密科普分鏡規範手冊 |
| [`docs/code-cleanup-and-rd-skill-patterns.md`](./code-cleanup-and-rd-skill-patterns.md) | 程式碼清理與 R&D 工程 Skill 模式萃取（`Hao0321/claude-skill-code-cleanup` v0.25.0 唯讀評估） |
| [`docs/codex-plugin-cc-readonly-assessment.md`](./codex-plugin-cc-readonly-assessment.md) | codex-plugin-cc 唯讀評估：Windows 權限與 hook 邊界 |
| [`docs/codex-skills-agents-bootstrap-guide.md`](./codex-skills-agents-bootstrap-guide.md) | Codex／Claude Code／Antigravity：AGENTS.md 起步與 Skill 預算控制手冊 |
| [`docs/coding-agent-retrieval-routing.md`](./coding-agent-retrieval-routing.md) | 本機 Coding Agent 程式碼檢索分流與工具邊界規格 |
| [`docs/codync-agent-fallback-and-mobile-relay-spec.md`](./codync-agent-fallback-and-mobile-relay-spec.md) | Codync 解析：ACP 橋接、Agent 容錯降級與 E2EE 遠端審批規格 |
| [`docs/correction-queue-evaluation.md`](./correction-queue-evaluation.md) | 評估：在共用 SSOT 倉庫引進「糾正審查佇列」（correction-queue.jsonl） |
| [`docs/cross-agent-mcp-parity-spec.md`](./cross-agent-mcp-parity-spec.md) | 跨 Agent（Claude Code / Codex / Antigravity）MCP Server 唯讀對等檢查規格 |
| [`docs/cross-platform-skill-spec.md`](./cross-platform-skill-spec.md) | SKILL.md 跨平台相容性檢查清單與提示詞定錨規範 |
| [`docs/deterministic-gtd-agent-harness-spec.md`](./deterministic-gtd-agent-harness-spec.md) | 以 Markdown 為外部硬碟之確定性 GTD Agent Harness 與沙盒邊界規範 |
| [`docs/director-work-hooks-eval.md`](./director-work-hooks-eval.md) | DIRECTOR-WORK（`cld-DIRECTOR-WORKER` / `agy-DIRECTOR-WORKER`）單行程 Hook 分派器、安全設定與交接開卷檢核評析 |
| [`docs/dynamic-workflow-orchestration-spec.md`](./dynamic-workflow-orchestration-spec.md) | 程式化工作流編排規格：選型、五大防呆契約與 Edge 契約 |
| [`docs/ego-lite-security-eval.md`](./ego-lite-security-eval.md) | Ego Lite（citrolabs/ego-lite）唯讀安全審查：不安裝，只借鏡交接與清除範圍兩個設計 |
| [`docs/elephant-goldfish-model-spec.md`](./elephant-goldfish-model-spec.md) | 大象-金魚模型（EGM）規格手冊：長上下文起草、零上下文審查與 CUJ 驅動設計流程 |
| [`docs/evidence/2026-10-26-buzz-windows-build.md`](./evidence/2026-10-26-buzz-windows-build.md) | Buzz 在 Windows 11 的編譯檢查與 Job Object 驗證 |
| [`docs/evidence/external-refs-check-2026-11.md`](./evidence/external-refs-check-2026-11.md) | T-20261108-06：2026-11 外部連結巡檢證據 |
| [`docs/evidence/external-refs-check-2026-12.md`](./evidence/external-refs-check-2026-12.md) | 2026-12 外部連結巡檢證據 |
| [`docs/evidence/relay-20261211-readonly-tasks.md`](./evidence/relay-20261211-readonly-tasks.md) | Relay 九項待辦唯讀交付證據 |
| [`docs/evidence/task-audit-23-20261228.md`](./evidence/task-audit-23-20261228.md) | 23 篇筆記的任務覆核（2026-12-28） |
| [`docs/evidence/windows-agent-ops-readonly-check.md`](./evidence/windows-agent-ops-readonly-check.md) | Windows Agent 維運唯讀檢查證據 |
| [`docs/evidence/written-evals-implemented-20261229.md`](./evidence/written-evals-implemented-20261229.md) | 書面評估的落實結果（2026-12-29） |
| [`docs/external-judge-audit.md`](./external-judge-audit.md) | AI Inbox 任務 DoD 外部裁判（External Judge）稽核報告 |
| [`docs/fastmcp-scaffolding-eval.md`](./fastmcp-scaffolding-eval.md) | PrefectHQ/fastmcp 本機 Python MCP Server 腳手架評估與安全邊界規範 |
| [`docs/feedback-desk-architecture-and-handoff-spec.md`](./feedback-desk-architecture-and-handoff-spec.md) | feedback-desk 架構解構與跨 Agent 工單交接規範 |
| [`docs/feedback-desk-vs-agent-relay.md`](./feedback-desk-vs-agent-relay.md) | feedback-desk 與 agent-relay 多 Agent 協作機制對照分析 |
| [`docs/firecrawl-local-windows-eval.md`](./firecrawl-local-windows-eval.md) | `Firecrawl Local` Windows 11 編譯可行性、純離線設定與爬蟲分工評估 |
| [`docs/free-public-apis.md`](./free-public-apis.md) | Public APIs 免金鑰與 CORS 支援精選手冊 |
| [`docs/freelance-contract-scope-and-prerequisites-spec.md`](./freelance-contract-scope-and-prerequisites-spec.md) | AI 接案防失控合約與時程前提規範指南 |
| [`docs/gemini-tool-retrieval-and-mcp-spec.md`](./gemini-tool-retrieval-and-mcp-spec.md) | Gemini API Tool Retrieval 與 MCP 工具按需延遲載入架構規範 |
| [`docs/gemini-web-custom-mcp-tailscale-eval.md`](./gemini-web-custom-mcp-tailscale-eval.md) | Gemini 網頁版 Custom Apps／Tailscale Funnel 安全評估 |
| [`docs/github-apps-s2s-copilot-workload-identity-guide.md`](./github-apps-s2s-copilot-workload-identity-guide.md) | GitHub Apps Server-to-Server 與 Copilot SDK 工作負載身分整合指南 |
| [`docs/google-ai-pro-ecosystem-and-credit-routing.md`](./google-ai-pro-ecosystem-and-credit-routing.md) | Google AI Pro 八大工具分工、點數路由與 Antigravity 權限安全規範 |
| [`docs/google-colab-cli-gpu-workflow.md`](./google-colab-cli-gpu-workflow.md) | Google Colab CLI GPU 工作流與遠端推論安全規範 |
| [`docs/grok-herdr-agents-bootstrap.md`](./grok-herdr-agents-bootstrap.md) | Grok Bot + Herdr 統一工作目錄進入點與 AGENTS.md 起步驅動規範 |
| [`docs/harness-rule-slimming-and-cdc-prefilter-audit.md`](./harness-rule-slimming-and-cdc-prefilter-audit.md) | 多 Agent 規則與定時巡檢唯讀瘦身盤點（三分桶宣告式分類＋本機水位線預過濾提案） |
| [`docs/harness2-recursive-agent-harnessing-spec.md`](./harness2-recursive-agent-harnessing-spec.md) | Harness² 雙層遞迴與 8 大模組演進及防弊規範 |
| [`docs/haruka-ai-skills-review-spec-eval.md`](./haruka-ai-skills-review-spec-eval.md) | Haruka AI Skills：Scope Audit 與分層驗收評估 |
| [`docs/hidden-dom-prompt-injection-and-memory-taint-defense.md`](./hidden-dom-prompt-injection-and-memory-taint-defense.md) | 隱藏 DOM 提示注入與長期記憶污染防禦規範 |
| [`docs/irrefutable-evidence-and-invalid-patterns-spec.md`](./irrefutable-evidence-and-invalid-patterns-spec.md) | 無可辯駁證據（Irrefutable Evidence）與無效證據黑名單規範 |
| [`docs/jev-ecosystem-project-evaluations.md`](./jev-ecosystem-project-evaluations.md) | Jev 生態專案逐一細評（2026-12-23） |
| [`docs/karpathy-rules-mechanical-hardening-spec.md`](./karpathy-rules-mechanical-hardening-spec.md) | Karpathy 四原則工程加固指引：從 Prompt 到硬閘門 |
| [`docs/line-summary-mcp-readonly-eval.md`](./line-summary-mcp-readonly-eval.md) | LINE 摘要 MCP 唯讀安全評估 |
| [`docs/live-subtitle-pc-eval.md`](./live-subtitle-pc-eval.md) | `steve19860004/live-subtitle-pc` 唯讀架構審查：指定 App 音訊、`Breeze-ASR-26` 台語管線與授權邊界 |
| [`docs/llm-usage-tracker-windows-eval.md`](./llm-usage-tracker-windows-eval.md) | `ninedter/llm-usage-tracker` 四家採集器資安審查與 Windows 11 相容性評估 |
| [`docs/llmjacking-cloud-defense-spec.md`](./llmjacking-cloud-defense-spec.md) | 雲端算力竊盜防禦：LLMJacking、AMOS 與延遲式自動停用 |
| [`docs/lobehub-acceptance-eval.md`](./lobehub-acceptance-eval.md) | lobehub/acceptance 唯讀檢閱：驗收回合格式與本機 verification-protocol 的借鏡點 |
| [`docs/local-svg-logo-options-review.md`](./local-svg-logo-options-review.md) | 本機 SVG Logo 方案唯讀比較 |
| [`docs/marketingagent-critique-and-video-json-eval.md`](./marketingagent-critique-and-video-json-eval.md) | MarketingAgent：`video.json`、`critique` 與中文配音評估 |
| [`docs/mcp-skills-tasks-elicitation-governance.md`](./mcp-skills-tasks-elicitation-governance.md) | MCP 擴充協議（`Skills`、`Tasks`、`Elicitation`、`File Uploads`）遠端技能防漂移與審批治理準則 |
| [`docs/mempalace-and-browser-mcp-lite-eval.md`](./mempalace-and-browser-mcp-lite-eval.md) | `MemPalace/mempalace` 與 `notoriouslab/browser-mcp-lite` 唯讀原始碼與權限邊界評估 |
| [`docs/model-burn-rate-routing-matrix.md`](./model-burn-rate-routing-matrix.md) | 長程並行開發：模型選型與配額消耗速查表（Sol 6.1／Terra 6.1／Astra 6／Luna 6） |
| [`docs/multi-agent-parallel-dispatch-spec.md`](./multi-agent-parallel-dispatch-spec.md) | 四 Agent 平行派工協議與人類審核門檻規範 |
| [`docs/multi-session-engineering-lessons.md`](./multi-session-engineering-lessons.md) | 多 Session 工程協作規範借鏡與本機治理對照 |
| [`docs/muse-find-a-way-fallback-eval.md`](./muse-find-a-way-fallback-eval.md) | Muse find-a-way：公開檢索換路評估 |
| [`docs/muse-humanizer-zhtw-vocab-diff.md`](./muse-humanizer-zhtw-vocab-diff.md) | Muse Humanizer 台灣用語與風格規則差異 |
| [`docs/n8n-selfhosted-upgrade-and-oauth-checklist.md`](./n8n-selfhosted-upgrade-and-oauth-checklist.md) | 自架 n8n `2.x → 3.4+` 升級避坑與 Google Custom OAuth2 恢復檢核表 |
| [`docs/nvidia-nemotron-transcribe-pipeline-spec.md`](./nvidia-nemotron-transcribe-pipeline-spec.md) | NVIDIA Nemotron 3.5 Transcribe 語音辨識模型技術規格與 Windows 本機語音輸入適用性評估 |
| [`docs/open-design-readonly-eval.md`](./open-design-readonly-eval.md) | `nexu-io/open-design` 唯讀安全稽核與架構採納評估（`T-20261206-08`） |
| [`docs/open-slide-windows-export-eval.md`](./open-slide-windows-export-eval.md) | `open-slide`（`@open-slide/cli`）Windows 11 架構審查與簡報匯出路線評估 |
| [`docs/openab-switchboard-vs-local-bridge-eval.md`](./openab-switchboard-vs-local-bridge-eval.md) | OpenAB Switchboard、Funnel 與本機 relay 的架構邊界 |
| [`docs/openai-plugin-submission-feasibility.md`](./openai-plugin-submission-feasibility.md) | OpenAI Plugins（原 Apps SDK）上架可行性檢核表 |
| [`docs/openui-vs-json-render-eval.md`](./openui-vs-json-render-eval.md) | OpenUI Lang 與 json-render：唯讀選型 |
| [`docs/oss-scanner-threat-model-and-sandbox-patterns.md`](./oss-scanner-threat-model-and-sandbox-patterns.md) | Anthropic OSS Scanner 威脅模型契約與離線沙盒範式 |
| [`docs/pdd-kit-formal-verification-eval.md`](./pdd-kit-formal-verification-eval.md) | PDD Kit 形式化驗證閘門：適用邊界評估 |
| [`docs/photo-riso-poster-readonly-assessment.md`](./photo-riso-poster-readonly-assessment.md) | photo-riso-poster 唯讀評估：構圖規則、授權與提示詞安全 |
| [`docs/pi-hybrid-harness-readonly-assessment.md`](./pi-hybrid-harness-readonly-assessment.md) | Pi 混合型 Harness 唯讀評估 |
| [`docs/pii-guard-readonly-assessment.md`](./pii-guard-readonly-assessment.md) | pii-guard 唯讀採納評估 |
| [`docs/production-smoke-security-checklist.md`](./production-smoke-security-checklist.md) | 全端網站上線前 QA 與資安稽核檢核表 (Production Smoke & Security Checklist) |
| [`docs/pstack-agent-playbooks.md`](./pstack-agent-playbooks.md) | pstack 技能庫與 Playbooks：官方結構與跨 Agent CLI 使用說明 |
| [`docs/pstack-governance-integration.md`](./pstack-governance-integration.md) | pstack 工程防線與 agent-governance-toolkit 運行期政策檢查整合實踐 |
| [`docs/ratchet-rule-linter-and-hook-eval.md`](./ratchet-rule-linter-and-hook-eval.md) | Ratchet（`itsthecsguy/ratchet`）靜態規則 Linter、Fail-Closed 邊界與 Windows 11 相容性評估 |
| [`docs/rea-sandbox-evaluation-evidence.md`](./rea-sandbox-evaluation-evidence.md) | REA（Reverse Engineer Anything）沙盒環境實測報告 |
| [`docs/rea-video-windows-eval.md`](./rea-video-windows-eval.md) | `JuneYaooo/rea-video` 靜態安全審查與 `code-as-video-studio` 串接評估 |
| [`docs/reanimate-motion-skill-eval.md`](./reanimate-motion-skill-eval.md) | reanimate：短動效唯讀評估 |
| [`docs/reverse-engineering-pipeline-spec.md`](./reverse-engineering-pipeline-spec.md) | REA + CLI-Anything 逆向分析與功能重造流水線規格 (Reverse Engineering Pipeline Spec) |
| [`docs/review-pipeline-plan.md`](./review-pipeline-plan.md) | 新筆記獨立審查管線：規劃 |
| [`docs/review-pipeline-postmortem.md`](./review-pipeline-postmortem.md) | 獨立審查管線（2026-11-21～12-05）Token 消耗與 ROI 復盤 |
| [`docs/saas-subscription-and-api-defense-spec.md`](./saas-subscription-and-api-defense-spec.md) | SaaS 訂閱與 API 鑑權防繞過架構設計規範 |
| [`docs/safeagents-proxy-guard-eval.md`](./safeagents-proxy-guard-eval.md) | `huggingface/safeagents` 本地 LLM Proxy 工具呼叫安全攔截層唯讀評估 |
| [`docs/scan-to-threejs-spatial-agent-spec.md`](./scan-to-threejs-spatial-agent-spec.md) | 空間運算 Agent 規範：LiDAR 測量、Three.js 程式化建模與相機內參比對閉環 |
| [`docs/scrapling-windows-eval.md`](./scrapling-windows-eval.md) | Scrapling 在 Windows 11 的沙盒實測 |
| [`docs/sculta-rust-3d-eval.md`](./sculta-rust-3d-eval.md) | Sculta（原 Forma）：唯讀 3D 選型備忘 |
| [`docs/silent-sabotage-and-cross-model-guard-eval.md`](./silent-sabotage-and-cross-model-guard-eval.md) | 防靜默退化與跨模型覆核評估：`eliseorobles/claude-research-guard`（MIT）唯讀檢閱與安檢報告 |
| [`docs/social-post-skill-and-actuator-patterns.md`](./social-post-skill-and-actuator-patterns.md) | Social Post：唯讀模式與發布防重送設計 |
| [`docs/source-review-sop.md`](./source-review-sop.md) | 筆記原始資料重審 SOP |
| [`docs/speak-human-tw-assessment.md`](./speak-human-tw-assessment.md) | speak-human-tw 唯讀評估 |
| [`docs/system-one-decision-model-landscape.md`](./system-one-decision-model-landscape.md) | System One 決策模型全景與 Agent 守門／路由架構手冊 |
| [`docs/target-story-generative-ui-spec.md`](./target-story-generative-ui-spec.md) | 靶心人故事編輯器 Generative UI 互動規格 (Target Story Generative UI Spec) |
| [`docs/toml-config-engineering-spec.md`](./toml-config-engineering-spec.md) | TOML v1.0 vs v1.1 規格差異與 AI Agent 設定檔工程指引 |
| [`docs/tw-pii-redaction-and-video-checkpoints-gap-audit.md`](./tw-pii-redaction-and-video-checkpoints-gap-audit.md) | `data-deidentification` 安全掃描、台灣個資脫敏缺口矩陣與 `auto-edit-workspace` 七停點對照報告 |
| [`docs/video-transcript-howto.md`](./video-transcript-howto.md) | 影片逐字稿 SOP：字幕取不到時，用 yt-dlp 抓音訊 + Whisper 本機 GPU 轉寫 |
| [`docs/video-use-and-design-md-eval.md`](./video-use-and-design-md-eval.md) | `browser-use/video-use`、`VoltAgent/awesome-design-md` 與 `alchaincyf/huashu-design` 唯讀評析與合規 `DESIGN.md` 範本 |
| [`docs/visual-agent-artifacts-engineering-spec.md`](./visual-agent-artifacts-engineering-spec.md) | AI Agent 視覺化工件輸出規範與 Token 節流工程指引 |
| [`docs/web-to-app-evaluation.md`](./web-to-app-evaluation.md) | WebToApp（網站轉 Android App）技術評估與本機環境驗證報告 |
| [`docs/web-to-app-freelance-workflow.md`](./web-to-app-freelance-workflow.md) | 網站轉 Android App 接案標準作業流程與風險防範規格 |
| [`docs/windows-24x7-agent-ops-spec.md`](./windows-24x7-agent-ops-spec.md) | Windows 11 常駐 Agent 維運規格 |
| [`docs/windows-ssh-pqc-assessment.md`](./windows-ssh-pqc-assessment.md) | Windows 11 OpenSSH 後量子加密（PQC）遷移評估與不改機檢核規格 |
| [`docs/x-post-reader-fxembed-eval.md`](./x-post-reader-fxembed-eval.md) | x-post-reader：FxEmbed 唯讀評估 |
| [`docs/xampp-php2shell-hardening-checklist.md`](./xampp-php2shell-hardening-checklist.md) | Windows XAMPP 架站安全加固與 PHP2Shell 應變檢核表 (XAMPP & PHP2Shell Hardening Checklist) |
| [`docs/zeabur-incident-credential-audit.md`](./zeabur-incident-credential-audit.md) | Zeabur 資安事件衝擊盤點與憑證安全稽核報告 |
| [`docs/zero-build-shader-hero-sections-spec.md`](./zero-build-shader-hero-sections-spec.md) | Zero-Build WebGL/Shader Hero Section 架構規範與視覺資產手冊 |

## 3. 可重用 Prompt 與 Skill 範本（`templates/`，共 26 份）及互動展示（`assets/`，共 8 組）

- **範本（`templates/`）**：[學術閱讀與知識管理三層框架提示詞範本 (5W1H -> CQR -> KSU)](../templates/academic-reading-prompt.md) ｜ [建置導入＋月費維運（Retainer）雙階段提案與邊界範本](../templates/agency-retainer-proposal-template.md) ｜ [Agent 桌面操控指令集與 STALE_REF 安全重試 Prompt 模板](../templates/agent-desktop-skill-prompt.md) ｜ [Agent Reach — 互联网能力路由器](../templates/agent-reach/SKILL.md) ｜ [AI 野心升級檢查表（Ambition Prompt Checklist）](../templates/ambition-prompt-checklist.md) ｜ [8 條輕量治病 Agent 系統提示詞模組（適用 CLAUDE.md / AGENTS.md / GEMINI.md）](../templates/anti-overengineering-agent-prompt.md) ｜ [article-analysis 範本](../templates/article-analysis.md) ｜ [Claude Code security-guidance 自訂資安審查規範範本與三層防禦配置手冊](../templates/claude-security-guidance.md) ｜ [需求解壓縮與名詞規格化提示詞範本](../templates/client-requirement-decomposition-prompt.md) ｜ [EGM 工作流 Prompt 範本庫（Brainstorm／Draft／Review／Resolve／Drift-report）](../templates/egm-workflow-prompts.md) ｜ [feedback-desk 跨 Agent 工單認領與調整說明 Prompt 範本](../templates/feedback-desk-agent-prompt.md) ｜ [Fullstack Website Builder Agent Skill (全端商業建站技能規格)](../templates/fullstack-website-builder-skill.md) ｜ [GitHub App S2S 認證腳本與夜間 Agent 工作流範本](../templates/github-app-s2s-agent-workflow.md) ｜ [Karpathy 風格加固版 AGENTS.md 範本](../templates/karpathy-hardened-agents-md.md) ｜ [學術論文雙語解讀與翻譯：LaTeX 數學公式與引用保護提示詞範本](../templates/latex-citation-protection-prompt.md) ｜ [輕量化 Agent Skill 範本](../templates/lightweight-skill-template.md) ｜ [雲端 AI API 延遲式預算停用與安裝審查 Prompt](../templates/llmjacking-defense-checklist-prompt.md) ｜ [中文潤飾提示詞：去 AI 味・台灣繁體中文版](../templates/muse-humanizer-zh-tw-prompt.md) ｜ [託管平台資安事件應變清單（Platform Breach Response Checklist）](../templates/platform-breach-response.md) ｜ [Public APIs 動態檢索 Skill / MCP 伺服器規格 (Public APIs Search Protocol)](../templates/public-apis-search-skill.md) ｜ [Single-File Creative Coding Skill 範本](../templates/single-file-creative-coding-skill.md) ｜ [一人公司 48 小時極速商業驗證與 Lean Canvas 評估範本](../templates/solopreneur-48h-validation-canvas.md) ｜ [主體資產盤點 (Subject Inventory) 與論證寫作前置提示詞範本](../templates/subject-inventory-argument-writing-prompt.md) ｜ [Team-Dispatch：先拆單、等「派」、再同時派工](../templates/team-dispatch-skill-template.md) ｜ [Coding Agent 上游端點容錯切換策略範本](../templates/upstream-proxy-fallback-policy.md) ｜ [Zero-Build Hero Section 快速注入技能 (Skill 範本)](../templates/zero-build-hero-injector-skill.md)
- **互動展示與擴充資產（`assets/`）**：[`ai-video-workflow-advisor`](../assets/ai-video-workflow-advisor/index.html) ｜ [`anti-slop-demo`](../assets/anti-slop-demo/index.html) ｜ [`creative-coding-demo`](../assets/creative-coding-demo/threejs-particle-galaxy.html) ｜ [`inbox-band-mod`](../assets/inbox-band-mod/.claude-plugin/plugin.json) ｜ [`open-meteo-weather-chart`](../assets/open-meteo-weather-chart/index.html) ｜ [`shader-hero-demo`](../assets/shader-hero-demo/index.html) ｜ [`spatial-room-viewer`](../assets/spatial-room-viewer/index.html) ｜ [`target-story-editor`](../assets/target-story-editor/index.html)
