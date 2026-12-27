---
id: "2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval"
title: "凱文大叔《voice-advisor》中文破音字配音把關技能評估：Whisper 強制對齊聲學評分、安全掃描與實測邊界"
source_url: "https://www.facebook.com/permalink.php?story_fbid=pfbid02e3WZVhweUC8MuCbZY3ba2AdZEo9nSSxwVyvtoAt5Q8QWiHkuexzz2RCwmD96b8ESl&id=61564137718583"
source_urls:
  - "https://www.facebook.com/permalink.php?story_fbid=pfbid02e3WZVhweUC8MuCbZY3ba2AdZEo9nSSxwVyvtoAt5Q8QWiHkuexzz2RCwmD96b8ESl&id=61564137718583"
  - "https://www.facebook.com/story.php?story_fbid=122235006248471257&id=61564137718583"
  - "https://github.com/kevintsai1202/voice-advisor"
source_platform: "Facebook (凱文大叔教你寫程式) / GitHub"
author: "凱文大叔教你寫程式 (@kevintsai1202)"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_by: "codex/gpt-6.2-sol@01a2b5ca-5300-7671-ae9f-2271606bc4c2"
revised_at: "2026-12-27"
source_review: full
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 5
source_review_note: "2026-12-26 透過已登入瀏覽器完整讀取主貼文（122235006248471257，2026-12-23 11:47，16 互動／3 留言／7 分享）、1/1 張資訊圖卡全文與全部留言（3 則頂層留言含展開之隱藏留言，加 2 則巢狀回覆，共 5 則）。另透過 GitHub API 與淺層 clone 對 kevintsai1202/voice-advisor@b1e4438 執行 verify_agent_skill_pack_safety.py 靜態掃描（PASS，39/39 檔），並檢閱 README.md、SKILL.md、method.md、va.py、va_audio.py、calibration.json 與資料表筆數（未於本機重跑 TTS 音檔評測）。"
status: done
cluster: 2
cluster_role: "中文破音字把關"
short_title: "voice-advisor破音字驗證"
tags:
  - tts
  - polyphone
  - zh-tw
  - faster-whisper
  - audio-qa
  - agent-skills
  - voice-advisor
  - facebook
---

# 凱文大叔《`voice-advisor`》中文破音字配音把關技能評估

- **來源貼文**：[Facebook `凱文大叔教你寫程式`（`122235006248471257`）](https://www.facebook.com/permalink.php?story_fbid=pfbid02e3WZVhweUC8MuCbZY3ba2AdZEo9nSSxwVyvtoAt5Q8QWiHkuexzz2RCwmD96b8ESl&id=61564137718583)（`2026-12-23 11:47`，`16` 互動／`3` 留言／`7` 分享；含 `1` 張資訊圖卡）
- **開源倉庫**：[`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor)（**`MIT`**、`7`★／`2` forks、`0` open issues、`31` 檔案、HEAD `b1e4438ffcf4f73710634f87571f46e221472910`、建倉／推送 `2026-12-23`）
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：已建立個人 fork `SanHsien/voice-advisor`，其 `va_audio.py` 仍寫死 CPU INT8 且尚未接入既有中文旁白影片管線，改開 `T-20261227-01` 補齊 CUDA 加速與整合規格）
- **相關交叉參照**：
  - [`notes/2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md`](2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md)（台灣口音 TTS 與 Muse 配音評估）
  - [`notes/2026-12-23-fabwaseem-firevoice-offline-tts-eval.md`](2026-12-23-fabwaseem-firevoice-offline-tts-eval.md)（離線 TTS 工具評估）
  - [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md)（本機 `faster-whisper` CUDA 與 `ffmpeg` 環境說明）

---

## 0. 貼文、圖卡與留言重點

- **痛點（貼文＋圖卡）**：中文 TTS 常把「行業」念成「形業」、「量一下」念成「亮一下」；但直接用 Whisper ASR 轉文字檢查時，語言模型會自動將錯音修成通順詞句，造成「文字全對、聲音全錯」。
- **留言區（`3` 頂層＋`2` 回覆，含展開 `1` 則 Facebook 隱藏留言）**：
  - `蔡承凱`（被隱藏留言）：提供 `https://github.com/kevintsai1202/voice-advisor`，並註明完整模式需 `ffmpeg + faster-whisper`（首次下載約 `480 MB` 模型），輕量模式僅需 Python。
  - `郭泇吟` 詢問如何追蹤教育部讀音更新 → 作者回覆目前僅維護個人發音校正，無自動同步機制。
  - `Hc Chang` 詢問是否適用 `f5-tts` → 作者未回覆（**技術上只要透過 `loop --synth-cmd` 能產生音檔並接收 `{text_file}`／`{out}` 即可套用，但錯誤庫與改寫策略未針對 `f5-tts` 校正**）。

---

## 1. 一手原始碼拆解與安全掃描（HEAD `b1e4438`）

- **靜態安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：**`PASS`（`EXIT=0`，`39/39` 檔全掃描，`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`）**；唯一 `REVIEW` 為 `.git/hooks/pre-receive.sample`。掃描完成已移除暫存 clone。
- **資料表筆數核實**：`polyphones.json` **`134`** 字、`default_rewrites.json` **`23`** 筆預設改寫、`confusables.json` **`19`** 筆常錯詞、`tools/holdout.json` **`24`** 組評測案例（與貼文／文件宣稱一致）。
- **核心聲學評分設計（`va_audio.py`）**：
  - 將目標字分別換成兩個候選讀音的代表字（如「航業」與「形業」），用 `faster-whisper` 的 CTranslate2 INT8 `model.align()` 對齊已知候選句，再把整句各 token 的條件機率取對數相加。代表字與靜音校正用來降低文字偏差，分數仍受前文 token 影響。無須 PyTorch。[評分實作](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L73-L105)、[CTranslate2 解碼器](https://github.com/OpenNMT/CTranslate2/blob/v4.6.0/src/models/whisper.cc#L451-L497)。
    - `分數 = 音檔對數機率 − 0.75 × 靜音對數機率 + proxy_bias`（`calibration.json` 含 `lm_weight: 0.75`、`proxy_bias: {"胼": 8.0}`、`unreliable: {"銀行": 1}`）。
    - `margin < -3.0` → `fail`；`-3.0 ≤ margin < 1.0`（常錯字上限 `0.0`）→ `review`；其餘 `pass`。
  - **波形品管閘門**：檢查無聲（`no-speech`）、削波破音（`clipping`）、尾端截斷（`cut-off`）、長停頓（`long-pause > 1.5s`）、語速異常（`<2.0` 或 `>7.0` 字/秒），並支援 `ffmpeg` 兩段式 `loudnorm` 拉平至 `-16 LUFS`（峰值 `-1.5 dBTP`）。
- **命令執行安全性與工程品質（`va.py:136–164`）**：
  - `loop --synth-cmd` 以 `shlex.split` 解析命令，再以參數陣列呼叫 `subprocess.run`。台詞由 UTF-8 檔案 `{text_file}` 傳給合成程式，降低台詞直接進入命令列的風險。命令模板應來自可信設定，Windows 的 `.bat`／`.cmd` 仍可能由系統 shell 解析。[合成命令實作](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L136-L152)、[Python 安全說明](https://github.com/python/cpython/blob/v3.14.0/Doc/library/subprocess.rst#L754-L773)。
  - `loop` 每完成一句就覆寫 `report.json`。寫入時中斷可能留下殘缺報告，重跑會從第一句重新合成，可能再次計費。可用 `VOICE_ADVISOR_HOME` 指向持久化錯誤庫。[報告寫入](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L25-L33)、[合成迴圈](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L136-L166)。
  - 依賴僅 `faster-whisper>=1.2` 與 `numpy`（`ffmpeg` 可選，無則僅支援 16-bit PCM WAV）。

---

## 2. CQR 準確度與實務限制核驗

- **官方揭露之 `48` 組對照實測（`2026-12-23`，`Fish Audio` `24` 組＋`Edge HsiaoChen` `24` 組）**：
  - 念錯的 `48` 句：`35` 句 `FAIL`、`10` 句 `REVIEW`、漏 `3` 句（`PASS`）。
  - 念對的 `48` 句：`2` 句誤判 `FAIL`、`5` 句 `REVIEW`、`41` 句 `PASS`。
  - 扣靜音分數前後 AUC：`Fish` 組 `0.896 → 0.943`、`Edge` 組 `0.902 → 0.940`。
- **三項必須記下的限制（作者於 `method.md` 誠實自述＋程式碼審閱）**：
  1. **非完全獨立測試集**：`lm_weight=0.75` 與 `"胼" +8` 皆參考過這兩組資料；且念錯對照音檔是以同音字人工合成，未必等價所有自然 TTS 誤讀分布。
  2. **涵蓋邊界**：純聲調差異（如 `liang2/liang4`、`jia3/jia4`）最易漏判。「銀行」屬不可靠詞，程式只把原判 `fail` 降為 `review`，仍可能得到 `pass`。沒有代表字可比的預設讀音標為 `skipped`，整句仍可能通過。評分不檢查「一、不」變調、輕聲、表外字與英文。[裁決實作](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L132-L148)。
  3. **硬體加速缺口**：`va_audio.py` 寫死 `WhisperModel(model, device="cpu", compute_type="int8")`，CPU 每句約 `15–20` 秒；若在本機 NVIDIA GPU（RTX 3060）大量批跑，可參考 `docs/video-transcript-howto.md` 的 CUDA DLL 載入模式另行評估。`loop` 的 `--max-takes` 預設每句最多合成 `4` 次，含首次，最多再合成 `3` 次。只有 `fail` 才可能再合成，付費引擎每次呼叫皆可能扣額度。[計次與停止條件](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L185-L203)、[預設值](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L223-L229)。

---

## 3. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：個人 fork [`SanHsien/voice-advisor`](https://github.com/SanHsien/voice-advisor)（`MIT`）已存在且其 `ROADMAP.md` 近期為空，而 `va_audio.py` 仍寫死 CPU INT8（每句 `15–20` 秒），尚未善用本機 NVIDIA GPU CUDA 加速，亦未與既有中文旁白影片管線（`video-autopilot-kit`／`code-as-video-studio`）定義低耦合驗證掛勾。重啟並開立高優先級任務直接補齊。

- [x] **`T-20261227-01`**｜**[優先級：高]** 為 `SanHsien/voice-advisor` 補上可選 CUDA 推論（含安全 CPU 回退）並整理中文旁白影片管線接入規格
  - **目標範圍**：`SanHsien/voice-advisor`（`skills/voice-advisor/scripts/va_audio.py`、`va.py` 與測試檔）＋對接 `SanHsien/video-autopilot-kit`／`SanHsien/code-as-video-studio` 之旁白 QA 整合說明
  - **具體做法**：
    1. 參考 [影片轉寫腳本的 DLL 註冊與裝置偵測](https://github.com/SanHsien/ai-inbox/blob/5532dbf1f063a25ddaa44b8161047b5b111a8803/tools/video_transcript.py#L40-L87)，為 `va_audio.py`／`va.py` 新增 `--device auto|cuda|cpu`，預設 `auto`。[既有轉寫流程](https://github.com/SanHsien/ai-inbox/blob/5532dbf1f063a25ddaa44b8161047b5b111a8803/tools/video_transcript.py#L234-L253) 在選定裝置後直接載入模型與執行推論。另為 `auto` 實作 CUDA 不可用或載入、推論遇到 CUDA 環境錯誤時，印出提示並回退至 `cpu`＋`int8`。
    2. 在本機 Windows 11 環境以合成測試音檔與 `tools/holdout.json` 樣本實跑 CPU vs CUDA 對照，驗證 `margin` 分數偏差與 `pass/review/fail` 裁決一致性，記錄單句平均耗時提升幅度。
    3. 補寫獨立 venv 呼叫與 `VOICE_ADVISOR_HOME` 持久化路徑範本。`video-autopilot-kit`／`code-as-video-studio` 合成後以 `va.py check` 讀取既有音檔並產出報告，預設不自動重抽付費 TTS。[`check` 在通過且有符合條件的修正時會寫入錯誤庫](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L98-L112)，以 `--home` 指向每次 QA 專用的目錄，需要既有規則時使用錯誤庫副本，避免寫回共享錯誤庫，並附錄對照 [`2026-12-21-whybuythis01-muse-human-presence-skill-eval.md`](2026-12-21-whybuythis01-muse-human-presence-skill-eval.md)（`Voice Identity` vs `Voice State` 分離與 `BreezyVoice`/`BlueMagpie-TTS` 參考）、[`2026-12-23-fabwaseem-firevoice-offline-tts-eval.md`](2026-12-23-fabwaseem-firevoice-offline-tts-eval.md) 與 [`2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md`](2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md) 的離線 TTS 授權邊界，於 `SanHsien/voice-advisor` 標註上游出處與修改點。
  - **驗收標準（DoD）**：`SanHsien/voice-advisor` 新增 `--device` 參數與單元／冒煙測試通過，實測紀錄明載 CPU vs CUDA 耗時與裁決一致率，且不觸發全域安裝或未授權付費 TTS 呼叫。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：[SanHsien/voice-advisor@38f1115](https://github.com/SanHsien/voice-advisor/commit/38f1115) 新增 `--device` 的 auto、cuda、cpu 選項、CPU 回退、doctor CUDA 欄位與 `tests/test_cuda_device.py`。RTX 3060 的 16 句實測加速 17.72 倍，裁決 16/16 一致。[260d832 接入說明](https://github.com/SanHsien/voice-advisor/blob/260d832/docs/VIDEO_PIPELINE_QA.md) 釐清 `check` 只在單句通過且符合學習條件時更新錯誤庫，驗收使用獨立目錄。兩筆 CI 與 CodeQL 均通過。
