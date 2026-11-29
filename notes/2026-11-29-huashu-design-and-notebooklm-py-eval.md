---
id: "2026-11-29-huashu-design-and-notebooklm-py-eval"
title: "LINE 舊筆記精選：Huashu Design（HTML 原生設計 Skill）與 notebooklm-py（非官方 NotebookLM API）評估"
source_url: "https://github.com/alchaincyf/huashu-design"
source_platform: "LINE 歷史筆記 / GitHub / Blog"
author: "社群分享（alchaincyf / teng-lin / 電腦王阿達 / pcrookie）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-11-29"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "來源為使用者 2026-06-06 LINE 歷史筆記；已透過 GitHub API 核對 alchaincyf/huashu-design 與 teng-lin/notebooklm-py 即時星數、授權與說明，並查證電腦王阿達 #639936 與 pcrookie 導覽文主題。"
tags:
  - huashu-design
  - notebooklm-py
  - generative-ui
  - slides
  - agent-skill
status: archived
cluster: 2
cluster_role: "設計Skill與API"
short_title: "Huashu與notebooklm"
---

# LINE 舊筆記精選：Huashu Design（HTML 原生設計 Skill）與 notebooklm-py（非官方 NotebookLM API）評估

- **來源連結**：[`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) ｜ [電腦王阿達：Huashu Design 介紹](https://www.kocpc.com.tw/archives/639936) ｜ [`teng-lin/notebooklm-py`](https://github.com/teng-lin/notebooklm-py) ｜ [pcrookie：`notebooklm-py` 指南](https://pcrookie.com/notebooklm-py-ai-agent-guide/)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（整理 `2026-06-06` 兩則條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`⚪ 已封存 (Archived)`

---

## 0. 原始資料盤點

- **官方倉庫即時核對（`2026-11-29`）**：
  | 專案 | 倉庫 | 授權 / 星數 | 核心定位與風險備註 |
  | :--- | :--- | :--- | :--- |
  | `Huashu Design` | [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | `MIT` / `31,214` stars | `SKILL.md` 標示 `3.5.0`（README 節錄已有 `3.5`；原 LINE 筆記寫 `3.4`）：以 Skill 指引協調 Python／Node 腳本、瀏覽器與簡報匯出工具及選用雲端能力，內建 **92 種帶樣張風格庫**與「品牌資產協議（Brand Asset Protocol）」，產出網頁／App 原型、可編輯 PPTX、MP4/GIF（品牌素材個別使用條款尚未查核，不憑 MIT 推論可任意再利用） |
  | `notebooklm-py` | [`teng-lin/notebooklm-py`](https://github.com/teng-lin/notebooklm-py) | `MIT` / `20,427` stars | 非官方 Google Gemini Notebook（NotebookLM）Python API、CLI 與 Agent Skill，支援自動化生成簡報、測驗與音訊；屬非官方未公開 Google API，預設 Web 路徑仰賴瀏覽器 Cookie／Session（官方 README 亦另列 Android bearer 驗證），存在認證與上游變動失效風險 |

---

## 1. 核心內容摘要（5W1H 初篩）

- **1. `Huashu Design`（`SKILL.md` 標示 `3.5.0`，MIT，以 Skill 指引協調腳本、素材與匯出工具）**：
  - 由花叔（`alchaincyf`）打造的終端原生設計方案（`2026-11-29` 檢閱節錄之 `SKILL.md` 標示 `3.5.0`；原社群轉述「Claude Design 發布後 4 天內打造」因缺兩端發布紀錄已移除時間斷言）。
  - 核心工作流：「六個候選挑三個方向」＋「92 種帶樣張風格庫」＋「Brand Asset Protocol（自動抓取視覺規範與色票；品牌標誌／截圖等素材個別授權尚未查核）」＋「該是圖的地方放真圖」，產出 HTML 原型、可編輯 PPTX 與動畫（依賴 Python／Node 腳本、瀏覽器與匯出工具及選用雲端能力；輸出品質與相容性未實測）。
- **2. `teng-lin/notebooklm-py`（高關注但須嚴守憑證邊界）**：
  - 透過 Python / CLI 操控 Google NotebookLM（Gemini Notebook），突破網頁版手動操作限制；但因其為**非官方未公開 Google API**，預設 Web 路徑仰賴瀏覽器登入 Cookie／Session 驗證（另提供 Android bearer 驗證路徑），觸及本機「不讀瀏覽器 Cookie、謹慎控管帳號風險」安全紅線，**不建議直接安裝於主力 Google 帳號環境**。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `C:\GitHub\ai-inbox\tools\render_artifact_html.py`、`SanHsien/code-as-video-studio` 與 `generative_ui`：`Huashu Design` 的「92 風格樣張庫＋品牌資產協議＋六選三方向收斂」對提升 HTML／簡報視覺交付品質具備直接參考價值。
- **採納判斷**：
  - **`huashu-design`**：值得開立**唯讀檢閱**任務（先過 `verify_agent_skill_pack_safety.py` 掃描，不直接安裝）。
  - **`notebooklm-py`**：因屬非官方逆向介面且涉帳號／Cookie 風險，僅記錄備查、不建議安裝。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261129-06`**｜**[優先級：中]** 唯讀檢閱 `alchaincyf/huashu-design`（MIT，31.2k stars）之 `SKILL.md`、Brand Asset Protocol 與風格樣張架構，產出 `docs/huashu-design-eval.md`
  - **狀態**：⚪ 不做（已併入 T-20261129-03 統一唯讀檢閱並產出 docs/video-use-and-design-md-eval.md）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\huashu-design-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `alchaincyf/huashu-design`（註明檢閱版本／commit）的核心 `SKILL.md`、腳本／瀏覽器／匯出依賴、Brand Asset Protocol 規格與可編輯 PPTX／動畫輸出管線，並**必做** `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>` 靜態掃描（不執行安裝腳本）。
    2. 評估可萃取至本機 `render_artifact_html.py` 或 `code-as-video-studio` 的設計規格與風格選型流程，並記錄品牌素材來源與個別使用條款（區分文件宣稱、原始碼確認與實測結果）。
  - **驗收標準（DoD）**：產出 `docs/huashu-design-eval.md`，附上檢閱版本與檔案清單、安全掃描結果（含工具、版本／提交、範圍、未掃描項目與人工檢閱結論，明註靜態掃描不代表安全保證）、品牌素材使用條款紀錄與採納建議，且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：
  - **實作紀錄 / 證據**：
