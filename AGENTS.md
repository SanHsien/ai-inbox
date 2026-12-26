# AI Inbox — 跨 Agent 任務總管規範 (AGENTS.md)

本倉庫 (`SanHsien/ai-inbox`，本地路徑 `C:\GitHub\ai-inbox`) 是維護者的 **個人 AI 情報分析與任務總管 Repo**（公開倉庫）。所有 Agent（Claude Code、Codex、Antigravity、Hermes）在分析文章、認領任務或回寫狀態時必須遵守本協定。

---

## 1. 目錄結構與單一資料來源

```text
notes/YYYY-MM-DD-<slug>.md   ★ 唯一資料來源（筆記分析 + 待辦任務狀態）
  ├── tools/build_index.py  ──▶ README.md（Active Queue + 最近 10 篇 + 摘要）+ docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md
  ├── tools/verify_inbox.py ──▶ 契約驗證（格式、ID 唯一、連結、機密、家目錄、DoD 產出檔、審查紀錄）
  ├── tools/task_cli.py     ──▶ next / show / claim / complete / close（優先使用，勿手改狀態行）
  └── tools/review_pipeline.py ─▶ 獨立審查派工（queue / prompt / run / ingest），紀錄存 reviews/
```

- `README.md` 的 `<!-- BEGIN GENERATED -->` 區塊與 `docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md` 一律由 `tools/build_index.py` 產生，禁止手改。
- `ROADMAP.md` 是後續工作單一真相源；完成或新增工作時同一個 commit 更新。
- 已獨立移出的專案工具不放本 repo：`health-bank-toolkit`、`code-as-video-studio`、`sticker-forge`、`claude-context-audit`、`agent-safety-checks`、`zhtw-vocab-guard`。

---

## 2. 標準作業流程 (SOP)

### 流程 A：新增 AI 文章分析與待辦拆解

1. 讀 `templates/article-analysis.md`，在 `notes/YYYY-MM-DD-<slug>.md` 建立分析檔（含 5W1H 初篩；論文／實驗文章補 CQR 檢驗）。
2. frontmatter 必填：
   - `written_by`：`<runtime>/<model>@<session>`（小寫；`claude`/`codex` 必為完整 UUID、`antigravity`/`hermes` 至少 8 字元、維護者寫 `human/maintainer@YYYY-MM-DD`）。
   - `source_review`（`full`／`partial`／`unavailable`）、`source_reviewed_at`、`cluster`、`cluster_role`、`short_title`。
3. 任務行須完全照範本：``- [ ] **`T-YYYYMMDD-XX`**｜**[優先級：高/中/低]** 標題``，底下至少含 `目標範圍` 與 `驗收標準（DoD）`（DoD 要求產出本 repo 檔案時用反引號標出路徑）。低優先或純閱讀的筆記直接 `status: archived`，不強湊待辦。要不要獨立成 repo，開工時才判斷，分析階段不做。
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

### 流程 C：開工前審查與修正（2026-12-17）

```text
寫筆記時查一手來源
  +-- 低優先／純閱讀 -> archived，免審
  +-- 要開工 -> claim 記錄審查要求 -> review 審＋修 -> verify_inbox -> claim
```

- 待審時 `claim` 會拒絕，並指示 `python tools/review_pipeline.py review <slug> --commit`；要求存在本機 STATE_DIR，不進 repo。
- `queue`／`run`／`cron` 預設只看要求清單；`--all` 手動處理全部待審。只有 `queue --legacy N` 可查看免審舊筆記，不自動補審，沒有逾期警告。
- Codex 在專用工作樹的隔離副本中，只修指定筆記的 blocking 錯誤並附一手來源。範圍是 `facts`、`evidence`、`task_impact`；minor 記在報告即可。
- findings 每筆填 `fixed`；全修好給 `pass`，修不了才 `changes_requested`。修後驗證失敗就還原、不入帳。
- 修稿填 `revised_at`／`revised_by`，不把審查者加入 `written_by`；紀錄綁修後雜湊並保留 diff。之後內容再改仍須重審；退修複審只看差異。
- 只有非強模型審查觸發強模型 `audit`，取消隨機抽查。作者不能自審；既有紀錄、報告與 legacy 基準只能追加，不改寫。
- 設計見 [管線規劃](docs/review-pipeline-plan.md)，prompt 來自 [SOP 第 6 節](docs/source-review-sop.md#6-開工前審查與修正)。

---

## 3. 寫作與分析鐵律

- **深挖官方一手來源**：文章提及工具、框架、論文或模型時，主動查官方 GitHub／文件站／arXiv 補齊連結與事實；查個人 Fork 或遠端 repo 必須直連 URL／GitHub API，不可憑搜尋引擎空結果斷言不存在。
- **工具、作者、版本、數字一定附一手連結**：查不到就寫「未查證」，不要推測或把二手數字寫成官方數字。歷次審查退修最常見的就是這幾類。
- **影片必取逐字稿**：YouTube 等影片先用 `yt_dlp` 抓字幕，失敗則用 `python tools/video_transcript.py`（見 [`docs/video-transcript-howto.md`](docs/video-transcript-howto.md)）。
- **原始資料盤點**：社群貼文盡可能檢視附圖與作者補充並寫入第 0 段（不為低價值留言無限捲動）；轉貼文不必人肉原 PO，聚焦技術本身。
- **任務具體可驗收**：拒絕空泛待辦；執行中途若調整提議之任務編號或範圍，須於回報開頭主動揭露。
- **不再新增關鍵字型外部裁判驗證器**（見 [`docs/external-judge-audit.md`](docs/external-judge-audit.md)）。

---

## 4. 公開倉庫安全與隱私防護線

1. **私有 repo 標示**：寫真名加「（私有）」，例 `` `SanHsien/agent-assets`（私有） ``；內部程式碼與商業邏輯不外流，只寫抽象驗證結論。
2. **零機密與去本機帳號**：嚴禁任何 API Key、Token、私鑰、IP；家目錄路徑一律寫 `%USERPROFILE%\...` 或 `~/...`（`verify_inbox.py` 會擋真實帳號）。
3. **版權與截圖隱私**：不轉貼付費或私密完整原文；本機截圖／錄影／OCR 須先經 `SanHsien/agent-safety-checks` 的 `tools/screen_privacy.py` 檢驗。
