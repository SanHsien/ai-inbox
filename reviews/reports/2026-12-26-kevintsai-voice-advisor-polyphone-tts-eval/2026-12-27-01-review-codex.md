# 獨立審查報告：2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval

- reviewer: codex/gpt-6.2-sol@01a2b5ca-5300-7671-ae9f-2271606bc4c2
- content_sha256: ef189bb70d032185845f3b50096a4a8cab9f01b7dbe4f647e138cb68111cf2ea
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 7；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2b5ca-5300-7671-ae9f-2271606bc4c2

---
## 本次修改範圍

```diff
--- notes/2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval.md
+++ notes/2026-12-26-kevintsai-voice-advisor-polyphone-tts-eval.md
@@ -11,7 +11,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
+revised_by: "codex/gpt-6.2-sol@01a2b5ca-5300-7671-ae9f-2271606bc4c2"
 revised_at: "2026-12-27"
 source_review: full
 source_reviewed_at: "2026-12-26"
@@ -61,13 +61,13 @@
 - **靜態安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：**`PASS`（`EXIT=0`，`39/39` 檔全掃描，`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`）**；唯一 `REVIEW` 為 `.git/hooks/pre-receive.sample`。掃描完成已移除暫存 clone。
 - **資料表筆數核實**：`polyphones.json` **`134`** 字、`default_rewrites.json` **`23`** 筆預設改寫、`confusables.json` **`19`** 筆常錯詞、`tools/holdout.json` **`24`** 組評測案例（與貼文／文件宣稱一致）。
 - **核心聲學評分設計（`va_audio.py`）**：
-  - 不走 ASR 文字解碼，而是將目標字分別替換為「正確讀音代表字」與「競爭讀音代表字」（例如 `航業…` vs `形業…`，兩者皆非原詞以避免語言模型偏袒），直接呼叫 `faster-whisper` CTranslate2 INT8 之 **`model.align()`**（免 PyTorch）計算對數機率：
+  - 將目標字分別換成兩個候選讀音的代表字（如「航業」與「形業」），用 `faster-whisper` 的 CTranslate2 INT8 `model.align()` 對齊已知候選句，再把整句各 token 的條件機率取對數相加。代表字與靜音校正用來降低文字偏差，分數仍受前文 token 影響。無須 PyTorch。[評分實作](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L73-L105)、[CTranslate2 解碼器](https://github.com/OpenNMT/CTranslate2/blob/v4.6.0/src/models/whisper.cc#L451-L497)。
     - `分數 = 音檔對數機率 − 0.75 × 靜音對數機率 + proxy_bias`（`calibration.json` 含 `lm_weight: 0.75`、`proxy_bias: {"胼": 8.0}`、`unreliable: {"銀行": 1}`）。
     - `margin < -3.0` → `fail`；`-3.0 ≤ margin < 1.0`（常錯字上限 `0.0`）→ `review`；其餘 `pass`。
   - **波形品管閘門**：檢查無聲（`no-speech`）、削波破音（`clipping`）、尾端截斷（`cut-off`）、長停頓（`long-pause > 1.5s`）、語速異常（`<2.0` 或 `>7.0` 字/秒），並支援 `ffmpeg` 兩段式 `loudnorm` 拉平至 `-16 LUFS`（峰值 `-1.5 dBTP`）。
 - **命令執行安全性與工程品質（`va.py:136–164`）**：
-  - `loop --synth-cmd` 以 `shlex.split`＋陣列參數呼叫 `subprocess.run`（**無 `shell=True`**），並透過 UTF-8 暫存文字檔 `{text_file}` 傳遞台詞，避免指令跳脫與注入風險。
-  - 每句合成完畢立即持久化 `report.json`（中斷不白做），且支援 `VOICE_ADVISOR_HOME` 覆寫錯誤庫位置（避免雲端容器重置遺失）。
+  - `loop --synth-cmd` 以 `shlex.split` 解析命令，再以參數陣列呼叫 `subprocess.run`。台詞由 UTF-8 檔案 `{text_file}` 傳給合成程式，降低台詞直接進入命令列的風險。命令模板應來自可信設定，Windows 的 `.bat`／`.cmd` 仍可能由系統 shell 解析。[合成命令實作](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L136-L152)、[Python 安全說明](https://github.com/python/cpython/blob/v3.14.0/Doc/library/subprocess.rst#L754-L773)。
+  - `loop` 每完成一句就覆寫 `report.json`。寫入時中斷可能留下殘缺報告，重跑會從第一句重新合成，可能再次計費。可用 `VOICE_ADVISOR_HOME` 指向持久化錯誤庫。[報告寫入](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L25-L33)、[合成迴圈](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L136-L166)。
   - 依賴僅 `faster-whisper>=1.2` 與 `numpy`（`ffmpeg` 可選，無則僅支援 16-bit PCM WAV）。
 
 ---
@@ -80,8 +80,8 @@
   - 扣靜音分數前後 AUC：`Fish` 組 `0.896 → 0.943`、`Edge` 組 `0.902 → 0.940`。
 - **三項必須記下的限制（作者於 `method.md` 誠實自述＋程式碼審閱）**：
   1. **非完全獨立測試集**：`lm_weight=0.75` 與 `"胼" +8` 皆參考過這兩組資料；且念錯對照音檔是以同音字人工合成，未必等價所有自然 TTS 誤讀分布。
-  2. **涵蓋邊界**：純聲調差異（如 `liang2/liang4`、`jia3/jia4`）最易漏判；「銀行」無法靠此法區分對錯（已降為 `REVIEW`）；不檢查「一、不」變調、輕聲、表外字與英文。
-  3. **硬體加速缺口**：`va_audio.py` 寫死 `WhisperModel(model, device="cpu", compute_type="int8")`，CPU 每句約 `15–20` 秒；若在本機 NVIDIA GPU（RTX 3060）大量批跑，可參考 `docs/video-transcript-howto.md` 的 CUDA DLL 載入模式另行評估。另留意自動修正迴圈預設每句最多重抽 `4` 次，會消耗付費 TTS 額度。
+  2. **涵蓋邊界**：純聲調差異（如 `liang2/liang4`、`jia3/jia4`）最易漏判。「銀行」屬不可靠詞，程式只把原判 `fail` 降為 `review`，仍可能得到 `pass`。沒有代表字可比的預設讀音標為 `skipped`，整句仍可能通過。評分不檢查「一、不」變調、輕聲、表外字與英文。[裁決實作](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L132-L148)。
+  3. **硬體加速缺口**：`va_audio.py` 寫死 `WhisperModel(model, device="cpu", compute_type="int8")`，CPU 每句約 `15–20` 秒；若在本機 NVIDIA GPU（RTX 3060）大量批跑，可參考 `docs/video-transcript-howto.md` 的 CUDA DLL 載入模式另行評估。`loop` 的 `--max-takes` 預設每句最多合成 `4` 次，含首次，最多再合成 `3` 次。只有 `fail` 才可能再合成，付費引擎每次呼叫皆可能扣額度。[計次與停止條件](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L185-L203)、[預設值](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L223-L229)。
 
 ---
 
@@ -92,7 +92,7 @@
 - [ ] **`T-20261227-01`**｜**[優先級：高]** 為 `SanHsien/voice-advisor` 補上可選 CUDA 推論（含安全 CPU 回退）並整理中文旁白影片管線接入規格
   - **目標範圍**：`SanHsien/voice-advisor`（`skills/voice-advisor/scripts/va_audio.py`、`va.py` 與測試檔）＋對接 `SanHsien/video-autopilot-kit`／`SanHsien/code-as-video-studio` 之旁白 QA 整合說明
   - **具體做法**：
-    1. 參考 `ai-inbox/tools/video_transcript.py` 的 `_register_cuda_dlls()` 與安全回退模式，為 `va_audio.py`／`va.py` 新增 `--device auto|cuda|cpu`（預設 `auto`，無 CUDA 或驅動不符時自動降回 `cpu`＋`int8` 並印出明確提示）。
+    1. 參考 [影片轉寫腳本的 DLL 註冊與裝置偵測](https://github.com/SanHsien/ai-inbox/blob/5532dbf1f063a25ddaa44b8161047b5b111a8803/tools/video_transcript.py#L40-L87)，為 `va_audio.py`／`va.py` 新增 `--device auto|cuda|cpu`，預設 `auto`。[既有轉寫流程](https://github.com/SanHsien/ai-inbox/blob/5532dbf1f063a25ddaa44b8161047b5b111a8803/tools/video_transcript.py#L234-L253) 在選定裝置後直接載入模型與執行推論。另為 `auto` 實作 CUDA 不可用或載入、推論遇到 CUDA 環境錯誤時，印出提示並回退至 `cpu`＋`int8`。
     2. 在本機 Windows 11 環境以合成測試音檔與 `tools/holdout.json` 樣本實跑 CPU vs CUDA 對照，驗證 `margin` 分數偏差與 `pass/review/fail` 裁決一致性，記錄單句平均耗時提升幅度。
-    3. 補寫獨立 venv 呼叫與 `VOICE_ADVISOR_HOME` 持久化路徑範本，說明如何在 `video-autopilot-kit`／`code-as-video-studio` 旁白合成後串接單向只讀審核（預設不自動重抽付費 TTS，避免無上限消耗額度），並附錄對照 [`2026-12-21-whybuythis01-muse-human-presence-skill-eval.md`](2026-12-21-whybuythis01-muse-human-presence-skill-eval.md)（`Voice Identity` vs `Voice State` 分離與 `BreezyVoice`/`BlueMagpie-TTS` 參考）、[`2026-12-23-fabwaseem-firevoice-offline-tts-eval.md`](2026-12-23-fabwaseem-firevoice-offline-tts-eval.md) 與 [`2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md`](2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md) 的離線 TTS 授權邊界，於 `SanHsien/voice-advisor` 標註上游出處與修改點。
+    3. 補寫獨立 venv 呼叫與 `VOICE_ADVISOR_HOME` 持久化路徑範本。`video-autopilot-kit`／`code-as-video-studio` 合成後以 `va.py check` 讀取既有音檔並產出報告，預設不自動重抽付費 TTS。[`check` 在通過且有符合條件的修正時會寫入錯誤庫](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L98-L112)，以 `--home` 指向每次 QA 專用的目錄，需要既有規則時使用錯誤庫副本，避免寫回共享錯誤庫，並附錄對照 [`2026-12-21-whybuythis01-muse-human-presence-skill-eval.md`](2026-12-21-whybuythis01-muse-human-presence-skill-eval.md)（`Voice Identity` vs `Voice State` 分離與 `BreezyVoice`/`BlueMagpie-TTS` 參考）、[`2026-12-23-fabwaseem-firevoice-offline-tts-eval.md`](2026-12-23-fabwaseem-firevoice-offline-tts-eval.md) 與 [`2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md`](2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval.md) 的離線 TTS 授權邊界，於 `SanHsien/voice-advisor` 標註上游出處與修改點。
   - **驗收標準（DoD）**：`SanHsien/voice-advisor` 新增 `--device` 參數與單元／冒煙測試通過，實測紀錄明載 CPU vs CUDA 耗時與裁決一致率，且不觸發全域安裝或未授權付費 TTS 呼叫。
```

**通過。** 審前雜湊相符，7 項更正均核對為唯一匹配。

1. **原始來源**　不在本次範圍。
2. **事實**　MIT、三份資料表的 134／23／19 筆及 24 組樣本均相符。上方更正涵蓋評分、裁決、命令安全與合成計次。次要誤差是 Git 樹的 31 項含 7 個目錄，實為 24 個檔案。[授權](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/LICENSE) · [Git 樹](https://api.github.com/repos/kevintsai1202/voice-advisor/git/trees/b1e4438ffcf4f73710634f87571f46e221472910?recursive=1)
3. **證據**　48 組對照與 AUC 均符合上游自報，同批資料曾用於校正。CPU 每句 15–20 秒來自上游 Linux VM。掃描 PASS 是筆記作者的紀錄，REVIEW 仍須人工判讀。[對照實測](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/references/method.md#L10-L20) · [環境實測](https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/SKILL.md#L104-L106) · [掃描判準](https://github.com/SanHsien/agent-safety-checks/blob/5c1fc8063ed8b11c338e8873a90afff1a16d941d/tools/verify_agent_skill_pack_safety.py#L32-L42)
4. **任務影響**　`T-20261227-01` 須另做 CUDA 錯誤回退，並隔離 `check` 的錯誤庫寫入。台灣時間 `12/27 01:42 筆記修訂 -> 01:57 fork 提交 CUDA`。後續接入規格仍把可能寫入共享錯誤庫的 `check` 稱為只讀。[筆記修訂](https://github.com/SanHsien/ai-inbox/commit/5532dbf1f063a25ddaa44b8161047b5b111a8803) · [CUDA 提交](https://github.com/SanHsien/voice-advisor/commit/38f1115ee9c62cad6db73cd8ca2222919f5ca989) · [接入規格](https://github.com/SanHsien/voice-advisor/blob/38f1115ee9c62cad6db73cd8ca2222919f5ca989/docs/VIDEO_PIPELINE_QA.md#L38-L53)

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 7,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "兩者皆非原詞以避免語言模型偏袒，直接呼叫 model.align() 計算對數機率",
      "problem": "對齊回傳的 token 機率仍受候選句前文影響。代表字和靜音校正只能降低文字偏差。",
      "evidence": "https://github.com/OpenNMT/CTranslate2/blob/v4.6.0/src/models/whisper.cc#L451-L497",
      "fix": "說明整句 token 條件機率的取對數加總，以及校正的邊界。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "「銀行」無法靠此法區分對錯（已降為 REVIEW）",
      "problem": "只降級原判 FAIL 的結果。原判 PASS 仍通過，跳過無代表字的預設讀音時整句也可能通過。",
      "evidence": "https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L132-L148",
      "fix": "寫明降級條件與 skipped 對整句裁決的影響。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "無 shell=True 且以暫存文字檔傳遞台詞，可避免指令跳脫與注入風險",
      "problem": "台詞經檔案傳遞可降低風險。Windows 批次檔仍可能由系統 shell 解析，命令模板也需要信任邊界。",
      "evidence": "https://github.com/python/cpython/blob/v3.14.0/Doc/library/subprocess.rst#L754-L773",
      "fix": "限定風險降低的範圍，標明可信命令模板與 Windows 批次檔例外。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "每句合成完畢立即持久化 report.json（中斷不白做）",
      "problem": "報告以覆寫方式儲存。重跑從第一句開始，可能再次呼叫付費 TTS。",
      "evidence": "https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L136-L166",
      "fix": "釐清逐句寫入、中斷時報告可能殘缺及重跑計費。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "自動修正迴圈預設每句最多重抽 4 次",
      "problem": "上限包含首次合成，預設最多額外合成三次。",
      "evidence": "https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va_audio.py#L185-L203",
      "fix": "改為每句最多合成四次，並說明只有 FAIL 才可能重試。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "參考 video_transcript.py 的安全回退模式處理 CUDA 驅動不符",
      "problem": "腳本在裝置偵測時選擇 CPU，選定 CUDA 後的模型載入與推論沒有 CPU 重試。",
      "evidence": "https://github.com/SanHsien/ai-inbox/blob/5532dbf1f063a25ddaa44b8161047b5b111a8803/tools/video_transcript.py#L234-L253",
      "fix": "沿用 DLL 註冊與裝置偵測，另實作 auto 模式的 CUDA 錯誤回退。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "旁白合成後串接單向只讀審核",
      "problem": "check 通過且有符合條件的修正時會呼叫 learn，可能寫入共享 pron-library.json。",
      "evidence": "https://github.com/kevintsai1202/voice-advisor/blob/b1e4438ffcf4f73710634f87571f46e221472910/skills/voice-advisor/scripts/va.py#L98-L112",
      "fix": "保留 check 作為既有音檔的審核入口，使用每次 QA 專用的 --home 隔離錯誤庫寫入。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-01",
      "file": "docs/VIDEO_PIPELINE_QA.md",
      "issue": "SanHsien/voice-advisor 第 3 節把 va.py check 稱為只讀品管閘門，第 2 節卻配置持久化錯誤庫。符合學習條件的 PASS 會寫回該庫。"
    }
  ]
}
```
