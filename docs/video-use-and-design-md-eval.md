# `browser-use/video-use`、`VoltAgent/awesome-design-md` 與 `alchaincyf/huashu-design` 唯讀評析與合規 `DESIGN.md` 範本

> **對應任務**：`T-20261129-03`（承接原 `T-20261129-06` 合併範圍）
> **來源筆記**：`notes/2026-11-29-agent-video-edit-and-design-md-eval.md`
> **檢閱日期**：`2026-12-07`（全程唯讀檢閱與靜態掃描，未執行任何安裝腳本或外部 API 呼叫）

---

## 1. 檢閱版本與檔案清單

| 倉庫 | 倉庫授權 | 固定 Commit SHA（2026-12-07） | 星數 | 檢閱檔案路徑 |
| :--- | :--- | :--- | ---: | :--- |
| [`browser-use/video-use`](https://github.com/browser-use/video-use) | MIT | `43cfc566833548093455c9d4a46bd69913b7e552` | 31,996 | `README.md`、`SKILL.md`、`pyproject.toml`、[`install.md`](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/install.md)、[`transcribe.py`](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/transcribe.py)、[`transcribe_batch.py`](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/transcribe_batch.py) 與 `helpers/` 目錄清單 |
| [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) | MIT | `7bbe41f49bf73c902d5825b4374976c3be3f3f62` | 136,319 | `README.md`、`design-md/` 目錄（134 份品牌規格）與樣本 `design-md/1win/DESIGN.md` 章節結構 |
| [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | MIT | `40db3790f842e0cba5898127e7f5b18c558b31aa` | 31,815 | `README.md`、`SKILL.md`（`v3.5.0`，10,956 chars）、`scripts/` 清單與全倉靜態安檢 |

---

## 2. `browser-use/video-use` 評估（對應 `SanHsien/code-as-video-studio`）

### 2.1 核心剪輯工具鏈架構
- **設計哲學（`SKILL.md`）**：以音訊逐字稿為主、畫面抽樣為輔；唯一核心中介產物為壓縮後的詞組級逐字稿 `takes_packed.md`，由 LLM 在決策期直接執行去冗詞、挑選重錄段落與切點規劃，並以「先問 → 確認計畫 → 執行 → 迭代 → 寫入 `project.md`」推進。
- **依賴與渲染鏈（`pyproject.toml` / `helpers/`）**：Python `>=3.10`（`requests`、`librosa`、`matplotlib`、`pillow`、`numpy`；選配 `manim`），底層依賴 `ffmpeg`，動效覆蓋層可平行呼叫 HyperFrames、Remotion、Manim 或 PIL。

### 2.2 外部轉寫依賴、資料流與成本邊界
- **預設依賴 ElevenLabs Scribe API（`helpers/transcribe.py`）**：
  - 2026-12-27 複核固定版本。批次工具會跳過已有逐字稿的項目。單檔工具依影片與音軌檢查快取，預設選第 0 軌。需要轉寫時才用 `ffmpeg` 將選定音軌轉成單聲道 16 kHz 音訊，透過 HTTPS 送到 `https://api.elevenlabs.io/v1/speech-to-text`。第 0 軌快取檔名為 `<video_stem>.json`，其他軌為 `<video_stem>.trackN.json`。
  - **資料流與成本風險**。送出轉寫請求會將該段音訊交給第三方，可能耗用額度或產生費用，實際計費未測。含客戶機密、未公開產品或個資的影音素材不得直接走預設管線。
- **本機轉寫替代可行性**：
  - 因下游 `pack_transcripts.py` 僅讀取本地快取的 JSON 逐字稿，理論上可改寫 `transcribe.py` 改接本機 `faster-whisper` 或 `whisper.cpp` 輸出相容的詞級時間戳 JSON（零音訊外傳、無 API 費）；但本機替代方案會缺少 ElevenLabs 原生語者分離與音效事件標註，且尚未實測整合。
  - 注意：`VoxCPM2` 為語音生成（TTS）模型，僅可用於配音生成，不能替代輸入音訊轉寫（ASR）。

### 2.3 Windows 11 原生相容性與整合判斷
- **靜態評估**：Python `helpers/*.py` 採 `pathlib` 撰寫，核心邏輯跨平台；但 `install.md` 預設 Unix 路徑與指令慣例，且 `ffmpeg`、`librosa`（音訊編解碼依賴）與平行子代理渲染於 Windows 11 PowerShell 尚未實測。
- **對 `code-as-video-studio` 建議**：**不直接整包安裝**；借鏡其「詞級逐字稿驅動切點（`takes_packed.md`）＋ 30ms 音訊淡入淡出防爆音 ＋ 切點邊界自檢」三項設計模式，於 `code-as-video-studio` 自行實作並優先支援本機 ASR 介面。

---

## 3. `alchaincyf/huashu-design` 必做安全掃描與唯讀評析

### 3.1 靜態安全掃描結果（必做項目）
- **掃描工具**：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>`
- **掃描對象**：`alchaincyf/huashu-design`（commit `40db3790f842e0cba5898127e7f5b18c558b31aa`，淺層唯讀檢出，未執行任何腳本）
- **執行結果**：退出碼 **`2`（`[INCOMPLETE]`，無法完整掃描，依全域規範不可視為通過）**
  - **已掃描**：`311` 個檔案
  - **`FAIL`**：`0` 項
  - **`REVIEW`（2 項）**：
    1. `.git/hooks/pre-receive.sample`（第 14 行）：Git 預設範例檔 `eval`。
    2. `scripts/verify-video.sh`（第 48 行）：`[DYNAMIC-EXEC]` `print(round(eval(${FPS_RAW:-0} if ${FPS_RAW:-0}!=0/0 else 0),2))`——在 Shell 內將外部變數直接拼接進 Python `eval()`，屬不安全動態求值寫法（應改用 `fractions.Fraction` 或顯式拆分子母解析）。
  - **`UNSCANNED`（200 個檔案）**：
    - `199` 個二進位媒體檔（`assets/` 下之 `.mp3` 背景音樂／音效、`.jpg`/`.png`/`.webp` 風格樣張與貼圖、`scripts/tests/fixtures/assets/logo.png`）。
    - `1` 個超過 5 MiB 掃描上限之音檔：`assets/bgm-tutorial.mp3`（`5,542,744 > 5,242,880 bytes`）。
  - **人工檢閱限制**：靜態掃描無法檢視 200 個二進位媒體檔內部是否夾帶隱寫／惡意 metadata，亦未逐一驗證這些內建 `.mp3` 音效與樣張圖片的原始商業授權鏈。

### 3.2 `SKILL.md`、匯出依賴與 Brand Asset Protocol 檢閱
- **上下文預算超標**：`SKILL.md` 長達 `10,956` 字元（UTF-8 超過 20 KiB），遠超本庫 `8,192 bytes` 政策上限。
- **外部網路與雲端腳本依賴**：`scripts/` 含 `cloud/ai-review-video.py`、`cloud/tts-doubao.mjs`、`fetch_images.py`、`gen_image.py`，涉及雲端 LLM／豆包 TTS 與網路抓圖；另有多支 POSIX `.sh` 腳本（`design-gate-hook.sh`、`verify-video.sh`、`add-music.sh`、`convert-formats.sh`、`mix-voiceover.sh`），於 Windows 11 原生 PowerShell 無法直接執行。
- **Brand Asset Protocol 借鏡與風險**：其強調「先出三個方向初稿供選擇」、「明確指出模型預設 AI slop 審美並要求從題材長出設計」、「品牌研究員使用真實資產不憑空假造」極具方法論價值；但實務上須以「使用者明確提供之自有授權資產」取代自動網路抓圖。
- **結論**：**不安裝 `huashu-design` 整包**（安檢 `EXIT=2` 未完整覆蓋 200 個二進位檔、`verify-video.sh` 含不安全 `eval`、`SKILL.md` 超出預算且含大量 POSIX 腳本）；僅萃取「三方向初稿＋反 AI slop 檢查＋自製 `DESIGN.md`」方法論。

---

## 4. 倉庫 MIT 授權 vs 第三方品牌素材權利邊界

無論參考 `VoltAgent/awesome-design-md`（134 份品牌 `DESIGN.md`）或 `alchaincyf/huashu-design`，皆必須嚴格區分以下兩層法律與授權邊界：

| 層級 | 授權狀態 | 允許與禁止範圍 |
| :--- | :--- | :--- |
| **倉庫本身之 Markdown 結構、工具腳本與範本框架** | MIT（由倉庫作者宣告） | 可於保留版權聲明下參考結構、改寫範本與借鏡設計模式 |
| **第三方品牌商標（Logo）、專屬商務字型、官方產品截圖與內附 `.mp3`/圖片樣張** | **歸原權利人所有（非 MIT 涵蓋）** | **嚴禁**將他人商標、受版權保護字型（如商業字體檔案）或未授權官方截圖直接納入商業專案或假定可隨 MIT 自由重製；字型須替換為已確認開源授權字體（如 Google Fonts `Inter`、`Noto Sans TC`、`JetBrains Mono`），圖片與圖示改用自製或明確 `CC0`/`MIT` 授權素材 |

---

## 5. 自製合規 `DESIGN.md` 範本結構（零第三方侵權素材）

萃取 `awesome-design-md`（`Overview` / `Colors` / `Typography` / `Layout`）與 `huashu-design`（反預設 AI slop、明確元件狀態）之精華，制定可直接落地於本機前端專案與 `generative_ui` 的精簡合規範本結構：

```markdown
# DESIGN.md — <專案名稱>

## 1. Overview & Anti-Slop Constraints
- 目標產品與受眾：一句話界定介面用途與語氣（例如：開發者資料儀表板，冷靜高資訊密度）。
- 禁用預設模板清單：明列禁止滑回的無關預設樣式（例如禁止無意義霓虹漸層或假 01/02/03 裝飾編號）。

## 2. Color Tokens (Semantic)
- Surface：`--bg-canvas`、`--bg-surface`、`--bg-elevated`
- Text：`--text-primary`、`--text-secondary`、`--text-muted`（明定對比度 >= WCAG AA 4.5:1）
- Brand & Semantic：`--accent-primary`、`--status-success`、`--status-warn`、`--status-danger`

## 3. Typography (Open-License Only)
- Font Stack：僅列已確認授權之系統字體或開源字體（如 `Inter`, `Noto Sans TC`, `JetBrains Mono`），**不引用未授權商業字型**。
- Type Scale：H1 / H2 / H3 / Body / Caption / Mono 之字級、行高與字重。

## 4. Layout, Spacing & Responsive Strategy
- Spacing Scale：4px / 8px 基準倍數表。
- Grid & Container：最大寬度、斷點（mobile / tablet / desktop）與留白原則。

## 5. Component States & Asset Provenance
- 互動狀態：default / hover / focus-visible / active / disabled / loading / empty / error。
- 資產來源聲明：僅使用專案自有 SVG／圖示（如 MIT 授權 Lucide）與使用者明確提供之合法品牌素材。
```
