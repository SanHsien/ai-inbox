---
id: "2026-12-27-whiteboardyy-memo-memory-as-a-model-vs-rag-eval"
title: "MeMo（Memory as a Model）論文查證：「RAG 危險了」的說法與實測成本"
source_url: "https://www.threads.com/@whiteboardyy/post/DhVQogfj46C"
source_urls:
  - "https://www.threads.com/@whiteboardyy/post/DhVQogfj46C"
  - "https://www.threads.com/@whiteboardyy/post/DhVQqkejxmA"
  - "https://x.com/thesupermannx/status/2124755826967740620"
  - "https://arxiv.org/abs/2605.15156"
  - "https://github.com/arunv3rma/MeMo"
source_platform: "Threads / X / arXiv / GitHub"
author: "WhiteBoardy (@whiteboardyy)；論文第一作者 Ryan Wei Heng Quek"
analyzed_at: "2026-12-27"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
source_reviewed_at: "2026-12-27"
source_images: 1
source_replies: 17
source_review_note: "已讀主貼文、作者第 2 則、唯一一張圖、展開後的 17 則回覆（含作者第 2 則與 1 則被 Threads 隱藏的回覆）。頁面顯示 20 則，差額沒有顯示內容。X 原帖只讀到主文與前兩則回覆。論文讀 arXiv HTML v2 的摘要、第 5 節與附錄 B、C、G、H、O；沒有執行程式碼或重現實驗。"
tags:
  - agent-memory
  - rag
  - paper-review
  - fact-check
status: archived
cluster: 4
cluster_role: "參數化記憶論文"
short_title: "MeMo記憶模型與RAG"
---

# MeMo（Memory as a Model）論文查證：「RAG 危險了」的說法與實測成本

- **來源連結**：[Threads 貼文](https://www.threads.com/@whiteboardyy/post/DhVQogfj46C)｜[作者附的 X 原帖](https://x.com/thesupermannx/status/2124755826967740620)｜[論文 arXiv:2605.15156v2](https://arxiv.org/abs/2605.15156)｜[官方程式碼](https://github.com/arunv3rma/MeMo)
- **發布平台 / 作者**：`Threads` / `@whiteboardyy`（`2026-12-24`）
- **分析日期**：`2026-12-27`
- **當前狀態**：`⚪ 已歸檔 (Archived)`——不採用，沒有待辦

**結論**：MeMo 是認真的研究，但「RAG 危險了」說過頭。它適合很少變動、需要跨文件推理的大量資料；資料常更新、要附出處或要能刪除時，仍該用檢索。維護者的記憶庫屬於後者，所以不採用。

---

## 0. 原始資料盤點

- **作者圖片**：1 張文字圖卡，對比「RAG：文件存進向量資料庫，要用時再搜尋」與「MeMo：文件訓練成記憶模型，主模型拆題逐輪提問」。沒有數據。
- **作者留言補充**：第 2 則只附來源，指向 X 帳號 `@thesupermannx` 於 2026-11-23 的貼文。Threads 貼文大致是它的中文改寫，「贏過微調」的說法也來自那裡。
- **網友留言重點**：
  - 多數人反對「RAG 被淘汰」，認為兩者用途不同、會分工。
  - 有人指出記憶模型有容量上限、前期成本高；有人問資料怎麼更新，以及跟 LoRA／微調差在哪。
  - 最有用的一則提出兩個判斷條件：更新頻率、能否溯源與刪除。
- **對分析的影響**：上面的問題都拿去對照論文，答案在第 2 節。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：九位作者，單位包括新加坡國立大學、A\*STAR、Singapore-MIT Alliance（SMART）與 MIT。貼文只寫「MIT」，不完整。
- **What**：把新知識訓練進一個小的記憶模型（Memory model），主模型（Executive model）不改參數。程式碼為 MIT 授權。ICML 2026 頁面標示為 [workshop 海報](https://icml.cc/virtual/2026/74613)，不是主會議論文。
- **Why**：檢索容易受無關文件干擾，跨文件推理也弱；直接訓練主模型又貴、會忘記舊知識，閉源模型還不能訓練。
- **How**：

  ```text
  訓練：文件 -> 五步驟合成問答 -> 微調出記憶模型（每批資料各做一次）
  使用：問題 -> 主模型拆成小題 -> 多輪問記憶模型 -> 主模型整合答案
  ```

- **When & Where**：資料很少變動、問題需要串起多份長文件，而且有 GPU 可以訓練時。
- **Key Metrics**：見下表。記憶模型為 `Qwen2.5-14B-Instruct`，數字是正確率（%），取自論文 Table 2。

| 方法 | BrowseComp-Plus（Qwen／Gemini） | NarrativeQA（Qwen／Gemini） | MuSiQue（Qwen／Gemini） |
| :--- | :---: | :---: | :---: |
| HippoRAG2（圖譜式 RAG） | **56.11**／66.33 | 21.39／23.21 | 42.17／57.00 |
| MeMo | 54.22／**66.67** | **26.85**／**53.58** | **48.30**／**60.20** |
| 直接給正確文件（上限） | 79.67／88.33 | 51.42／60.41 | 62.83／73.00 |

Qwen 指 `Qwen2.5-32B-Instruct`，Gemini 指 `Gemini-3-Flash`，都是主模型。

---

## 2. CQR 深入論證檢驗

| 貼文說法 | 查證結果 |
| :--- | :--- |
| 三個測試都贏過 RAG | **不完全對**。六組比較贏五組；BrowseComp-Plus 配 Qwen 時輸給 HippoRAG2。配 Gemini 時只贏 0.34 個百分點，300 題約差 1 題，而且 Gemini 只跑一次。 |
| 贏過微調 | **論文沒有這項比較**。對照組是 BM25、NV-Embed-V2、HippoRAG2、Cartridges；沒有直接微調主模型的結果。 |
| 主模型不用動、閉源模型也能接 | **對**。論文用 Gemini-3-Flash 實測過。 |
| 不會學新忘舊 | **只對主模型成立**。記憶模型要加新資料時，合併法讓 NarrativeQA 從 26.85% 掉到 15.81%（Qwen）、53.58% 掉到 34.47%（Gemini）；要保住正確率就得整個重訓。 |
| 資料再多，推理成本也不漲 | **對，但只講了一半**。成本移到訓練：BrowseComp-Plus 的 3,541 份文件，合成資料約 240、訓練約 180 個 H200 GPU 小時。作者也承認固定大小的模型應有容量上限。 |

- **跟 LoRA 的關係**：LoRA 是訓練方法，MeMo 是「另外訓練一個模型來問」的架構，兩者可以併用。論文試過用 LoRA 訓練記憶模型，14B 在 BrowseComp-Plus 為 48.78%，低於完整微調的 54.22%。
- **溯源與刪除**：論文自己寫明 MeMo 可能讓資訊來源更難追查；沒有提出刪除單一文件的方法。
- **其他限制**：MeMo 的數字取自表現最好的訓練輪次，可能偏樂觀；評分由 `Gemini-2.5-Flash-Lite` 判定。論文 v2 內文寫 MuSiQue 配 Gemini 為 58.70%，表格寫 60.20%；內文自己算的增幅（11.90）與表格相符，本篇採表格數字。

---

## 3. 啟發與適用性評估

- **對應現有系統**：維護者的跨 Agent 記憶是 Markdown 檔加 QMD 本機檢索，相關比較見 [MemPalace 與 Honcho 評估](2026-11-29-local-agent-memory-mempalace-honcho-eval.md)。
- **值得採納的部分**：選型時先問「多久更新一次」「要不要附出處或刪除」，兩題有一題答「要」，就先用檢索。
- **不適用的部分**：記憶每天都在改，每次更新都要重訓或承受正確率下降；回答要能指回原檔；也沒有必要為約九百份小文件準備訓練用 GPU。
- **重新評估的條件**：出現能低成本增量更新、又能指出來源的版本，或維護者有一批固定不變的大型資料要做跨文件問答。

---

## 4. 拆解待辦事項（Action Items）

無。現有檢索已符合需求，照 AGENTS.md「低優先或純閱讀直接歸檔」處理，不為了湊數開任務。
