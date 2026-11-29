---
id: "2026-11-29-huashu-design-and-notebooklm-py-eval"
title: "LINE 舊筆記精選：Huashu Design（HTML 原生設計 Skill）與 notebooklm-py（非官方 NotebookLM API）評估"
source_url: "https://github.com/alchaincyf/huashu-design"
source_platform: "LINE 歷史筆記 / GitHub / Blog"
author: "社群分享（alchaincyf / teng-lin / 電腦王阿達 / pcrookie）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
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
  | `Huashu Design` | [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | `MIT` / `31,214` stars | `Huashu Design 3.4`：HTML-native 設計 Skill（支援 Claude Code / Codex / Cursor），內建 **92 種帶樣張風格庫**與「品牌資產協議（Brand Asset Protocol）」，一句話產出網頁／App 原型、可編輯 PPTX、MP4 動畫與資訊圖 |
  | `notebooklm-py` | [`teng-lin/notebooklm-py`](https://github.com/teng-lin/notebooklm-py) | `MIT` / `20,427` stars | 非官方 Google Gemini Notebook（NotebookLM）Python API、CLI 與 Agent Skill，支援自動化生成簡報、測驗與 Podcast；屬非官方逆向介面，存在認證 Cookie 風險與上游介面變動失效風險 |

---

## 1. 核心內容摘要（5W1H 初篩）

- **1. `Huashu Design 3.4`（高價值、MIT、純 Skill 架構）**：
  - 緣起於 Claude Design 發布後 4 天內由花叔（`alchaincyf`）打造的終端原生替代方案，現已迭代至 `3.4`（`31.2k` stars）。
  - 核心工作流：「六個候選挑三個方向」＋「92 種帶樣張風格庫」＋「Brand Asset Protocol（自動抓取視覺規範與色票）」＋「該是圖的地方放真圖」，產出可交付之 HTML 原型、可編輯 PPTX 與動畫。
- **2. `teng-lin/notebooklm-py`（高關注但須嚴守憑證邊界）**：
  - 透過 Python / CLI 操控 Google NotebookLM（Gemini Notebook），突破網頁版手動操作限制；但因其為**非官方 API**，通常仰賴瀏覽器登入 Cookie／Session 驗證，直接觸及本機「不讀瀏覽器 Cookie、謹慎控管帳號風險」安全紅線，**不建議直接安裝於主力 Google 帳號環境**。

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
    1. 唯讀檢視 `alchaincyf/huashu-design` 的核心 `SKILL.md`、Brand Asset Protocol 規格與可編輯 PPTX／動畫輸出管線（必要時以 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>` 掃描，不執行安裝腳本）。
    2. 評估可萃取至本機 `render_artifact_html.py` 或 `code-as-video-studio` 的設計規格與風格選型流程。
  - **驗收標準（DoD）**：產出 `docs/huashu-design-eval.md`，附上檢閱檔案清單、安全掃描結果與採納建議，且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：
  - **實作紀錄 / 證據**：
