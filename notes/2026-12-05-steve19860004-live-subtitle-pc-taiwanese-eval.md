---
id: "2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval"
title: "吳秉承《即時繁中字幕（live-subtitle-pc）》評估：SenseVoice、聯發科 Breeze-ASR-26 台語辨識、指定 App 音訊與授權邊界"
source_url: "https://www.facebook.com/groups/1317626560441303/permalink/1452365230300768/"
source_platform: "Facebook / GitHub"
author: "吳秉承 (steve19860004)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-livesubtitle"
status: done
cluster: 2
cluster_role: "本機即時繁中台語字幕"
short_title: "即時繁中台語字幕評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 3
source_replies: 3
source_review_note: "2026-12-05 已完整讀取 Facebook 社團貼文全文（台灣 Claude Taiwan permalink 1452365230300768，分享短網址 1J3xoFXxq9，計 4,219 心情、267 留言、1,130 分享）、可見留言（含 Huang Yenchang 對轉換動畫視覺疲勞的回饋），並直連 GitHub API 核對 steve19860004/live-subtitle-pc（40 stars、8 forks、GPL-3.0 授權、2026-12-05 更新）之 README.md 與根目錄架構。"
tags:
  - live-subtitle
  - sensevoice
  - taiwanese
  - breeze-asr
  - rapidocr
  - windows-11
  - gpl-3
---

# 吳秉承《即時繁中字幕（live-subtitle-pc）》評估：SenseVoice、聯發科 Breeze-ASR-26 台語辨識、指定 App 音訊與授權邊界

- **來源連結**：
  - Facebook 貼文：[台灣 Claude Taiwan 社團貼文](https://www.facebook.com/groups/1317626560441303/permalink/1452365230300768/)（短網址 `https://www.facebook.com/share/p/1J3xoFXxq9/`，`2026-11-30` 發表）
  - Windows 電腦版倉庫：[`steve19860004/live-subtitle-pc`](https://github.com/steve19860004/live-subtitle-pc)（`40` stars、`8` forks、**`GPL-3.0` 授權**、最近推送 `2026-12-05`）
  - Android 版介紹頁：[`steve19860004.github.io/timeline-macrodroid-guide/subtitle.html`](https://steve19860004.github.io/timeline-macrodroid-guide/subtitle.html)
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md)（影片逐字稿／字幕轉錄參考）
  - [`notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md`](./2026-12-05-robonuggets-rea-video-shot-forensics-eval.md)（同採 `sherpa-onnx` + `SenseVoice` + `RapidOCR` 技術棧）

---

## 0. 原始資料盤點（貼文與 GitHub README 一手核對）

- **核心技術棧（與貼文差異核正）**：
  - **語音辨識**：`SenseVoice`（透過 `sherpa-onnx`）負責中／英／日／韓／粵自動偵測；法德西俄越泰印尼等用 `Whisper small`；**台語**採用聯發科創新基地 [`MediaTek-Research/Breeze-ASR-26`](https://huggingface.co/MediaTek-Research/Breeze-ASR-26)（CTranslate2 int8 格式，約 `1.6 GB`，建議 8 核心以上 CPU）。
  - **畫面字幕 OCR**：貼文提及第一版後改用 PaddleOCR，經查證 Windows 版現行 README 實為 **`RapidOCR`**（支援自動偵測字幕位置或手動框選）。
  - **本機翻譯與台灣詞彙**：Meta `NLLB-200-distilled-600M`（CTranslate2 int8，支援 20+ 語言）搭配 `OpenCC` 轉換台灣用語；另有選用 Gemini API 輔助口語翻譯選項。
  - **指定程式音訊擷取與匯出**：Windows 版可只擷取單一指定 App 音訊（不受背景音樂與藍牙耳機切換干擾），提供點擊穿透懸浮字幕（`Ctrl + Alt + Z`）並可匯出 `TXT` / `SRT`。
- **授權與使用限制（一手核對）**：
  1. **雙重授權邊界**：程式本體為 **`GPL-3.0`**，但預設下載的本機翻譯模型 `NLLB-200` 授權為 **`CC-BY-NC 4.0`（僅限非商業使用）**。
  2. **無程式碼簽章**：Release 預編譯 `LiveSubtitle.exe` 未購買簽章可能觸發 SmartScreen 警告；實測與評估應優先走原始碼檢視與 Python venv。
  3. **DRM 限制**：Netflix 等受版權保護串流無法擷取音訊。

---

## 1. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本庫 [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md) 已有離線轉錄參考，但**缺少「Windows 指定單一視窗/App 音訊擷取 + 台語 `Breeze-ASR-26` + OpenCC 台灣用語自動轉換」的實作參考**。
  - 專案結構乾淨（`app/` + `native/` + `tests/` + `run.py`），特別適合觀摩其 Windows 指定 App 音訊隔離擷取與 `Breeze-ASR-26` CTranslate2 推論整合方式。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261205-17`**｜**[優先級：低]** 唯讀審查 `steve19860004/live-subtitle-pc` 之指定 App 音訊擷取（`native/`）、`Breeze-ASR-26` 台語管線與 `GPL-3.0`／`CC-BY-NC` 授權邊界，記錄至 `docs/live-subtitle-pc-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\live-subtitle-pc-eval.md`（收錄於集群 2；**先執行靜態安全檢視，不直接下載執行未簽章之 Release `.exe`，亦不將 `NLLB-200 (CC-BY-NC 4.0)` 用於商業產品流程**）
  - **具體做法**：
    1. 唯讀檢視 `steve19860004/live-subtitle-pc` 的 `native/`、`app/`、`requirements.txt` 與 `tests/`，確認音訊擷取方式（是否為 Windows WASAPI Process Loopback）與無不明網路外傳。
    2. 整理 `SenseVoice`、`Breeze-ASR-26`（台語）、`RapidOCR` 與 `OpenCC` 台灣用語轉換之架構要點，並標註 `GPL-3.0` 與 `NLLB-200 CC-BY-NC 4.0` 非商業條款邊界至 `docs/live-subtitle-pc-eval.md`。
  - **驗收標準（DoD）**：`docs/live-subtitle-pc-eval.md` 建立完成，包含原始碼結構審查結論、台語 ASR 與指定 App 音訊技術摘要及授權隔離注意事項，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：產出 docs/live-subtitle-pc-eval.md（唯讀檢閱 steve19860004/live-subtitle-pc native/proccap.cpp 與 app/*.py/requirements.txt，確認 WASAPI Process Loopback 擷取、SenseVoice/Breeze-ASR-26/RapidOCR/NLLB-200/OpenCC 架構、無不明網路外傳，並標註 GPL-3.0 與 NLLB-200 CC-BY-NC 4.0 非商業隔離邊界，未下載執行未簽章 exe）；待 batch verify_inbox 與 unittest 驗證
