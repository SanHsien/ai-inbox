---
id: "2026-12-05-kruk2-jasna-video-mosaic-restoration-eval"
title: "Kruk2/jasna《GPU 影片馬賽克修復與畫質增強工具》評估：AGPL-3.0、贊助商模型授權與歸檔決議"
source_url: "https://github.com/Kruk2/jasna"
source_platform: "GitHub"
author: "Kruk2"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-jasna"
status: archived
cluster: 2
cluster_role: "GPU影片修復工具"
short_title: "Jasna影片修復評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 0
source_review_note: "2026-12-05 已直連 GitHub API 核對 Kruk2/jasna（6,016 stars、533 forks、AGPL-3.0 授權、2026-12-05 更新）之 README.md 與根目錄結構（含 LICENSING.md、SUPPORTER_TERMS.md 與 RELEASE_SOURCES.md）。因屬特定馬賽克修復用途且高階模型須另購贊助許可證，與本機核心工作流無直接交集，歸檔備查不開待辦。"
tags:
  - video-restoration
  - gpu
  - agpl
  - basicvsr
  - cli
---

# Kruk2/jasna《GPU 影片馬賽克修復與畫質增強工具》評估：AGPL-3.0、贊助商模型授權與歸檔決議

- **來源連結**：[`Kruk2/jasna`](https://github.com/Kruk2/jasna)（`6,016` stars、`533` forks、**`AGPL-3.0` 授權**、最近更新 `2026-12-05`）
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（特定影片修復用途，非本機日常影音／Agent 管線需求，留存備查）

---

## 0. 一手核對重點（README 與授權結構）

- **核心功能**：專注影片與圖片馬賽克修復（僅重繪馬賽克區域），亦支援純升頻（1080p/1440p/4K）、去交錯、色彩 LUT 與 RTX 40/50 補幀，提供桌面 GUI、CLI 佇列及雲端 GPU（`docs/en/cloud.md`）執行指引。
- **雙層授權模式**：
  - 主程式採 `AGPL-3.0` 開源授權，內建免費模型 `BasicVSR++`。
  - 進階模型（`LTX` 影片修復、`SD 1.5` 靜態圖修復）須透過 Ko-fi／Unifans／指定管道取得贊助許可證碼（受 `SUPPORTER_TERMS.md` 約束）。
- **硬體與環境門檻**：需 NVIDIA GTX 16 / RTX 20 系列以上（Compute Capability `>= 7.5`，Windows 驅動 610+）或實驗性 AMD RX 6000+，且本地磁碟路徑不可含中文或非英文字元。

---

## 1. 歸檔結論

- 本機目前聚焦於程式化剪片（Remotion）、語音合成與多 Agent 自動化，並無馬賽克去碼修復需求；直接歸檔（`archived`）備查，不建立待辦任務。
