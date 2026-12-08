# `JuneYaooo/rea-video` 靜態安全審查與 `code-as-video-studio` 串接評估

> **狀態**：**未實測，僅唯讀檢閱**（本文件於 Windows 11 環境彙整，基於安全與隔離規範，**未在本機 clone/安裝 `rea-video`、未執行 `verify_agent_skill_pack_safety.py --pack` 本機掃描、未建立 Python venv 試跑拆片、亦未下載 216–411 MB ONNX 模型**；所有技術細節均核對自 [`JuneYaooo/rea-video`](https://github.com/JuneYaooo/rea-video) 一手原始碼、`pyproject.toml`、`scripts/install_skill.sh`、`SKILL.md` 與相關模組）。  
> **定位**：收錄於知識圖譜集群 2，來源筆記 [`2026-12-05-robonuggets-rea-video-shot-forensics-eval.md`](../notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md)（`T-20261205-15`）。  
> **安全紅線**：若維護者後續欲於本機試跑，**必須先將倉庫唯讀下載至隔離暫存區並執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <目錄>` 確認通過**，嚴禁直接透過 `/plugin marketplace add` 或 `install_skill.sh` 裝進全域 Claude／Codex 設定。

---

## 1. 一手原始碼唯讀安全審查（模型來源、外傳路徑與安裝腳本）

以下逐檔唯讀檢閱 `JuneYaooo/rea-video`（`Apache-2.0` 授權）：

### 1.1 模型下載來源與完整性校驗
| 模組 / 模型 | 下載來源（一手原始碼） | 完整性校驗與寫入方式 | 大小 |
| --- | --- | --- | --- |
| **音訊分離（`rea_video/stems.py`）**<br>`UVR-MDX-NET-Inst_HQ_3.onnx` | `https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Inst_HQ_3.onnx` | **強制 SHA-256 校驗**（`MODEL_SHA256 = "317554b0..."`），先寫入 `.part` 暫存檔驗證通過後再原子 `replace` 至 `$REA_VIDEO_MODELS`（預設 `~/.cache/rea-video/models`）。 | ~67 MB（另有 BandIt v2 ~149 MB，依 `pyproject.toml`） |
| **本機 ASR（`rea_video/speech.py`）**<br>SenseVoice + `silero_vad.onnx` | `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/...` | **強制 SHA-256 校驗**（`ARCHIVE_SHA256`、`VAD_SHA256`），選配 `--asr-lang bn` 亦附 `BN_ARCHIVE_SHA256`。 | ~160 MB（含說話人分離另約 ~35 MB） |

### 1.2 外部網路傳輸邊界（`rea_video/gemini.py`）
- **預設離線分析**：影片切鏡、音訊分離、OCR 與結構拆解皆於本機完成。
- **VLM 顯式外傳條件**：`rea_video/gemini.py` 明確標註「`Used only when the user asks for a VLM (--vlm): the video leaves the machine`」。僅在設定 `GEMINI_API_KEY`／`GOOGLE_API_KEY` 並顯式啟用 `--vlm` 時，才會將切片送至官方 `https://generativelanguage.googleapis.com`（<=14 MB 走 inline，其餘走 Files API 並於回答後刪除；未設定不外傳）。
- **未見異常回傳**：檢閱 `stems.py`、`speech.py`、`gemini.py`、`code_remake.py`、`util.py`，未發現讀取瀏覽器 Cookie、未授權上傳或第三方不明中轉站連線（**註：因未在本機跑 `verify_agent_skill_pack_safety.py --pack`，全包每個檔案尚未經過自動化靜態規則掃描**）。

### 1.3 `scripts/install_skill.sh` 風險提示
- 該腳本會自動將 `skills/rea-video` 以 symlink／Windows `junction` 寫入全域 agent skills 目錄並全域註冊 CLI，且在 Python `<= 3.12` 時會解除安裝 `opencv-python` 再重裝 `opencv-python-headless`（解決 `rapidocr-onnxruntime` 夾帶 GUI 版 `opencv-python` 的衝突）。
- **建議**：不要直接執行 `install_skill.sh`；若後續實測，應手動建置獨立 `python -m venv`，以 `pip install -e .` 隔離測試（Python `3.13+` 直接搭 `rapidocr>=3.4,<4` 可原生避開 `opencv-python` 衝突）。

---

## 2. Windows 11 依賴與相容性預檢（未實測，核對自 `pyproject.toml` 與 `install_skill.sh`）

- **系統依賴**：必須先備妥 `ffmpeg` 與 `ffprobe`（Windows 可由 `winget install Gyan.FFmpeg` 提供）及 `Python >= 3.10`（`install_skill.sh` 建議 `3.10–3.14`，因 `onnxruntime` 對剛發布的過新 Python 小版本可能尚無預編譯 wheel）。
- **Python 套件與 OpenCV 衝突**：
  - 核心依賴：`numpy>=1.24,<3`、`opencv-python-headless>=4.8,<5`、`Pillow>=9.0`、`PyYAML>=6.0`、`videomd>=1.2`、`onnxruntime>=1.16`。
  - **關鍵分歧**：Python `< 3.13` 選用 `rapidocr-onnxruntime>=1.3,<2` 時會連帶裝入 GUI 版 `opencv-python` 並覆蓋 `headless` 的 `cv2`；Python `>= 3.13`（如本機常見之 3.13/3.14）改用 `rapidocr>=3.4,<4`，其本身即依賴 `opencv-python-headless`，可免去套件衝突（**實際在 Windows 11 + Python 3.14 venv 安裝與執行 `VIDEO.md` 拆片流程尚未實測**）。

---

## 3. `rea-video` → `code-as-video-studio` 串接邊界規範

依據 `rea_video/code_remake.py` 與 `skills/rea-video/references/remake.md`、`SKILL.md`，整理其與本機現有工具鏈（`C:\GitHub\code-as-video-studio`、[`reanimate`](../notes/2026-12-05-nick-saraev-reanimate-motion-skill-eval.md)）之清晰分工與資料交接邊界：

```text
[參考影片 (<=30s 短片測試)]
   │
   ▼ `rea-video`（本機拆解，產出 VIDEO.md 拆片包）
   ├─ `VIDEO.md` + `breakdown.json`：逐鏡頭標籤（實拍 / AI / 程式渲染 / 混合）、切點時間軸
   ├─ `video/rhythm.md`：剪輯節奏、轉場類型與每鏡關鍵幀時間點
   └─ `frames/scenes.json` + `shots/`：元素截圖、字體顏色、文字與運動軌跡
        │
        ├──▶ [程式渲染類鏡頭 (`code_render`)] ──▶ **`code-as-video-studio`（Remotion / React）**
        │       （以 `rhythm.md` 時間軸＋`scenes.json` 座標/配色正式重建，不直接使用 `code-remake` 簡陋草稿）
        │
        ├──▶ [單段精密 UI 微動效] ──▶ **`reanimate` 工作流**（逐幀對齊動畫曲線）
        │
        └──▶ [AI 生成／實拍替換鏡頭] ──▶ `remake/mine.json` 填入成品路徑 ──▶ 依原時間線合成與疊回字幕
```

### 串接實務守則
1. **先短片控額度**：首次測試僅用 `<= 30` 秒無版權短片（如測試素材），且優先不開 `--vlm` 驗證純本地拆鏡與 `VIDEO.md` 輸出結構，確認無誤後才考慮單次開 VLM 補描述。
2. **將 `rea-video` 定位為「前置拆解器」、Remotion 維持「最終渲染引擎」**：`rea_video/code_remake.py` 自帶的 `render.py` 僅為粒子／暗底點雲快速草稿，複雜 UI 動畫與排版應交由 `code-as-video-studio` 寫正式 Remotion 元件重建。
3. **跨倉庫檔案不混用**：測試產生的 `out/ref/` 拆片包（含 JPG 關鍵幀與 WAV 音軌）一律留在暫存工作區，只將結構化規格與精簡文字提示詞帶入目標專案，不把大體積拆片素材提交至 `ai-inbox` 或 `code-as-video-studio`。
