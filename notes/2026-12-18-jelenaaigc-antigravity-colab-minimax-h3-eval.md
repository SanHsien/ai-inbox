---
id: "2026-12-18-jelenaaigc-antigravity-colab-minimax-h3-eval"
title: "Jelena AIGC（@jelenaaigc）《Antigravity 串接 Colab 200 點跑 MiniMax H3 2 分鐘動畫》評估：定妝鎖定、自癒封裝與算力替代補充"
source_url: "https://www.threads.com/@jelenaaigc/post/DhA05qBD3jW"
source_urls:
  - "https://www.threads.com/share/FSil3HDB5"
  - "https://www.threads.com/@jelenaaigc/post/DhA05qBD3jW"
  - "https://www.threads.com/@houchiaokai/post/DhChpy7E5ov"
source_platform: "Threads (@jelenaaigc)"
author: "Jelena AIGC (@jelenaaigc)"
analyzed_at: "2026-12-18"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 15
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 15 則／平台顯示 18，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-18 透過未登入瀏覽器完整讀取主貼文（DhA05qBD3jW，2026-12-16 22:34 +08:00，1.0 萬瀏覽、93 讚、18 留言、123 分享）、示範影片封面與高關聯留言（含 @airo0215 獲作者按讚之工作台截圖與 @houchiaokai 子串）；受 Threads 登入牆限制未載入全部 18 則留言，無外部 GitHub 倉庫。"
status: archived
cluster: 2
cluster_role: "ColabH3小劇場"
short_title: "Antigravity串Colab跑H3"
tags:
  - antigravity
  - google-colab
  - google-ai-pro
  - minimax-h3
  - video-workflow
  - lora
  - threads
---

# Jelena AIGC（@jelenaaigc）《Antigravity 串接 Colab 200 點跑 MiniMax H3 2 分鐘動畫》評估：定妝鎖定、自癒封裝與算力替代補充

- **來源串文**：[Jelena AIGC Threads 主文（`DhA05qBD3jW`）](https://www.threads.com/@jelenaaigc/post/DhA05qBD3jW)（短網址 `https://www.threads.com/share/FSil3HDB5`，`2026-12-16 22:34 +08:00` 發表；`1.0 萬` 瀏覽、`93` 讚、`18` 則留言、`4` 轉發、`123` 分享）
- **分析日期**：`2026-12-18`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（無開源程式碼；Antigravity＋Colab 算力調度與 MiniMax H3 技術規格已由 [`docs/google-colab-cli-gpu-workflow.md`](../docs/google-colab-cli-gpu-workflow.md) 及既有筆記完整覆蓋，僅留存流程補充與社群參數經驗，不重複開單）
- **相關交叉參照**：
  - [`docs/google-colab-cli-gpu-workflow.md`](../docs/google-colab-cli-gpu-workflow.md)（Google Colab CLI／MCP 遙控開關機與計費管理規範）
  - [`notes/2026-11-15-minimax-h3-lora-colab-skill-eval.md`](2026-11-15-minimax-h3-lora-colab-skill-eval.md)（`MiniMax H3 + LoRA` 在 Colab 上的執行條件與技術邊界）
  - [`notes/2026-12-14-ian09270927-muse-colab-minimax-h3-video-eval.md`](2026-12-14-ian09270927-muse-colab-minimax-h3-video-eval.md)（Muse 遙控 Colab 跑 MiniMax H3 的算力消耗實測對照）

---

## 0. 貼文 3 步流程與留言區實務補充

作者利用 Google AI Pro 訂閱每月附贈的 `200` 點 Google Colab 雲端算力，於 Antigravity 內完成 `2` 分鐘 Q 版動畫短片，核心步驟如下：
1. **同帳號授權串接**：於 Antigravity 以同一付費 Gmail 登入並串接 Google Colab。
2. **定妝與提示詞前置鎖定**：先定好劇本，把人物設定與畫風鎖死並產出定妝圖與提示詞。
3. **雲端跑完即關機**：將 `MiniMax H3` 交由 Colab 雲端 GPU 運算，成果拉回本機後**立即關閉機器避免空轉扣點**。

### 留言區高價值實作補充
- **管線自癒＋批次不熱機重載（`@airo0215`，獲作者按讚）**：
  - 建議先派 Agent 盯著新管線跑通並完成錯誤自癒，確定穩定後再固化為 Skill 進行批次推論，可避免頻繁熱機重新載入模型權重。
  - 附圖展示自製 `MiniMax-H3 + LoRA` 出片工作台（零 ComfyUI、免掛 Google Drive、直連 Colab Pro G4/A100/L4），區分單鏡生成（`FL2VA`）、接尾幀延伸與多圖鎖定連拍（`Ref2VA`），並支援最愛 LoRA 組合暫存。
- **實景地圖整合（`@houchiaokai`，獲作者按讚）**：以 Muse 串接 Colab＋MiniMax H3 Skill，搭配腳本想法與 Google Maps 實景圖輔助生成場景連貫片段。
- **算力方案補充（未獨立核實費率）**：`@jaron` 提及 Google AI Plus 方案每月亦附 `80` CU；`@linche.taiwan` 宣傳台灣本地按秒計費 GPU（`GPUtw.ai`，RTX 5090 32GB NT\$27/h 起、PRO 6000 96GB 等，屬廠商廣告留言）。

---

## 1. 與現況對照結論

- **本庫已覆蓋完整工程路徑**：Colab 訂閱額度運用、CLI/MCP 開關機防空轉、`MiniMax H3` + `LoRA` 的模型細節均已記錄於既有 [`docs/google-colab-cli-gpu-workflow.md`](../docs/google-colab-cli-gpu-workflow.md) 與多篇同集群筆記；本案作為 Antigravity 實作範例歸檔留存。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 15 則／平台顯示 18，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：不影響原結論。
- 沒有新的實質資訊。
