---
id: "2026-11-15-audio-first-greenscreen-ai-commercial-pipeline"
title: "免剪輯軟體 17 秒 AI 商業廣告管線：Audio-First 節奏表、綠幕角色解耦與 FFmpeg Chroma Key 合成評估"
source_url: "N/A"
source_platform: "Social / Threads"
author: "匿名社群分享"
analyzed_at: "2026-11-15"
analyzed_by: "antigravity"
status: done
cluster: 2
cluster_role: "綠幕合成廣告管線"
short_title: "Audio-First綠幕廣告管線"
source_review: unavailable
source_reviewed_at: 2026-11-17
source_review_note: "建檔時只有轉貼的貼文文字，沒有原始貼文連結、作者與平台，無法開啟原貼查看 17 秒成品影片、圖片與留言"
tags:
  - ai-video
  - audio-first
  - chroma-key
  - ffmpeg
  - elevenlabs
  - remotion
written_by: "legacy/unknown@pre-review; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
---

# 免剪輯軟體 17 秒 AI 商業廣告管線：Audio-First 節奏表、綠幕角色解耦與 FFmpeg Chroma Key 合成評估

- **來源連結**：`N/A`（社群貼文分享「不開傳統剪輯軟體，由 Claude Opus 5.5 擔任導演編排並合成 17 秒商業廣告」）
- **發布平台 / 作者**：`社群平台` / `匿名作者`
- **分析日期**：`2026-11-15`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-18-awesome-opus5-5-videos-prompt-zoo.md`](./2026-10-18-awesome-opus5-5-videos-prompt-zoo.md)（Remotion / 程式化影片生成）
  - [`notes/2026-10-24-ai-influencer-ig-story-chatgpt-heygen-elevenlabs.md`](./2026-10-24-ai-influencer-ig-story-chatgpt-heygen-elevenlabs.md)（數位人與 ElevenLabs 配音工作流）
  - [`notes/2026-11-30-hao0321-editkin-social-post-integration-eval.md`](./2026-11-30-hao0321-editkin-social-post-integration-eval.md)（Windows 本機 AI 剪輯工具）

---

## 0. 原始資料盤點

> 2026-11-17 重審。本篇 `source_url` 為 N/A：建檔時拿到的是轉貼的貼文文字，沒有原始貼文連結、作者帳號或平台。依 AGENTS.md 第 3 節，不人肉搜尋轉貼來源。

- **作者圖片**：看不到。貼文主題是一支 17 秒的廣告成品，但成品影片、綠幕分鏡圖、節奏表截圖都沒看到——也就是說，這條管線「做出來長什麼樣、去背邊緣乾不乾淨、對嘴準不準」完全沒有畫面可以檢驗。
- **作者留言補充**：看不到。作者是否在留言放了提示詞、FFmpeg 指令或成本，無從得知。
- **網友留言重點**：看不到。沒有其他人的實測回報或質疑可用來對照。
- **對分析的影響**：沒有新資料，內容不改。5W1H 已註明模型名稱、版本與能力都是貼文宣稱；這裡再補一點：成品品質同樣是未見過的宣稱。本篇已完成的任務是依文字描述在本機重做「Audio-First 節奏表＋綠幕合成」這兩個技巧，其驗收依據是本機產出，不依賴原貼成品，所以任務狀態不受影響。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who / What（管線角色分工，以下模型名稱、版本與能力都是貼文宣稱，未逐一驗證）**：
  - **導演／時間軸／合成工程師**：Claude Opus 5.5（撰寫腳本、精算秒數分鏡表、逐張生成綠幕圖提示詞，最後寫程式做 Chroma Key 去背與多軌合成）。
  - **Audio-First 配音層**：ElevenLabs v4（先出音檔，支援如 `[tired, sighing]` 語氣標籤控制情緒與停頓）。
  - **綠幕角色生成層**：GPT Image（純綠幕分鏡底圖）$\rightarrow$ Kling AI Avatar 2.0（吃音檔直接對嘴）／Hailuo 2.3（生成動作鏡頭）。
  - **配樂層**：Pixabay Music。
  - **採用限制**：Kling 是[快手](https://ir.kuaishou.com/news-releases/news-release-details/kuaishou-kling-ai-integrates-deepseek-lowering-entry-barrier-ai?mobile=1)的產品、Hailuo 是 [MiniMax](https://github.com/minimax-official/MiniMax) 的產品，都是中國服務，而且整條管線要多個付費訂閱；維護者不照這條管線執行，只取 Audio-First 與圖層解耦這兩個本機做得到的技巧。
- **Why（為解決什麼核心痛點）**：
  - 傳統 AI 影片模型若直接生「人物＋真實產品 UI＋中文字幕」，容易文字亂碼、UI 變形、時間節奏失控。
  - 若先做畫面再配音，常發生「畫面秒數固定但旁白唸不完」的對齊地獄。
- **How（核心運作流程）**：

```text
1. [Script & Audio-First] ElevenLabs v4 先產配音音檔 ─▶ 量測精確毫秒時間軸 (Timing Sheet)
                                                               │
2. [Decoupled Green-Screen] GPT Image 生成純綠幕分鏡圖 ────────┼─▶ Kling Avatar 2.0 (對嘴) / Hailuo 2.3 (動作)
                                                               │
3. [Code-Driven Compositing] Claude 產出 FFmpeg / Remotion 腳本 ─▶ Chroma Key 去背 + 真實產品圖/UI + 字幕 + Pixabay 配樂混流
```

- **When & Where（適用時機與場景）**：15–30 秒短影音廣告、產品功能展示片、App／SaaS 社群投放素材（需精準 UI 與中文字幕疊加時）。
- **Key Metrics / Numbers**：貼文宣稱成品為 17 秒商業短片，全程未開 Premiere / CapCut 手動剪輯，改由程式時間軸對齊音軌。原影片、素材、逐字稿與工程檔都沒有提供，未查證。

---

## 2. 啟發與技術坑點評估

- **值得直接採納的設計哲學**：
  1. **Audio-First（先聲後畫）時間軸定錨**：以語音音檔的實際時長（搭配 ASR／Whisper 時間戳或 ElevenLabs alignment）反推每個鏡頭的幀數與轉場點，能大幅減少音畫不同步；但時間軸還會受 fps、取樣率、編碼與 offset 影響，要實測，不能說完全消除。
  2. **「綠幕表演層」與「UI／字幕／排版層」徹底解耦**：讓影片生成模型只做它最擅長的人物表情與肢體，所有品牌字體、真實產品截圖、動態數據與價格卡全交給確定性的程式合成（FFmpeg / Remotion / HyperFrames），疊上去的文字就不經過生成模型，不會亂碼。
- **實務落地時必踩的 3 個坑（貼文未提的工程細節）**：
  1. **AI 綠幕的 Green Spill（綠色溢色）與動態邊緣雜訊**：AI 生成的綠幕光線常不均勻、髮絲與衣物邊緣帶有綠色反光，若只寫最陽春的 FFmpeg `chromakey=green:0.1:0.2`，成品會有明顯綠邊與閃爍；腳本要加入 `despill` 去溢色、Alpha 通道輕微侵蝕羽化與色彩匹配（[FFmpeg 官方濾鏡文件](https://ffmpeg.org/ffmpeg-filters.html)有 `chromakey`、`despill`、`sidechaincompress`）。
  2. **授權邊界**：貼文提到用免費版 ElevenLabs v4 試水溫，但依 [ElevenLabs 現行定價頁](https://elevenlabs.io/pricing)，**商用授權列在付費方案**，接案或商業廣告正式輸出須切換至付費授權方案，Pixabay 音樂亦須確認單曲授權標記。
  3. **跨平台多模型工具成本**：單支 17 秒短片串了 4–5 個付費訂閱／點數平台，較適合已有訂閱的個人創作者；若要規模化接案，應透過標準化 Python/Node 合成管線把「剪輯／Chroma Key／字幕壓制」自動化，降低人工操作時間。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261115-11`**｜**[優先級：低]** 在 video-autopilot-kit 以合成素材實作本機 Audio-First 綠幕合成切片，驗證時長、畫面與音量
  - **目標範圍**：`SanHsien/video-autopilot-kit`；預定新增 `src/audio_first_compositor.py`、`tests/test_audio_first_compositor.py`、`docs/audio-first-compositor-validation.md`。認領時先依該 repo 結構確認名稱，若需改路徑須先揭露。
  - **具體做法**：先確認現有合成模組是否可重用，僅補最小缺口。輸入本機配音、綠幕與背景素材，以實際音訊時長建立時間軸；濾鏡參數包含 chromakey、despill 與 BGM ducking。以本機產生的色塊、測試音與已授權字型驗證，不呼叫 ElevenLabs／Kling／Hailuo，不增加付費或第三方安裝。
  - **驗收標準（DoD）**：固定 fps，ffprobe 顯示輸出時長與目標音訊相差不超過一格；同時具有預期的影音 stream、解析度與可解碼格式。對合成圖的已知前景／背景取樣建立容差檢查，BGM ducking 用固定測試音驗證旁白區間相對非旁白區間至少降低 6 dB。錯誤輸入明確失敗且不覆寫原檔。上述報告保存命令、版本、結果、素材來源與限制；合成影片留 repo 外，不將真實影音或帳號資料提交。執行目標 repo 相關測試及必要 gate，缺 ffmpeg／隔離或依賴時標未完成，不偷偷安裝。只推 `SanHsien/video-autopilot-kit`。
  - **完成日期**：2026-11-15
  - **實作紀錄 / 證據**：完成（2026-11-15，SanHsien/video-autopilot-kit main f3d335f、4484386，CI 綠）：src/audio_first_compositor.py＋23 項測試＋docs/audio-first-compositor-validation.md。ffmpeg 9.0.2 實測：時長差 0.61 格、h264＋aac 可完整解碼、前景 (252,0,0)、背景 (0,0,254)、ducking 28.87 dB；帶 alpha 的綠幕會拒絕；despill 與 duck_ratio 有測試守住；不覆寫輸出。只用本機合成素材，不呼叫雲端服務。Codex 初稿在沙盒內無法執行 ffmpeg，改由 Fable 完成實測；Fable 獨立複審通過，建議項另修。
