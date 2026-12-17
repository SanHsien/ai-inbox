---
id: 2026-10-31-nvidia-nemotron-3-5-transcribe-prompt-guided-asr
title: "NVIDIA Nemotron 3.5 Transcribe 開源語音大模型解構：30B-A4B MoE 架構、提示詞導向 ASR、8 人搶話分離與端到端音訊問答實戰"
source_url: "https://www.threads.com/share/BAaSbRIvmR/"
source_platform: "Threads (@it.oppa.twhk) / Hugging Face (nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)"
author: "it.oppa.twhk (@it.oppa.twhk) / NVIDIA Applied Research"
analyzed_at: 2026-10-31
analyzed_by: "Antigravity"
written_by: "codex/gpt-6.2-sol@01a2819b-b529-7e82-83ba-9f53498acf9c"
revised_at: 2026-12-17
status: done
cluster: "3"
cluster_role: "語音轉錄與生成式媒體"
short_title: "NVIDIA Nemotron 3.5語音轉錄大模型"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 3
source_replies: 11
tags:
  - nvidia
  - nemotron
  - nemotron-transcribe
  - speech-language-model
  - asr
  - mixture-of-experts
  - mamba-2
  - speaker-diarization
  - whisper-alternative
  - audio-qa
---

# NVIDIA Nemotron 3.5 Transcribe 開源語音大模型解構：30B-A4B MoE 架構、提示詞導向 ASR、8 人搶話分離與端到端音訊問答實戰

- **來源連結**：[Threads 原文分享 (@it.oppa.twhk)](https://www.threads.com/share/BAaSbRIvmR/) ｜ [貼文永久網址](https://www.threads.com/@it.oppa.twhk/post/DfE-QUGCNJ1) ｜ [Hugging Face 官方開源模型庫 (nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) ｜ [NVIDIA NeMo 語音框架文檔](https://docs.nvidia.com/nemo-framework/)
- **核心作者**：it.oppa.twhk（@it.oppa.twhk，軟體架構與 AI 實戰創作者）／ NVIDIA 語音與多模態 AI 研究團隊
- **分析主題**：解構 NVIDIA 正式於 Hugging Face 商用開源釋出的震撼性語音多模態大模型——**Nemotron 3.5 Transcribe（`NVIDIA-Nemotron-3.5-Transcribe-30B-A4B`）**。深入剖析其如何徹底顛覆傳統 OpenAI Whisper 固化、死板的 Sequence-to-Sequence 轉錄範式，採用 **34B 混合專家（MoE）架構（僅激活 4.3B 參數）**，結合 Mamba-2 狀態空間模型與 Transformer 注意力機制，實現 65,536 超長上下文（支援單次輸入 1 小時音訊）、首創提示詞導向轉錄（Prompt-Guided ASR）、8 人重疊爭辯發言分離（Overlapping Speaker Diarization + Word-Level Timestamps）、專有名詞實體引導（Contextual Biasing）以及端到端免轉文字直接音訊問答（Direct Audio QA）。
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md`](./2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md)（VoiceStudio 本地語音合成與聲音克隆管線：TTS 與 ASR 的雙向多模態協同）
  - [`notes/2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline.md`](./2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline.md)（海外一手副業案例與影音情報萃取管線：會議長音訊情報化）
  - [`2026-10-28-motion-design-agent-harness-opus-55.md`](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-28-motion-design-agent-harness-opus-55.md)（Remotion / WebGL 動效與音訊精確字級對齊）
  - [`notes/2026-10-21-0x-alpha-glm-5-3-flash-1m-context.md`](./2026-10-21-0x-alpha-glm-5-3-flash-1m-context.md)（超長上下文處理與非同步模型調度矩陣）

---

## 0. 原始資料盤點

> 2026-11-16 重審：Threads 主文、3 張輪播圖與留言區都看過。
> 2026-11-17 登入補讀：登入後用「最新」排序捲到底、點開「顯示回覆」，並逐一打開有子回覆的留言頁面，平台可顯示的回覆共 11 則，全部讀完。計數器現在顯示 14 則，頁尾標示「部分新增回覆無法顯示」，多出的 3 則登入也讀不到。

- **作者圖片**：3 張輪播資訊圖，是主文四個亮點的圖像版，沒有實測數據或官方圖表：
  - 圖 1：封面，標語「告別死板 Whisper」，副標寫提示詞轉錄、8 人搶話分離、僅 4.3B 激活。
  - 圖 2：「三大核心殺手鐧」——提示詞導向轉錄、8 人搶話分離加字級時間戳（寫支援 40 種語言、最長處理 1 小時音訊）、4.3B 激活加音訊直接問答。
  - 圖 3：「傳統 Whisper 困境」對比「Nemotron 3.5 Transcribe 時代」的口號式對照，加一句問讀者最常轉錄什麼。
- **作者留言補充**：作者回覆 @anzs1152 的質疑時承認貼文沒把場景講清楚：這個模型解決的是「會議後錄音」這類離線轉錄的痛點，即時串流方面 Whisper 仍是好工具，並說會改進用詞。
- **網友留言重點**：平台可顯示的 11 則（含作者 3 則）：
  - @anzs1152 反駁「告別 Whisper」的說法：這個模型不能串流，只能一段音訊進、一段文字出；語言只有 40 種，Whisper 有 80 種以上且不限長度；並質疑貼文作者沒有實際用過。
  - @franky_tzuyang：原始 BF16 權重約 67 GB，本機要跑得有相當的硬體預算。
  - @anguslou.hk：模型規模跟 Whisper 不是同一個量級（意思是不該直接相比）。
  - @westwong.ca 兩則與作者一則只是寒暄；@martinlee8202 是收藏用留言。
  - 2026-11-17 補讀到 @franky_tzuyang 那則底下的 3 則子回覆：本人一句自嘲、@tinawang_7986 一句感嘆檔案很大、作者一句附和。沒有新的技術資訊。
  - 沒有任何人回報實測結果。
- **對分析的影響**：
  1. **「取代 Whisper」的框架要收斂**：留言指出、作者也承認，這是離線模型，不能即時串流。原筆記第 1、3 節把它寫成全面勝過 Whisper，已在兩節加註。這與 [`docs/nvidia-nemotron-transcribe-pipeline-spec.md`](../docs/nvidia-nemotron-transcribe-pipeline-spec.md) 對照模型卡後的結論一致（離線非串流、不適合即時聽寫）。
  2. **2026-12-17 補正八人支援依據**：[官方技術報告第 37 頁](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=37) 明載最多支援 8 位說話人，不能因模型卡缺少說明便否定支援；這不等於八人同時搶話都能精確辨識。第 3 節的優劣比較未經本 repo 實測。規格文件的舊否定說法仍待整合者於另行授權範圍修正。
  3. **硬體門檻比原筆記寫的高**：留言提到 BF16 權重約 67 GB，與規格文件查到的 62.9 GiB（67.5 GB）相符；規格文件另記載模型卡的硬體表在消費級顯卡只列 RTX 5090 搭配 NVFP4。原筆記寫「RTX 4090／5090 可流暢運行」已改掉。維護者的 RTX 3060 跑不動。
  4. 語言數：貼文與留言都說 40 種，少於 Whisper，原筆記的對比表沒有列這一項劣勢，已在加註裡補上。
  5. 2026-11-17 登入補讀多讀到 3 則，都是閒聊，沒有實測回報或新的反駁，上面四點不變。
  - 已完成任務 `T-20261031-34` 的產出檔以模型卡為準，結論與留言區的反駁方向相同，本次重審與登入補讀都沒有發現需要更正之處。

---

## 1. 核心內容摘要：ASR 範式轉移——從「死板轉錄」到「語音語言大模型（SALM）」

在過去數年間，OpenAI Whisper 奠定了現代開源語音辨識（ASR）的標準，但工程實務中存在長期難以根治的結構性痛點（以下對比是貼文的說法；留言區有人反駁，見第 0 節）：

```text
【傳統 Whisper / WhisperX 管線瓶頸】
  1. 固化的 Seq2Seq 輸出：無法透過 Prompt 要求模型修除口吃贅字、調整語氣或按 Markdown 表格輸出。
  2. 多人搶話時崩潰：依賴外部 PyAnnote 做二度切割，遇多方同時爭吵搶話時，說話人時間戳記錯亂。
  3. 生僻實體高誤辨：醫學術語、最新代碼庫名、特定商業品牌因發音相近頻繁翻車（幻覺填詞）。
  4. 兩階段延遲：音訊 -> 完整逐字稿 (ASR) -> 交給文字 LLM 總結 (LLM)；音訊情緒與語氣細節遺失。

===================================================================================

【NVIDIA Nemotron 3.5 Transcribe 突破點：整合式 Speech-Language Model】
+---------------------------------------------------------------------------------+
| 1. 首創提示詞導向 (Prompt-Guided ASR): 自然語言直接控制「純逐字稿」、「洗稿去贅字」或「決策摘要」|
| 2. 說話人辨識最多支援 8 人；重疊發言的準確度須實測，不保證多人同秒皆能精確標註 speaker ID |
| 3. 實體偏置注入 (Contextual Entity Biasing): 提示詞可注入術語詞表，生僻專有名詞 WER 暴跌      |
| 4. 端到端音訊直接問答 (Direct Audio QA): 繞過逐字稿，直接就錄音聲調、情緒與核心結論提問       |
| 5. 30B-A4B MoE 架構 (Nemotron Lightning): 參數量 34B，但每 Token 僅激活 4.3B 參數，兼具大容量與高吞吐 |
+---------------------------------------------------------------------------------+
```

---

## 2. 系統架構與 MoE 聲學推論機制（Model Architecture）

Nemotron 3.5 Transcribe 採用統一的語音-語言音訊模型（Speech-Language Audio Model, SALM）架構：

```text
[輸入音訊 (WAV / FLAC, 最長 1 小時)] + [自然語言提示詞 (Prompt / Contextual Entity)]
                     │
                     ▼
+-------------------------------------------------------------------------+
|                  多模態輸入前處理層 (Multimodal Inputs)                  |
|   ~800M Transformer/Conformer Speech Encoder (16kHz 音訊特徵提取)        |
|   + 65,536-Token 上下文；可提交最長 1 小時錄音，內部仍分塊編碼             |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|           語言主幹模型：Nemotron 3.5 Lightning (MoE 架構)               |
|      - 混合狀態空間與注意力機制 (Hybrid Mamba-2 SSM + Transformer)       |
|      - 語言主幹約 31.6B / 3.5B 活躍；整體約 34B / 4.3B 活躍            |
|      - 支援三種量化精度發布：BF16、FP8 與 NVFP4                         |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                    多任務統一解碼輸出 (Unified Outputs)                  |
|  * 40 種語言自動辨識 (ASR) & 跨語言翻譯 (Speech Translation)              |
|  * 最多 8 位說話人標註與字級時間戳；非重疊辨識準確度保證                 |
|  * 端到端語音內容問答 (Direct Audio Summarization & Question-Answering)  |
+-------------------------------------------------------------------------+
```

### 關鍵架構特點：
長度與輸出邊界：可提交最長一小時錄音，編碼器內部仍以分塊處理，並非即時串流服務；輸出是文字與選用的時間戳等資料，不是清理後的音訊。[官方模型卡 Inputs／Outputs](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)、[分塊架構](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=7)

1. **Mamba-2 + Transformer 混合架構**：
   混合架構可減少注意力層的 KV cache 需求，但本文沒有隔離 Mamba-2 效果的比較實驗，撤除「數倍加速」因果說法。官方效能測試另涉及量化、推測解碼與服務設定，引用速度時須附硬體、精度、解碼方式及比較基準。[官方技術報告](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=32)
2. **極致輕量激活（4.3B Active Params）**：
   整體約 34B、活躍約 4.3B，包含音訊編碼器等元件；語言主幹約 31.6B、活躍約 3.5B，不能把整體活躍參數全算成專家權重，也不能用活躍數推定只需載入同等大小權重。本機門檻仍高：既有模型卡查核記載 RTX 5090 搭配 NVFP4、BF16 權重約 67 GB；「RTX 4090 可流暢運行」沒有依據。[參數架構來源](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=7)
3. **原生支援 HuggingFace Transformers Pipeline**：
   官方提供標準商用開源權重，開發者可直接透過 `AutoModelForMultimodalLM` 與 `AutoProcessor` 進行即插即用的 Python 代碼調用。

---

## 3. 語音辨識新範式對比矩陣

> 2026-12-17 更新：下表的優劣比較未經本 repo 實測。模型為離線轉錄，支援 40 種語言；官方技術報告支持最多 8 位說話人，但未保證多人同時搶話皆準確。貼文作者也承認即時場景仍適合 Whisper。

| 特性面向 | OpenAI Whisper-Large-v3 | WhisperX (Whisper + PyAnnote) | NVIDIA Nemotron 3.5 Transcribe |
| :--- | :--- | :--- | :--- |
| **模型架構** | 密集型 Encoder-Decoder (1.5B) | 兩階段外部拼裝工具鏈 | 統一 SALM (34B MoE, 4.3B 激活) |
| **提示詞受控性** | ❌ 僅支援簡單前綴文字 | ❌ 不支援提示詞導引輸出 | ✅ 支援完整 Prompt 自由調整風格與格式 |
| **說話人分離** | ❌ 不支援 | ⚠️ 二階段依賴外部 PyAnnote 模型 | 最多支援 8 位說話人標註 |
| **多人搶話處理** | 原貼文負面比較未實測 | 原貼文負面比較未實測 | 重疊辨識準確度須以目標錄音實測 |
| **上下文視窗** | 30 秒分塊滑動（容易切斷語句） | 依賴 VAD 分塊 | 65,536 Tokens（單次整段載入 1 小時） |
| **音訊直接問答** | ❌ 不支援 | ❌ 不支援 | ✅ 支援免轉文字端到端問答與分析 |
| **生僻詞引導** | 弱（僅靠 prompt 填詞） | 弱 | 強（支援 Contextual Entity Biasing） |

---

## 4. 跨專案應用：AI-Inbox 多模態工作流升級

結合庫內既有專案，Nemotron 3.5 Transcribe 為音訊與視訊處理帶來質的飛躍：

| 應用場景 | 既有架構痛點 | Nemotron 3.5 升級解法 | 關聯筆記交叉參照 |
| :--- | :--- | :--- | :--- |
| **影音案例採掘** | 長篇 YouTube 專訪提取依賴多段字幕拼裝 | 單次載入 1 小時影片，直接下 Prompt 輸出 5W1H 商業畫布 | [`2026-10-31-global-solopreneur`](./2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline.md) |
| **本地語音合成** | VoiceStudio 克隆前需準備參考音訊 | 提示詞可產出整理後文字，不會清理音波或輸出乾淨音檔；音訊須另行裁切、處理及驗證 | [`2026-10-31-voicestudio`](./2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md) |
| **動效字級對齊** | Remotion 動畫字幕對齊遇到重疊語音時時間戳錯位 | 原生提供字級高精時間戳與多說話人標籤，實現精確排版 | [`2026-10-28-motion-design`](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-28-motion-design-agent-harness-opus-55.md) |

---

## 5. 關聯任務與知識拓撲（Task & Knowledge Relations）

- **本地語音合成與克隆管線**：
  - [VoiceStudio 本地聲音克隆與 Agent 語音合成管線](./2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md) ｜ 關聯任務：`T-20261031-22`、`T-20261031-23`
- **海外一手案例與影音情報萃取**：
  - [海外一手副業案例與影音情報萃取管線](./2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline.md) ｜ 關聯任務：`T-20261031-28`、`T-20261031-29`
- **代碼驅動動效與精準字幕對齊**：
  - [Remotion / WebGL 代碼驅動動效與語音配音管線](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-28-motion-design-agent-harness-opus-55.md) ｜ 關聯任務：`T-20261028-01`
- **長上下文模型調度與多 Agent 協同**：
  - [0x Alpha (GLM-5.3-Flash) 1M 長上下文調度](./2026-10-21-0x-alpha-glm-5-3-flash-1m-context.md) ｜ 關聯任務：`T-20261021-01`

---

## 6. Action Items 任務拆解

本分析轉化為 3 項具體工程落地任務，納入集群 2 待辦隊列：

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261031-34`**｜**[優先級：高]** 撰寫「NVIDIA Nemotron 3.5 Transcribe 次世代語音辨識與多說話人管線技術規格指南：MoE 4.3B 激活、Prompt 導引與端到端音訊 QA」收錄於 `docs/nvidia-nemotron-transcribe-pipeline-spec.md`
  - **目標範圍**：`docs/nvidia-nemotron-transcribe-pipeline-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 深入對比傳統 OpenAI Whisper/WhisperX 與 Nemotron 3.5 Transcribe 30B-A4B 的核心差異（固定 Seq2Seq vs 提示詞導引 SALM）。
    2. 深度拆解其混合專家架構（Nemotron 3.5 Lightning：Mamba-2 + Transformer 注意力機制，34B 參數量中僅激活 4.3B）。
    3. 規範 8 人重疊語音分離（Overlapping Diarization）、字級時間戳與實體偏置注入（Entity Biasing）之工程調用參數。
    4. 定義音訊直接問答（Direct Audio QA）在會議紀要與長音訊情報萃取場景中的呼叫標準。
  - **驗收標準（DoD）**：產出 `docs/nvidia-nemotron-transcribe-pipeline-spec.md`，具備標準 Markdown 結構與 Whisper 對比基準表；以 `Test-Path docs/nvidia-nemotron-transcribe-pipeline-spec.md` 驗證存在。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：docs/nvidia-nemotron-transcribe-pipeline-spec.md：對照 Hugging Face 模型卡（revision c176676）：34B 總參數／4.3B 激活、離線模型非串流、硬體表只列 RTX 5090 NVFP4；筆記的 RTX 4090、8 人分離與 Whisper 比較查無依據未採用（模型卡沒有 Whisper 數據，故無對比表）。結論：不適合即時聽寫，台灣繁中品質未驗證。

- [ ] **`T-20261031-35`**｜**[優先級：中]** 實作「語音辨識輸出結構與多說話人時間戳校驗工具」於 `tools/verify_asr_diarization_output.py` 與單元測試
  - **狀態**：⚪ 不做（沒有實際跑這個模型的環境，輸出驗證器與推論配置範本都驗不了；規格文件（T-20261031-34）保留，供語音輸入專案評估。）
  - **目標範圍**：`tools/verify_asr_diarization_output.py` 與 `tests/test_verify_asr_diarization_output.py`
  - **具體做法**：
    1. 實作 ASR / Diarization 結構化輸出（JSON / SRT / VTT）之靜態校驗工具。
    2. 驗證說話人標籤（Speaker ID）、詞級時間戳連續性（Start < End、無單調性倒退）、重疊時間區間合法性。
    3. 支援專有名詞覆蓋率檢查與口語贅字過濾（Disfluency Filtered）狀態判定。
    4. 產出結構化 Markdown / JSON 審查報告並給予 `[PASS]/[FAIL]` 判定，具備 CLI exit code 規範。
  - **驗收標準（DoD）**：產出 `tools/verify_asr_diarization_output.py` 與對應測試；執行 `python -m unittest tests/test_verify_asr_diarization_output.py` 全綠通過。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261031-36`**｜**[優先級：低]** 產出標準化「Nemotron 3.5 Transcribe 提示詞模板庫與本地 vLLM / HuggingFace 推論配置範本」收錄於 `templates/nemotron-transcribe-prompt-zoo.md`
  - **狀態**：⚪ 不做（沒有實際跑這個模型的環境，輸出驗證器與推論配置範本都驗不了；規格文件（T-20261031-34）保留，供語音輸入專案評估。）
  - **目標範圍**：`templates/nemotron-transcribe-prompt-zoo.md`
  - **具體做法**：
    1. 提供三大多樣化提示詞模板：極致忠實逐字稿（Verbatim）、出版級口吃贅字過濾（Clean Edited）、結構化決策與行動清單（Meeting Summary & Action Items）。
    2. 提供本機 HuggingFace Transformers / vLLM / TensorRT-LLM 部署推論腳本範本（支援 BF16、FP8 與 NVFP4 量化格式）。
  - **驗收標準（DoD）**：產出 `templates/nemotron-transcribe-prompt-zoo.md`，具備標準 YAML frontmatter 與完整配置代碼；以 `Test-Path templates/nemotron-transcribe-prompt-zoo.md` 驗證存在。
