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
> 共 360 項任務：🔴 未做 4／🟡 進行中 0／🟢 已做 257／⚪ 不做 99
> 💡 **快速派工／認領**：執行 `python tools/task_cli.py next` 查看推薦待辦、`claim <ID>` 認領、`complete <ID> --evidence "..."` 結案。

### 🔴 待辦與進行中（Active Queue — 依進行中與優先級排序）

| 任務 ID | 狀態 | 優先級 | 待辦事項摘要 | 目標專案 / 範圍 | 來源分析文章 | 建立日期 |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| `T-20261231-01` | 🔴 未做 | 中 | 為 agent-desktop 加上危險按鈕的點擊前確認 | `SanHsien/agent-desktop`（既有 fork） | [2026-12-31-kevintsai-opensky-open-source-skydive-eval](./notes/2026-12-31-kevintsai-opensky-open-source-skydive-eval.md) | 2026-12-31 |
| `T-20261231-03` | 🔴 未做 | 中 | 為 business-diagnosis 加上反對者與可驗證的結論 | 既有的 `business-diagnosis` 技能（私有 repo），不新增技能或 repo | [2026-12-31-vincentyeh-marketing-council-skill-eval](./notes/2026-12-31-vincentyeh-marketing-council-skill-eval.md) | 2026-12-31 |
| `T-20270101-01` | 🔴 未做 | 中 | 在程式化影片規範加入音效對點與音量規則 | `C:\GitHub\code-as-video-studio` 的 `docs/cinetic-motion-dictionary.md` 與 `templates/video-studio-harness.md`；不新增 repo | [2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval](./notes/2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval.md) | 2027-01-01 |
| `T-20261231-02` | 🔴 未做 | 低 | 用自有網站的搜尋資料試做一次關鍵字缺口檢查 | 維護者的網站（私有 repo）；匯出資料與結果都不放進本公開 repo | [2026-12-31-andreisaioc-search-console-keyword-gap-eval](./notes/2026-12-31-andreisaioc-search-console-keyword-gap-eval.md) | 2026-12-31 |

### 🟢 已做（257 項）與 ⚪ 不做（99 項）歷史紀錄

> 為避免 `README.md` 過度膨脹（耗費 Agent 讀取 token），已完成與已關閉任務明細已拆分至 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)。
<!-- END GENERATED: tasks -->

---

## 📚 文章分析索引（Notes Index）

<!-- BEGIN GENERATED: index -->
> 顯示最近 10 篇（全庫共 358 篇，完整歷史索引見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。

| 日期 | 狀態 | 文章標題 / 主題 | 核心標籤 | 衍生任務（已做/有效） |
| :---: | :---: | :--- | :--- | :---: |
| 2027-01-01 | ⚪ | [KTV 點歌台：兩天用 AI 做出並上架 Chrome 擴充套件的案例、權限與登入資料使用查證](./notes/2027-01-01-neoli999-ktv-chrome-extension-eval.md) | `chrome-extension`, `chrome-web-store`, `youtube` | 0 / 0 |
| 2027-01-01 | 🔴 | ⏳ 待獨立審查｜[SFX Kit：320 個 CC0 音效與 AI 可讀的對點資料，讓程式做影片時知道聲音何時放、放多大聲](./notes/2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval.md) | `sfx-kit`, `sound-design`, `video-editing` | 0 / 1 |
| 2026-12-31 | ⚪ | [15 個常見 UI/UX 名詞：給 AI 下設計指令的詞彙表、使用時機與無障礙補充](./notes/2026-12-31-yrrah9-15-uiux-terms-eval.md) | `ui-ux`, `design-vocabulary`, `accessibility` | 0 / 0 |
| 2026-12-31 | 🔴 | ⏳ 待獨立審查｜[marketing-council 模擬行銷顧問會：固定安排反對者的決策技能、原文查證與可借鏡規則](./notes/2026-12-31-vincentyeh-marketing-council-skill-eval.md) | `marketing-council`, `marketingskills`, `agent-skills` | 0 / 1 |
| 2026-12-31 | ⚪ | [NVIDIA NOCA 電腦操控 Agent 研究框架：五項安全控制、Windows 限制與可借鏡處](./notes/2026-12-31-otto-scope-nvidia-noca-computer-agent-eval.md) | `nvidia`, `noca`, `openshell` | 0 / 0 |
| 2026-12-31 | 🔴 | ⏳ 待獨立審查｜[凱文大叔介紹 Opensky：開源版 Skydive 桌面操控工具的查證、隱私邊界與可借鏡處](./notes/2026-12-31-kevintsai-opensky-open-source-skydive-eval.md) | `opensky`, `skydive`, `computer-use` | 0 / 1 |
| 2026-12-31 | 🔴 | ⏳ 待獨立審查｜[Andrei Saioc 的 Search Console＋Claude 關鍵字缺口檢查：可用步驟、修正版提示詞與外鏈違規風險](./notes/2026-12-31-andreisaioc-search-console-keyword-gap-eval.md) | `seo`, `google-search-console`, `keyword-gap` | 0 / 1 |
| 2026-12-30 | ⚪ | [Will 保哥《Gemini 網頁版遠端電腦沙盒分析（gemini-sandbox-report）》評估：Debian 12 軟硬體規格、ASN 396178 代理出口與 VPN／VPS 替代邊界](./notes/2026-12-30-will-fans-gemini-web-sandbox-spec-eval.md) | `gemini-web`, `google-ai-pro`, `linux-sandbox` | 0 / 0 |
| 2026-12-27 | ⚪ | [MeMo（Memory as a Model）論文查證：「RAG 危險了」的說法與實測成本](./notes/2026-12-27-whiteboardyy-memo-memory-as-a-model-vs-rag-eval.md) | `agent-memory`, `rag`, `paper-review` | 0 / 0 |
| 2026-12-26 | 🟢 | [Woshipm 三篇 GPT-6.3 Astra 實測與思辨評估：官方規格基準核對、原生音視閉環、carl-3d-ppt 與 MOV2RIG 安全掃描](./notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md) | `openai`, `gpt-6-3-astra`, `persistent-mode` | 2 / 2 |
<!-- END GENERATED: index -->

---

## 🕸️ 核心知識圖譜與四大主題集群（Knowledge Clusters）

<!-- BEGIN GENERATED: clusters -->
> 完整四大主題知識圖譜（共 358 篇）與多 Agent 派工閉環 Phase 1–4 路線已拆分至 [`docs/CLUSTERS.md`](./docs/CLUSTERS.md)。

| 集群 | 主題 | 篇數 |
| :---: | :--- | :---: |
| 集群 1 | 多 Agent 共同大腦、通訊與協同調度 | 128 |
| 集群 2 | Code-as-Video、視覺動效與 Generative UI | 81 |
| 集群 3 | Agent 原生工具鏈、環境感知與擴充生態 | 118 |
| 集群 4 | 文獻研究、論文閱讀與全端工程實踐 | 31 |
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
| [`SanHsien/frontend-visual-qa`](https://github.com/SanHsien/frontend-visual-qa)（2026-12-29 新建） | 零 API 金鑰實渲染前端視覺 QA 閘門（純 stdlib PNG 解碼、四視口、WCAG 對比度、`0px` 位移、`--offline` 檢查）與 Anti-AI-Slop 靜態檢測器 | `tools/verify_visual_qa.py`、`tools/verify_no_slop.py`、`assets/anti-slop-demo/`、`docs/anti-ai-slop-frontend.md`（本庫保留副本以相容歷史筆記連結） |
| [`SanHsien/ai-video-workflow-advisor`](https://github.com/SanHsien/ai-video-workflow-advisor)（2026-12-29 新建） | 單檔離線 Clean-Room《AI 剪輯工作流選型診斷器》（96 種組合、6 條可達路線、嚴格 CSP、零外部請求） | `assets/ai-video-workflow-advisor/`、`tests/video_advisor.test.cjs`、`tests/test_video_advisor.py`（本庫保留副本以相容歷史筆記連結） |
| [`SanHsien/video-transcript-cli`](https://github.com/SanHsien/video-transcript-cli)（2026-12-29 新建） | 本機影片下載（`yt-dlp`）與 CUDA/CPU `faster-whisper` 逐字稿轉寫 CLI，含依賴宣告檔與每月 `dependency-freshness` 檢查 | `tools/video_transcript.py`、`docs/video-transcript-howto.md`、`tests/test_video_transcript.py`（本庫保留副本供既有流程與歷史連結相容） |
| [`SanHsien/fullstack-security-audit`](https://github.com/SanHsien/fullstack-security-audit)（2026-12-30 新建） | 零依賴純 Python 標準函式庫全端上線前資安與架構自檢 CLI（`.gitignore`、`.env.example`、Client Components、SQL RLS、Wrangler／`.dev.vars`）與 41 項雙向測試 | `tools/audit_fullstack_security.py`、`tests/test_audit_fullstack_security.py`、`docs/production-smoke-security-checklist.md`、`docs/blackbox-defense-verification-spec.md`、`templates/fullstack-website-builder-skill.md`（本庫保留副本以相容歷史筆記連結） |
| [`SanHsien/surgical-diff-audit`](https://github.com/SanHsien/surgical-diff-audit)（2026-12-31 新建） | 零依賴純 Python 標準函式庫外科手術式 diff 與 Karpathy 規範機械硬化稽核 CLI（偵測未授權檔案變更、註解刪除與過度抽象）及 60 項雙向測試 | `tools/audit_surgical_diff.py`、`tests/test_audit_surgical_diff.py`、`docs/karpathy-rules-mechanical-hardening-spec.md`、`templates/karpathy-hardened-agents-md.md`（本庫保留副本以相容歷史筆記連結與既有測試） |
| [`SanHsien/skills-context-budget`](https://github.com/SanHsien/skills-context-budget)（2026-12-31 新建） | 零依賴純 Python 標準函式庫 Agent Skills 上下文預算稽核 CLI、三層治理規範與輕量 Skill 範本（27 項單元與 CLI 測試） | `tools/audit_skills_context_budget.py`、`tests/test_audit_skills_context_budget.py`、`docs/agent-skills-curation-and-context-budget-spec.md`、`docs/codex-skills-agents-bootstrap-guide.md`、`templates/lightweight-skill-template.md`（本庫保留副本以相容歷史筆記連結與既有測試） |
| [`SanHsien/artifact-html-renderer`](https://github.com/SanHsien/artifact-html-renderer)（2026-12-31 新建） | 零依賴純 Python 標準函式庫單檔自包含 HTML 工件確定性渲染器（嚴格 CSP、零外部資源）與 22 項編譯／安全測試 | `tools/render_artifact_html.py`、`tests/test_render_artifact_html.py`、`docs/visual-agent-artifacts-engineering-spec.md`（本庫保留副本以相容歷史筆記連結與既有測試） |

上述前 6 個 repo 保留了搬移檔案原本的 git 歷史，搬走的筆記與任務不再列入本 repo 的任務總表；2026-12-29～12-31 獨立的 7 個工具 repo 則於本庫保留既有副本以相容歷史筆記連結與內部驗證，後續獨立開發於新 repo 進行。

<!-- BEGIN GENERATED: catalog -->
> 完整工具、技術規範、範本與互動資產清冊已拆分至 [`docs/CATALOG.md`](./docs/CATALOG.md)（歷史筆記與已結案任務見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。

| 類別 | 目錄 | 數量 | 說明 |
| :--- | :--- | :---: | :--- |
| CLI 工具與驗證器 | `tools/` | 33 支 | 任務 CLI、索引建置、契約驗證與各項審計腳本 |
| 技術規範與實測報告 | `docs/` | 151 份 | 含自動產生索引與各項架構規格／證據報告 |
| Prompt 與 Skill 範本 | `templates/` | 26 份 | 可重用分析模板、Skill 與工作流範本 |
| 互動展示與擴充資產 | `assets/` | 8 組 | 互動網頁展示、編輯器與外掛資產 |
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
