---
id: "2026-12-05-laeshaai-8-repos-long-video-to-shorts-eval"
title: "laeshaai《8 個 GitHub 工具長片轉短片技術棧》事實查核與評估：ClipsAI 停更與 LosslessCut 自動化限制、及活躍 CLI 元件選型"
source_url: "https://www.threads.com/@laeshaai/post/Dgi1eHnDQhc"
source_platform: "Threads / GitHub"
author: "laeshaai"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-videostack"
status: archived
cluster: 2
cluster_role: "長片轉短片工具棧核實"
short_title: "長片轉短片8工具核實"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 1
source_replies: 0
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@laeshaai/post/Dgi1eHnDQhc，計 66 讚、2 轉發、5,946 瀏覽；未展開登入留言區但無作者自回補充）並視覺判讀唯一附圖（GitHub Lists『long videos into shorts』截圖，8 個儲存庫）；同時直連 GitHub API 一手核對全部 8 個專案之最新 star 數、授權條款與最近維護日期。"
tags:
  - video-editing
  - shorts
  - yt-dlp
  - whisperx
  - pyscenedetect
  - auto-editor
  - ffmpeg
  - fact-check
---

# laeshaai《8 個 GitHub 工具長片轉短片技術棧》事實查核與評估：ClipsAI 停更與 LosslessCut 自動化限制、及活躍 CLI 元件選型

- **來源連結**：[laeshaai Threads 貼文（@laeshaai/post/Dgi1eHnDQhc）](https://www.threads.com/@laeshaai/post/Dgi1eHnDQhc)（短網址 `https://www.threads.com/share/BAXpMpc7C8`）
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - `code-as-video-studio`（已獨立移出本 repo 之程式化影音工作室專案）
  - [`tools/video_transcript.py`](../tools/video_transcript.py)（本庫既有 `yt-dlp` + `faster-whisper` 逐字稿工具）
  - [`notes/2026-11-29-agent-video-edit-and-design-md-eval.md`](./2026-11-29-agent-video-edit-and-design-md-eval.md)（`video-use` 自動剪輯管線對照）

---

## 0. 原始資料盤點（Threads 貼文、附圖與 8 個 GitHub 專案一手核對）

- **貼文正文**：宣稱用 Claude Code 將長影片轉成短片，列舉 8 個免費開源 GitHub 專案（`yt-dlp`、`WhisperX`、`ClipsAI`、`PySceneDetect`、`auto-editor`、`MediaPipe`、`FFmpeg`、`LosslessCut`），但未提供任何實際提示詞、Skill、膠水腳本或成品範例。
- **作者圖片（`1/1` 張，已視覺判讀）**：為 GitHub Stars Lists 頁面截圖（標題 `long videos into shorts`，副標 `8 repositories · my clipping stack`），逐一列出 8 個 repo 的一句話用途與當下星數。
- **GitHub API 一手實查（`2026-12-05`）**：

| 專案 | 圖中星數 | 實查星數 (`12-05`) | 授權 | 最近推送 | 實務狀態與核對結論 |
| :--- | :---: | :---: | :--- | :---: | :--- |
| [`yt-dlp/yt-dlp`](https://github.com/yt-dlp/yt-dlp) | `212.5k` | `213,039` | `Unlicense` | `2026-12-05` | 活躍，本庫已採用 |
| [`m-bain/whisperX`](https://github.com/m-bain/whisperX) | `26.4k` | `26,510` | `BSD-2-Clause` | `2026-11-21` | 活躍，本機已有 `faster-whisper` |
| [`ClipsAI/clipsai`](https://github.com/ClipsAI/clipsai) | `734` | `775` | `MIT` | **`2024-01-17`** | **近 3 年未更新，且與 WhisperX／MediaPipe 重複** |
| [`Breakthrough/PySceneDetect`](https://github.com/Breakthrough/PySceneDetect) | `5.7k` | `5,759` | `BSD-3-Clause` | `2026-12-05` | 活躍，CLI 可偵測鏡頭轉場邊界 |
| [`WyattBlue/auto-editor`](https://github.com/WyattBlue/auto-editor) | `6.3k` | `6,307` | `Unlicense` | `2026-12-05` | 活躍，CLI 可自動刪減靜音氣口 |
| [`google-ai-edge/mediapipe`](https://github.com/google-ai-edge/mediapipe) | `38k` | `38,033` | `Apache-2.0` | `2026-12-05` | 活躍，人臉偵測追焦用 |
| [`FFmpeg/FFmpeg`](https://github.com/FFmpeg/FFmpeg) | `68.8k` | `68,930` | `NOASSERTION` | `2026-12-05` | 活躍，核心底層編碼裁切，本機已採用 |
| [`mifi/lossless-cut`](https://github.com/mifi/lossless-cut) | `46.7k` | `46,738` | `GPL-2.0` | `2026-11-25` | 以桌面 GUI 為主，提供有限 CLI／HTTP API；可先無損粗剪再交由 FFmpeg 重編碼 |

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`laeshaai`（Threads 上專門整理「Claude Code + 8/16 個 GitHub 工具清單」的流量型帳號）。
- **What**：拼湊 8 個開源專案組成「下載 → 轉錄抓精華 → 切靜音與轉場 → 人臉追焦 9:16 裁切 → 剪輯匯出」的長片轉短片清單。
- **Why**：吸引開發者與創作者書籤收藏，展示免費開源組裝短片工作流的可能性。
- **How（貼文隱含管線 vs 實際工程拆解）**：

```text
貼文宣稱 8 件套：yt-dlp ─▶ WhisperX + ClipsAI ─▶ PySceneDetect + auto-editor ─▶ MediaPipe ─▶ FFmpeg + LosslessCut
                                 ▲                                                                   ▲
                         [重複且 2024 停更]                                              [GUI 為主，有有限自動化介面]

可行串接：原片 -> LosslessCut 無損粗剪 -> FFmpeg 裁切／燒錄字幕（重編碼） -> 短片
```

- **When & Where**：可作為快速索引「開源影音工具箱」的參考清單，但不能直接照單全裝。
- **Key Metrics / Numbers**：無實測速度、轉換率或膠水程式碼；`ClipsAI` 已停更近 3 年。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 維護者本機已有獨立專案 `code-as-video-studio`（已自 `ai-inbox` 移出），且本庫 `tools/video_transcript.py` 已實作 `yt-dlp` + `faster-whisper`，`FFmpeg` 亦為現成基礎建設。
- **真實工程落差（拆穿流量清單盲區）**：
  1. **`ClipsAI` 停更且冗餘**：`ClipsAI/clipsai` 自 `2024-01-17` 起未再推送，在 2026 年底極易遇到 Python／PyTorch／WhisperX 依賴衝突；既然已有 `WhisperX`（或 `faster-whisper`）產出帶時間戳逐字稿，直接讓 Claude Code 讀取 JSON 挑選精華片段更乾淨可控。
  2. **`LosslessCut` 自動化限制**：依 2026-12-13 審查所引[官方 v3.64.0 README](https://raw.githubusercontent.com/mifi/lossless-cut/v3.64.0/README.md) 與 [CLI 文件](https://losslesscut.app/docs/cli)，它以 Electron 桌面 GUI（`GPL-2.0`）為主，但提供有限 CLI／HTTP API，可控制既有程式實例；自動化仍須考慮桌面實例與對話框限制。本次修訂未查證端到端無人值守操作。可先無損粗剪，再由 `FFmpeg` 重編碼進行動態人臉裁切 9:16 或燒錄字幕，兩者並不矛盾。既有管線已有 FFmpeg，因此目前無新增桌面實例控制的需求，暫不引入；不是因為兩者不能串接。
  3. **真正值得留檔的兩個活躍 CLI 元件**：若未來 `code-as-video-studio` 需要補齊「長片自動切短片」的前處理階段，只需納入 **`Breakthrough/PySceneDetect`**（避免在鏡頭轉換瞬間硬切）與 **`WyattBlue/auto-editor`**（`Unlicense`、自動刪靜音空白提升節奏），其餘無須重複引進。
- **結論與處置**：
  - **不新增待辦任務（`status: archived`）**：屬於無實作程式碼的 GitHub Lists 拼盤貼文，且 `code-as-video-studio` 已獨立移出本 repo 維護；本筆記僅留存 8 項工具的真偽核對與可採納 CLI 備忘。
