# 獨立審查報告：2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: b6e7d9066b5f336c729a316502150e29b2fea366eda45d329eb82b636dd23491
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval

- 審查範圍：facts、evidence、task_impact
- 筆記內容雜湊（review_ledger.content_hash 實算）：`b6e7d9066b5f336c729a316502150e29b2fea366eda45d329eb82b636dd23491`，與派工一致。
- 一手來源：GitHub API `repos/steve19860004/live-subtitle-pc`、README.md、`native/proccap.cpp`、`app/proccap.py`、`app/taigi.py`、`app/gemini.py`、`app/screen.py`、`requirements.txt`；Hugging Face 模型 API；作者 Android 版介紹頁。

## 1. 原始資料讀完度（source）

不在本次範圍（Facebook 社團貼文與留言本審查讀不到）。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 主張 | 一手來源核對結果 |
|---|---|
| 倉庫 GPL-3.0、8 forks、最近推送 2026-12-05 | 正確（https://api.github.com/repos/steve19860004/live-subtitle-pc；pushed_at 2026-12-05T23:25Z） |
| 40 stars | 2026-12-08 實查 42；時間快照，minor |
| SenseVoice（sherpa-onnx）中英日韓粵；其他語言 Whisper small | 正確（README；requirements.txt 有 `sherpa-onnx==2.0.3`） |
| 台語 Breeze-ASR-26，CTranslate2 int8、約 1.6 GB、建議 8 核心 | 正確（README；`app/taigi.py` 第 2、123 行 `compute_type="int8"`）；HF 模型存在，base model 為 openai/whisper-large-v2，授權 apache-2.0（https://huggingface.co/MediaTek-Research/Breeze-ASR-26） |
| OCR 現行為 RapidOCR，可自動找字幕位置或手動框選 | 正確（README；`app/screen.py` 第 1、25 行；`rapidocr>=3.4`） |
| NLLB-200-distilled-600M CTranslate2 int8、20+ 語言、OpenCC 台灣用語 | 正確（README） |
| 選用 Gemini API 輔助翻譯 | 正確（`app/gemini.py` 呼叫 generativelanguage.googleapis.com） |
| 只擷取單一指定 App 音訊 | 正確（`native/proccap.cpp` 使用 `AUDIOCLIENT_ACTIVATION_TYPE_PROCESS_LOOPBACK`；`app/proccap.py` 說明不支援時退回錄整台電腦）。這也回答了任務第 1 步「是否為 WASAPI Process Loopback」：是 |
| 點擊穿透、Ctrl+Alt+Z、匯出 TXT/SRT | 正確（README） |
| 程式 GPL-3.0、NLLB-200 為 CC-BY-NC 4.0 限非商業 | 正確（README「授權」段；https://huggingface.co/facebook/nllb-200-distilled-600M license cc-by-nc-4.0） |
| Release exe 未購買程式碼簽章、可能觸發 SmartScreen | 正確（README「使用」段） |
| DRM：Netflix 等無法擷取音訊 | 出處是 Android 版介紹頁（https://steve19860004.github.io/timeline-macrodroid-guide/subtitle.html「限制」段），Windows 版 README 與主要原始碼未提及。見下方 minor |

## 3. 證據分級（evidence）

- 一手已確認：上表除 DRM 外各項。
- Minor（不計入 corrections）：
  - §0「授權與使用限制（一手核對）」第 3 點 DRM 限制實為 Android 版頁面的說明，套用到 Windows 版屬推論；建議標明「出自 Android 版介紹頁，Windows 版未明載」。
  - 「貼文提及第一版後改用 PaddleOCR」無法查證（Facebook 讀不到）；RapidOCR 內部使用 PP-OCRv5 模型（`app/screen.py` 第 12 行），兩者說法不衝突。
  - 「不受背景音樂與藍牙耳機切換干擾」：程式碼可佐證單一程式擷取與換輸出裝置自動重接（`app/audio.py` 第 62、121 行），屬合理推述。
  - stars 數字建議標明實查日快照。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-17`：README.md 第 73 行狀態為「🔴 未做」，產出檔 `docs/live-subtitle-pc-eval.md` 不存在，無受影響產出檔。任務前提（GPL-3.0／NLLB CC-BY-NC 邊界、`native/` Process Loopback、未簽章 exe 不直接執行）經原始碼與 README 核對皆成立。

## 結論

沒有 blocking 錯誤。verdict：`pass`。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1,
 "corrections": 0, "scope": ["facts", "evidence", "task_impact"],
 "findings": [],
 "task_impact": []}
```
