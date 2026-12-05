# AI Inbox — 跨 Agent 任務總管規範 (AGENTS.md)

本倉庫 (`SanHsien/ai-inbox`，本地路徑 `C:\GitHub\ai-inbox`) 是維護者的 **個人 AI 情報分析與任務總管 Repo**（公開倉庫）。所有 Agent（Claude Code、Codex、Antigravity、Hermes）在分析文章、認領任務或回寫狀態時必須遵守本協定。

---

## 1. 目錄結構與單一資料來源

```text
notes/YYYY-MM-DD-<slug>.md   ★ 唯一資料來源（筆記分析 + 待辦任務狀態）
  ├── tools/build_index.py  ──▶ README.md（Active Queue + 最近 30 篇）+ docs/ARCHIVE_INDEX.md（全庫歷史）
  ├── tools/verify_inbox.py ──▶ 契約驗證（格式、ID 唯一、連結、機密、家目錄、DoD 產出檔、審查紀錄）
  ├── tools/task_cli.py     ──▶ next / show / claim / complete / close（優先使用，勿手改狀態行）
  └── tools/review_pipeline.py ─▶ 獨立審查派工（queue / prompt / run / ingest），紀錄存 reviews/
```

- `README.md` 的 `<!-- BEGIN GENERATED -->` 區塊與 `docs/ARCHIVE_INDEX.md` 一律由 `tools/build_index.py` 產生，禁止手改。
- `ROADMAP.md` 是後續工作單一真相源；完成或新增工作時同一個 commit 更新。
- 已獨立移出的專案工具不放本 repo：`health-bank-toolkit`、`code-as-video-studio`、`sticker-forge`、`claude-context-audit`、`agent-safety-checks`、`zhtw-vocab-guard`。

---

## 2. 標準作業流程 (SOP)

### 流程 A：新增 AI 文章分析與待辦拆解

1. 讀 `templates/article-analysis.md`，在 `notes/YYYY-MM-DD-<slug>.md` 建立分析檔（含 5W1H 初篩；論文／實驗文章補 CQR 檢驗）。
2. frontmatter 必填：
   - `written_by`：`<runtime>/<model>@<session>`（小寫；`claude`/`codex` 必為完整 UUID、`antigravity`/`hermes` 至少 8 字元、維護者寫 `human/maintainer@YYYY-MM-DD`）。
   - `source_review`（`full`／`partial`／`unavailable`）、`source_reviewed_at`、`cluster`、`cluster_role`、`short_title`。
3. 任務行須完全照範本：``- [ ] **`T-YYYYMMDD-XX`**｜**[優先級：高/中/低]** 標題``，底下至少含 `目標範圍` 與 `驗收標準（DoD）`（DoD 要求產出本 repo 檔案時用反引號標出路徑）。若評估無須落地，`status: archived`，不強湊待辦。
4. 驗證並推送：
   ```bash
   python tools/build_index.py && python tools/verify_inbox.py
   git add -A && git commit -m "docs(inbox): add analysis and tasks for <slug>" && git push
   ```

### 流程 B：認領、實作與回寫狀態

1. 先 `git pull --rebase --autostash`，用 `tools/task_cli.py` 操作：
   ```bash
   python tools/task_cli.py next
   python tools/task_cli.py claim T-YYYYMMDD-XX
   python tools/task_cli.py complete T-YYYYMMDD-XX --evidence "<Commit SHA / 產出路徑 / 驗證輸出摘要>"
   python tools/task_cli.py close T-YYYYMMDD-XX --reason "<關閉理由>"
   ```
2. **嚴禁未驗證即結案**：DoD 要求的實測或檔案未達成前不可 `complete`。筆記若處於「⏳ 待獨立審查」，`claim`/`complete` 會被擋（`close` 不受限）。
3. 驗證通過才提交：`python tools/verify_inbox.py && python -m unittest discover -s tests && git add -A && git commit ... && git push`。
4. 跨 Agent 桌面派工指令見 [`docs/agent-dispatch.md`](docs/agent-dispatch.md)。

### 流程 C：獨立審查（2026-12-05 精簡版）

設計見 [`docs/review-pipeline-plan.md`](docs/review-pipeline-plan.md)，審查清單在 [`docs/source-review-sop.md`](docs/source-review-sop.md) 第 6 節，歷史 token 復盤見 [`docs/review-pipeline-postmortem.md`](docs/review-pipeline-postmortem.md)。

```text
有未完成有效待辦的筆記 ──▶ ⏳ 待審 ──▶ review_pipeline.py（codex 單道核心 3-scope）
                                         ├─ 無 blocking 錯誤 ─▶ pass（可 claim／complete）
                                         └─ 有 blocking 錯誤 ─▶ changes_requested ─▶ 修正後只驗 diff
純閱讀／無待辦（archived）筆記 ──▶ 免獨立審查
```

- **分級納管**：只有仍有未完成有效待辦的筆記須獨立審查；寫筆記的 session 不能自審放行。
- **單道收斂**：必審範圍為 `facts`、`evidence`、`task_impact`（不再強制每篇跑 Chrome 捲社群留言）。
- **Blocking vs Minor**：只有影響核心事實、工具／作者識別或實作前提的錯誤才列 `findings` 退修；語氣標註與小格式瑕疵記在報告正文直接 `pass`。
- **複審看 Diff**：修訂後複審只核對前次退修清單與改動處，不全文重審。
- **覆核與逾期**：僅弱模型審查或 1/10 隨機抽查觸發強模型 `audit`；超過 7 天僅印 warning（不再鎖死全庫 CI），實質閘門在 `task_cli` 認領／結案前。
- **常用指令**：`python tools/review_pipeline.py queue`、`prompt <slug> --lane codex`、`run --lane codex`。
- **不可改寫歷史**：有審查紀錄的筆記不改檔名（移出請追加 `reviews/removed.json`）；不篡改 `reviews/` 既有紀錄與 `reviews/legacy-baseline.json`。

---

## 3. 寫作與分析鐵律

- **深挖官方一手來源**：文章提及工具、框架、論文或模型時，主動查官方 GitHub／文件站／arXiv 補齊連結與事實；查個人 Fork 或遠端 repo 必須直連 URL／GitHub API，不可憑搜尋引擎空結果斷言不存在。
- **影片必取逐字稿**：YouTube 等影片先用 `yt_dlp` 抓字幕，失敗則用 `python tools/video_transcript.py`（見 [`docs/video-transcript-howto.md`](docs/video-transcript-howto.md)）。
- **原始資料盤點**：社群貼文盡可能檢視附圖與作者補充並寫入第 0 段（不為低價值留言無限捲動）；轉貼文不必人肉原 PO，聚焦技術本身。
- **任務具體可驗收**：拒絕空泛待辦；執行中途若調整提議之任務編號或範圍，須於回報開頭主動揭露。
- **不再新增關鍵字型外部裁判驗證器**（見 [`docs/external-judge-audit.md`](docs/external-judge-audit.md)）。

---

## 4. 公開倉庫安全與隱私防護線

1. **私有 repo 標示**：寫真名加「（私有）」，例 `` `SanHsien/agent-assets`（私有） ``；內部程式碼與商業邏輯不外流，只寫抽象驗證結論。
2. **零機密與去本機帳號**：嚴禁任何 API Key、Token、私鑰、IP；家目錄路徑一律寫 `%USERPROFILE%\...` 或 `~/...`（`verify_inbox.py` 會擋真實帳號）。
3. **版權與截圖隱私**：不轉貼付費或私密完整原文；本機截圖／錄影／OCR 須先經 `SanHsien/agent-safety-checks` 的 `tools/screen_privacy.py` 檢驗。
