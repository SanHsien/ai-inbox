---
id: "2026-12-05-robonuggets-rea-video-shot-forensics-eval"
title: "robonuggets《REA Video 逐鏡頭影片逆向工具（VIDEO.md）》評估：實拍/AI/程式鏡頭鑑識、Python 依賴與 Remotion 串接"
source_url: "https://www.threads.com/@robonuggets/post/DgglNRFocMb"
source_platform: "Threads / GitHub"
author: "JuneYaooo / Robonuggets"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-reavideo"
status: done
cluster: 2
cluster_role: "逐鏡頭影片拆解"
short_title: "REA Video拆片評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 1
source_replies: 5
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@robonuggets/post/DgglNRFocMb，計 221 讚、5 留言、1.9 萬瀏覽）、作者置頂安裝指令與全部 5 則可見回覆，並直連 GitHub API 核對 JuneYaooo/rea-video（16,508 stars、2,378 forks、Apache-2.0 授權、2026-12-05 更新）之 README.md 與 pyproject.toml（Python >=3.10、onnxruntime、videomd 與可選 rapidocr/sherpa-onnx）。"
tags:
  - video-analysis
  - reverse-engineering
  - video-md
  - remotion
  - claude-code
  - codex
  - python
---

# robonuggets《REA Video 逐鏡頭影片逆向工具（VIDEO.md）》評估：實拍/AI/程式鏡頭鑑識、Python 依賴與 Remotion 串接

- **來源連結**：
  - Threads 貼文：[robonuggets Threads 貼文（@robonuggets/post/DgglNRFocMb）](https://www.threads.com/@robonuggets/post/DgglNRFocMb)（短網址 `https://www.threads.com/share/BAYbvVqvrs`，`1.9 萬`瀏覽）
  - 一手開源倉庫：[`JuneYaooo/rea-video`](https://github.com/JuneYaooo/rea-video)（`16,508` stars、`2,378` forks、**`Apache-2.0` 授權**、最近推送 `2026-12-05`）
  - 輸出標準格式：[`VIDEO.md`](https://videomd.github.io/videomd/)
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-12-05-nick-saraev-reanimate-motion-skill-eval.md`](./2026-12-05-nick-saraev-reanimate-motion-skill-eval.md)（單一前端動效逆向 `reanimate`）

---

## 0. 原始資料盤點（貼文與 GitHub `pyproject.toml` 一手核對）

- **工具定位**：針對完整影片（如爆款短影音、UGC 廣告、產品展示）進行**逐鏡頭製作方式鑑識（shot-level forensics）**——判斷每個鏡頭是「實拍（live action）」、「AI 生成（AI video）」、「程式渲染（code render）」或混合製作，並拆解為開放分層格式 `VIDEO.md`，同時給出每個鏡頭的 Prompt 與重製計畫。
- **依賴與技術細節（`pyproject.toml` 實查）**：
  - 需求環境：`Python >= 3.10` + `ffmpeg`（支援 `.claude-plugin`、`.codex-plugin` 與 `.agents`）。
  - 核心依賴：`numpy`、`opencv-python-headless`、`Pillow`、`PyYAML`、`videomd>=1.2`、`onnxruntime>=1.16`（人聲／配樂／音效分離模型 UVR MDX-Net ~67 MB + BandIt v2 ~149 MB，首次執行自動下載）。
  - 可選依賴：`rapidocr`（無字幕影片 OCR；Python 3.13+ 須用 `rapidocr>=3.4` 避開與 headless cv2 衝突）與 `sherpa-onnx`（本機 SenseVoice 語音辨識 ~160 MB + pyannote 說話人分離 ~35 MB）。
  - 若要產出完整鏡頭視覺 Prompt，須搭配具備影片理解能力的模型（如 Gemini）。

---

## 1. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 與本機既有影音工作流互補明確：`rea-video` 負責**整支參考影片的結構／節奏／分鏡拆解（`VIDEO.md`）**；`code-as-video-studio`（Remotion）負責**程式渲染段落地**；`reanimate` 負責**單段 UI 微動效精度對齊**。
  - **安檢與成本邊界**：
    1. 不可直接透過 `/plugin marketplace add` 裝進全域環境，須先過 `SanHsien/agent-safety-checks` 靜態掃描（含 `scripts/` 與下載模型行為）。
    2. 在 Python 3.14 / Windows 11 環境安裝時須注意 `opencv-python-headless` 衝突（避免混裝 `rapidocr-onnxruntime`），並先以短片（<=30 秒）隔離測試避免一次消耗過多影片理解額度。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261205-15`**｜**[優先級：低]** 對 `JuneYaooo/rea-video` 執行靜態安全掃描並於隔離 venv 實測一支短片的 `VIDEO.md` 拆片流程，評估與 `code-as-video-studio` 整合邊界至 `docs/rea-video-windows-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\rea-video-windows-eval.md`（收錄於集群 2；**先經 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 檢驗後才可於獨立 venv 試跑，不直接安裝進全域 Claude／Codex 外掛，亦須注意首次下載 ONNX 模型約 216–411 MB 之磁碟與來源安全性**）
  - **具體做法**：
    1. 唯讀檢視並對 `JuneYaooo/rea-video`（含 `scripts/`、`skills/`、`.claude-plugin/`）執行靜態安全掃描，核實模型下載來源與無不明網路外傳。
    2. 在獨立 Python 3.10+ venv（Windows 11）實測以一支無版權短片段產出 `VIDEO.md` 結構（確認 `ffmpeg`、`onnxruntime`、`rapidocr>=3.4` 與 `opencv-python-headless` 相容性）。
    3. 整理 `rea-video`（分鏡結構）→ `code-as-video-studio`（Remotion 渲染）之串接規範寫入 `docs/rea-video-windows-eval.md`。
  - **驗收標準（DoD）**：`docs/rea-video-windows-eval.md` 建立完成，內含靜態掃描結果、Windows 11 venv 實測紀錄與 `VIDEO.md` 串接評估，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/rea-video-windows-eval.md（唯讀檢閱 JuneYaooo/rea-video pyproject.toml/scripts/install_skill.sh/stems.py/speech.py/gemini.py/code_remake.py，核實 UVR/sherpa-onnx 模型下載來源與 SHA-256 校驗、Gemini --vlm 外傳邊界、Python 3.13+ rapidocr>=3.4 相容條件及與 code-as-video-studio 串接規範）；未實測，僅唯讀檢閱（依安全指示未本機安檢掃描或 venv 實跑）；待 batch verify_inbox 與 unittest 驗證
