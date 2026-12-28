# `data-deidentification` 安全掃描、台灣個資脫敏缺口矩陣與 `auto-edit-workspace` 七停點對照報告

- **對應任務**：`T-20261227-05`
- **盤點日期**：`2026-12-27`
- **來源筆記**：[`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`](../notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md)
- **合規邊界**：全程僅使用**合成假資料**實測，嚴禁接觸任何真實個人資料；暫存 clone 於掃描完成後立即刪除，未全域安裝任何外部套件。

---

## 1. `dean9703111/data-deidentification` 全庫靜態安全掃描

- **查驗版本**：`https://github.com/dean9703111/data-deidentification`（`MIT`），固定 HEAD SHA **`a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13`**。
- **掃描工具**：`agent-safety-checks/tools/verify_agent_skill_pack_safety.py --pack`（淺層 clone，停用 `core.symlinks` 與 `core.hooksPath`）。
- **掃描結果**：**`EXIT=2`（`INCOMPLETE`）— 已掃描 `222` 個檔案，`FAIL 0`、`REVIEW 4`、`UNSCANNED 47`**。
  - **`REVIEW 4`（人工複核全屬非執行期開發範本）**：
    1. `.git/hooks/pre-receive.sample`（Git 內建範例）
    2. `.specify/scripts/bash/check-prerequisites.sh:89`（`eval $_paths_output`，Spec-Kit 開發輔助腳本）
    3. `.specify/scripts/bash/setup-plan.sh:32`（同上）
    4. `.specify/scripts/bash/setup-tasks.sh:27`（同上）
    - 應用程式主體 `src/**`（`src/core/*`、`src/formats/*`、`src/ui/*`）**`FAIL 0`、`REVIEW 0`**。
  - **`UNSCANNED 47`**：全數為文件截圖（`.playwright-mcp/*.png`、`docs/screenshots/*.png`）、範例與測試二進位檔案（`examples/`、`public/samples/*.{docx,pdf,xlsx}`、`tests/fixtures/*.{docx,pdf,xlsx}`、`scripts/assets/scan/*.{png,jpg}`）。

---

## 2. 合成假資料實測：台灣個資脫敏覆蓋率與缺口矩陣

2026-12-27 修補後以 14 組純合成文字重測 [health-bank-toolkit@41a982f](https://github.com/SanHsien/health-bank-toolkit/blob/41a982fe59c5d484c517153ca414afecd9f185ab/tools/health_bank_parser.py) 的 `anonymize_text(..., addresses=True)`，以及 [agent-safety-checks@0333402](https://github.com/SanHsien/agent-safety-checks/blob/0333402431bb739a27da3e09c6aa731bc96c3e44/tools/screen_privacy.py) 的 `redact_text` 與 `inspect_ocr_text`。樣本包含 3 種身分證寫法、4 種手機格式，另有市話、地址、生日、Email、統編、車牌和銀行帳號各 1 組。文件格式與 `data-deidentification` 欄只對照實作，未用真實文件測試。

文字遮蔽與整張截圖的處置是兩項不同檢查。手機樣本的 OCR 文字會遮蔽，單憑手機號碼不會觸發 `drop_image`，原圖仍可能看得到號碼。身分證的 3 組樣本均會觸發 `drop_image`。

| 合成測試項目 | `health-bank-toolkit` 實測結果 | `agent-safety-checks/screen_privacy.py` 實測結果 | `data-deidentification` 架構能力 | 缺口與處理判斷 |
| --- | --- | --- | --- | --- |
| 台灣身分證（帶標籤／裸字串／JSON 內） | **全遮**（`[ID_REDACTED]`） | **全遮**（`[身分證]`＋`drop_image`） | 支援＋檢查碼驗證（`twid.ts`） | 三者皆已覆蓋 |
| 台灣手機 `09xx-xxx-xxx` | **遮蔽**（`[PHONE_REDACTED]`） | **遮蔽**（`[手機]`） | 支援（`libphonenumber-js`） | 三者皆已覆蓋 |
| **國際格式台灣手機 `+886-9xx`** | **遮蔽**（`[PHONE_REDACTED]`） | **修補後遮蔽**（`[手機]`） | 支援 | [0333402](https://github.com/SanHsien/agent-safety-checks/commit/0333402431bb739a27da3e09c6aa731bc96c3e44) 修正原先漏遮。連字號、空格含前導 0、無分隔符號三種寫法均通過 |
| 台灣市話 `(02)2345-6789` | **遮蔽**（`[PHONE_REDACTED]`） | 不遮（設計刻意控誤報） | 支援 | `screen_privacy.py` 維持低誤報定位即可 |
| 台灣地址（縣市區路號） | **遮蔽**（`[ADDRESS_REDACTED]`） | 不遮（註：僅 NFKC 轉半形冒號） | 支援 | 文件類走 `data-deidentification`／`health-bank-toolkit` |
| 民國生日（`民國80年05月12日`） | **遮蔽**（`[BIRTHDATE_REDACTED]`） | 不遮 | 支援 | 維持領域分工 |
| Email（`demo.user@example.invalid`） | 不遮（健保表單少見） | **遮蔽**（`[email]`） | 支援 | 依用途互補 |
| 統一編號／車牌號碼 | 不遮 | 不遮 | 統編和車牌須分開核對 | 車牌未確認有內建規則，另設自訂規則並人工覆核 |
| **銀行帳號 `012-1234-5678-9012`** | **部分誤中市話正則**（變成 `[PHONE_REDACTED]-9012`，殘留末 4 碼） | 不遮 | 內建 IBAN，不能推定可覆蓋台灣一般帳號，需自訂規則或人工覆核 | 記為 `health-bank-toolkit` 邊界案例（醫事文件少見但須留意正則順序） |
| **PDF／DOCX／XLSX 結構層脫敏** | 僅支援健保 HTML／ZIP | 僅純文字 OCR 檢核 | **PDF 文字重建（`pdf.ts`＋`ttf-subset.ts`）＋Excel 處理文字儲存格，僅清空[已無引用的共用字串](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/src/formats/xlsx.ts#L178-L225)＋DOCX XML（`docx.ts`）＋離線 OCR** | **最大互補價值**：非 HTML 辦公文件脫敏目前為本機空白 |

---

## 3. `auto-edit-workspace` 七停點契約 vs `SanHsien/video-autopilot-kit`

| `auto-edit-workspace` [四個主流程停點與三個條件停點](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/AGENTS.md#L63-L73)（MIT / CC BY 4.0） | `SanHsien/video-autopilot-kit` 現行模組對照 | 差異與可借鏡處 |
| --- | --- | --- |
| ① 剪輯清單（粗剪刪段確認） | `src/longform_maker/plan_gate.py`、`script_gate.py` | 已有程式閘門；可補「人類一眼核對之精簡 Markdown 清單＋單向覆寫鎖」 |
| ② 構圖／比例 | `src/silent_vlog_maker/shorts_vertical.py` | 已覆蓋直式裁切 |
| ③ 分鏡表 | `src/capcut_helpers/caption_broll_matcher.py`、`broll_audit.py` | 已覆蓋 B-roll 配對與稽核 |
| ④ 預覽／⑤ 收到修改要求才開啟剪輯台 | `src/longform_maker/gate_core.py`、`path1_core.py` | `auto-edit-workspace` 將中間檔留於 `work/` 並以結構化「修改單」驅動局部重跑，值得納入 `video-autopilot-kit` 迭代文件 |
| ⑥ 需要選背景或配樂時預覽／⑦ 需要補錄時開啟補錄台 | `src/audio_first_compositor.py`、`src/capcut_helpers/mute.py` | 補錄與破音字把關可直接銜接 `SanHsien/voice-advisor`（見 `T-20261227-01`） |
| **輸出前先去除相近畫格，再對保留畫格執行 OCR** | `src/silent_vlog_maker/frame_audit.py`、`src/longform_maker/screen_clean.py` | [內建辨識](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/shared/template/tools/lib/screen-read.mjs#L23-L52)用 macOS Vision，另有外部 OCR 介面。Windows 預設略過，[仍可輸出影片](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/shared/template/tools/lib/deliver.mjs#L613-L620)，須另驗證隱私檢查有執行。`video-autopilot-kit` 在 Windows 11 可直接串接本機 `agent-safety-checks/tools/screen_privacy.py` 補上跨平台螢幕錄影隱私檢核 |

---

## 4. 採納／補丁／不搬運決策表

| 項目 | 決策 | 具體理由與下一步 |
| --- | :---: | --- |
| `dean9703111/data-deidentification` 作為辦公文件（PDF／DOCX／XLSX）脫敏候選 | **按需使用（不搬運改寫）** | 全庫掃描未完整。先隔離試用合成資料，依[格式限制](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/README.md#L263-L272)覆核混合 PDF 的影像層、Excel 非文字欄及仍被引用的共用字串 |
| `agent-safety-checks/tools/screen_privacy.py` 補 `+886-9xx` 台灣國際手機規則 | **已補丁（`0333402`）** | 合成實測已證明原規則漏遮 `+886-912-345-678`，已於 `SanHsien/agent-safety-checks@0333402` 補齊正則與單元測試並通過雙版本 Python 測試 |
| `video-autopilot-kit` 吸收「`work/` 中間檔＋修改單」與 Windows 螢幕錄影隱私檢核 | **文件／設計借鏡（不整包搬運 `auto-edit-workspace`）** | `auto-edit-workspace` 綁定 `hyperframes@0.9.28` 且內含多份二進位模型與 macOS 腳本；只提取停點契約與結合本機 `screen_privacy.py`，並標註原作者林鼎淵（`MIT`／`CC BY 4.0`）出處 |

## 2026-12-29 落實

螢幕錄影隱私檢核已實作於 `SanHsien/video-autopilot-kit@0ceaf58`，銀行帳號遮蔽已補於 `SanHsien/health-bank-toolkit@639d913`。理由與驗證見[落實結果](evidence/written-evals-implemented-20261229.md)。
