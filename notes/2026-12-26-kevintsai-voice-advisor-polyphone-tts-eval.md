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
source_review: full
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 5
source_review_note: "2026-12-26 透過已登入瀏覽器完整讀取主貼文（122235006248471257，2026-12-23 11:47，16 互動／3 留言／7 分享）、1/1 張資訊圖卡全文與全部留言（3 則頂層留言含展開之隱藏留言，加 2 則巢狀回覆，共 5 則）。另透過 GitHub API 與淺層 clone 對 kevintsai1202/voice-advisor@b1e4438 執行 verify_agent_skill_pack_safety.py 靜態掃描（PASS，39/39 檔），並檢閱 README.md、SKILL.md、method.md、va.py、va_audio.py、calibration.json 與資料表筆數（未於本機重跑 TTS 音檔評測）。"
status: archived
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
- **當前狀態**：`⚪ 已封存 (Archived)`（靜態掃描 **`PASS`**、程式碼工程品質高，且方法論極具參考價值；暫不擅自全域安裝，留作後續中文配音／`code-as-video` 旁白管線按需選用）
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
  - 不走 ASR 文字解碼，而是將目標字分別替換為「正確讀音代表字」與「競爭讀音代表字」（例如 `航業…` vs `形業…`，兩者皆非原詞以避免語言模型偏袒），直接呼叫 `faster-whisper` CTranslate2 INT8 之 **`model.align()`**（免 PyTorch）計算對數機率：
    - `分數 = 音檔對數機率 − 0.75 × 靜音對數機率 + proxy_bias`（`calibration.json` 含 `lm_weight: 0.75`、`proxy_bias: {"胼": 8.0}`、`unreliable: {"銀行": 1}`）。
    - `margin < -3.0` → `fail`；`-3.0 ≤ margin < 1.0`（常錯字上限 `0.0`）→ `review`；其餘 `pass`。
  - **波形品管閘門**：檢查無聲（`no-speech`）、削波破音（`clipping`）、尾端截斷（`cut-off`）、長停頓（`long-pause > 1.5s`）、語速異常（`<2.0` 或 `>7.0` 字/秒），並支援 `ffmpeg` 兩段式 `loudnorm` 拉平至 `-16 LUFS`（峰值 `-1.5 dBTP`）。
- **命令執行安全性與工程品質（`va.py:136–164`）**：
  - `loop --synth-cmd` 以 `shlex.split`＋陣列參數呼叫 `subprocess.run`（**無 `shell=True`**），並透過 UTF-8 暫存文字檔 `{text_file}` 傳遞台詞，避免指令跳脫與注入風險。
  - 每句合成完畢立即持久化 `report.json`（中斷不白做），且支援 `VOICE_ADVISOR_HOME` 覆寫錯誤庫位置（避免雲端容器重置遺失）。
  - 依賴僅 `faster-whisper>=1.2` 與 `numpy`（`ffmpeg` 可選，無則僅支援 16-bit PCM WAV）。

---

## 2. CQR 準確度與實務限制核驗

- **官方揭露之 `48` 組對照實測（`2026-12-23`，`Fish Audio` `24` 組＋`Edge HsiaoChen` `24` 組）**：
  - 念錯的 `48` 句：`35` 句 `FAIL`、`10` 句 `REVIEW`、漏 `3` 句（`PASS`）。
  - 念對的 `48` 句：`2` 句誤判 `FAIL`、`5` 句 `REVIEW`、`41` 句 `PASS`。
  - 扣靜音分數前後 AUC：`Fish` 組 `0.896 → 0.943`、`Edge` 組 `0.902 → 0.940`。
- **三項必須記下的限制（作者於 `method.md` 誠實自述＋程式碼審閱）**：
  1. **非完全獨立測試集**：`lm_weight=0.75` 與 `"胼" +8` 皆參考過這兩組資料；且念錯對照音檔是以同音字人工合成，未必等價所有自然 TTS 誤讀分布。
  2. **涵蓋邊界**：純聲調差異（如 `liang2/liang4`、`jia3/jia4`）最易漏判；「銀行」無法靠此法區分對錯（已降為 `REVIEW`）；不檢查「一、不」變調、輕聲、表外字與英文。
  3. **硬體加速缺口**：`va_audio.py` 寫死 `WhisperModel(model, device="cpu", compute_type="int8")`，CPU 每句約 `15–20` 秒；若在本機 NVIDIA GPU（RTX 3060）大量批跑，可參考 `docs/video-transcript-howto.md` 的 CUDA DLL 載入模式另行評估。另留意自動修正迴圈預設每句最多重抽 `4` 次，會消耗付費 TTS 額度。

---

## 3. 歸檔決議

- **維持 `archived`**：屬於品質極高、誠實揭露侷限且靜態安檢 `PASS` 的 `MIT` 台灣中文配音 QA 技能；其「**非詞同音代表字 `model.align()`＋扣除靜音偏置**」做法可直接解決本 repo 既有影片旁白轉寫 QA 盲區。後續若有中文旁白自動化產製需求，建議直接以獨立 venv 按需試用並核對 `VOICE_ADVISOR_HOME` 持久化路徑，暫不全域安裝。
