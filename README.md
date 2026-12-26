# AI Inbox — 任務總管與情報分析庫

> 🌐 *Notice: Personal AI intelligence & task tracker in Traditional Chinese, publicly shared for workflow reference.*

> 💡 **宣告與定位**：本倉庫為**個人專用（Personal Use）**之 AI 情報分析庫與任務總管。所有收集之文獻、文章與社群貼文均來自**個人日常技術閱讀與學習歷程**，透過 Agent 拆解為具體可落地的待辦事項。**公開本儲存庫旨在提供社群與其他開發者自由參考其架構、Agent 協作協定與技術分析脈絡。**

> 集中收納網路與社群平台上的 AI 文章分析、拆解出的可執行待辦事項（Action Items），並提供各 Agent（Claude Code / Codex / Antigravity / Hermes）統一查閱與回寫實作狀態的總控台。

**快速跳轉**：[📋 待辦佇列](#-待辦任務總表依實作情形區分) ｜ [📚 最近筆記](#-文章分析索引notes-index) ｜ [🕸️ 四大主題集群](#️-核心知識圖譜與四大主題集群knowledge-clusters) ｜ [🧰 工具與產出物](#-全庫工具與產出物導覽tools-docs-templates--assets) ｜ [🤖 Agent 指南](#-agent-操作快速指南) ｜ [📦 全庫封存](./docs/ARCHIVE_INDEX.md)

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
> 共 356 項任務：🔴 未做 12／🟡 進行中 0／🟢 已做 245／⚪ 不做 99
> 💡 **快速派工／認領**：執行 `python tools/task_cli.py next` 查看推薦待辦、`claim <ID>` 認領、`complete <ID> --evidence "..."` 結案。

### 🔴 待辦與進行中（Active Queue — 依進行中與優先級排序）

| 任務 ID | 狀態 | 優先級 | 待辦事項摘要 | 目標專案 / 範圍 | 來源分析文章 | 建立日期 |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| `T-20261227-01` | 🔴 未做 | 高 | 為 `SanHsien/voice-advisor` 補上可選 CUDA 推論（含安全 CPU 回退）並整理中文旁白影片管線接入規格 | `SanHsien/voice-advisor`（`skills/voice-advisor/scripts/va_audio.py`、`va.py` 與測試檔）＋對接 `SanHsien/video-autopilot-kit`／`SanHsien/code-as-video-studio` 之旁白 QA 整合說明 | [2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval](./notes/2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval.md) | 2026-12-27 |
| `T-20261227-02` | 🔴 未做 | 高 | 補齊 `docs/model-burn-rate-routing-matrix.md` 之 GPT-6.3 Astra／Nano Banana 3 一手基準，並實測 `SanHsien/carl-3d-ppt` Windows 11 瀏覽器與 ANGLE D3D11 渲染 | `docs/model-burn-rate-routing-matrix.md`（新增 §14）＋`SanHsien/carl-3d-ppt`（`shoot.mjs`／`record.mjs` 與 `ROADMAP.md`） | [2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval](./notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md) | 2026-12-27 |
| `T-20261227-03` | 🔴 未做 | 中 | 抽取零 API 金鑰「實渲染前端視覺 QA 閘門」（整合 `demolab` 像素對比度與 `immersive-web-skills` 版面穩態斷言） | `ai-inbox/tools/`（新增可選 Playwright 視覺 QA 腳本與單元測試）或 `SanHsien/code-as-video-studio` 通用檢核模組 | [2026-12-26-google-gemini-demolab-4-skills-eval](./notes/2026-12-26-google-gemini-demolab-4-skills-eval.md) | 2026-12-27 |
| `T-20261227-04` | 🔴 未做 | 中 | 執行多 Agent 規則與定時巡檢唯讀瘦身盤點（三分桶宣告式分類＋本機水位線前置過濾提案） | 本庫 `docs/` 新增去敏化盤點與瘦身提案報告（例如 `docs/harness-rule-slimming-and-cdc-prefilter-audit.md`）；對外部共用規則、Hook 與排程僅作**唯讀審計**，未經維護者批准不改任何安全邊界 | [2026-12-19-dustin-gmat-harness-imperative-to-declarative-eval](./notes/2026-12-19-dustin-gmat-harness-imperative-to-declarative-eval.md) | 2026-12-27 |
| `T-20261227-05` | 🔴 未做 | 中 | 補跑 `data-deidentification` 全庫安全掃描，並產出台灣個資脫敏缺口矩陣與 `auto-edit-workspace` 七停點對照報告 | 本庫 `docs/` 新增安全掃描與對照報告（例如 `docs/tw-pii-redaction-and-video-checkpoints-gap-audit.md`）；唯讀檢閱 `dean9703111/data-deidentification`、`SanHsien/health-bank-toolkit`、`SanHsien/agent-safety-checks` 與 `SanHsien/video-autopilot-kit` | [2026-12-26-deanlin-4-ai-workflow-tools-eval](./notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md) | 2026-12-27 |
| `T-20261227-06` | 🔴 未做 | 中 | 將 2026-12 PQC 延伸生態、`git-crypt` 風險與 AI Bot 憑證／審批疲勞反模式合併至 `docs/windows-ssh-pqc-assessment.md` 與 `agent-safety-checks`／`harness-guard`／`SkillSpector` 檢核清單 | `docs/windows-ssh-pqc-assessment.md`（新增 §5）＋`SanHsien/agent-safety-checks`／`SanHsien/harness-guard`／`SanHsien/SkillSpector` 之威脅模型與反模式對照筆記 | [2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval](./notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md) | 2026-12-27 |
| `T-20261227-07` | 🔴 未做 | 中 | 拆解 `dextune/mov2rig` 純 `MIT` 核心解算器與 `GPL-3.0-or-later` Blender adapter 授權邊界，並評估與 Live2D 圖層拆分設計併入 `SanHsien/voxavatar` 之可行性 | `SanHsien/voxavatar`（新增設計／授權評估筆記，如 `docs/motion-and-expression-bridge-eval.md`）或本庫 `docs/`；跨參照 `notes/2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval.md` | [2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval](./notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md) | 2026-12-27 |
| `T-20261226-01` | 🔴 未做 | 低 | 以 Clean-Room 方式（不複製 `aicut.mov`／`kevintsai1202/ai-video-advisor` 專有程式碼與權重）設計並實作本機離線《AI 剪輯工作流選型診斷器》 | `C:\GitHub\ai-inbox\assets\ai-video-workflow-advisor\`（或維護者指定之獨立 repo），附 `README.md` 註明靈感來源、授權區隔與引用基準；**動工前須由維護者確認存放位置與是否需要**。 | [2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval](./notes/2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md) | 2026-12-26 |
| `T-20261226-02` | 🔴 未做 | 低 | 將轉場紀律（`1` 主＋`1` 強調、`0.3–0.8s` 推移／甩鏡）、`12` 種程式化片頭原理表與 `30/90/170` 幀抽檢規則整合入 `docs/code-as-video-creative-patterns.md` | `C:\GitHub\ai-inbox\docs\code-as-video-creative-patterns.md`（可於 `T-20261226-01` 之後或獨立執行） | [2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval](./notes/2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval.md) | 2026-12-26 |
| `T-20261227-08` | 🔴 未做 | 低 | 提煉離線單檔 HTML 防呆／JSON 單向匯入、互動教材與九宮格切圖邊界原則，分別合併至 `html-anything`、`agent-skill-lecture-builder` 與 `sticker-forge` 規格文件 | `SanHsien/html-anything`、`SanHsien/agent-skill-lecture-builder` 與 `SanHsien/sticker-forge`（文件／規範範本層，不複製任何無授權外部程式碼） | [2026-12-25-lifehacker-momo-catlendar-workstation-eval](./notes/2026-12-25-lifehacker-momo-catlendar-workstation-eval.md) | 2026-12-27 |
| `T-20261227-09` | 🔴 未做 | 低 | 彙整 4 篇 LINE 整合封存筆記之四路線選型矩陣與 Webhook 防線檢查清單至 `docs/line-summary-mcp-readonly-eval.md` 並對照 `line-desktop-mcp`／`gpt-ai-assistant` | `docs/line-summary-mcp-readonly-eval.md`（增補 LINE 串接路線與防線對照節）＋於 `SanHsien/line-desktop-mcp`／`SanHsien/gpt-ai-assistant` 文件層對照補註安全檢核點 | [2026-12-26-chixun-muse-line-webhook-longpoll-eval](./notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md) | 2026-12-27 |
| `T-20261227-10` | 🔴 未做 | 低 | 將 Meta 2026-12 Threads 官方推薦規則與防封號半自動草稿紅線合併至 `SanHsien/claude-skill-social-post` 與 `SanHsien/social-ai-scraper-analysis` | `SanHsien/claude-skill-social-post`（Threads 規範與回覆草稿護欄）＋`SanHsien/social-ai-scraper-analysis`（互動指標權重／分析維度說明） | [2026-12-09-poonce-meta-threads-algorithm-replies-eval](./notes/2026-12-09-poonce-meta-threads-algorithm-replies-eval.md) | 2026-12-27 |

### 🟢 已做（245 項）與 ⚪ 不做（99 項）歷史紀錄

> 為避免 `README.md` 過度膨脹（耗費 Agent 讀取 token），已完成與已關閉任務明細已拆分至 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)。
<!-- END GENERATED: tasks -->

---

## 📚 文章分析索引（Notes Index）

<!-- BEGIN GENERATED: index -->
> 顯示最近 10 篇（全庫共 349 篇，完整歷史索引見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。

| 日期 | 狀態 | 文章標題 / 主題 | 核心標籤 | 衍生任務（已做/有效） |
| :---: | :---: | :--- | :--- | :---: |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[Woshipm 三篇 GPT-6.3 Astra 實測與思辨評估：官方規格基準核對、原生音視閉環、carl-3d-ppt 與 MOV2RIG 安全掃描](./notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md) | `openai`, `gpt-6-3-astra`, `persistent-mode` | 0 / 2 |
| 2026-12-26 | ⚪ | [suki_bb22《AI9app × Antigravity 短劇續貼》補驗：官方定價拆解、Meta AI 報價勘誤與 Skill 安全掃描](./notes/2026-12-26-suki-bb22-ai9app-seedance25-pricing-followup.md) | `ai-video`, `ai9app`, `seedance` | 0 / 0 |
| 2026-12-26 | ⚪ | [維護者實測紀錄：Muse 兩段式提示詞手搓「九宮格分鏡提示詞＋拼圖切割批次 ZIP／高清工具站」評估](./notes/2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md) | `muse-bot`, `meta-muse`, `nine-grid` | 0 / 0 |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[凱文大叔《voice-advisor》中文破音字配音把關技能評估：Whisper 強制對齊聲學評分、安全掃描與實測邊界](./notes/2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval.md) | `tts`, `polyphone`, `zh-tw` | 0 / 1 |
| 2026-12-26 | ⚪ | [凱文大叔《immersive-web-skills》沉浸式網頁技能包評估：純文件安全掃描、捲動防禦閘門與視覺風格落差](./notes/2026-12-26-kevintsai-immersive-web-skills-eval.md) | `immersive-web`, `gsap`, `scrolltrigger` | 0 / 0 |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[凱文大叔 8 則 AI 剪輯 Reels 彙整：轉場紀律、12 種程式化片頭原理與 25 種 VFX 預覽（含待辦 T-20261226-02）](./notes/2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval.md) | `video-editing`, `remotion`, `code-as-video` | 0 / 1 |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[Google Gemini DemoLab（google-gemini/demolab）評估：4 大官方 Demo 技能拆解、安全掃描、Nano Banana 3 官方定價與混裝衝突警示](./notes/2026-12-26-google-gemini-demolab-4-skills-eval.md) | `google-gemini`, `demolab`, `agent-skills` | 0 / 1 |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[Dennysora《YubiKey＋PQC 兩層套娃、Bitwarden、git-crypt 與 AI Bot 機密管理》貼文查證與風險評估](./notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md) | `yubikey`, `bitwarden`, `git-crypt` | 0 / 1 |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[林鼎淵（@deanlin5288）4 款自製 AI 工作流工具評估：auto-edit-workspace、data-deidentification、multicam-recorder 與雙倉庫靜態掃描](./notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md) | `video-editing`, `hyperframes`, `pii-redaction` | 0 / 1 |
| 2026-12-26 | 🔴 | ⏳ 待獨立審查｜[訊馳（@chi.xun）《Muse 接 LINE 事件快速觸發版》評估：SSH 5 秒長輪詢實況、延遲自承落差與官方 Webhook 防線缺口](./notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md) | `line-messaging-api`, `webhook`, `long-polling` | 0 / 1 |
<!-- END GENERATED: index -->

---

## 🕸️ 核心知識圖譜與四大主題集群（Knowledge Clusters）

<!-- BEGIN GENERATED: clusters -->
> 完整四大主題知識圖譜（共 349 篇）與多 Agent 派工閉環 Phase 1–4 路線已拆分至 [`docs/CLUSTERS.md`](./docs/CLUSTERS.md)。

| 集群 | 主題 | 篇數 |
| :---: | :--- | :---: |
| 集群 1 | 多 Agent 共同大腦、通訊與協同調度 | 126 |
| 集群 2 | Code-as-Video、視覺動效與 Generative UI | 80 |
| 集群 3 | Agent 原生工具鏈、環境感知與擴充生態 | 116 |
| 集群 4 | 文獻研究、論文閱讀與全端工程實踐 | 27 |
<!-- END GENERATED: clusters -->

- **多 Agent 派工與驗收閉環（Phase 1–4 已完成）**：實作集中於 **[SanHsien/agent-relay](https://github.com/SanHsien/agent-relay)**（[SPEC.md](https://github.com/SanHsien/agent-relay/blob/main/SPEC.md)），完整四階段路線圖與歷史回顧見 [`docs/CLUSTERS.md`](./docs/CLUSTERS.md) 及 [Phase 4 計畫](./notes/2026-10-21-agent-relay-pipeline-phase4.md)。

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
> 完整工具、技術規範、範本與互動資產清冊已拆分至 [`docs/CATALOG.md`](./docs/CATALOG.md)（歷史筆記與已結案任務見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。

| 類別 | 目錄 | 數量 | 說明 |
| :--- | :--- | :---: | :--- |
| CLI 工具與驗證器 | `tools/` | 32 支 | 任務 CLI、索引建置、契約驗證與各項審計腳本 |
| 技術規範與實測報告 | `docs/` | 147 份 | 含自動產生索引與各項架構規格／證據報告 |
| Prompt 與 Skill 範本 | `templates/` | 26 份 | 可重用分析模板、Skill 與工作流範本 |
| 互動展示與擴充資產 | `assets/` | 7 組 | 互動網頁展示、編輯器與外掛資產 |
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
