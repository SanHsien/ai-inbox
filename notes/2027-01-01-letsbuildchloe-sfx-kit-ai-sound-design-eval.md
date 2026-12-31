---
id: "2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval"
title: "SFX Kit：320 個 CC0 音效與 AI 可讀的對點資料，讓程式做影片時知道聲音何時放、放多大聲"
source_url: "https://www.threads.com/@letsbuildchloe/post/Dhiwyl2mHhP"
source_platform: "Threads (@letsbuildchloe) / GitHub"
author: "@letsbuildchloe 轉介 / Wyzowl"
analyzed_at: "2027-01-01"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
source_review_note: "貼文標示 7 則回覆，平台只顯示 4 則並標示其餘無法顯示；10 張圖已全部看完。"
source_reviewed_at: "2027-01-01"
source_images: 10
source_replies: 4
status: pending
cluster: 2
cluster_role: "AI影片音效對點"
short_title: "SFX Kit音效庫"
tags:
  - sfx-kit
  - sound-design
  - video-editing
  - cc0
  - code-as-video
  - threads
---

# SFX Kit：320 個 CC0 音效與 AI 可讀的對點資料，讓程式做影片時知道聲音何時放、放多大聲

- **來源貼文**：[Threads `@letsbuildchloe`](https://www.threads.com/@letsbuildchloe/post/Dhiwyl2mHhP)（10 張圖）
- **音效庫**：[`wyzowl/sfx-kit`](https://github.com/wyzowl/sfx-kit)
- **分析日期**：2027-01-01
- **當前狀態**：`🔴 未做 (Pending)`
- **相關筆記**：[影片剪輯技能與工具清單](2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md)

## 結論

**值得採用，優先度中。** 它不只是 320 個聲音檔。每個音效都附有用途、不適合的情境、對點時間與建議音量，AI 不必靠猜。

最有用的是一條簡單規則：

```text
音效開始時間 = 畫面動作時間 - 音效的對點時間
例：動作在 5.0 秒，音效重點在第 0.1 秒 --> 從 4.9 秒開始播放
```

如果直接把音效開頭放在 5.0 秒，聽起來就會慢半拍。

---

## 0. 原始資料盤點

- **作者圖片**：10 張介紹圖，包括分類、資料欄位、對點算法、支援工具、提示詞與授權。
- **作者留言補充**：無。
- **網友留言重點**：一人認為關鍵在清楚的命名；其餘是感謝與一般感想，沒有實測。
- **對分析的影響**：網友提到的命名只是其中一部分，真正有用的是對點與音量資料。

---

## 1. 查證結果

| 貼文說法 | 查證結果（2027-01-01） |
| --- | --- |
| 320 個音效、28 類 | 正確，`sounds.json` 有 320 筆 |
| 可商用、不必標示來源 | 正確，授權為 CC0 1.0 |
| 有對點與音量資料 | 正確。例如 `whoosh-fast-hard` 的對點是 0.092 秒，配旁白時建議降低 4 dB |
| 每個都是原創 | 官方說全部以程式合成，沒有使用錄音或其他音效庫，並由人試聽；本篇無法獨立證明 |

檔案為 48 kHz、24-bit WAV，合計約 67 MB。repo 有 1,142 星，最後更新為 2026-10-20。本篇只讀文件與資料，沒有下載音檔或試聽。

---

## 2. 對既有專案的用處

| 專案 | 現況 | 可以補上的部分 |
| --- | --- | --- |
| [`code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio) | 規範要求音效對齊拍點 | 補上「扣掉對點時間」的算法 |
| [`video-autopilot-kit`](https://github.com/SanHsien/video-autopilot-kit) | 已能自行合成五種基本音效 | 種類不夠時再選用，不必取代現有功能 |

**注意**：

- 音效不是越多越好。旁白優先，每個音效都要對應明確的畫面動作。
- 不把 67 MB 音檔放進 repo，只記錄來源，需要時再下載。
- AI 能照資料安排，不代表成品一定好聽，最後仍要由人試聽。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20270101-01`**｜**[優先級：中]** 在程式化影片規範加入音效對點與音量規則
  - **目標範圍**：`C:\GitHub\code-as-video-studio` 的 `docs/cinetic-motion-dictionary.md` 與 `templates/video-studio-harness.md`；不新增 repo
  - **具體做法**：
    1. 寫入「開始時間 = 動作時間 − 對點時間」，並附 60 FPS 換算例子。算出負數時，要延後動作或換用較短的音效。
    2. 要求音效清單列出：畫面動作、檔名、對點時間、開始時間、有旁白時的音量。
    3. 規定沒有對應動作就不放音效，避免整支影片塞滿特效聲。
    4. 將 SFX Kit 列為選用來源，註明 CC0、出處與致謝；不提交音檔。
  - **驗收標準（DoD）**：
    1. 用一支 10 秒的虛構分鏡算出至少 3 個音效的開始時間，數字可由公式重算。
    2. 其中一例涵蓋開始時間小於 0 的處理方式。
    3. repo 既有測試通過，且沒有新增音訊檔。
