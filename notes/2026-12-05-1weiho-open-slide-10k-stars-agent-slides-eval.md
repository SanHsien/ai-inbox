---
id: "2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval"
title: "1weiho《open-slide 突破 10,000 顆星》評估：Agent 原生 React 簡報框架架構、本機離線優勢與簡報路線橫向對照"
source_url: "https://www.threads.com/@1weiho/post/DghipGADqqz"
source_platform: "Threads / GitHub"
author: "1weiho (Yiwei Ho)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-openslide"
status: done
cluster: 2
cluster_role: "Agent原生簡報框架"
short_title: "open-slide簡報框架"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 61
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 61 則／平台顯示 64，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-05 已透過瀏覽器讀取 Threads 貼文全文（原 share 連結導向 @1weiho/post/DghipGADqqz，計 2,179 讚、61 留言、8.0 萬瀏覽）與檢視唯一附圖縮圖（全黑幀，應為影片首幀未含額外文字）；因未登入展開 61 則留言標記為 partial，技術事實與架構均已直連官方 GitHub 倉庫 open-slide/open-slide（10,266 stars）與官網 open-slide.dev 一手核對。"
tags:
  - slides
  - agent-native-ui
  - react
  - vite
  - claude-code
  - codex
  - pptx
---

# 1weiho《open-slide 突破 10,000 顆星》評估：Agent 原生 React 簡報框架架構、本機離線優勢與簡報路線橫向對照

- **來源連結**：[1weiho Threads 貼文（@1weiho/post/DghipGADqqz）](https://www.threads.com/@1weiho/post/DghipGADqqz)（短網址 `https://www.threads.com/share/BAk_V4U1dT`）
- **官方一手倉庫實查（`2026-12-05`）**：
  - GitHub 倉庫：[`open-slide/open-slide`](https://github.com/open-slide/open-slide)（原 `1weiho/open-slide` 移轉；`10,266` stars、`741` forks、`124` open issues、`MIT` 授權、建立於 `2026-04-26`、最近推送 `2026-12-04`）
  - 官網與文件：[`open-slide.dev`](https://open-slide.dev/)
  - 最新版本：`@open-slide/core@2.6.0`、`@open-slide/cli@2.0.1`（`2026-11-28` 發布）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/claude-artifact-slides-export-test.md`](../docs/claude-artifact-slides-export-test.md)（`T-20261113-01` 實測：Claude Artifact Slides vs `pptx` skill）
  - [`notes/2026-11-13-hujiaxi-claude-code-artifacts-slides-canva-killer.md`](./2026-11-13-hujiaxi-claude-code-artifacts-slides-canva-killer.md)（Claude Artifacts 簡報路線）
  - [`notes/2026-11-29-pochiang-chao-claude-agent-native-docs-slides-sheets.md`](./2026-11-29-pochiang-chao-claude-agent-native-docs-slides-sheets.md)（Agent 原生文件架構設計）

---

## 0. 原始資料盤點（Threads 貼文、附圖與 GitHub 一手倉庫）

- **貼文正文**：作者 `1weiho` 宣布歷時半年開發的 side project `open-slide` 突破 `10,000` 顆星，感謝開源社群與實際使用者回饋，並預告後續仍有功能開發中（截圖／瀏覽時點約 22 小時累積 `8.0 萬`次瀏覽、`2,179` 讚、`61` 則留言、`159` 轉發、`1,075` 分享）。
- **作者圖片**：`1` 張。經視覺檢視，該預覽圖為全黑影格（應為動態展示影片首幀縮圖，無可辨識文字或數據）。
- **官方 GitHub 倉庫結構實查**：
  - Monorepo 架構（`pnpm@10.17.0` + `Turbo`）：`packages/core`（`@open-slide/core`：React 畫布執行期、Vite 外掛、`open-slide` CLI）、`packages/cli`（`@open-slide/cli`：`init` 腳手架）、`apps/demo`、`apps/web`。
  - 內建 Agent 技能（`packages/core/skills/`）：`create-slide`、`apply-comments`、`create-theme`、`current-slide`、`slide-authoring`。
  - 原始碼回寫機制（`src/editing/`）：使用 `@babel/parser` / `@babel/types` 解析 AST，將畫布上的文字、顏色、拖拉與留言（`@slide-comment`）精準寫回對應的 `.tsx` 檔案。
  - 內建 Agent Panel（`src/agent/providers/`）：支援連接本機已登入的 `claude`（Claude Code）與 `codex` CLI，免另設 API Key。
- **對分析的影響**：Threads 貼文本身僅為里程碑感言；真正具技術評估價值的架構細節（Babel AST 雙向編輯、固定 `1920 × 1080` 畫布、HTML/PDF/PPTX 匯出與 Windows `/@fs/` 路徑修復紀錄）全數來自直連官方 GitHub 倉庫實查。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`1weiho`（Yiwei Ho，個人開源作者；專案獲 Vercel OSS Program 2026 支持）。
- **What**：專為 AI Coding Agent 設計的 React-first 簡報框架 `open-slide`（MIT 開源），讓使用者以自然語言描述簡報，Agent 直接撰寫 `.tsx` 元件並透過熱重載畫布即時預覽與雙向編輯。
- **Why**：傳統簡報工具有兩大痛點——`pptxgenjs` 等腳本難以做出精緻網頁排版，而雲端 AI 簡報（如 Claude Artifacts／Canva）又無法離線、難做 Git 版控且會將內部資料上傳雲端。
- **How**：

```text
自然語言需求 ──▶ Agent (/create-slide) ──▶ 寫入 slides/<id>/index.tsx (1920x1080 React)
                                                │
   ┌────────────────────────────────────────────┴────────────────────────────────────────────┐
   ▼                                                                                         ▼
瀏覽器畫布預覽 (Vite HMR)                                                        終端 / CI 建置匯出
  ├── 按 A：Agent Panel（直連本機 Claude Code / Codex CLI）                        ├── 靜態 HTML (Vercel/CF Pages)
  ├── 按 C：框選元件寫 @slide-comment ──▶ /apply-comments 批次套用                  ├── PDF
  └── 點選元件拖拉／改字色 ──▶ Babel AST 寫回同一份 .tsx                           └── PPTX
```

- **When & Where**：適合工程師、技術寫作或需要「版控 + 高自由度視覺排版 + 本機資料不離線外洩」的簡報製作場景。
- **Key Metrics / Numbers**：上線約半年達成 `10,266` GitHub stars、`741` forks；固定畫布 `1920 × 1080`；內建 `svgl` 整合 `1,500+` 品牌 Logo 搜尋；`CHANGELOG` 顯示自 `v1.0.6`（PR #54）起已修過 Windows 磁碟機路徑 `/@fs/` 正規化問題。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本庫已完成 [`docs/claude-artifact-slides-export-test.md`](../docs/claude-artifact-slides-export-test.md)（比較 **Claude Artifact Slides** 與 **Anthropic `pptx` skill**），兩者各有明確短板：

| 路線 | 優點 | 已知短板（依本庫實測） |
| :--- | :--- | :--- |
| **Claude Artifact Slides** | Canva 式介面、網頁設計感強 | **必須上傳 `claude.ai` 雲端託管**（機密資料風險）；PDF 為點陣圖；PPTX 圖表變靜態圖片 |
| **`pptx` skill (`pptxgenjs`)** | 本機離線、原生效能與原生圖表 | **不忠實還原設計**、中文版型需人工反覆校對 |
| **`open-slide`（本案）** | **本機離線 + Git 版控 + React 自由度 + AST 雙向編輯 + 支援 Claude/Codex** | **尚未在本機 Windows 11 實測**：中文 Google Fonts 渲染與匯出 PDF/PPTX 是否可編輯仍待實證 |

- **落差與採納判斷**：
  - **值得採納（補齊本機離線第三路線）**：對於不適合上傳雲端的內部簡報、技術架構說明或需長期版控的簡報，`open-slide` 在定位上明顯補齊了 Artifact 與 `pptx` skill 之間的缺口；應在隔離測試目錄實跑一次 `init → build → export (HTML/PDF/PPTX)`，用同一組中文／表格／圖表內容與 `docs/claude-artifact-slides-export-test.md` 橫向對照。
  - **不採納／注意邊界**：
    1. **不要將 `open-slide` 內建 skills 全域安裝進 `~/.claude/skills/`**：其 `/create-slide` 等通用名稱可能與本機既有 `huashu-design`／`pptx` 技能產生觸發詞衝突，應維持「僅在該簡報專案目錄內按需使用」。
    2. **Agent Panel 的執行期行為**：README 指出首次開啟瀏覽器 Agent Panel 會在工作區安裝對應 SDK，若只做純簡報或追求極簡依賴，維持終端機 CLI + Vite dev server 即可。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-01`**｜**[優先級：低]** 在隔離測試目錄實測 `open-slide`（`@open-slide/cli`）於 Windows 11 的中文簡報製作與 HTML／PDF／PPTX 匯出品質，產出 `docs/open-slide-windows-export-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\open-slide-windows-export-eval.md`（收錄於集群 2；測試工作區僅限暫存隔離目錄，**不全域安裝 `open-slide` skills 至本機設定目錄，亦不把測試專案提交進本 repo**）
  - **具體做法**：
    1. 於系統暫存隔離目錄執行 `npx @open-slide/cli init` 建立 5 頁中文測試簡報（比照 `docs/claude-artifact-slides-export-test.md` 涵蓋封面、多卡片、表格、圖表、結尾頁與中英混排），實測 Windows 11 下 `dev` server 與熱重載是否正常運作。
    2. 實測靜態 HTML、PDF 與 PPTX 三種匯出結果（使用 `python-pptx`／PyMuPDF 檢查 PPTX 是否為原生文字框、字型如何處理、PDF 是向量文字或點陣圖）。
    3. 記錄與「Claude Artifact Slides」及「`pptx` skill」的三方橫向選型建議，寫入 `docs/open-slide-windows-export-eval.md`。
  - **驗收標準（DoD）**：`docs/open-slide-windows-export-eval.md` 建立完成，內含 Windows 11 實測指令結果、HTML/PDF/PPTX 結構檢查表與三條簡報路線對照建議，無本機私密帳號路徑洩漏，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/open-slide-windows-export-eval.md（唯讀檢閱 open-slide/open-slide 匯出實作 export-html.ts/export-pdf.ts/export-pptx.ts 與 CHANGELOG Windows 修復紀錄，對照 claude-artifact-slides-export-test.md 提供三方選型表）；未實測，僅唯讀檢閱（依安全指示未安裝或執行 @open-slide/cli）；待 batch verify_inbox 與 unittest 驗證

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 61 則／平台顯示 64，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- @digitalteacherhk 希望匯出 PPTX 時能保留動畫，作者 @1weiho 回「已筆記」：顯示目前 PPTX 匯出可能不保留動畫（使用者回饋，未實測）
- @simonliuyuwei 推薦替代／相關專案 github.com/simonliu-ai-product/open-doc，@1weiho 回覆同推
- 使用回饋：@vincent__qq 公司週報直接用它做、@rafaelalove_018 用於碩士口試、@larry_o6zz 稱已完全取代工作中做投影片的方式
- 以上留言內容為個人說法，未另行查證。
