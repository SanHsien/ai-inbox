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
> 共 344 項任務：🔴 未做 0／🟡 進行中 0／🟢 已做 245／⚪ 不做 99
> 💡 **快速派工／認領**：執行 `python tools/task_cli.py next` 查看推薦待辦、`claim <ID>` 認領、`complete <ID> --evidence "..."` 結案。

### 🔴 待辦與進行中（Active Queue — 依進行中與優先級排序）

| 任務 ID | 狀態 | 優先級 | 待辦事項摘要 | 目標專案 / 範圍 | 來源分析文章 | 建立日期 |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| *（目前沒有未完成任務）* | - | - | - | - | - | - |

### 🟢 已做（245 項）與 ⚪ 不做（99 項）歷史紀錄

> 為避免 `README.md` 過度膨脹（耗費 Agent 讀取 token），已完成與已關閉任務明細已拆分至 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)。
<!-- END GENERATED: tasks -->

---

## 📚 文章分析索引（Notes Index）

<!-- BEGIN GENERATED: index -->
> 顯示最近 30 篇（全庫共 342 篇，完整歷史索引見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。

| 日期 | 狀態 | 文章標題 / 主題 | 核心標籤 | 衍生任務（已做/有效） |
| :---: | :---: | :--- | :--- | :---: |
| 2026-12-26 | ⚪ | [suki_bb22《AI9app × Antigravity 短劇續貼》補驗：官方定價拆解、Meta AI 報價勘誤與 Skill 安全掃描](./notes/2026-12-26-suki-bb22-ai9app-seedance25-pricing-followup.md) | `ai-video`, `ai9app`, `seedance` | 0 / 0 |
| 2026-12-26 | ⚪ | [Google Gemini DemoLab（google-gemini/demolab）評估：4 大官方 Demo 技能拆解、安全掃描、Nano Banana 3 官方定價與混裝衝突警示](./notes/2026-12-26-google-gemini-demolab-4-skills-eval.md) | `google-gemini`, `demolab`, `agent-skills` | 0 / 0 |
| 2026-12-26 | ⚪ | [林鼎淵（@deanlin5288）4 款自製 AI 工作流工具評估：auto-edit-workspace、data-deidentification、multicam-recorder 與雙倉庫靜態掃描](./notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md) | `video-editing`, `hyperframes`, `pii-redaction` | 0 / 0 |
| 2026-12-26 | ⚪ | [訊馳（@chi.xun）《Muse 接 LINE 事件快速觸發版》評估：SSH 5 秒長輪詢實況、延遲自承落差與官方 Webhook 防線缺口](./notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md) | `line-messaging-api`, `webhook`, `long-polling` | 0 / 0 |
| 2026-12-25 | ⚪ | [鍾誠華《龜山島職安闖關教材》案例評估：心智圖先看骨架、指畫面改隱喻與主動砍掉方向鍵操控](./notes/2026-12-25-zhong-chenghua-turtle-island-safety-game-eval.md) | `gamification`, `occupational-safety`, `interactive-learning` | 0 / 0 |
| 2026-12-25 | ⚪ | [Tonny Liu（@tonnylotus）《AI 分身「小柳」投標評估》案例評估：標案平行決策單流程與自評「九成」風險指標之證據邊界](./notes/2026-12-25-tonnylotus-bidding-eval-ai-employee-eval.md) | `bidding-evaluation`, `multi-agent`, `parallel-workflow` | 0 / 0 |
| 2026-12-25 | ⚪ | [偉剛《台灣 ICD-10 外傷代碼快查》案例評估：單檔離線人體圖、資料／規則／入口分離排查與不預選防呆設計](./notes/2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md) | `codex`, `offline-html`, `medical-coding` | 0 / 0 |
| 2026-12-25 | ⚪ | [丫打.TimYang《留一點時間：上課休息倒數＋照片輪播》案例評估：brainstorm 規格問答與零外連本機檔案 API 實查](./notes/2026-12-25-lifehacker-timyang-class-break-timer-eval.md) | `codex`, `brainstorm-skill`, `vibe-coding` | 0 / 0 |
| 2026-12-25 | ⚪ | [抹抹《Catlendar 離線單檔任務工作站》案例評估：AI 產 JSON 單向匯入鏡像、三層備份與 barefooty/catlendar-app 實查](./notes/2026-12-25-lifehacker-momo-catlendar-workstation-eval.md) | `claude-code`, `offline-html`, `local-storage` | 0 / 0 |
| 2026-12-25 | ⚪ | [kokotseng《KOOK Living 品牌知識庫》案例評估：保留第一人稱原稿、區分暫定與定案及公開／私人隔離輸出](./notes/2026-12-25-lifehacker-kook-living-brand-wiki-eval.md) | `personal-wiki`, `knowledge-management`, `brand-kb` | 0 / 0 |
| 2026-12-25 | ⚪ | [Julia《自動血壓紀錄 LINE AI 機器人》案例評估：零元隱私選型核對、Gemma 4 thinking 吃光上限與不亂猜防呆](./notes/2026-12-25-lifehacker-julia-line-bp-bot-eval.md) | `line-bot`, `cloudflare-workers-ai`, `gemma-4` | 0 / 0 |
| 2026-12-25 | ⚪ | [imchars《Seed 雷達法》評估：本地游標差集先掃再喚醒 AI 的省算力架構、CDC 用詞邊界與量化宣稱核驗](./notes/2026-12-25-imchars-seed-radar-cdc-polling-eval.md) | `polling`, `watermark`, `token-cost` | 0 / 0 |
| 2026-12-24 | ⚪ | [Yihui（@yihui_indie）《獨立開發者研究 Higgsfield 行銷 3–6 個月》討論串：資本燒錢不可複製性、流量與轉換拆解](./notes/2026-12-24-yihui-indie-higgsfield-marketing-indie-eval.md) | `marketing`, `solopreneur`, `growth` | 0 / 0 |
| 2026-12-24 | ⚪ | [Will 保哥《為何有人燒光 $500–$1,000 Token？》討論串：認知負荷與 AI 垃圾 vs 驗證／多代理／3D 剛性耗損](./notes/2026-12-24-will-fans-token-burn-cognitive-load-eval.md) | `token-cost`, `cognitive-load`, `ai-slop` | 0 / 0 |
| 2026-12-24 | ⚪ | [Macaca Liu（@macaca_0325）《Claude Opus 5.6 用 Python 生成 CAD 別墅圖》評估：繞過 GUI 的檔案層路線與建築簽證現實邊界](./notes/2026-12-24-macaca-0325-claude-opus56-python-cad-dxf-eval.md) | `claude-opus-5-6`, `cad`, `dxf` | 0 / 0 |
| 2026-12-24 | ⚪ | [Kai Lee《本機 MCP 虛擬 AI 辦公室》評估：零月費常開機方案、無法主動喚醒之輪詢限制與 Token 耗損警示](./notes/2026-12-24-kai-lee-local-mcp-ai-office-eval.md) | `mcp-server`, `multi-agent`, `polling` | 0 / 0 |
| 2026-12-24 | ⚪ | [Boris Cherny（@boris_cherny）《2026 年底我怎麼用 Claude Code（12 點）》一手串文＋蕭上農導讀整併](./notes/2026-12-24-boris-cherny-claude-code-12-tips-eval.md) | `claude-code`, `boris-cherny`, `opus-5-6` | 0 / 0 |
| 2026-12-23 | ⚪ | [PoOnce（@poonce_official）《免費 Sonnet 5.6 + 1 個遠端 MCP》評估：Anthropic 12/22 官方事實核對與第三方託管推廣註記](./notes/2026-12-23-poonce-claude-sonnet56-free-mcp-eval.md) | `claude`, `sonnet-5-6`, `mcp-server` | 0 / 0 |
| 2026-12-23 | ⚪ | [Eric Li（@liishygo）《讓 ChatGPT / Antigravity / Claude 桌面版互聊》評估：檔案交接契約、未公開本機 API 與權限洗白防線](./notes/2026-12-23-liishygo-desktop-agent-mutual-chat-eval.md) | `multi-agent`, `antigravity`, `codex` | 0 / 0 |
| 2026-12-23 | ⚪ | [Waseem Anjum（@fabwaseem）《FireVoice》離線語音工作室評估：MIT 軟體本體、多款非商用模型權重與 cloud.rs 掃描](./notes/2026-12-23-fabwaseem-firevoice-offline-tts-eval.md) | `tts`, `voice-cloning`, `dictation` | 0 / 0 |
| 2026-12-21 | ⚪ | [大叔的Ai新手村（@whybuythis01）《大叔活人感 Skill（v1.0.0＋v1.1.0／2.0 台灣口音版）》評估：Minimal Delta、聲卡分離與安檢結論](./notes/2026-12-21-whybuythis01-muse-human-presence-skill-eval.md) | `muse-bot`, `meta-muse`, `agent-skill` | 0 / 0 |
| 2026-12-21 | ⚪ | [Mia（@mia_dev_0930）《Muse 值得裝的 12 個技能》盤點：8 個既收錄去重與 4 個新倉庫實測掃描（anatomy / gsap / blender / motion-design）](./notes/2026-12-21-mia-dev-0930-muse-12-skills-4-new-repos-eval.md) | `muse-bot`, `meta-muse`, `agent-skills` | 0 / 0 |
| 2026-12-21 | ⚪ | [Maple Kuo 轉譯 @YourWhitePeach《Claude Duet 12 個使用案例》盤點：多 Agent 分工、高耗額度回饋與社群疑問](./notes/2026-12-21-maplekuo-yourwhitepeach-claude-duet-12-cases-eval.md) | `claude-duet`, `meta-muse`, `multi-agent` | 0 / 0 |
| 2026-12-21 | ⚪ | [Manny YH Li《Glottis 安全設計》評估：唯讀 Subagent 隔離流程與「純文字規範無法強制執法」盲點](./notes/2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md) | `muse-bot`, `meta-muse`, `security-design` | 0 / 0 |
| 2026-12-21 | ⚪ | [凱文大叔《2026-W51 GitHub 週榜 Top 6》盤點：2 個既收錄去重與 4 個新專案複核（magnitude / hindsight / archify / LangBot）](./notes/2026-12-21-kevintsai-github-trending-w51-top6-eval.md) | `github-trending`, `local-inference`, `agent-memory` | 0 / 0 |
| 2026-12-21 | ⚪ | [Jane Street 開源《socratic-tutor》Skill 評估：數位時代（93554）實測核對、純 Markdown 掃描通過與幻覺提醒](./notes/2026-12-21-janestreet-socratic-tutor-skill-eval.md) | `agent-skills`, `learning`, `socratic-method` | 0 / 0 |
| 2026-12-21 | ⚪ | [胡嘉璽《Orca IDE Bots 一統雲端與地端 Agent（對比 Meta Muse／Claude Duet／Herdr）》評估：信任模型、Token 成本與憑證邊界](./notes/2026-12-21-hujiaxi-orca-ide-bots-vs-muse-herdr-eval.md) | `orca`, `herdr`, `meta-muse` | 0 / 0 |
| 2026-12-21 | ⚪ | [Gnimnek Wang《Orca 多 Agent 協作調度》評估：stablyai/orca 架構、記憶／調度／Token 三限制與協調者選型回饋](./notes/2026-12-21-gnimnek-wang-orca-orchestration-limits-eval.md) | `orca`, `multi-agent`, `agent-orchestration` | 0 / 0 |
| 2026-12-21 | ⚪ | [Gnimnek Wang《Gemini + Remote Desktop Commander（RDC）》評估：OpenAI 12/14 合併額度查核、第三方中繼資安邊界](./notes/2026-12-21-gnimnek-wang-gemini-rdc-remote-mcp-eval.md) | `gemini`, `mcp-server`, `remote-desktop-commander` | 0 / 0 |
| 2026-12-21 | ⚪ | [Frank（haunchen）《把 Antigravity CLI 作為 Claude Code 子代理》實測：gemini-plugin-cc 掃描、Hydrogen/Neon 基準與 6 個 headless 靜默坑](./notes/2026-12-21-frankchen-agy-headless-subagent-pitfalls-eval.md) | `antigravity`, `agy`, `headless-cli` | 0 / 0 |
<!-- END GENERATED: index -->

---

## 🕸️ 核心知識圖譜與四大主題集群（Knowledge Clusters）

<!-- BEGIN GENERATED: clusters -->
全庫筆記圍繞「AI 程式開發工業化與多代理協同」形成四個互相引用的集群：

**集群 1：多 Agent 共同大腦、通訊與協同調度**
- 記憶繼承與共用大腦：[Idle Compaction 與 cc-session-reader](./notes/2026-10-17-claude-code-idle-compaction-cc-session-reader.md)、[Claude-Mem 跨 Session 記憶](./notes/2026-10-17-claude-mem-autocompact-context.md)、[AI 共同大腦全景規劃](./notes/2026-10-19-ai-shared-brain-multi-agent-architecture.md)、[AI 共用記憶與三 Agent 全景](./notes/2026-10-26-ai-shared-memory-template-team-collaboration.md)
- 模型路由與配額分流：[/model opusplan 與 /advisor 雙軌架構](./notes/2026-10-17-model-routing-opusplan-advisor.md)、[0x Alpha (GLM-5.3-Flash) 1M 模型](./notes/2026-10-21-0x-alpha-glm-5-3-flash-1m-context.md)、[Sol/Astra/Luna 燒額與快取觀察](./notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md)、[Claude Code四級模型分工架構](./notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)、[Copilot Fusion 模型分派評估](./notes/2026-11-07-github-copilot-fusion-model-routing-cascade-critique.md)、[Claude原生/advisor指令評估](./notes/2026-11-08-claude-code-builtin-advisor-command-evaluation.md)、[colibri三層MoE推理與System One決策](./notes/2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md)
- 跨 CLI 與階層派工：[Opus 規劃顧問 + 多 Agent 降維外包](./notes/2026-10-17-cross-cli-subagent-orchestration-space-bunny.md)、[Herdr 終端復用 + Magpie 統一網關](./notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md)、[ChatGPT-6.1 全景實測與工具鏈映射](./notes/2026-10-26-chatgpt-6-1-gpt-work-codex-skills-practitioner-guide.md)、[Going Li 四 Agent 派工與五路工具流](./notes/2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md)、[保哥Opus+Haiku動態工作流實測](./notes/2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark.md)
- A2A 通訊與協同工作區：[Crossroad A2A 跨機器寄信](./notes/2026-10-19-crossroad-a2a-agent-mail-relay.md)、[agent-relay Phase 4：工人擴充、跨機器回傳與驗收合併](./notes/2026-10-21-agent-relay-pipeline-phase4.md)、[Block Buzz 協同工作區](./notes/2026-10-26-block-buzz-nostr-agent-workspace.md)、[Codync 開源 Agent 中繼](./notes/2026-10-26-codync-open-source-agent-relay-fallback.md)、[feedback-desk 開源 Agent 工單系統](./notes/2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff.md)、[OpenBot本地優先Agent工作台](./notes/2026-10-31-openbot-local-first-multi-agent-desktop-workspace.md)、[Agent-Autoloop事件溯源與掛起零消耗](./notes/2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend.md)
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
- Worktree協作：[Git Worktree×Skills協作](./notes/2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md)
- 程式化工作流編排：[Anthropic動態工作流架構](./notes/2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md)
- Loop與Graph：[Loop與Graph工程分工](./notes/2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md)
- 技術債稽核與R&D閘門：[Hao0321清理與R&D Skill](./notes/2026-12-08-hao0321-claude-skill-code-cleanup-rd-eval.md)
- Harness適配器：[HF Harness適配器與SafeAgents](./notes/2026-12-08-infoq-hf-harness-adapters-safeagents-eval.md)
- AI自動核可反模式：[Claude代點Muse權限評估](./notes/2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md)
- Org與Work圖分離：[易安說AI Graph雙圖原則](./notes/2026-12-08-woshipm-yian-graph-engineering-org-work-eval.md)
- 時間錨點反查個案：[Hermes+Hydrogen數位考古](./notes/2026-12-09-leo-chang-hermes-gemini4-hydrogen-digital-archaeology-eval.md)
- 遠端MCP橋接風險：[Muse+WindowsMCP橋接評估](./notes/2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md)
- Muse台灣上線實測：[Meta Muse台灣上線實測](./notes/2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md)
- Muse推廣與帳密風險：[Muse台灣Day1推廣評估](./notes/2026-12-10-shrak00-muse-taiwan-day1-referral-eval.md)
- Muse教學與Soul：[Muse教學與Soul邊界](./notes/2026-12-11-bnext-fc-muse-hands-on-soul-eval.md)
- Muse連接器與技能：[Muse連接器與15技能清單](./notes/2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)
- Muse+SSH遠控評估：[放棄Hermes改Muse+SSH評估](./notes/2026-12-11-ting-huang-lin-muse-tailscale-ssh-vs-hermes-eval.md)
- LINE本機唯讀MCP：[LINE本機唯讀摘要MCP](./notes/2026-12-12-yung13yubabie-line-summary-mcp-eval.md)
- Muse信箱四提示詞：[Muse信箱白手套提示詞](./notes/2026-12-13-cheng-anhung-muse-mail-four-prompts-eval.md)
- Muse攻略與雙技能：[Muse攻略與換路去AI味](./notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md)
- LINE桌面OCR分支：[line-desktop-mcp評估](./notes/2026-12-13-sung-tsan-line-desktop-mcp-eval.md)
- Muse本地MCP記憶：[Muse本地MCP記憶與分層](./notes/2026-12-14-darkschen-muse-mcp-tailscale-memory-hub-eval.md)
- Muse控Colab片：[Muse接管Colab與MiniMaxH3](./notes/2026-12-14-ian09270927-muse-colab-minimax-h3-video-eval.md)
- Muse配音與台灣口音：[Muse配音目錄與台灣口音](./notes/2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md)
- Muse日語可愛TTS：[Muse日語TTS與irodori-cpu](./notes/2026-12-14-tokami1919-muse-irodori-cpu-japanese-tts-skill-eval.md)
- Muse私庫交接：[Muse私庫Git交接治理](./notes/2026-12-15-wang-jieli-muse-grok-github-secretary-handoff-eval.md)
- Muse先問才做規則：[Muse先問才做十四條安全規則](./notes/2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)
- MuseLive2D室：[Muse×Live2D虛擬聊天室](./notes/2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval.md)
- 求職履歷Skill評估：[HireReady履歷評估與Dot交接](./notes/2026-12-21-charliecl-006-muse-hireready-resume-skill-eval.md)
- LINE接AI四法評估：[LINE接AI四法與LineBridge實查](./notes/2026-12-21-chiachengh-linebridge-4-ways-eval.md)
- agy無頭六坑實測：[agy-p六坑與Hydrogen/Neon實測](./notes/2026-12-21-frankchen-agy-headless-subagent-pitfalls-eval.md)
- Gemini接RDC評：[Gemini接RDC與額度合併查核](./notes/2026-12-21-gnimnek-wang-gemini-rdc-remote-mcp-eval.md)
- GitHub週榜W51：[W51 GitHub成長榜Top6盤點](./notes/2026-12-21-kevintsai-github-trending-w51-top6-eval.md)
- 唯讀隔離安全設計：[Glottis唯讀隔離安全流程](./notes/2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md)
- Duet十二案例盤點：[Claude Duet 12案例與多Agent分工](./notes/2026-12-21-maplekuo-yourwhitepeach-claude-duet-12-cases-eval.md)
- Muse12技能盤點：[Muse 12技能與4新倉庫掃描](./notes/2026-12-21-mia-dev-0930-muse-12-skills-4-new-repos-eval.md)
- 活人感Skill：[Muse大叔活人感Skill](./notes/2026-12-21-whybuythis01-muse-human-presence-skill-eval.md)
- 桌面AI互聊橋接：[三桌面AI本機互聊與檔案交接](./notes/2026-12-23-liishygo-desktop-agent-mutual-chat-eval.md)
- CC12點新流程：[Boris 2026底ClaudeCode12點](./notes/2026-12-24-boris-cherny-claude-code-12-tips-eval.md)
- 本機MCP辦公室：[本機MCP虛擬辦公室與輪詢坑](./notes/2026-12-24-kai-lee-local-mcp-ai-office-eval.md)
- 標案平行評估案例：[AI分身小柳4案投標評估](./notes/2026-12-25-tonnylotus-bidding-eval-ai-employee-eval.md)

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
- Image2.5實測：[GPT Image 2.5四家實測整併](./notes/2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md)
- Blender灰盒控片：[Claude+Blender控片教學](./notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md)
- 四框架動畫對比：[Claude四框架動畫對比](./notes/2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md)
- 影音與設計規格：[video-use與DESIGN.md](./notes/2026-11-29-agent-video-edit-and-design-md-eval.md)
- AI 接案商業實測：[Claude+Higgsfield接案實測](./notes/2026-11-29-darkschen-claude-higgsfield-7day-agency-eval.md)
- 設計Skill與API：[Huashu與notebooklm](./notes/2026-11-29-huashu-design-and-notebooklm-py-eval.md)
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
- 音訊轉寫字幕流：[Podcast轉寫與AI字幕流](./notes/2026-12-06-raymondhouch-podcast-ai-transcription-subtitle-eval.md)
- 3D離線簡報引擎：[CinematicDeck3D簡報評估](./notes/2026-12-10-romanticamaj-cinematic-deck-3d-skill-eval.md)
- Astra雲端MV省點：[Astra×Suno雲端MV架構](./notes/2026-12-13-tmgm-roy-gpt63-astra-suno-mcp-mv-eval.md)
- Astra動態工作室：[Astra動態工作室工作流](./notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md)
- ColabH3小劇場：[Antigravity串Colab跑H3](./notes/2026-12-18-jelenaaigc-antigravity-colab-minimax-h3-eval.md)
- 10大AI剪輯清單：[10大AI剪輯Skill實查](./notes/2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md)
- 本地行銷影片CLI：[MarketingAgent本地影片Skill](./notes/2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval.md)
- 7種Hero動效詞彙：[7種Hero動態版型詞彙](./notes/2026-12-19-kopp-7-ai-hero-section-patterns-eval.md)
- 3D動畫工作流蒸餾：[3D水獺工作流蒸餾Skill](./notes/2026-12-19-prompt-case-astra-3d-otter-workflow-distillation-eval.md)
- 一人新聞團隊片：[一人AI新聞團隊影音流](./notes/2026-12-19-raymond0917-bensonprobro-one-person-ai-newsroom-eval.md)
- 3D影片Skill圖：[3D影片製作Skills圖卡](./notes/2026-12-20-fb-3d-video-skills-codex-infographic-eval.md)
- 99風格YT實戰：[lemo-opuscar與YT實戰](./notes/2026-12-20-neilia-global-claude-lemo-opuscar-youtube-eval.md)
- 影片Skill實測：[HyperFrames對比Remotion實測](./notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)
- 蘇格拉底教學Skill：[Jane Street蘇格拉底Skill](./notes/2026-12-21-janestreet-socratic-tutor-skill-eval.md)
- 離線語音工作室評估：[FireVoice離線語音與授權核對](./notes/2026-12-23-fabwaseem-firevoice-offline-tts-eval.md)
- 程式生CAD圖評估：[Opus5.6程式生DXF建築圖](./notes/2026-12-24-macaca-0325-claude-opus56-python-cad-dxf-eval.md)
- 教材遊戲化案例：[龜山島職安六關闖關教材](./notes/2026-12-25-zhong-chenghua-turtle-island-safety-game-eval.md)
- 口播剪輯工作流：[林鼎淵4款AI創作工作流工具](./notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md)
- 官方Demo技能庫：[Gemini DemoLab四技能評估](./notes/2026-12-26-google-gemini-demolab-4-skills-eval.md)
- SaaS定價補驗：[AI9app續貼定價與掃描補驗](./notes/2026-12-26-suki-bb22-ai9app-seedance25-pricing-followup.md)

**集群 3：Agent 原生工具鏈、環境感知與擴充生態**
- 跨網情報與知識檢索：[Agent-Reach](./notes/2026-10-17-agent-reach-social-intelligence.md)、[XERJ Corpus Hub](./notes/2026-10-17-xerj-corpus-hub.md)、[Public APIs 免費 API 資源庫](./notes/2026-10-20-public-apis-free-open-resources.md)、[Gemini Notebook MCP 預覽評估](./notes/2026-11-07-gemini-notebook-official-api-mcp-preview.md)
- 外掛生態與設定治理：[Claude Code 官方插件目錄](./notes/2026-10-17-claude-plugins-official-directory.md)、[Claude Code Mods](./notes/2026-10-18-claude-code-mods-self-extending-runtime.md)、[Google Android 官方 Agent Skills](./notes/2026-10-19-android-official-skills-google-coding-agent.md)、[GitHub 必裝 Skill 實測](./notes/2026-10-26-github-trending-agent-skills-benchmark.md)、[TOML v1.1 規格與設定檔工程](./notes/2026-10-26-toml-v11-specification-and-config-engineering.md)
- 逆向工程與軟體封裝：[CLI-Anything](./notes/2026-10-18-cli-anything-agent-native-computer-use.md)、[REA 逆向工程 MCP Server](./notes/2026-10-19-rea-reverse-engineer-anything-agent.md)、[WebToApp 網站轉 Android App](./notes/2026-10-23-web-to-app-android-packaging.md)、[IDA接AI逆向貼文評估](./notes/2026-11-06-fengxue-ida-pro-ai-mcp-reverse-engineering-concern.md)
- 螢幕感知與瀏覽器代理：[desktop-sense 本機螢幕上下文](./notes/2026-10-18-desktop-sense-local-screen-context.md)、[clearcam開源智慧NVR與VLM摘要](./notes/2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md)、[Cloudflare Agents與Browser驗證閉環](./notes/2026-10-31-cloudflare-agents-sdk-browser-run-verification-loop.md)、[Frigate開源本地AI監視器NVR](./notes/2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera.md)
- 語音轉錄與生成式媒體：[AI 網紅限動：ChatGPT＋HeyGen＋ElevenLabs](./notes/2026-10-24-ai-influencer-ig-story-chatgpt-heygen-elevenlabs.md)、[NVIDIA Nemotron 3.5語音轉錄大模型](./notes/2026-10-31-nvidia-nemotron-3-5-transcribe-prompt-guided-asr.md)、[VoiceStudio本地語音克隆管線](./notes/2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md)
- 端點資安與雲端基建：[Strata 12GB 顯卡運行 125B 大模型](./notes/2026-10-21-strata-consumer-gpu-large-llm-inference.md)、[security-guidance 三層左移資安外掛](./notes/2026-10-23-claude-plugin-security-guidance.md)、[Zeabur 十月資安事件與憑證輪替](./notes/2026-10-23-zeabur-october-2026-security-incident.md)、[Grok OAuth 訂閱轉 API 鑑權破綻解構](./notes/2026-10-28-grok-oauth-subscription-proxy-api-bypass.md)、[Zeabur開源PaaS架構與資安反思](./notes/2026-10-31-zeabur-open-source-paas-architecture-analysis.md)、[Zero-Breach-Toolkit間諜軟體鑑識](./notes/2026-10-31-zero-breach-toolkit-mercenary-spyware-forensics.md)、[假Claude Code釣魚與Vertex AI盜刷鑑別診斷](./notes/2026-11-04-nicholas-lin-gcp-vertex-ai-amos-llmjacking.md)
- 高槓桿思維與工作流：[AI 野心四維框架與深度四問](./notes/2026-10-24-felix-rieseberg-how-to-be-more-ambitious.md)、[Dan Koe數位匠人與經驗時代架構](./notes/2026-10-31-dan-koe-digital-artisan-body-of-work-framework.md)
- 免費算力整合：[Muse指揮10免費工具](./notes/2026-11-13-soveryai9319-muse-free-ai-studio-10-tools.md)
- 人生指南Skill：[台灣版人生指南](./notes/2026-11-14-will-baoge-howtolivebetter-taiwan-edition-life-guide-restored.md)
- Dots權限規則評估：[ChatGPT Dots權限評估](./notes/2026-11-15-chatgpt-dots-custom-permissions-eval.md)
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
- Opus5.5影音實測：[Opus5.5雙頻道實測評析](./notes/2026-11-24-lingdu-claude-opus-5-5-demos-and-caveats.md)
- AQuA邊車品質稽核：[Google AQuA邊車稽核評析](./notes/2026-11-25-google-aqua-adk-recipes-ambient-quality-eval.md)
- UN統計MCP知識圖譜：[UN數據圖譜與MCP評析](./notes/2026-11-26-un-system-data-commons-google-mcp.md)
- 學術語料庫工作流：[GeminiNotebook學術指南](./notes/2026-11-26-vista-researcher-tw-gemini-notebook-academic-guide.md)
- 多平台IM框架：[AstrBot多平台IM框架評估](./notes/2026-11-27-aiposthub-astrbot-im-agent-framework-eval.md)
- 地端無審查模型選型：[六種地端模型十組量化實測](./notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md)
- Astra規則調優：[GPT-6 Astra規則優化指南](./notes/2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra.md)
- 四個外掛與安檢：[Claude四外掛與Skill安檢](./notes/2026-11-28-shuhao-chang-four-claude-plugins-skillspector.md)
- Pi課程體系拆解：[AI Agent自學網拆解](./notes/2026-11-29-darkschen-ai-agent-school-curriculum-eval.md)
- 本機記憶與瀏覽MCP：[MemPalace與瀏覽MCP](./notes/2026-11-29-local-agent-memory-mempalace-honcho-eval.md)
- Agent 原生文件設計：[Claude 原生文件架構思考](./notes/2026-11-29-pochiang-chao-claude-agent-native-docs-slides-sheets.md)
- MCP技能與任務規範：[MCP兩週年四大升級](./notes/2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval.md)
- Jev三段式路由：[Jev三段對話與Vercel限制](./notes/2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval.md)
- Skill裝前審查：[Skill裝前審查提示詞](./notes/2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)
- 9類Skill分類：[Anthropic9類Skill盤點](./notes/2026-12-03-yangmicky-anthropic-9-skill-categories-eval.md)
- PQC與SSH加密評估：[Windows SSH與四層PQC評估](./notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md)
- 瀏覽器除錯CLI：[ChromeDevToolsMCP評估](./notes/2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval.md)
- ColabGPU申請管線：[Colab GPU自動申請評估](./notes/2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md)
- 網頁AI本地MCP橋接：[web-ai-local-mcp評估](./notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md)
- 免Cookie讀X工具：[x-post-reader免Cookie讀X](./notes/2026-12-05-ryanchou0210-x-post-reader-fxembed-eval.md)
- 本機高速爬蟲引擎：[Firecrawl Local評估](./notes/2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval.md)
- Colab生圖工作流：[Colab Pro ComfyUI評估](./notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md)
- n8n官方技術基準：[n8n官方3.x演進與OAuth](./notes/2026-12-06-n8n-official-docs-3x-jev-oauth-eval.md)
- Agent協議與PAP：[Meta+Sierra PAP協議與協議棧](./notes/2026-12-06-techorange-meta-sierra-pap-poppy-agent-protocols-eval.md)
- Jev上下文剪枝實作：[Jev快速剪枝工程實踐](./notes/2026-12-06-woshipm-jev-fast-compaction-engineering-eval.md)
- 逆向護城河反思：[AI逆向與軟體護城河](./notes/2026-12-06-woshipm-rea-adobe-cleanroom-software-moats-eval.md)
- PQC簽章追蹤：[OpenSSH ML-DSA-87評估](./notes/2026-12-08-appinn-openssh-post-quantum-mldsa87-eval.md)
- Colab影片實作紀錄：[Colab雲端GPU做AI影片](./notes/2026-12-08-digiknow-colab-cloud-gpu-ai-video-eval.md)
- Colab批次管線：[200 CU ComfyUI管線指南](./notes/2026-12-08-es2idea-google-ai-pro-colab-comfyui-eval.md)
- 發布合規Hook範式：[App上架合規Skill與Hook](./notes/2026-12-08-ithome-app-store-compliance-skill-hook-eval.md)
- Skill架構與消融：[Skills取代百Agent與消融](./notes/2026-12-08-rain-snoopy-anthropic-skills-hobbling-eval.md)
- Flow自動化MCP：[flow-mcp與GoogleFlow評估](./notes/2026-12-09-lefthow-gtai-flow-mcp-google-flow-eval.md)
- 隱藏DOM注入防線：[GitLab隱藏指令注入評估](./notes/2026-12-13-chichieh-huang-gitlab-hidden-ai-context-prompt-injection-eval.md)
- Lean形式化法規評估：[Lean4驗證IRS會計評估](./notes/2026-12-13-elderengineer-lean4-irs-accounting-formal-eval.md)
- OpenAB共腦室：[Cairn記憶與OpenAB多代理室](./notes/2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md)
- Gemini自訂MCP：[Gemini網頁MCP與gemini-local-mcp](./notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)
- 6AI異質喚醒實測：[6AI異質喚醒與DO持久化](./notes/2026-12-15-chichieh-huang-6-ai-wakeup-cloudflare-do-room-eval.md)
- 20繁中Skills包：[Haruka20繁中Skills工作流](./notes/2026-12-15-maplestar0729-haruka-ai-skills-20-workflow-eval.md)
- ObsidianOS：[Obsidian＋CC個人OS](./notes/2026-12-17-chiukaun-obsidian-claude-code-human-os-eval.md)
- AI調校WiFi工程：[AI調校WiFi變更控制Prompt](./notes/2026-12-17-tamio-tsiu-ai-wifi-optimization-prompt-eval.md)
- AI協作5步驟：[Thariq5步Agent協作法](./notes/2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md)
- 極限目標優化：[AI極限目標優化與風險](./notes/2026-12-18-hsiaohsincheng-goal-driven-ai-optimization-risk-eval.md)
- 8步數位品Prompt：[8步數位商品Prompt查核](./notes/2026-12-18-laeshaai-8-prompts-digital-product-fact-check.md)
- 規則瘦身宣告式：[Harness規則瘦身宣告式](./notes/2026-12-19-dustin-gmat-harness-imperative-to-declarative-eval.md)
- Awesome7工具庫：[AwesomeHub7領域工具索引](./notes/2026-12-20-romanticamaj-awesome-hub-gh-7-toolkits-eval.md)
- 口徑腳本逐行對帳：[口徑文件＋本地對帳腳本](./notes/2026-12-20-sspai-120090-ai-local-script-reconciliation-eval.md)
- PDD形式驗證套件：[GitHubNext PDD Kit評估](./notes/2026-12-20-will-fans-githubnext-pdd-kit-eval.md)
- AI變現案例匯整：[AI變現案例(台灣+Deniz8法)](./notes/2026-12-21-27ee-ai-monetization-cases-taiwan-eval.md)
- Orca協作調度評：[Orca調度架構與Token限制](./notes/2026-12-21-gnimnek-wang-orca-orchestration-limits-eval.md)
- Orca對比Muse：[OrcaBots對比Muse與Herdr](./notes/2026-12-21-hujiaxi-orca-ide-bots-vs-muse-herdr-eval.md)
- 免費Sonnet5.6：[免費Sonnet5.6與遠端MCP核對](./notes/2026-12-23-poonce-claude-sonnet56-free-mcp-eval.md)
- Token耗損思辨：[Token耗損與認知負荷辯論](./notes/2026-12-24-will-fans-token-burn-cognitive-load-eval.md)
- HF行銷策略辨：[Higgsfield行銷策略與反例](./notes/2026-12-24-yihui-indie-higgsfield-marketing-indie-eval.md)
- 差集雷達省算力：[Seed雷達法差集觸發省算力](./notes/2026-12-25-imchars-seed-radar-cdc-polling-eval.md)
- 零元隱私自動化：[LINE血壓辨識零元隱私架構](./notes/2026-12-25-lifehacker-julia-line-bp-bot-eval.md)
- 品牌知識庫工作流：[KOOK品牌Wiki與公開隔離](./notes/2026-12-25-lifehacker-kook-living-brand-wiki-eval.md)
- 單檔AI協作站：[Catlendar與JSON鏡像模式](./notes/2026-12-25-lifehacker-momo-catlendar-workstation-eval.md)
- 規格問答小工具：[brainstorm本機鬧鐘輪播](./notes/2026-12-25-lifehacker-timyang-class-break-timer-eval.md)
- LINE長輪詢觸發：[Muse接LINE長輪詢與防線缺口](./notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md)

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
- n8n中文生態總歸檔：[n8n中文生態與實戰歸檔](./notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md)
- MECE產品企劃框架：[MECE×產品企劃Skill評估](./notes/2026-12-06-mrpm-mece-and-product-planning-skill-eval.md)
- ChatGPT團隊分工：[ChatGPT多員工團隊分工](./notes/2026-12-06-playpcesor-chatgpt-ai-team-employees-workflow-eval.md)
- Agent產品PM轉型：[Agent時代PM三重轉變](./notes/2026-12-06-woshipm-agent-era-pm-three-shifts-eval.md)
- Threads演算法規則：[Meta Threads演算法拆解](./notes/2026-12-09-poonce-meta-threads-algorithm-replies-eval.md)
- 離線單檔工具：[ICD-10外傷快查離線案例](./notes/2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval.md)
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
### 1. CLI 工具與驗證器（`tools/`，共 32 支）
| 腳本 | 用途 | 對應測試 |
| :--- | :--- | :--- |
| [`tools/task_cli.py`](./tools/task_cli.py) | AI 與維護者共用的任務佇列查詢、認領、結案與狀態同步 CLI | [`tests/test_inbox.py`](./tests/test_inbox.py) |
| [`tools/build_index.py`](./tools/build_index.py) | 從 notes/*.md（唯一資料來源）產生 README.md 內的任務總表、文章索引與知識圖譜 | [`tests/test_inbox.py`](./tests/test_inbox.py) |
| [`tools/verify_inbox.py`](./tools/verify_inbox.py) | 驗證 ai-inbox 的契約完整性（CI 與本地共用） | [`tests/test_inbox.py`](./tests/test_inbox.py) |
| [`tools/antigravity_lane.py`](./tools/antigravity_lane.py) | Antigravity 審查道：審查者身分只取自 relay 的派工紀錄與 Antigravity App 自己的對話紀錄，不靠審查者自報 | [`tests/test_antigravity_lane.py`](./tests/test_antigravity_lane.py) |
| [`tools/audit_fullstack_security.py`](./tools/audit_fullstack_security.py) | 全端商業網站上線前資安與架構自檢工具 | [`tests/test_audit_fullstack_security.py`](./tests/test_audit_fullstack_security.py) |
| [`tools/audit_skills_context_budget.py`](./tools/audit_skills_context_budget.py) | Agent Skills 上下文預算稽核工具 | [`tests/test_audit_skills_context_budget.py`](./tests/test_audit_skills_context_budget.py) |
| [`tools/audit_surgical_diff.py`](./tools/audit_surgical_diff.py) | 外科手術式修改（Surgical Changes）的 Git 變更範圍審查。唯讀，不改任何檔案、不改 git 狀態 | [`tests/test_audit_surgical_diff.py`](./tests/test_audit_surgical_diff.py) |
| [`tools/check_external_refs.py`](./tools/check_external_refs.py) | 巡檢 notes/*.md 引用的公開 GitHub 倉庫與 arXiv 論文連結有效性（預設唯讀呼叫 gh api，支援 --offline 與快照快取） | [`tests/test_check_external_refs.py`](./tests/test_check_external_refs.py) |
| [`tools/cli_to_skill.py`](./tools/cli_to_skill.py) | Agent-Native CLI to SKILL.md 自動轉換工具 | [`tests/test_cli_to_skill.py`](./tests/test_cli_to_skill.py) |
| [`tools/generate_dod_verifier.py`](./tools/generate_dod_verifier.py) | 從任務的 DoD（驗收標準）文字或 JSON 規格，產生一支獨立、可執行的驗收腳本 verify_delivery.py | [`tests/test_generate_dod_verifier.py`](./tests/test_generate_dod_verifier.py) |
| [`tools/public_apis_indexer.py`](./tools/public_apis_indexer.py) | Public APIs 本地離線索引與免金鑰 API 篩選工具 | [`tests/test_public_apis_indexer.py`](./tests/test_public_apis_indexer.py) |
| [`tools/render_artifact_html.py`](./tools/render_artifact_html.py) | 把「語意草稿（Draft）」確定性地編譯成單檔自包含 HTML（規格：docs/visual-agent-artifacts-engineering-spec.md） | [`tests/test_render_artifact_html.py`](./tests/test_render_artifact_html.py) |
| [`tools/review_ledger.py`](./tools/review_ledger.py) | 新筆記獨立審查紀錄（設計見 docs/review-pipeline-plan.md，審查標準見 docs/source-review-sop.md） | [`tests/test_review_ledger.py`](./tests/test_review_ledger.py) |
| [`tools/review_pipeline.py`](./tools/review_pipeline.py) | 新筆記獨立審查的派審與入帳（設計見 docs/review-pipeline-plan.md；審查清單的唯一來源是 docs/source-review-sop.md 第 6 節） | [`tests/test_review_pipeline.py`](./tests/test_review_pipeline.py) |
| [`tools/toml_validator.py`](./tools/toml_validator.py) | TOML 設定檔輕量校驗工具（只用標準庫 tomllib，需要 Python 3.11+） | [`tests/test_toml_validator.py`](./tests/test_toml_validator.py) |
| [`tools/verify_a11y_tree_snapshot.py`](./tools/verify_a11y_tree_snapshot.py) | Windows UI Automation (UIA) 與 OS 級無障礙樹快照與 Ref 點擊驗證工具 | [`tests/test_verify_a11y_tree_snapshot.py`](./tests/test_verify_a11y_tree_snapshot.py) |
| [`tools/verify_academic_and_latex_guard.py`](./tools/verify_academic_and_latex_guard.py) | 學術論文雙語翻譯「LaTeX 公式與引用零竄改保護」及「5W1H-CQR-KSU 結構」之外部裁判驗證器（純 Python stdlib） | [`tests/test_verify_academic_and_latex_guard.py`](./tests/test_verify_academic_and_latex_guard.py) |
| [`tools/verify_agent_lean_rules.py`](./tools/verify_agent_lean_rules.py) | 麥克風 8 條防過度設計規約稽核器：檢查單次修改 300 行預算說明與規則檔淨零增長 | [`tests/test_verify_agent_lean_rules.py`](./tests/test_verify_agent_lean_rules.py) |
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
| [`tools/verify_tool_fallback_matrix.py`](./tools/verify_tool_fallback_matrix.py) | 檢查「產出導向工具流矩陣」設定檔（JSON）：驗證五條產出路徑的主力／異質備援、數字白名單與外發人類確認旗標 | [`tests/test_verify_tool_fallback_matrix.py`](./tests/test_verify_tool_fallback_matrix.py) |
| [`tools/video_transcript.py`](./tools/video_transcript.py) | 影片逐字稿工具：yt-dlp 抓音訊 + faster-whisper 本機轉寫（支援 NVIDIA GPU 加速） | [`tests/test_video_transcript.py`](./tests/test_video_transcript.py) |

### 2. 技術規範與實測報告（`docs/`，共 145 份）
<details><summary>展開查看全部 145 份技術規範與實測報告</summary>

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
| [`docs/agent-protocol-stack-comparison.md`](./docs/agent-protocol-stack-comparison.md) | Agent 協議分層對照：MCP／A2A／UCP／ACP／AP2／TAP／PAP（Poppy） |
| [`docs/agent-skills-curation-and-context-budget-spec.md`](./docs/agent-skills-curation-and-context-budget-spec.md) | Agent Skills 評選矩陣與上下文預算工程規範 |
| [`docs/agents-knowledge-ab-test-protocol.md`](./docs/agents-knowledge-ab-test-protocol.md) | AGENTS.md 與 Skills 知識有效性 A/B 盲測實驗協議 |
| [`docs/agy-fast-io-and-codebase-memory-audit.md`](./docs/agy-fast-io-and-codebase-memory-audit.md) | agy-fast-io 與 codebase-memory-mcp 唯讀安全審查：都不跑安裝程式，各借鏡一部分 |
| [`docs/ai-agency-delivery-playbook.md`](./docs/ai-agency-delivery-playbook.md) | AI-Native 一人接案營運總綱（7 階段交付流水線與人工閘門規範） |
| [`docs/ai-influencer-claims-check.md`](./docs/ai-influencer-claims-check.md) | AI 網紅與數位人口播流程宣稱查證報告（Claims Verification） |
| [`docs/ai-monetization-playbook-and-index.md`](./docs/ai-monetization-playbook-and-index.md) | AI 變現（AI Monetization）筆記、任務與落地成果整合總覽 |
| [`docs/ai-performance-ratchet-spec.md`](./docs/ai-performance-ratchet-spec.md) | AI 效能 Ratchet 規格：門檻只降不升 |
| [`docs/ai-persona-compliance-checklist.md`](./docs/ai-persona-compliance-checklist.md) | AI 生成人物與聲音使用合規檢查清單（AI Persona Compliance Checklist） |
| [`docs/ai-shared-memory-engineering-spec.md`](./docs/ai-shared-memory-engineering-spec.md) | 多 Agent 團隊共用記憶系統工程規範 |
| [`docs/always-on-relay-gap-check.md`](./docs/always-on-relay-gap-check.md) | agent-relay 對照常駐 Agent 五原語的缺口盤點 |
| [`docs/ambient-quality-agent-sidecar-spec.md`](./docs/ambient-quality-agent-sidecar-spec.md) | Ambient Quality Agent (AQuA) 唯讀邊車品質稽核參考規格 |
| [`docs/android-cli-plugin-windows-validation.md`](./docs/android-cli-plugin-windows-validation.md) | Android CLI Plugin 在 Windows 11 之安裝安全評估與整合驗證報告 |
| [`docs/android-official-skills-anti-hallucination.md`](./docs/android-official-skills-anti-hallucination.md) | Google Android 官方 Skills 深度盤點與現代 Android 開發防幻覺手冊 |
| [`docs/anti-ai-slop-frontend.md`](./docs/anti-ai-slop-frontend.md) | 反 AI 罐頭設計前端工程規範 (Anti-AI-Slop Frontend Guidelines) |
| [`docs/anti-overengineering-agent-rules-spec.md`](./docs/anti-overengineering-agent-rules-spec.md) | AI Coding Agent 防過度設計與防官僚化精實工程手冊（8 條白話規約與反模式清單） |
| [`docs/antigravity-context-mode-and-ext-apps-eval.md`](./docs/antigravity-context-mode-and-ext-apps-eval.md) | `Domush/antigravity-plugin-context-mode` 靜態安檢與 `ext-apps` 側欄安全邊界評估 |
| [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md) | AI Inbox 全庫歷史索引與已結案任務（自動產生） |
| [`docs/blackbox-defense-verification-spec.md`](./docs/blackbox-defense-verification-spec.md) | 全端部署後授權黑箱防禦驗證與自有環境隔離覆蓋矩陣規格 |
| [`docs/blast-radius-code-review-guide.md`](./docs/blast-radius-code-review-guide.md) | 爆破半徑審查（Blast Radius Review）與核心 5 檔案門檻指南 |
| [`docs/buzz-nas-deployment-and-heartbeat-spec.md`](./docs/buzz-nas-deployment-and-heartbeat-spec.md) | Buzz 私有化 NAS 常駐部署、預算路由與額度心跳協議規格 |
| [`docs/buzz-nostr-agent-architecture.md`](./docs/buzz-nostr-agent-architecture.md) | Block Buzz 架構解析與 Nostr + ACP/MCP 代理人協同設計指引 |
| [`docs/caveman-and-ecc-token-eval.md`](./docs/caveman-and-ecc-token-eval.md) | `JuliusBrussee/caveman` 工具輸出壓縮與 `affaan-m/ECC` MCP 上下文治理唯讀評估 |
| [`docs/ccc-mcp-architecture-review.md`](./docs/ccc-mcp-architecture-review.md) | ccc-mcp 架構唯讀檢閱：與 agent-relay、claim-guard 的對照 |
| [`docs/chrome-devtools-cli-eval.md`](./docs/chrome-devtools-cli-eval.md) | Chrome DevTools CLI：唯讀選型備忘 |
| [`docs/cinematic-deck-3d-slides-eval.md`](./docs/cinematic-deck-3d-slides-eval.md) | Cinematic Deck：3D 簡報工程模式唯讀評估 |
| [`docs/claude-advisor-cost-check.md`](./docs/claude-advisor-cost-check.md) | Claude Code 原生顧問（`/advisor`）計費與快取行為查證 |
| [`docs/claude-artifact-slides-export-test.md`](./docs/claude-artifact-slides-export-test.md) | Claude Artifact「Slides」簡報匯出實測 |
| [`docs/claude-bughunter-security-audit.md`](./docs/claude-bughunter-security-audit.md) | Claude-BugHunter 零信任安全審查：不安裝，只借鏡兩段純文字清單 |
| [`docs/claude-code-domain-skill-packs-and-mcp-audit.md`](./docs/claude-code-domain-skill-packs-and-mcp-audit.md) | Claude Code 垂直領域 Skill 與 MCP 生態系盤點及安全採納規範 |
| [`docs/claude-code-mods-windows-validation.md`](./docs/claude-code-mods-windows-validation.md) | Claude Code Mods 自體改造機制 Windows 11 本機二進位深度查驗與替代方案驗證報告 |
| [`docs/claude-code-playground-and-cma-review.md`](./docs/claude-code-playground-and-cma-review.md) | `anthropics/claude-code-playground` 與 `anthropics/launch-your-agent` 唯讀檢閱報告 |
| [`docs/claude-code-review-and-verification-patterns.md`](./docs/claude-code-review-and-verification-patterns.md) | Claude Code 審查收斂與基線隔離實務：Anthropic 原文對照與 `review-pipeline-plan` 補強評估 |
| [`docs/claude-idle-compaction-setup.md`](./docs/claude-idle-compaction-setup.md) | Claude Code 閒置壓縮（Idle Compaction）Windows 11 本地配置與實測指南 |
| [`docs/claude-plugins-official-review.md`](./docs/claude-plugins-official-review.md) | Anthropic 官方 Claude Code 外掛清單深度檢閱與工作流適配報告 |
| [`docs/claude-prompt-and-api-readonly-audit.md`](./docs/claude-prompt-and-api-readonly-audit.md) | Claude 提示檔與 API 相容性唯讀稽核 |
| [`docs/claude-security-guidance-windows-setup.md`](./docs/claude-security-guidance-windows-setup.md) | Claude Code security-guidance 外掛 Windows 11 安裝評估、配置驗證與三層防禦整合報告 |
| [`docs/cli-anything-to-skill-protocol.md`](./docs/cli-anything-to-skill-protocol.md) | Agent-Native CLI 封裝與自動生成 Skill 標準協議 (CLI-Anything to Skill Protocol) |
| [`docs/cloudflare-security-audit-readonly-review.md`](./docs/cloudflare-security-audit-readonly-review.md) | Cloudflare security-audit-skill 唯讀審查 |
| [`docs/code-as-video-creative-patterns.md`](./docs/code-as-video-creative-patterns.md) | Code-as-Video 代碼驅動動態視覺：10 大創意反差與精密科普分鏡規範手冊 |
| [`docs/code-cleanup-and-rd-skill-patterns.md`](./docs/code-cleanup-and-rd-skill-patterns.md) | 程式碼清理與 R&D 工程 Skill 模式萃取（`Hao0321/claude-skill-code-cleanup` v0.25.0 唯讀評估） |
| [`docs/codex-plugin-cc-readonly-assessment.md`](./docs/codex-plugin-cc-readonly-assessment.md) | codex-plugin-cc 唯讀評估：Windows 權限與 hook 邊界 |
| [`docs/codex-skills-agents-bootstrap-guide.md`](./docs/codex-skills-agents-bootstrap-guide.md) | Codex／Claude Code／Antigravity：AGENTS.md 起步與 Skill 預算控制手冊 |
| [`docs/coding-agent-retrieval-routing.md`](./docs/coding-agent-retrieval-routing.md) | 本機 Coding Agent 程式碼檢索分流與工具邊界規格 |
| [`docs/codync-agent-fallback-and-mobile-relay-spec.md`](./docs/codync-agent-fallback-and-mobile-relay-spec.md) | Codync 解析：ACP 橋接、Agent 容錯降級與 E2EE 遠端審批規格 |
| [`docs/correction-queue-evaluation.md`](./docs/correction-queue-evaluation.md) | 評估：在共用 SSOT 倉庫引進「糾正審查佇列」（correction-queue.jsonl） |
| [`docs/cross-agent-mcp-parity-spec.md`](./docs/cross-agent-mcp-parity-spec.md) | 跨 Agent（Claude Code / Codex / Antigravity）MCP Server 唯讀對等檢查規格 |
| [`docs/cross-platform-skill-spec.md`](./docs/cross-platform-skill-spec.md) | SKILL.md 跨平台相容性檢查清單與提示詞定錨規範 |
| [`docs/deterministic-gtd-agent-harness-spec.md`](./docs/deterministic-gtd-agent-harness-spec.md) | 以 Markdown 為外部硬碟之確定性 GTD Agent Harness 與沙盒邊界規範 |
| [`docs/director-work-hooks-eval.md`](./docs/director-work-hooks-eval.md) | DIRECTOR-WORK（`cld-DIRECTOR-WORKER` / `agy-DIRECTOR-WORKER`）單行程 Hook 分派器、安全設定與交接開卷檢核評析 |
| [`docs/dynamic-workflow-orchestration-spec.md`](./docs/dynamic-workflow-orchestration-spec.md) | 程式化工作流編排規格：選型、五大防呆契約與 Edge 契約 |
| [`docs/ego-lite-security-eval.md`](./docs/ego-lite-security-eval.md) | Ego Lite（citrolabs/ego-lite）唯讀安全審查：不安裝，只借鏡交接與清除範圍兩個設計 |
| [`docs/elephant-goldfish-model-spec.md`](./docs/elephant-goldfish-model-spec.md) | 大象-金魚模型（EGM）規格手冊：長上下文起草、零上下文審查與 CUJ 驅動設計流程 |
| [`docs/evidence/2026-10-26-buzz-windows-build.md`](./docs/evidence/2026-10-26-buzz-windows-build.md) | Buzz 在 Windows 11 的編譯檢查與 Job Object 驗證 |
| [`docs/evidence/external-refs-check-2026-11.md`](./docs/evidence/external-refs-check-2026-11.md) | T-20261108-06：2026-11 外部連結巡檢證據 |
| [`docs/evidence/external-refs-check-2026-12.md`](./docs/evidence/external-refs-check-2026-12.md) | 2026-12 外部連結巡檢證據 |
| [`docs/evidence/relay-20261211-readonly-tasks.md`](./docs/evidence/relay-20261211-readonly-tasks.md) | Relay 九項待辦唯讀交付證據 |
| [`docs/evidence/windows-agent-ops-readonly-check.md`](./docs/evidence/windows-agent-ops-readonly-check.md) | Windows Agent 維運唯讀檢查證據 |
| [`docs/external-judge-audit.md`](./docs/external-judge-audit.md) | AI Inbox 任務 DoD 外部裁判（External Judge）稽核報告 |
| [`docs/fastmcp-scaffolding-eval.md`](./docs/fastmcp-scaffolding-eval.md) | PrefectHQ/fastmcp 本機 Python MCP Server 腳手架評估與安全邊界規範 |
| [`docs/feedback-desk-architecture-and-handoff-spec.md`](./docs/feedback-desk-architecture-and-handoff-spec.md) | feedback-desk 架構解構與跨 Agent 工單交接規範 |
| [`docs/feedback-desk-vs-agent-relay.md`](./docs/feedback-desk-vs-agent-relay.md) | feedback-desk 與 agent-relay 多 Agent 協作機制對照分析 |
| [`docs/firecrawl-local-windows-eval.md`](./docs/firecrawl-local-windows-eval.md) | `Firecrawl Local` Windows 11 編譯可行性、純離線設定與爬蟲分工評估 |
| [`docs/free-public-apis.md`](./docs/free-public-apis.md) | Public APIs 免金鑰與 CORS 支援精選手冊 |
| [`docs/freelance-contract-scope-and-prerequisites-spec.md`](./docs/freelance-contract-scope-and-prerequisites-spec.md) | AI 接案防失控合約與時程前提規範指南 |
| [`docs/gemini-tool-retrieval-and-mcp-spec.md`](./docs/gemini-tool-retrieval-and-mcp-spec.md) | Gemini API Tool Retrieval 與 MCP 工具按需延遲載入架構規範 |
| [`docs/gemini-web-custom-mcp-tailscale-eval.md`](./docs/gemini-web-custom-mcp-tailscale-eval.md) | Gemini 網頁版 Custom Apps／Tailscale Funnel 安全評估 |
| [`docs/github-apps-s2s-copilot-workload-identity-guide.md`](./docs/github-apps-s2s-copilot-workload-identity-guide.md) | GitHub Apps Server-to-Server 與 Copilot SDK 工作負載身分整合指南 |
| [`docs/google-ai-pro-ecosystem-and-credit-routing.md`](./docs/google-ai-pro-ecosystem-and-credit-routing.md) | Google AI Pro 八大工具分工、點數路由與 Antigravity 權限安全規範 |
| [`docs/google-colab-cli-gpu-workflow.md`](./docs/google-colab-cli-gpu-workflow.md) | Google Colab CLI GPU 工作流與遠端推論安全規範 |
| [`docs/grok-herdr-agents-bootstrap.md`](./docs/grok-herdr-agents-bootstrap.md) | Grok Bot + Herdr 統一工作目錄進入點與 AGENTS.md 起步驅動規範 |
| [`docs/harness2-recursive-agent-harnessing-spec.md`](./docs/harness2-recursive-agent-harnessing-spec.md) | Harness² 雙層遞迴與 8 大模組演進及防弊規範 |
| [`docs/haruka-ai-skills-review-spec-eval.md`](./docs/haruka-ai-skills-review-spec-eval.md) | Haruka AI Skills：Scope Audit 與分層驗收評估 |
| [`docs/hidden-dom-prompt-injection-and-memory-taint-defense.md`](./docs/hidden-dom-prompt-injection-and-memory-taint-defense.md) | 隱藏 DOM 提示注入與長期記憶污染防禦規範 |
| [`docs/irrefutable-evidence-and-invalid-patterns-spec.md`](./docs/irrefutable-evidence-and-invalid-patterns-spec.md) | 無可辯駁證據（Irrefutable Evidence）與無效證據黑名單規範 |
| [`docs/jev-ecosystem-project-evaluations.md`](./docs/jev-ecosystem-project-evaluations.md) | Jev 生態專案逐一細評（2026-12-23） |
| [`docs/karpathy-rules-mechanical-hardening-spec.md`](./docs/karpathy-rules-mechanical-hardening-spec.md) | Karpathy 四原則工程加固指引：從 Prompt 到硬閘門 |
| [`docs/line-summary-mcp-readonly-eval.md`](./docs/line-summary-mcp-readonly-eval.md) | LINE 摘要 MCP 唯讀安全評估 |
| [`docs/live-subtitle-pc-eval.md`](./docs/live-subtitle-pc-eval.md) | `steve19860004/live-subtitle-pc` 唯讀架構審查：指定 App 音訊、`Breeze-ASR-26` 台語管線與授權邊界 |
| [`docs/llm-usage-tracker-windows-eval.md`](./docs/llm-usage-tracker-windows-eval.md) | `ninedter/llm-usage-tracker` 四家採集器資安審查與 Windows 11 相容性評估 |
| [`docs/llmjacking-cloud-defense-spec.md`](./docs/llmjacking-cloud-defense-spec.md) | 雲端算力竊盜防禦：LLMJacking、AMOS 與延遲式自動停用 |
| [`docs/lobehub-acceptance-eval.md`](./docs/lobehub-acceptance-eval.md) | lobehub/acceptance 唯讀檢閱：驗收回合格式與本機 verification-protocol 的借鏡點 |
| [`docs/local-svg-logo-options-review.md`](./docs/local-svg-logo-options-review.md) | 本機 SVG Logo 方案唯讀比較 |
| [`docs/marketingagent-critique-and-video-json-eval.md`](./docs/marketingagent-critique-and-video-json-eval.md) | MarketingAgent：`video.json`、`critique` 與中文配音評估 |
| [`docs/mcp-skills-tasks-elicitation-governance.md`](./docs/mcp-skills-tasks-elicitation-governance.md) | MCP 擴充協議（`Skills`、`Tasks`、`Elicitation`、`File Uploads`）遠端技能防漂移與審批治理準則 |
| [`docs/mempalace-and-browser-mcp-lite-eval.md`](./docs/mempalace-and-browser-mcp-lite-eval.md) | `MemPalace/mempalace` 與 `notoriouslab/browser-mcp-lite` 唯讀原始碼與權限邊界評估 |
| [`docs/model-burn-rate-routing-matrix.md`](./docs/model-burn-rate-routing-matrix.md) | 長程並行開發：模型選型與配額消耗速查表（Sol 6.1／Terra 6.1／Astra 6／Luna 6） |
| [`docs/multi-agent-parallel-dispatch-spec.md`](./docs/multi-agent-parallel-dispatch-spec.md) | 四 Agent 平行派工協議與人類審核門檻規範 |
| [`docs/multi-session-engineering-lessons.md`](./docs/multi-session-engineering-lessons.md) | 多 Session 工程協作規範借鏡與本機治理對照 |
| [`docs/muse-find-a-way-fallback-eval.md`](./docs/muse-find-a-way-fallback-eval.md) | Muse find-a-way：公開檢索換路評估 |
| [`docs/muse-humanizer-zhtw-vocab-diff.md`](./docs/muse-humanizer-zhtw-vocab-diff.md) | Muse Humanizer 台灣用語與風格規則差異 |
| [`docs/n8n-selfhosted-upgrade-and-oauth-checklist.md`](./docs/n8n-selfhosted-upgrade-and-oauth-checklist.md) | 自架 n8n `2.x → 3.4+` 升級避坑與 Google Custom OAuth2 恢復檢核表 |
| [`docs/nvidia-nemotron-transcribe-pipeline-spec.md`](./docs/nvidia-nemotron-transcribe-pipeline-spec.md) | NVIDIA Nemotron 3.5 Transcribe 語音辨識模型技術規格與 Windows 本機語音輸入適用性評估 |
| [`docs/open-design-readonly-eval.md`](./docs/open-design-readonly-eval.md) | `nexu-io/open-design` 唯讀安全稽核與架構採納評估（`T-20261206-08`） |
| [`docs/open-slide-windows-export-eval.md`](./docs/open-slide-windows-export-eval.md) | `open-slide`（`@open-slide/cli`）Windows 11 架構審查與簡報匯出路線評估 |
| [`docs/openab-switchboard-vs-local-bridge-eval.md`](./docs/openab-switchboard-vs-local-bridge-eval.md) | OpenAB Switchboard、Funnel 與本機 relay 的架構邊界 |
| [`docs/openai-plugin-submission-feasibility.md`](./docs/openai-plugin-submission-feasibility.md) | OpenAI Plugins（原 Apps SDK）上架可行性檢核表 |
| [`docs/openui-vs-json-render-eval.md`](./docs/openui-vs-json-render-eval.md) | OpenUI Lang 與 json-render：唯讀選型 |
| [`docs/oss-scanner-threat-model-and-sandbox-patterns.md`](./docs/oss-scanner-threat-model-and-sandbox-patterns.md) | Anthropic OSS Scanner 威脅模型契約與離線沙盒範式 |
| [`docs/pdd-kit-formal-verification-eval.md`](./docs/pdd-kit-formal-verification-eval.md) | PDD Kit 形式化驗證閘門：適用邊界評估 |
| [`docs/photo-riso-poster-readonly-assessment.md`](./docs/photo-riso-poster-readonly-assessment.md) | photo-riso-poster 唯讀評估：構圖規則、授權與提示詞安全 |
| [`docs/pi-hybrid-harness-readonly-assessment.md`](./docs/pi-hybrid-harness-readonly-assessment.md) | Pi 混合型 Harness 唯讀評估 |
| [`docs/pii-guard-readonly-assessment.md`](./docs/pii-guard-readonly-assessment.md) | pii-guard 唯讀採納評估 |
| [`docs/production-smoke-security-checklist.md`](./docs/production-smoke-security-checklist.md) | 全端網站上線前 QA 與資安稽核檢核表 (Production Smoke & Security Checklist) |
| [`docs/pstack-agent-playbooks.md`](./docs/pstack-agent-playbooks.md) | pstack 技能庫與 Playbooks：官方結構與跨 Agent CLI 使用說明 |
| [`docs/pstack-governance-integration.md`](./docs/pstack-governance-integration.md) | pstack 工程防線與 agent-governance-toolkit 運行期政策檢查整合實踐 |
| [`docs/ratchet-rule-linter-and-hook-eval.md`](./docs/ratchet-rule-linter-and-hook-eval.md) | Ratchet（`itsthecsguy/ratchet`）靜態規則 Linter、Fail-Closed 邊界與 Windows 11 相容性評估 |
| [`docs/rea-sandbox-evaluation-evidence.md`](./docs/rea-sandbox-evaluation-evidence.md) | REA（Reverse Engineer Anything）沙盒環境實測報告 |
| [`docs/rea-video-windows-eval.md`](./docs/rea-video-windows-eval.md) | `JuneYaooo/rea-video` 靜態安全審查與 `code-as-video-studio` 串接評估 |
| [`docs/reanimate-motion-skill-eval.md`](./docs/reanimate-motion-skill-eval.md) | reanimate：短動效唯讀評估 |
| [`docs/reverse-engineering-pipeline-spec.md`](./docs/reverse-engineering-pipeline-spec.md) | REA + CLI-Anything 逆向分析與功能重造流水線規格 (Reverse Engineering Pipeline Spec) |
| [`docs/review-pipeline-plan.md`](./docs/review-pipeline-plan.md) | 新筆記獨立審查管線：規劃 |
| [`docs/review-pipeline-postmortem.md`](./docs/review-pipeline-postmortem.md) | 獨立審查管線（2026-11-21～12-05）Token 消耗與 ROI 復盤 |
| [`docs/saas-subscription-and-api-defense-spec.md`](./docs/saas-subscription-and-api-defense-spec.md) | SaaS 訂閱與 API 鑑權防繞過架構設計規範 |
| [`docs/safeagents-proxy-guard-eval.md`](./docs/safeagents-proxy-guard-eval.md) | `huggingface/safeagents` 本地 LLM Proxy 工具呼叫安全攔截層唯讀評估 |
| [`docs/scan-to-threejs-spatial-agent-spec.md`](./docs/scan-to-threejs-spatial-agent-spec.md) | 空間運算 Agent 規範：LiDAR 測量、Three.js 程式化建模與相機內參比對閉環 |
| [`docs/scrapling-windows-eval.md`](./docs/scrapling-windows-eval.md) | Scrapling 在 Windows 11 的沙盒實測 |
| [`docs/sculta-rust-3d-eval.md`](./docs/sculta-rust-3d-eval.md) | Sculta（原 Forma）：唯讀 3D 選型備忘 |
| [`docs/silent-sabotage-and-cross-model-guard-eval.md`](./docs/silent-sabotage-and-cross-model-guard-eval.md) | 防靜默退化與跨模型覆核評估：`eliseorobles/claude-research-guard`（MIT）唯讀檢閱與安檢報告 |
| [`docs/social-post-skill-and-actuator-patterns.md`](./docs/social-post-skill-and-actuator-patterns.md) | Social Post：唯讀模式與發布防重送設計 |
| [`docs/source-review-sop.md`](./docs/source-review-sop.md) | 筆記原始資料重審 SOP |
| [`docs/speak-human-tw-assessment.md`](./docs/speak-human-tw-assessment.md) | speak-human-tw 唯讀評估 |
| [`docs/system-one-decision-model-landscape.md`](./docs/system-one-decision-model-landscape.md) | System One 決策模型全景與 Agent 守門／路由架構手冊 |
| [`docs/target-story-generative-ui-spec.md`](./docs/target-story-generative-ui-spec.md) | 靶心人故事編輯器 Generative UI 互動規格 (Target Story Generative UI Spec) |
| [`docs/toml-config-engineering-spec.md`](./docs/toml-config-engineering-spec.md) | TOML v1.0 vs v1.1 規格差異與 AI Agent 設定檔工程指引 |
| [`docs/video-transcript-howto.md`](./docs/video-transcript-howto.md) | 影片逐字稿 SOP：字幕取不到時，用 yt-dlp 抓音訊 + Whisper 本機 GPU 轉寫 |
| [`docs/video-use-and-design-md-eval.md`](./docs/video-use-and-design-md-eval.md) | `browser-use/video-use`、`VoltAgent/awesome-design-md` 與 `alchaincyf/huashu-design` 唯讀評析與合規 `DESIGN.md` 範本 |
| [`docs/visual-agent-artifacts-engineering-spec.md`](./docs/visual-agent-artifacts-engineering-spec.md) | AI Agent 視覺化工件輸出規範與 Token 節流工程指引 |
| [`docs/web-to-app-evaluation.md`](./docs/web-to-app-evaluation.md) | WebToApp（網站轉 Android App）技術評估與本機環境驗證報告 |
| [`docs/web-to-app-freelance-workflow.md`](./docs/web-to-app-freelance-workflow.md) | 網站轉 Android App 接案標準作業流程與風險防範規格 |
| [`docs/windows-24x7-agent-ops-spec.md`](./docs/windows-24x7-agent-ops-spec.md) | Windows 11 常駐 Agent 維運規格 |
| [`docs/windows-ssh-pqc-assessment.md`](./docs/windows-ssh-pqc-assessment.md) | Windows 11 OpenSSH 後量子加密（PQC）遷移評估與不改機檢核規格 |
| [`docs/x-post-reader-fxembed-eval.md`](./docs/x-post-reader-fxembed-eval.md) | x-post-reader：FxEmbed 唯讀評估 |
| [`docs/xampp-php2shell-hardening-checklist.md`](./docs/xampp-php2shell-hardening-checklist.md) | Windows XAMPP 架站安全加固與 PHP2Shell 應變檢核表 (XAMPP & PHP2Shell Hardening Checklist) |
| [`docs/zeabur-incident-credential-audit.md`](./docs/zeabur-incident-credential-audit.md) | Zeabur 資安事件衝擊盤點與憑證安全稽核報告 |
| [`docs/zero-build-shader-hero-sections-spec.md`](./docs/zero-build-shader-hero-sections-spec.md) | Zero-Build WebGL/Shader Hero Section 架構規範與視覺資產手冊 |

</details>

### 3. 可重用 Prompt 與 Skill 範本（`templates/`，共 26 份）及互動展示（`assets/`，共 7 組）
- **範本（`templates/`）**：[學術閱讀與知識管理三層框架提示詞範本 (5W1H -> CQR -> KSU)](./templates/academic-reading-prompt.md) ｜ [建置導入＋月費維運（Retainer）雙階段提案與邊界範本](./templates/agency-retainer-proposal-template.md) ｜ [Agent 桌面操控指令集與 STALE_REF 安全重試 Prompt 模板](./templates/agent-desktop-skill-prompt.md) ｜ [Agent Reach — 互联网能力路由器](./templates/agent-reach/SKILL.md) ｜ [AI 野心升級檢查表（Ambition Prompt Checklist）](./templates/ambition-prompt-checklist.md) ｜ [8 條輕量治病 Agent 系統提示詞模組（適用 CLAUDE.md / AGENTS.md / GEMINI.md）](./templates/anti-overengineering-agent-prompt.md) ｜ [article-analysis 範本](./templates/article-analysis.md) ｜ [Claude Code security-guidance 自訂資安審查規範範本與三層防禦配置手冊](./templates/claude-security-guidance.md) ｜ [需求解壓縮與名詞規格化提示詞範本](./templates/client-requirement-decomposition-prompt.md) ｜ [EGM 工作流 Prompt 範本庫（Brainstorm／Draft／Review／Resolve／Drift-report）](./templates/egm-workflow-prompts.md) ｜ [feedback-desk 跨 Agent 工單認領與調整說明 Prompt 範本](./templates/feedback-desk-agent-prompt.md) ｜ [Fullstack Website Builder Agent Skill (全端商業建站技能規格)](./templates/fullstack-website-builder-skill.md) ｜ [GitHub App S2S 認證腳本與夜間 Agent 工作流範本](./templates/github-app-s2s-agent-workflow.md) ｜ [Karpathy 風格加固版 AGENTS.md 範本](./templates/karpathy-hardened-agents-md.md) ｜ [學術論文雙語解讀與翻譯：LaTeX 數學公式與引用保護提示詞範本](./templates/latex-citation-protection-prompt.md) ｜ [輕量化 Agent Skill 範本](./templates/lightweight-skill-template.md) ｜ [雲端 AI API 延遲式預算停用與安裝審查 Prompt](./templates/llmjacking-defense-checklist-prompt.md) ｜ [中文潤飾提示詞：去 AI 味・台灣繁體中文版](./templates/muse-humanizer-zh-tw-prompt.md) ｜ [託管平台資安事件應變清單（Platform Breach Response Checklist）](./templates/platform-breach-response.md) ｜ [Public APIs 動態檢索 Skill / MCP 伺服器規格 (Public APIs Search Protocol)](./templates/public-apis-search-skill.md) ｜ [Single-File Creative Coding Skill 範本](./templates/single-file-creative-coding-skill.md) ｜ [一人公司 48 小時極速商業驗證與 Lean Canvas 評估範本](./templates/solopreneur-48h-validation-canvas.md) ｜ [主體資產盤點 (Subject Inventory) 與論證寫作前置提示詞範本](./templates/subject-inventory-argument-writing-prompt.md) ｜ [Team-Dispatch：先拆單、等「派」、再同時派工](./templates/team-dispatch-skill-template.md) ｜ [Coding Agent 上游端點容錯切換策略範本](./templates/upstream-proxy-fallback-policy.md) ｜ [Zero-Build Hero Section 快速注入技能 (Skill 範本)](./templates/zero-build-hero-injector-skill.md)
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

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/SanHsien) [![台灣贊助（綠界 ECPay）](https://img.shields.io/badge/%E5%8F%B0%E7%81%A3%E8%B4%8A%E5%8A%A9-%E7%B6%A0%E7%95%8C%20ECPay-2EA44F?style=for-the-badge)](https://p.ecpay.com.tw/C93537C)
