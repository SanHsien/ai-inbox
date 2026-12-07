---
id: "2026-11-29-local-agent-memory-mempalace-honcho-eval"
title: "LINE 舊筆記精選：本機記憶系統（MemPalace / Honcho / 三層記憶）與最小權限 browser-mcp-lite 評估"
source_url: "https://github.com/MemPalace/mempalace"
source_platform: "LINE 歷史筆記 / GitHub"
author: "社群分享（MemPalace / Plastic Labs / notoriouslab / Judy AI Lab）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-carbon@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-11-29"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "來源為使用者 2026-04-03 與 2026-04-09 LINE 歷史筆記彙整；已透過 GitHub API 核對 MemPalace/mempalace、plastic-labs/honcho、notoriouslab/browser-mcp-lite 之即時星數、授權與說明。"
tags:
  - agent-memory
  - mempalace
  - honcho
  - browser-mcp
  - security
status: done
cluster: 3
cluster_role: "本機記憶與瀏覽MCP"
short_title: "MemPalace與瀏覽MCP"
---

# LINE 舊筆記精選：本機記憶系統（MemPalace / Honcho / 三層記憶）與最小權限 browser-mcp-lite 評估

- **來源連結**：[`MemPalace/mempalace`](https://github.com/MemPalace/mempalace)（原 `milla-jovovich/mempalace`）｜ [`plastic-labs/honcho`](https://github.com/plastic-labs/honcho) ｜ [`notoriouslab/browser-mcp-lite`](https://github.com/notoriouslab/browser-mcp-lite) ｜ [Judy AI Lab 三層記憶架構](https://judyailab.com/posts/ai-team-memory-system-architecture/)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（整理 `2026-04-03`、`04-09`、`04-19` 相關條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點

- **官方倉庫即時核對（`2026-11-29`）**：
  | 專案 | 倉庫 | 授權 / 星數 | 核心定位與實查備註 |
  | :--- | :--- | :--- | :--- |
  | `MemPalace` | [`MemPalace/mempalace`](https://github.com/MemPalace/mempalace) | `MIT` / `60,753` stars | 已由個人帳號移轉至 `MemPalace` 組織；現行官方 README 明載原文儲存、`wings/rooms/drawers` 結構化語意檢索與可替換後端（預設 ChromaDB）及 LongMemEval 原始檢索 `96.6% R@5`（至於 AAAK 30× 壓縮與 ~120 tokens 載入則另屬社群轉述／歷史版本說法，適用版本與實作待查證） |
  | `Honcho` | [`plastic-labs/honcho`](https://github.com/plastic-labs/honcho) | `AGPL-3.0` / `8,326` stars | 自架本機記憶伺服器（官方文件支持背景推理、摘要、向量化儲存、自架與多 Agent 整合；特定配置未於節錄確認） |
  | `browser-mcp-lite` | [`notoriouslab/browser-mcp-lite`](https://github.com/notoriouslab/browser-mcp-lite) | `MIT` / `42` stars | 約 500 行 Chrome Extension MV3 + Token auth + accessibility tree；README 宣稱不要求 `cookies` 權限，但支援讀取登入後頁面與執行腳本（Cookie 實際可讀範圍與執行期隔離尚未驗證） |
  | `memory-lancedb-pro` | [`CortexReach/memory-lancedb-pro`](https://github.com/CortexReach/memory-lancedb-pro) | 無明確授權 / `4,448` stars | 實查描述為 OpenClaw 專用插件（`Enhanced LanceDB memory plugin for OpenClaw`），因已停用 OpenClaw 僅留存對照不採納 |
- **對分析的影響**：同時收錄了正面吹捧（MemPalace LongMemEval 100%）與同批筆記中架構師的冷靜反面意見（認為記憶宮殿將房間／抽屜硬套在記憶結構上「有些疊床架屋、繞了遠路」），避免盲從單一宣傳文。

---

## 1. 核心內容摘要（5W1H 初篩）

- **What（兩條路線：本機記憶架構 vs. 最小權限瀏覽器 MCP）**：
  1. **本機記憶三流派比較**：
     - **純檔案三層架構（Judy AI Lab）**：`Auto Memory`（被動累積）＋ `CLAUDE.md`（行為硬閘門）＋ `Memory Files`（主題式索引），無需常駐資料庫。
     - **結構化檢索與壓縮（MemPalace）**：現行官方 README 確認採用原文儲存、`wings/rooms/drawers` 空間分層結構化語意檢索與可替換後端（預設 ChromaDB），並載明 LongMemEval 原始檢索 `96.6% R@5`；至於社群轉述的「無雲端單一依賴、AAAK 壓縮至 ~120 tokens 載入、LongMemEval `100%`（500/500）、ConvoMem `92.9%`、LoCoMo `100%`」未附可核對版本、測試配置與指標定義（檢索召回率不等於回答正確率或載入量），另列為歷史版本／社群轉述待查，不作現行能力結論。
     - **背景提煉伺服器（Honcho）**：官方文件支持背景推理、摘要、向量化儲存、自架與多 Agent 整合；原 LINE 筆記轉述的「自動寫會議紀要」與特定 `ollama` 中文 embedding 配置於官方節錄中未獲確認，且維運成本比較屬評估推測、尚未實測。
  2. **最小權限真實瀏覽器 MCP（`browser-mcp-lite`）**：`browser-mcp-lite` 專案作者在其 README 中將自家 ~500 行 Chrome MV3 + Accessibility Tree 方案，與部分其他瀏覽器 MCP（其作者指稱要求 `debugger`/`history`/`<all_urls>` 且混淆程式碼、headless 看不到登入分頁或送第三方雲端解析）作對比——此比較來自該專案作者說法、限縮於其指涉對象，未逐一核對市面專案；另該工具雖宣稱不要求 `cookies` 權限，但仍具備登入頁面讀取與腳本執行能力，敏感頁面與執行期隔離風險尚未驗證。
- **How（架構對比）**：
  ```text
  純檔案 SSOT：CLAUDE.md + 主題 Markdown（零維運、git 可版控）
  MemPalace  ：原文儲存 + wings/rooms/drawers 結構化語意檢索（預設 ChromaDB；AAAK 壓縮另列歷史版本待查）
  Honcho     ：本機 API Server + 背景推理/摘要 + 向量庫（AGPL-3.0，維運與推論成本待評估）
  ```

---

## 2. CQR 深入論證檢驗

- **Claim**：社群轉述 MemPalace 透過 AAAK 壓縮在 LongMemEval / LoCoMo 達 100% 滿分且僅需 120 tokens 載入；Honcho 可作為多 Agent 共享大腦。
- **Evidence**：現行官方 README 僅確認原文儲存／語意檢索（預設 ChromaDB）與 LongMemEval 原始檢索 `96.6% R@5`；其餘 100% 與 120 tokens 屬社群轉述（缺版本與指標定義）。
- **Reasoning（局限與檢核點）**：
  - `100%` 基準分數與「30 倍無損壓縮（AAAK）」及 `120 tokens` 載入量須先確認所屬版本與原始碼實作（是否為特定歷史版本或不同指標），不可未讀原始碼即採信為現行能力。
  - `Honcho` 採 `AGPL-3.0` 授權且須常駐本地伺服與背景推論，與目前「輕量檔案 SSOT（`agent-assets`）」相比評估維運成本明顯較高（未實測）。
  - `browser-mcp-lite` 雖宣稱不要求 `cookies` 權限，但可讀取已登入真實 Chrome 分頁內容並提供腳本執行工具（保留登入態不等於直接讀取 Cookie，但 Cookie 實際可讀範圍與執行期隔離未驗證），採納前必須嚴格審計其實作與隔離邊界。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261129-04`**｜**[優先級：低]** 唯讀檢閱 `MemPalace/mempalace`（MIT）AAAK 壓縮機制與 `notoriouslab/browser-mcp-lite`（MIT）權限邊界，產出 `docs/mempalace-and-browser-mcp-lite-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\mempalace-and-browser-mcp-lite-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `MemPalace/mempalace` 指定版本／commit 的原始碼與基準測試腳本（先確認 AAAK 壓縮適用版本與實際檢索機制），釐清是否值得借鏡至 `agent-assets` / `ai-inbox` 索引層。
    2. 唯讀檢視 `notoriouslab/browser-mcp-lite` 的 Chrome MV3 `manifest.json` 權限、腳本執行能力與 Token 驗證實作，評估其與 `agent-safety-checks` 零信任原則的相容邊界。
  - **驗收標準（DoD）**：產出 `docs/mempalace-and-browser-mcp-lite-eval.md`，附上實際原始碼檢閱結論與明確「採納／不採納」建議（明註採納建議僅依靜態檢閱，不代表執行期權限隔離、資料流或安全性已驗證），且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：產出 docs/mempalace-and-browser-mcp-lite-eval.md（含 MemPalace f7f28547 與 browser-mcp-lite 2ba22cce manifest.json 實查及靜態不採納建議）；verify_inbox.py 通過
