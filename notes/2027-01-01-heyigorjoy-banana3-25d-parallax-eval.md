---
id: "2027-01-01-heyigorjoy-banana3-25d-parallax-eval"
title: "banana3-25d-parallax：單圖拆層 RGBA、原像素移植與多平面 2.5D 視差影片管線評估"
source_url: "https://www.threads.com/@heyigorjoy/post/DhnyyRqhhhw"
source_platform: "Threads (@heyigorjoy) / GitHub"
author: "@heyigorjoy 轉介 / @maobao_ai (maobao-ai)"
analyzed_at: "2027-01-01"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 2
cluster_role: "2.5D視差拆層管線"
short_title: "banana3-25d-parallax評估"
source_review: partial
source_review_note: "主貼文、作者自串連結與全部 4 則留言皆已完整讀取（4/4）；附帶 19.7s 影片僅抽樣檢視關鍵影格，未轉寫音軌。核心倉庫 maobao-ai/banana3-25d-parallax 之 README_en.md、SKILL.md、requirements.txt、init_task.py、verify_layers.py、render_25d_parallax.py（關鍵函式）與 LICENSE 皆已實讀核對。"
source_reviewed_at: "2027-01-01"
source_images: 1
source_replies: 4
tags:
  - 25d-parallax
  - nano-banana-3
  - opencv
  - ffmpeg
  - ssim
  - antigravity-skill
  - threads
---

# banana3-25d-parallax：單圖拆層 RGBA、原像素移植與多平面 2.5D 視差影片管線評估

- **來源貼文**：[Threads `@heyigorjoy`](https://www.threads.com/@heyigorjoy/post/DhnyyRqhhhw)（原始分享短鏈：`https://www.threads.com/share/G_wDxVXwq`）
- **核心開源 Repo**：[maobao-ai/banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax)（MIT，建於 `2026-12-09`，最近推送 `2026-12-15`，2027-01-01 查為 `1,461` stars / `145` forks / `0` open issues）
- **姊妹倉庫**：[maobao-ai/banana3-3d-poster](https://github.com/maobao-ai/banana3-3d-poster)（MIT，`242` stars，最近推送 `2026-12-15`）
- **分析日期**：`2027-01-01`
- **當前狀態**：`🗄️ 已歸檔（純技術架構與實作方法參考，未安裝至本機、不開新 repo、不新增待辦）`
- **相關筆記**：[GPT-6.3 Astra 三文與 3D-PPT](2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md)

## 結論

工程設計紮實：**以多平面 RGBA Homography 投影取代單眼深度圖網格變形**，並以「ECC 對齊 + 統一色調鎖定 + 僅前景貼回原像素 + 定量 SSIM/熱點驅動單層重抽」解決生成式拆層常見的偏移、色偏與臉部重繪失真。限制在於**強依賴 Antigravity 內建 `image-generator`（Nano Banana 3）**，且僅適合靜態插畫／海報微運鏡。

---

## 0. 原始資料盤點

- **主貼文與作者自串**（`2026-12-31`，`7,168` 瀏覽／`129` 讚／`4` 留言／`90` 分享）：介紹這個免費 Antigravity Skill 能用 Nano Banana 3 把單張圖拆成 3–6 層並自動補洞運鏡；自串 `Dhny2zLiI0C` 附 `github.com/maobao-ai/banana3-25d-parallax`。
- **附帶影片（1 段，`1280×720`，`19.71s`，含音軌）**：浮水印 `@maobao_ai`；關鍵影格展示魔女騎掃帚插畫拆為 `L1`–`L4+` 真透明圖層、補洞零破洞提示，以及最終 60fps 視差運鏡對比。
- **網友留言（全部 4/4 則可見）**：
  - `@rogerjone` 指出髮絲與細物件邊緣是視差拆層最容易翻車的地方（未見作者回覆）。
  - `@bigggtech` 肯定「3–6 層是合理上限，超過後每像素補洞都會在運鏡中穿幫」，作者回 `100%`。
- **對分析的影響**：直接檢視 `verify_layers.py` 確認髮絲仍依賴模型輸出的 alpha 遮罩，原像素移植僅鎖定不遮擋實心內部 RGB。

---

## 1. 核心管線與架構（5W1H）

- **Who / What**：`@maobao_ai` 開源的 MIT 授權 Agent Skill，依賴僅 `pillow`、`numpy`、`opencv-python` 與系統 `ffmpeg`。
- **Why**：解決單眼深度網格變形造成邊緣橡皮拉伸，以及生成式拆層造成座標微偏、曝光漂移與主體細節走樣。
- **How**：

```text
單張平面圖
  |
  v
init_task.py ──> 建 ./25d-tasks/YYYYMMDD_HHMMSS/ + 自動裁切純色外框 -> original_clean.png
  |
  v
視覺深度拆層 (3–6 層動態規劃; 存 prompts.md / prompts.json)
  |  * 呼叫 Antigravity 內建 Nano Banana 3 (image-generator), 每批上限 3 併發
  |  * L1 = 不透明補洞背景；L2..LN = 原生 4 通道 RGBA 前景/中景層
  v
verify_layers.py (QA + 像素級保真修復)
  |  * ECC 次像素對齊 (Translation -> 覆蓋率 >= 8% 時加受限 Affine)
  |  * Uniform Tone Lock (L1..LN 統一增益/偏移, 避免視差露出補洞接縫)
  |  * Original Pixel Grafting (僅 L2..LN 實心不遮擋區貼回原圖 RGB, 保留 AI 柔邊 alpha)
  |  * 產出 SSIM/PSNR/MAE、4× diff heatmap、1:1 crops (FAIL/WARN 單層重抽上限 2 次)
  v
render_25d_parallax.py (OpenCV 3D 針孔多平面投影 + FFmpeg H.264 60fps)
  |  * 6 運鏡預設: figure8_loop / aerial_roll / push_in / pull_out / pan_drift / dolly_zoom
  |  * 選配 Bezier 飛行曲線 + dissolve_loop_frac / ping_pong + 1/4 解析度發光粒子
  v
output/parallax_25d_60fps.mp4 + qa/qa_video_keyframes.png
```

- **Key Metrics / Numbers（來源：官方 `README_en.md` 自測數據，未獨立復現）**：
  - 主體保真度（5 層動漫場景）：SSIM `0.8100 → 0.9685`、MAE `12.58 → 1.76`（整體 SSIM `0.8312 → 0.9316`）。
  - 人工 `+6px / -4px` 偏移壓力測試：ECC 校正 `-5.93px / +3.81px`，NCC `0.7878 → 0.9965`。
  - 算圖效能（`1080×1920@60fps`，`8.0s` / `480` 幀，8 workers + `uint8` warp + 1/4 解析度 glow）：`168.82s → 26.79s`（`6.3×`）。

---

## 2. 啟發、限制與資安檢視

- **值得借鑑的工程模式**：
  - **背景與前景差異化修復**：`L1` 背景刻意只做色調對齊、不硬貼原圖 RGB，防止前景移除輪廓變成殘影；僅 `L2..LN` 不遮擋實心區貼回原像素。
  - **定量 QA 驅動局部重試**：先存 `layers_raw/`、計算 `verdict` 與誤差熱點 `bbox_norm`，只重跑單一壞層（上限 2 次），而非整組重做。
  - **多進程防 CPU 爭搶**：worker 內設 `cv2.setNumThreads(1)`；`ffmpeg` 以參數陣列呼叫 `subprocess.Popen`，無 `shell=True`。
- **限制與注意事項**：
  - 腳本本身不含模型權重或獨立 API client，脫離 Antigravity 需自行依 `prompts.md` 產出 RGBA 圖層。
  - 不適用於對口型、角色表演或 360° 大幅轉視角。
  - 髮絲／細物件邊緣仍受限於拆層模型的 alpha 品質；若未來欲安裝至本機，須先通過 SkillSpector 與 `verify_agent_skill_pack_safety.py`。

---

## 3. 待辦事項

無（純架構與方法參考，設為 `status: archived`）。
