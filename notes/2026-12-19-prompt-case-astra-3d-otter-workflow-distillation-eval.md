---
id: "2026-12-19-prompt-case-astra-3d-otter-workflow-distillation-eval"
title: "Prompt Case（@prompt_case）《OpenAI 6.3 Astra 3D 水獺教學影片→Codex 工作流蒸餾為 Agent Skill》評估：程式化 3D 資產管線與逆向復刻"
source_url: "https://www.threads.com/@prompt_case/post/Dg-b3yNjdnn"
source_urls:
  - "https://www.threads.com/share/BAB0yNws5Q"
  - "https://www.threads.com/@prompt_case/post/Dg-b3yNjdnn"
source_platform: "Threads (@prompt_case)"
author: "Prompt Case (@prompt_case)"
analyzed_at: "2026-12-19"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 4
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 4 則／平台顯示 2。先前紀錄：2026-12-19 透過未登入瀏覽器完整讀取主貼文（Dg-b3yNjdnn，2026-12-16 00:16 +08:00，7,514 瀏覽、190 讚、2 留言、129 分享）、影片關鍵字幕畫面及頂層留言；無外部 GitHub 倉庫或可下載 Skill，另 1 則子回覆受登入牆限制未渲染。"
status: archived
cluster: 2
cluster_role: "3D動畫工作流蒸餾"
short_title: "3D水獺工作流蒸餾Skill"
tags:
  - gpt-6-3-astra
  - codex
  - 3d-animation
  - workflow-distillation
  - agent-skill
  - threads
---

# Prompt Case（@prompt_case）《OpenAI 6.3 Astra 3D 水獺教學影片→Codex 工作流蒸餾為 Agent Skill》評估：程式化 3D 資產管線與逆向復刻

- **來源串文**：[Prompt Case Threads 主文（`Dg-b3yNjdnn`）](https://www.threads.com/@prompt_case/post/Dg-b3yNjdnn)（短網址 `https://www.threads.com/share/BAB0yNws5Q`，`2026-12-16 00:16 +08:00` 發表；`7,514` 瀏覽、`190` 讚、`2` 則留言、`19` 轉發、`129` 分享）
- **分析日期**：`2026-12-19`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（短片轉譯＋工作流蒸餾概念分享，無附帶程式碼或原始 OpenAI 教學連結；「影片逆向拆解為可復刻規格」已有 `rea-video` 專文覆蓋，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`](2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md)（`GPT 6.3 Astra` 先靜幀後程式化渲染動畫工作流）
  - [`notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md`](2026-12-05-robonuggets-rea-video-shot-forensics-eval.md)（`JuneYaooo/rea-video` 逐鏡頭逆向拆解與 `VIDEO.md` 復刻規格）

---

## 0. 核心內容與方法論拆解

貼文附帶一段由作者翻譯中文字幕的 OpenAI 示範影片（`How did ChatGPT create this otter?`，展示以 `Otter agent`、`practical.py`、`body.vertices.add` 等程式化幾何操作在 `96 frames / 24 fps` 產出 4 秒 3D 水獺動畫），並提出「**影片 → 工作流蒸餾為 Agent Skill**」的兩步用法：
1. **不直接照抄影片畫面**：教學影片展示的是最終結果，直接請模型「做一隻 3D 水獺」容易遺漏多輪資產生成與網格／材質迭代邏輯。
2. **用 Codex 蒸餾資產生成管線**：將教學影片（或逐鏡頭參數／關鍵幀）輸入 Codex，提取背後的拆解順序、模型／貼圖／動畫迭代步驟，封裝成可重複呼叫的 `SKILL.md` 管線。

---

## 1. 與現況對照結論

- **實務執行邊界**：若僅將高階宣傳短片直接丟給通用模型，缺少的實作細節（例如 Blender Python API 版本、著色器節點參數、rigging 權重與渲染採樣）仍會導致模型腦補；較穩健的落地路徑是先用 [`JuneYaooo/rea-video`](2026-12-05-robonuggets-rea-video-shot-forensics-eval.md) 類工具產出結構化鏡頭規格，再搭配可驗證渲染靜幀的 [`GPT 6.3 Astra` 動態工作室工作流](2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md) 進行閉環蒸餾。
- **無待辦事項**：貼文未附原始影片出處、專案程式碼或已編譯 Skill，列為方法論歸檔參考。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 4 則／平台顯示 2。
- 影響：不影響原結論。
- 沒有新的實質資訊。
