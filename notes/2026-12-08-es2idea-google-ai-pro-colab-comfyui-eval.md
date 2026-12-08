---
id: "2026-12-08-es2idea-google-ai-pro-colab-comfyui-eval"
title: "徐享《Google AI Pro 每月 200 個 Colab 運算單元 × ComfyUI × AI Agent》評估：CU 費率試算、Colab CLI 與斷點續跑架構"
source_url: "https://blog.es2idea.com/posts/google-ai-pro-colab-comfyui/"
source_urls:
  - "https://blog.es2idea.com/posts/google-ai-pro-colab-comfyui/"
  - "https://github.com/googlecolab/google-colab-cli"
  - "https://github.com/jouyang4/AgenticColab"
  - "https://developers.googleblog.com/introducing-the-google-colab-cli/"
source_platform: "es2idea Blog (徐享)"
author: "徐享（享哥）"
analyzed_at: "2026-12-08"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-08"
source_images: 0
source_replies: 0
source_review_note: "2026-12-08 透過瀏覽器完整讀取全文（7,928 字元、12 章節含 FAQ、無登入牆與留言區、正文無內嵌插圖），並透過 gh api 查證 googlecolab/google-colab-cli（Apache-2.0、4,219 stars、pushed_at 2026-12-08）與 jouyang4/AgenticColab（MIT、6 stars）。因本庫已有 Colab GPU 調配待辦與 ComfyUI ZIT V7 稽核筆記，本篇作為 CU 費率、AI-Studio 斷點續跑目錄規範與批次 Prompt 範本歸檔留存，不重複開立待辦。"
status: archived
cluster: 3
cluster_role: "Colab批次管線"
short_title: "200 CU ComfyUI管線指南"
tags:
  - google-colab
  - google-colab-cli
  - google-ai-pro
  - comfyui
  - agentic-colab
  - checkpoint-resume
---

# 徐享《Google AI Pro 每月 200 個 Colab 運算單元 × ComfyUI × AI Agent》評估：CU 費率試算、Colab CLI 與斷點續跑架構

- **來源文章**：[徐享｜Google AI Pro 每月 200 個 Colab 運算單元怎麼用？用 ComfyUI × AI Agent 打造一人影音工廠](https://blog.es2idea.com/posts/google-ai-pro-colab-comfyui/)（`2026-12-04` 發表）
- **核心上游與參照**：
  - [`googlecolab/google-colab-cli`](https://github.com/googlecolab/google-colab-cli)（`Apache-2.0`、`4,219 stars`、`2026-12-08` 仍有提交；`2026-06-05` 官方發布）
  - [`jouyang4/AgenticColab`](https://github.com/jouyang4/AgenticColab)（`MIT`、`6 stars`；第三方量測之 GPU CU 費率與生命週期參考）
  - [`Comfy-Org/ComfyUI`](https://github.com/Comfy-Org/ComfyUI)
- **分析日期**：`2026-12-08`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（完整策略與操作範本歸檔，不重複開立待辦）
- **相關交叉參照**：
  - [`2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md`](2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md)（Antigravity × `google-colab-cli` GPU 調配待辦）
  - [`2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md`](2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md)（`ComfyUI-ZIT-V7-Colab` 實碼安全稽核）
  - [`2026-12-08-digiknow-colab-cloud-gpu-ai-video-eval.md`](2026-12-08-digiknow-colab-cloud-gpu-ai-video-eval.md)（Colab 雲端 GPU 長片實測與驗收清單）

---

## 0. 原始資料盤點（CU 試算、Colab CLI 指令與斷點續跑架構）

- **Google AI Pro 權益與 `200 CU` 費率試算（採 `AgenticColab` 第三方參考費率）**：
  - `T4`（`16 GB`）：`1.07 CU/hr` → `~187 hr`（程式測試、去背、SD 1.5）
  - `L4`（`24 GB`）：`1.54 CU/hr` → `~130 hr`（主力批次生圖、Z-Image Turbo、量化模型；按 80% 有效時間與 60s/張試算約 `6,234 張`）
  - `A100 40GB`：`5.30 CU/hr` → `~38 hr`｜`A100 80GB`：`6.77 CU/hr` → `~30 hr`｜`G4 96GB`（RTX PRO 6000 Blackwell）：`8.90 CU/hr` → `~22 hr`
  - 限制：Google One **免費試用期間不含** `200 CU`；與 Colab Pro/Pro+ 疊加時合併餘額；付費不保證指定 GPU 必有空位或長時不回收。
- **`google-colab-cli` 標準指令流**：
  - 安裝：`uv tool install google-colab-cli`
  - 生命週期：`colab usage` → `colab new -s media --gpu L4` → `colab status -s media` → `colab drivemount -s media` → `colab exec -s media -f generate.py` → `colab download -s media /content/result.png ./result.png` → `colab stop -s media` → `colab sessions`
- **固定程式 vs. AI Agent 分工原則**：
  - GPU 查詢、任務佇列、ComfyUI `127.0.0.1` 本機 API 呼叫、檔案同步交給 **Python / Shell / SQLite 確定性程式碼**；AI Agent 僅負責機型選擇、例外處理與角色一致性品檢（避免浪費 Agent token）。
- **防回收斷點續跑與 `AI-Studio/` Drive 目錄規範**：
  - 暫存檔留執行階段本機磁碟，以**固定任務 ID**比對已寫入且同步至 Drive 的成果與進度後才標記完成（回收重開從下一張續跑）。
  - Drive 建議結構：`AI-Studio/{bootstrap, workflows, models, manifests, assets, jobs, checkpoints, output/{images,videos,audio}, reports, logs}`。
  - **必須同時保存原始 PNG（內含工作流 metadata）＋ 工作流 JSON ＋ `manifests/` 模型來源清單**，避免社群平台壓縮洗掉參數，並支援無縫遷移至本機、RunningHub 或 RunPod。
- **預算分配與 Agent 提示詞範本**：
  - 建議配比：批次生圖 `50%`（100 CU）、影片／升頻 `25%`（50 CU）、LoRA 訓練 `15%`（30 CU）、測試預備 `10%`（20 CU）；另附 5 段式（環境檢查→算力部署→10 張試跑→預算止損續跑→交付釋放）Agent Prompt 範本。

---

## 1. 對現有系統的啟發與歸檔決議

- **高度互補本庫既有 Colab 路線**：本篇提供的 `CU` 費率估算公式、確定性排程 vs. Agent 監督分工、`AI-Studio/` 斷點續跑目錄樹及「原始 PNG + JSON + `manifests/`」保存規範，可直接作為 [`2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md`](2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md) 與 [`2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md`](2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md) 之參考基準，歸檔留存不另開重複待辦。
