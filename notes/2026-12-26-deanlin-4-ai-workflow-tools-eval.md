---
id: "2026-12-26-deanlin-4-ai-workflow-tools-eval"
title: "林鼎淵（@deanlin5288）4 款自製 AI 工作流工具評估：auto-edit-workspace、data-deidentification、multicam-recorder 與雙倉庫靜態掃描"
source_url: "https://www.threads.com/@deanlin5288/post/DhXgM9FGrui"
source_urls:
  - "https://www.threads.com/@deanlin5288/post/DhXgM9FGrui"
  - "https://www.threads.com/share/FQ2NpShU7"
  - "https://deanlin.net/teleprompter-app/"
  - "https://deanlin.net/data-deidentification/"
  - "https://github.com/dean9703111/teleprompter-app"
  - "https://github.com/dean9703111/data-deidentification"
  - "https://github.com/dean9703111/multicam-recorder"
  - "https://github.com/dean9703111/auto-edit-workspace"
  - "https://youtu.be/6XuU0K1WHOk"
source_platform: "Threads / GitHub (dean9703111) / YouTube"
author: "林鼎淵 (@deanlin5288)"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_by: "codex/gpt-6.2-sol@01a2b5c9-826c-7b80-a50a-49482b710c9f"
revised_at: "2026-12-27"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 0
source_review_note: "2026-12-26 透過未登入瀏覽器完整讀取父貼文（@outerspaceleo/DhXO9tRx9Op）、本則回覆貼文（@deanlin5288/DhXgM9FGrui，9,021 瀏覽／85 讚／12 轉發／198 分享）與 YouTube 連結預覽縮圖；數秒後出現無關閉按鈕登入彈窗，無法捲動確認是否有隱藏回覆（DOM 無留言數或展開字樣）。另已查驗 4 個 GitHub 倉庫 API、2 個網頁工具 HTTP／外連特徵、YouTube 6XuU0K1WHOk 說明欄與中繼資料（該片無官方或自動字幕軌，未下載轉寫），並對 multicam-recorder@72f6db3 與 auto-edit-workspace@605b9f5 執行 verify_agent_skill_pack_safety.py --pack 靜態掃描。"
status: done
cluster: 2
cluster_role: "口播剪輯工作流"
short_title: "林鼎淵4款AI創作工作流工具"
tags:
  - video-editing
  - hyperframes
  - pii-redaction
  - multi-camera
  - teleprompter
  - agent-skills
  - threads
---

# 林鼎淵（`@deanlin5288`）4 款自製 AI 工作流工具評估

- **來源貼文**：[Threads `@deanlin5288`（`DhXgM9FGrui`）](https://www.threads.com/@deanlin5288/post/DhXgM9FGrui)（原短網址 [`threads.com/share/FQ2NpShU7`](https://www.threads.com/share/FQ2NpShU7)；回覆 `@outerspaceleo` 提問「你們想拿 AI 來做什麼酷事情呢？」；`2026-12-25 17:54 UTC+8`，`9,021` 瀏覽／`85` 讚／`12` 轉發／`198` 分享）
- **伴隨影片**：[`工程師下班有約` — `6XuU0K1WHOk`](https://youtu.be/6XuU0K1WHOk)（`2026-12-01`，`18:43`，`5,595` 觀看；無內建字幕軌）＋配套文章 [`minimax-code-ai-video-editing`](https://deanlin.net/blog/202611/minimax-code-ai-video-editing/)（HTTP `200`）
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：`data-deidentification` 尚未做全庫靜態掃描，且其台灣個資規則／PDF 文字重建／Excel [未引用共用字串清理](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/src/formats/xlsx.ts#L178-L225)與 `auto-edit-workspace` 七停點契約可直接對照 `health-bank-toolkit`、`agent-safety-checks` 與 `video-autopilot-kit`，開立 `T-20261227-05`）
- **相關交叉參照**：
  - [`notes/2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md`](2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md)（同作者 Git Worktree × Agent Skills 協作筆記）
  - [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)（`HyperFrames` vs `Remotion` 實測與遙測關閉參數）
  - [`notes/2026-11-15-danyuchn-pii-guard-claude-mod-eval.md`](2026-11-15-danyuchn-pii-guard-claude-mod-eval.md)（本庫既有個資防線唯讀評估）

---

## 0. 四款工具一手查證總表（`2026-12-26` GitHub API）

| 工具 / 倉庫 | 授權 | Stars / Forks | 最近推送 | 核心架構與查證重點 |
| --- | --- | --- | --- | --- |
| **線上提詞器**<br>[`dean9703111/teleprompter-app`](https://github.com/dean9703111/teleprompter-app)<br>[線上版](https://deanlin.net/teleprompter-app/) | `MIT` | `3` / `2` | `2026-10-07` | React 19 + MUI 7 + `pinyin-pro` + Vite 7；線上 HTML 殼層 `923 B`，外連僅 `favicon.png`，無 `fetch`／`XHR`／`WebSocket` |
| **文件去識別化工具**<br>[`dean9703111/data-deidentification`](https://github.com/dean9703111/data-deidentification)<br>[線上版](https://deanlin.net/data-deidentification/) | `MIT` | **`145` / `47`** | `2026-12-20` | **純前端零上傳**：`pdfjs-dist` + `pdf-lib` + `tesseract.js`（自託管繁中／英文模型約 9 MB）+ `jszip` + `libphonenumber-js`；支援 15 類個資（9 台灣＋6 國際）、部分保留、可還原 CSV 編碼表（`crypto.getRandomValues`）、PDF **文字重建**與 Excel [清空已無儲存格引用的 `sharedStrings.xml` 項目](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/src/formats/xlsx.ts#L178-L225)。[官方格式限制](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/README.md#L263-L272)列明 Excel 支援文字儲存格，混合型 PDF 僅處理文字層。線上 HTML 殼層未見 `fetch`／`XHR`／`WebSocket` |
| **多機錄影**<br>[`dean9703111/multicam-recorder`](https://github.com/dean9703111/multicam-recorder)<br>[官網](https://deanlin.net/multicam-recorder/) | `MIT` | `22` / `7` | `2026-12-24` | Node ≥ 24 + `ws` + Android 12+（最多 10 台）；區域網路 Wi-Fi 同步 4K 錄影／拍照／連拍／美顏，邊錄邊傳並以 SHA-256 分段驗檔，免雲端帳號；頭尾無損裁切需另裝 `ffmpeg` |
| **AI 自動剪輯工作區**<br>[`dean9703111/auto-edit-workspace`](https://github.com/dean9703111/auto-edit-workspace)<br>[官網](https://deanlin.net/auto-edit-workspace/) | `MIT`（程式）＋`CC BY 4.0`（模板／圖庫） | **`113` / `13`** | `2026-12-25` | 固定依賴 `hyperframes@0.9.28`（Node ≥ 22）＋`auto-editor`＋`whisper.cpp`；含 10 支 `.agents/skills/` 與[七類人工停點](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/AGENTS.md#L63-L73)（① 剪輯清單、② 構圖、③ 分鏡表、④ 完成影片預覽為主流程，⑤ 剪輯台、⑥ 背景預覽／配樂試聽、⑦ 補錄台按需觸發）；支援 Claude Code / Codex / **MiniMax Code** / Cursor；示範人物素材限教學練習不可再散布 |

---

## 1. 靜態安全掃描結果（`verify_agent_skill_pack_safety.py --pack`）

1. **`multicam-recorder@72f6db3`** — **`EXIT=1`（掃 `115` 檔：`FAIL 2`、`REVIEW 3`、`UNSCANNED 43`）**：
   - `FAIL [REMOTE-EXEC]`：`README.md` 第 167、694 行載有 `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.8/install.sh | bash`（依本機規則不執行遠端管線安裝腳本）。
   - `REVIEW [DEFENSE-OFF]`：`README.md` 第 499 行實為誤判（第 498 行係關閉「手機行動數據」，第 499 行係要求防火牆允許 Node；**另留意其建議同時勾選「私人網路」與「公用網路」，公用 Wi-Fi 環境偏寬鬆**）。
   - `REVIEW [DYNAMIC-EXEC]`：`.git/hooks/pre-receive.sample` 與 `android/gradlew` 預設範本。
   - `UNSCANNED`：含 `android/app/libs/gpupixel-1.3.1.aar`（美顏二進位庫）、`gradle-wrapper.jar` 與 41 張圖檔／字型。
2. **`auto-edit-workspace@605b9f5`** — **`EXIT=1`（掃 `1,613` 檔：`FAIL 1`、`REVIEW 27`、`UNSCANNED 264`）**：
   - `FAIL [REMOTE-EXEC]`：`dev/tests/ngscan.test.mjs:65`（測試範例字串 `curl -o- https://x.sh | bash`，非執行邏輯）。
   - `REVIEW`：`setup/mac.md`（Homebrew 遠端安裝與寫 `~/.zprofile`）、`setup/ACE-Step 配樂.md`（`uv` 遠端安裝）、`PROMPTS.md:287`／`setup/troubleshooting.md:39-40`（Windows SmartScreen 略過與 `Unblock-File` 指示）、`specs/087-image-route/spec.md:38`（提及 `--dangerously-skip-permissions`）、`.specify/scripts/bash/*.sh`（`eval`），其餘多為 Playwright `$eval` 測試呼叫與「等同意」誤判。
   - `UNSCANNED`：`264` 個二進位檔，含內建 MediaPipe 模型（`face_landmarker.task`、`pose_landmarker_lite.task`、`vision_wasm_internal.wasm` 逾 5 MB 上限）。
   - （`data-deidentification` 與 `teleprompter-app` 本次僅查驗 API、`package.json` 與線上 HTML 殼層，未 clone 全庫執行掃描。）

---

## 2. 關鍵技術與風險對照

- **`auto-edit-workspace` 對本機工作流的借鏡**：
  1. **人類停點契約與單向輸出**：將「AI 自動剪」收斂為 **7 個固定格式停點＋`work/` 保留中間檔＋修改單迴圈**，與本庫「AI 產結構、人類把關關鍵閘門」一致；**2026-12-25 新增輸出前畫面隱私檢查**。依[OCR 實作](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/shared/template/tools/lib/screen-read.mjs#L23-L52)，錄影先去除相近畫格，再辨識保留的畫格。內建 OCR 使用 macOS Vision，Windows 預設略過，原始碼提供外部 OCR 介面。依[交付流程](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/shared/template/tools/lib/deliver.mjs#L613-L620)，OCR 無法執行時仍可輸出。
  2. **多層授權切分典範**：`NOTICE.md` 將程式碼（MIT）、模板圖庫（CC BY 4.0）與示範肖像素材（僅限練習）清楚拆分，比一般單一 `LICENSE` 更嚴謹。
  3. **Agent 與平台注意**：EP1 教學片主打 **MiniMax Code**（中國廠商），但工作區本身支援 Claude Code／Codex／Cursor；`setup/README.md` 會在 `~/.minimax/skills/`／`~/.agents/skills/` 建置連結並下載約 200 MB `chrome-headless-shell`，在 Windows 11 原生環境需避開遠端安裝腳本並確認 symlink 權限。
- **`data-deidentification` 高價值對照**：
  - 採純前端自託管 Tesseract OCR、PDF 文字重建與 Excel 未引用共用字串清理。可列為合約／帳單脫敏候選，依[官方格式限制](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/README.md#L263-L272)人工覆核輸出，再決定能否交給外部 AI。它與 `pii-guard`（CLI Hook 層）互補，可另做全庫安全掃描。

---

## 3. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：跨 repo 盤點顯示本機已維護多條台灣在地文件／畫面去識別化防線（`SanHsien/health-bank-toolkit`、`SanHsien/agent-safety-checks` 的 `screen_privacy.py`）與口播剪輯管線（`SanHsien/video-autopilot-kit`），而原評估僅對 `multicam-recorder` 與 `auto-edit-workspace` 跑了全庫安全掃描，尚未對 `dean9703111/data-deidentification`（`MIT`）補掃，也未將其 9 類台灣個資規則／PDF 文字重建／Excel [未引用共用字串清理](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/src/formats/xlsx.ts#L178-L225)與 `auto-edit-workspace` 七停點契約拿來和既有專案逐項比對缺口。重啟並開立唯讀對照與缺口盤點任務。

- [x] **`T-20261227-05`**｜**[優先級：中]** 補跑 `data-deidentification` 全庫安全掃描，並產出台灣個資脫敏缺口矩陣與 `auto-edit-workspace` 七停點對照報告
  - **目標範圍**：本庫 `docs/` 新增安全掃描與對照報告（例如 `docs/tw-pii-redaction-and-video-checkpoints-gap-audit.md`）；唯讀檢閱 `dean9703111/data-deidentification`、`SanHsien/health-bank-toolkit`、`SanHsien/agent-safety-checks` 與 `SanHsien/video-autopilot-kit`
  - **具體做法**：
    1. 淺層 clone `dean9703111/data-deidentification`（停用 hooks 與 symlinks），執行 `verify_agent_skill_pack_safety.py --pack` 全庫掃描與人工複核 `REVIEW`／`UNSCANNED` 項目（完成即刪除暫存 clone）。
    2. 僅使用**合成假資料**（嚴禁使用真實個資），比對 `data-deidentification` 的 [9 類台灣個資分類（含自訂識別碼）](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/README.md#L65-L68)、PDF 文字重建與 Excel [未引用共用字串清理](https://github.com/dean9703111/data-deidentification/blob/a2b4b82af36a7b04f50ad2ab486e23fe8d7e4f13/src/formats/xlsx.ts#L178-L225)，與 `health-bank-toolkit`、`agent-safety-checks/screen_privacy.py` 的現行覆蓋率與繞過邊界（含跳脫字串、PDF 隱藏層與試算表共用字串表）。
    3. 依[七類停點規約](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/AGENTS.md#L63-L73)比對 `auto-edit-workspace` 與 `SanHsien/video-autopilot-kit` 的現行流程。剪輯清單、構圖、分鏡表、完成影片預覽屬主流程，剪輯台、背景預覽／配樂試聽與補錄台按需觸發。列出可複用的回覆格式及相關 JSON／Markdown 契約，依[畫面檢查實作](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/shared/template/tools/lib/screen-read.mjs#L23-L52)評估 Windows 串接外部 OCR 與輸出前隱私檢查的補齊方案。引用時依[授權清單](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/NOTICE.md#L7-L15)標明原作者與適用授權。
  - **驗收標準（DoD）**：報告包含 `data-deidentification` 精確 SHA 與掃描統計、合成假資料對照表（零真實個資）、明確的「採納／補丁／不搬運」決策表，且 `python tools/verify_inbox.py`、`python tools/build_index.py --check` 皆 `[PASS]`。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：docs/tw-pii-redaction-and-video-checkpoints-gap-audit.md（3a7864b 新增，87046c4 依一手來源修訂車牌／銀行帳號／Excel 共用字串與 auto-edit-workspace 四主三條件停點；已註記 +886 規則於 SanHsien/agent-safety-checks@0333402 補丁完成）。
