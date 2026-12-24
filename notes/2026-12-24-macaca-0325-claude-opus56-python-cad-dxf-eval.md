---
id: "2026-12-24-macaca-0325-claude-opus56-python-cad-dxf-eval"
title: "Macaca Liu（@macaca_0325）《Claude Opus 5.6 用 Python 生成 CAD 別墅圖》評估：繞過 GUI 的檔案層路線與建築簽證現實邊界"
source_url: "https://www.threads.com/@macaca_0325/post/DhUXUMSDCMF"
source_urls:
  - "https://www.threads.com/@macaca_0325/post/DhUXUMSDCMF"
source_platform: "Threads"
author: "Macaca Liu (@macaca_0325)"
analyzed_at: "2026-12-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
source_reviewed_at: "2026-12-24"
source_images: 1
source_replies: 21
source_review_note: "2026-12-24 透過未登入瀏覽器讀取主貼文（DhUXUMSDCMF，2026-12-24 12:47 UTC+8，16 萬瀏覽／2,155 讚／127 留言／1,880 分享）、置頂作者回覆、30 秒 AutoCAD 錄影與登入牆前可見 21 則留言；無外部連結、原始碼或 GitHub 倉庫可供查核。"
status: archived
cluster: 2
cluster_role: "程式生CAD圖評估"
short_title: "Opus5.6程式生DXF建築圖"
tags:
  - claude-opus-5-6
  - cad
  - dxf
  - python
  - file-format-generation
  - threads
---

# Macaca Liu（`@macaca_0325`）《Claude Opus 5.6 用 Python 生成 CAD 別墅圖》評估

- **來源貼文**：[Threads `@macaca_0325`（`DhUXUMSDCMF`）](https://www.threads.com/@macaca_0325/post/DhUXUMSDCMF)（`2026-12-24 12:47 UTC+8`，`16 萬` 瀏覽／`2,155` 讚／`127` 留言／`116` 轉發／`1,880` 分享）
- **分析日期**：`2026-12-24`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（無開源倉庫或可驗證原始案源，`$25` Token 成本與 `13,747` 物件數屬未驗證轉述；保留「繞過 GUI 直接操作開放檔案格式」技術路線與工程責任邊界，不另開待辦）

---

## 0. 技術路線核對（影片實見指令）

- **轉述內容**：稱用 `Claude Opus 5.6`（約 `$25` Token）未開啟 CAD GUI，直接寫 Python 產出 `13,747` 個 CAD 物件、6 張圖紙（平面／屋頂／立面／剖面／門窗表），並另寫程式對照 `2021` 美國住宅規範（IRC）執行 `1,479` 項檢查。
- **影片實見細節**：30 秒 AutoCAD 深色模式錄影可見指令列執行 `PLINE`、`PASTECLIP`、`MTEXT`、`SCRIPT`（載入 `SHEETS.scr`）與開啟 `...4-800.dxf`，分頁含 `Model`、`A-101`～`A-103`、`A-201`、`A-301`、`A-302`。
- **本質拆解**：正如留言 `@yuru19917` 與 `@meta.ai` 指出，**`DXF` 與 `.scr` 均為純文字格式**（Python 如 `ezdxf` 可直接生成），並非 AI 學會操作 GUI；真正具遷移價值的模式是**「繞過 GUI、直接對開放純文字／結構化格式生成檔案＋搭配程式化規則檢查」**。

---

## 1. 社群留言關鍵反例與現實邊界

1. **法律責任與簽證不可替代**：`@trenddiary.h`（94 讚）直指瓶頸不在畫 6 張圖，而在**「誰敢在執照圖上蓋技師章扛刑責」**。
2. **自由發揮 Demo ≠ 真實客戶約束**：`@burnout12603`（77 讚）指出滿足客戶具體限制與「隨便生一棟概念圖」難度完全不同；`@dinopa0079` 提醒繪圖僅佔專案約 15–20%，多數時間耗在業主溝通與工地協調。
3. **結構安全與真實性保留**：留言質疑無建築師審核之漏水／倒塌風險（`@twsoriano`）、木造二樓柱位合理性（`@luke_chuang2`），以及影片是否全由 Claude 直接產出（`@albert.chang.9233`）；本貼文亦無附原始案源連結。

---

## 2. 歸檔決議

- **維持 `archived`**：屬於典型「**Code-as-Artifact（以程式產出開放檔案格式＋規則檢查器）**」案例，可對應本機其他非 GUI 生成任務（如 Markdown / SVG / HTML / JSON / 試算表）；未經專業審核與法規簽證前不得用於實務施工或對外保證。
