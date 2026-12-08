# `steve19860004/live-subtitle-pc` 唯讀架構審查：指定 App 音訊、`Breeze-ASR-26` 台語管線與授權邊界

> **定位**：收錄於知識圖譜集群 2，對 [`steve19860004/live-subtitle-pc`](https://github.com/steve19860004/live-subtitle-pc)（`40` stars／`8` forks，2026-12-05 快照；`GPL-3.0` 授權）執行唯讀原始碼審查。  
> **來源筆記**：[`2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md`](../notes/2026-12-05-steve19860004-live-subtitle-pc-taiwanese-eval.md)（`T-20261205-17`）。  
> **安全紅線**：**僅作靜態唯讀審查，未下載或執行未簽章之 Release `LiveSubtitle.exe`，亦不得將預設下載之 `NLLB-200 (CC-BY-NC 4.0)` 模型用於任何商業產品流程。**

---

## 1. 原始碼結構與安全審查結論

檢閱倉庫根目錄與關鍵目錄（`run.py`、`requirements.txt`、`native/proccap.cpp`、`app/`、`assets/`、`tests/`）：

| 審查項目 | 一手原始碼查核結論 | 風險評級與備註 |
| --- | --- | --- |
| **Windows 指定 App 音訊擷取（`native/proccap.cpp`、`app/proccap.py`）** | 確認採用 Windows 10 build 20348／Windows 11 原生 **WASAPI Process Loopback**（`<audioclientactivationparams.h>`、`AUDIOCLIENT_ACTIVATION_TYPE_PROCESS_LOOPBACK`），對目標 PID（含瀏覽器子行程，由 `app/proccap.py` 找最上層 `root_pid`）輸出 `16kHz` 單聲道 16-bit PCM 至 stdout；系統不支援時由 `app/audio.py` `LoopbackCapture` 退回整機擷取（`app/audio.py` 亦支援輸出裝置切換重接）。 | **技術乾淨、無掛鉤注入**：屬官方合法 WASAPI API，未見全域 DLL 注入或可疑驅動。（註：DRM 串流如 Netflix 無法錄音之說明出自作者 Android 版介紹頁，Windows 版 README／主碼未明載） |
| **依賴與模型下載來源（`requirements.txt`、`app/models.py`）** | `requirements.txt` 鎖定 `sherpa-onnx==2.0.3` 與 `onnxruntime==1.28.0`（避免同行程載入兩版 `onnxruntime.dll` 衝突）、`PySide6-Essentials>=6.8`、`ctranslate2>=4.5`、`rapidocr>=3.4`、`mss>=9.0`、`psutil>=5.9`、`truststore>=0.10`、`certifi`。<br>`app/models.py` 下載來源限於 `huggingface.co`／`hf-mirror.com`（SenseVoice、Whisper small、NLLB-200 ct2-int8）與該專案 GitHub Releases `taigi-model-v1`（由 `.github/workflows/taigi-model.yml` 從 `MediaTek-Research/Breeze-ASR-26` 轉換）。 | **無不明遠端二進位或遙測**：僅須留意預設鏡像站包含 `hf-mirror.com` 與無程式碼簽章之 `proccap.exe`／Release `.exe`（自行從 `native/proccap.cpp` 編譯可消弭二進位信任風險）。 |
| **網路外傳與 TLS（`app/net.py`、`app/gemini.py`）** | `app/net.py` 優先注入 `truststore` 使用 Windows 根憑證，退回 `certifi`。`app/gemini.py` 僅於使用者明確啟用 `gemini_tr` 且填入 `gemini_key` 時，才將辨識文字送往 `generativelanguage.googleapis.com` 輔助口語翻譯，預設走全本機離線路徑。 | **可控、無隱密外傳**：不填 API key 即完全離線推論。 |

---

## 2. 語音辨識、台語 `Breeze-ASR-26`、OCR 與台灣用語管線摘要

```text
[音訊來源]
  ├── 指定程式：`native/proccap.exe <root_pid> include` (WASAPI Process Loopback, 16kHz PCM)
  └── 退回／系統：soundcard LoopbackCapture
         │
         ▼ [app/asr.py + Silero VAD 切句]
  ├── 中/英/日/韓/粵：`sherpa-onnx` SenseVoice (int8, ~230 MB) — 串流邊講邊出字
  ├── 法/德/西/俄/越/泰等：`sherpa-onnx` Whisper small (int8, ~375 MB)
  └── 台語 (`nan`)：`app/taigi.py` + `MediaTek-Research/Breeze-ASR-26` (CTranslate2 int8, ~1.6 GB)
                     （純 numpy 實作 Slaney 80-bin mel 頻譜與解碼，免裝 torch/transformers）
         │
[畫面字幕 OCR]：`app/screen.py` (`mss` 擷取 + `RapidOCR` PP-OCRv5 mobile，支援自動鎖區或手動框選)
         │
         ▼ [本機翻譯 & 台灣用語轉換]
  ├── `app/translate.py`：NLLB-200-distilled-600M (CTranslate2 int8, ~630 MB) 依句逗號切段翻譯
  └── `app/s2t.py` + `assets/{s2t.txt,tw.txt,custom.txt}`：簡轉繁與台灣習慣用語替換（見 OPENCC_NOTICE.txt）
         │
         ▼
[輸出]：PySide6 點擊穿透懸浮字幕（Ctrl+Alt+Z）＋ 匯出 TXT / SRT
```

**實務亮點（可借鏡於本機工具）**：
1. **`app/taigi.py` 免 PyTorch 推論設計**：直接以 `numpy` 計算 `16kHz / n_fft=400 / hop=160 / 80 mels`（Slaney）搭配 `CTranslate2` 跑 `Breeze-ASR-26`，免除肥大的 `torch`／`transformers` 依賴，適合打包與輕量 Windows 部署。
2. **純 C++ WASAPI Process Loopback 小工具（`native/proccap.cpp`）**：單檔 C++ 透過 stdout 串流 16kHz PCM 給 Python，解耦 COM 套件依賴，是 Windows 11 音訊隔離擷取的簡潔範例。

---

## 3. 雙重授權邊界與隔離注意事項（極重要）

| 元件 | 授權條款（一手核對） | 商業使用與整合紅線 |
| --- | --- | --- |
| **`live-subtitle-pc` 程式碼本體** | **`GPL-3.0`**（`LICENSE` 與 GitHub API） | 具有強傳染性（Copyleft）。若重用、修改或靜態連結其原始碼（含 `native/proccap.cpp` 或 `app/*.py`）並對外散佈，衍生作品整體須以 `GPL-3.0` 開源；**不可直接抄入閉源或寬鬆授權（MIT/Apache-2.0）商業專案**，僅適合作為獨立工具或重新從頭實作參考。 |
| **`Breeze-ASR-26` 台語模型** | **`Apache-2.0`**（基座為 `openai/whisper-large-v2`，HF 模型卡核對） | 商用友善，可單獨下載官方模型並在自有 Apache-2.0/MIT/商業管線中使用。 |
| **`NLLB-200-distilled-600M` 翻譯模型** | **`CC-BY-NC 4.0`**（HF `facebook/nllb-200-distilled-600M` 核對） | **嚴禁商業使用**。即使本程式本體為 `GPL-3.0` 允許商用，只要搭載 `NLLB-200` 權重就受非商業條款限制；若有任何商業或接案需求，**必須抽換或停用 `NLLB-200` 模組**（改採商業許可 API 或寬鬆授權翻譯模型）。 |
| **預編譯 Release `.exe`** | 未購買數位簽章 | 會觸發 Windows SmartScreen 警告；評估測試應從原始碼檢閱並於隔離環境自行編譯 `proccap.cpp`，不直接執行未簽章執行檔。 |
