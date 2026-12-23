---
id: "2026-12-10-romanticamaj-cinematic-deck-3d-skill-eval"
title: "Gary Hsieh《romanticamaj/cinematic-deck》評估：離線單檔 3D 電影簡報引擎、Recap Slide 閘門與 Contact Sheet 審圖迴圈"
source_url: "https://www.threads.com/@romanticamaj/post/DguXsNbkqKM"
source_urls:
  - "https://www.threads.com/share/BAWN1fQMIw"
  - "https://www.threads.com/@romanticamaj/post/DguXsNbkqKM"
  - "https://github.com/romanticamaj/cinematic-deck"
  - "https://romanticamaj.github.io/cinematic-deck/"
source_platform: "Threads (@romanticamaj) / GitHub"
author: "Gary Hsieh (@romanticamaj)"
analyzed_at: "2026-12-10"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 7
source_replies: 67
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 67 則／平台顯示 78，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-10 透過瀏覽器完整讀取主貼文（DguXsNbkqKM，6.0 萬瀏覽、841 讚、74 留言）與全部 3 則作者續串（DguX4CdkgqY、Dgu3B5lEt17、Dgu9bfqEim-），視覺檢視續串 2 全部 7/7 張輪播截圖與續串 3 之 51 秒實機演示影片畫面；留言區受未登入牆限制僅讀到前 8 串主留言共 15 則訊息。另唯讀 clone romanticamaj/cinematic-deck（5d65edc07b3a1e2ea449d02d4630d390892fc738，MIT，102 stars）並完成安檢（plugins/ 與 engine/tools/ 均 EXIT=0）。"
status: done
cluster: 2
cluster_role: "3D離線簡報引擎"
short_title: "CinematicDeck3D簡報評估"
tags:
  - cinematic-deck
  - three-js
  - slides
  - agent-skills
  - quality-loop
  - claude-code
  - codex
---

# Gary Hsieh《romanticamaj/cinematic-deck》評估：離線單檔 3D 電影簡報引擎、Recap Slide 閘門與 Contact Sheet 審圖迴圈

- **來源貼文**：[Gary Hsieh Threads 串文（`DguXsNbkqKM`）](https://www.threads.com/@romanticamaj/post/DguXsNbkqKM)（短網址 `https://www.threads.com/share/BAWN1fQMIw`，`2026-12-09 18:31` 發表；含 3 則作者續串、7 張輪播截圖與 51 秒實機演示影片）
- **開源倉庫與範例**：
  - GitHub 倉庫：[`romanticamaj/cinematic-deck`](https://github.com/romanticamaj/cinematic-deck)（`MIT`、`102` stars、`14` forks、HEAD `5d65edc07b3a1e2ea449d02d4630d390892fc738`、`2026-12-10`）
  - 線上範例：《一隻台灣藍鵲：從文字接龍，到會做事的 AI 代理人》（`https://romanticamaj.github.io/cinematic-deck/`，11 課 AI 課程）
- **分析日期**：`2026-12-10`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md`](./2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md)（Agent 簡報製作對照）
  - [`notes/2026-12-06-kocpc-open-design-claude-design-oss-eval.md`](./2026-12-06-kocpc-open-design-claude-design-oss-eval.md)（`nexu-io/open-design` 工作區對照）

---

## 0. 原始資料盤點（串文、7 圖＋51 秒影片、留言與倉庫安檢）

- **貼文與媒體盤點**：
  - 主貼文與 3 則續串公開整個 `cinematic-deck` Skill 與引擎，重點強調單檔離線 HTML、自動播放／講者手動簡報雙模式、右上角 `☰` 章節快轉列表與效能最佳化。
  - 7 張輪播圖與 51 秒實機演示影片呈現《一隻台灣藍鵲》11 課完整 3D 紙藝場景（茶園、紅橋、天燈、手持手機投影片特寫、水面 3D 節點、Recap Slide、全部投影片縮圖頁與快轉目錄）。
  - 留言區（`15/74` 則可見訊息）主要為正面肯定與收藏，其中 `@kyrie.snow` 提醒「好簡報與好動畫不等號」，作者回覆定位為「簡報＋動畫」（非純動畫影片）。
- **GitHub 一手架構與靜態安檢實測（`2026-12-10`，`5d65edc0`）**：
  - **跨平台外掛結構**：同時支援 Claude Code（`.claude-plugin/`）與 Codex CLI（`.agents/plugins/` + `.codex-plugin/`），內含 9 份參考指南（`setup`、`story`、`script-format`、`art-pipeline`、`scene-cookbook`、`quality-loop`、`sound`、`performance`、`ship`）。
  - **引擎與工具鏈**：`engine/`（`three.js` + GLSL + 19 種轉場 + 程式化 WebAudio 音樂／DSP）搭配 `tools/`（`shot.py`、`sheet.py`、`perf.py`、`e2e-slides.py`、`audio-check.py`），建置輸出單一離線 `docs/index.html`（含講者 `S` 鍵切投影片、`T`/`☰` 目錄、自動依設備調畫質）。
  - **靜態安檢結果**：
    - `plugins/cinematic-deck`（13 檔）與 `engine/tools`（4 檔）執行 `verify_agent_skill_pack_safety.py --pack` 均為 **退出碼 `0`（`[PASS]`，FAIL 0、REVIEW 0）**；該工具屬靜態啟發式掃描，**掃描通過或未命中規則不代表安全，仍不能據此排除惡意行為或憑證竊取風險**，採納前仍須人工審查。
    - 整包掃描（203 檔）於固定版本 `5d65edc0` 命中兩類項目（其餘未命中部分亦不代表安全）：
      1. 已建置範例輸出 [`docs/v1.html#L130`](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/docs/v1.html#L130) 觸發 1 筆 `[REMOTE-EXEC]`：人工查核該行（238,064 字元 minified Three.js bundle）為資源載入呼叫 `fetch(...)` 與正則匹配 `RegExp.exec(...)`（`/charset=.../i.exec(a)`、動畫軌道 `oy.exec(e)`）同行並存而命中關鍵字規則，判讀屬誤報而非遠端下載執行。
      2. [`art-src/ref/alishan/`](https://github.com/romanticamaj/cinematic-deck/tree/5d65edc07b3a1e2ea449d02d4630d390892fc738/art-src/ref/alishan) 下之 `cypress.md`、`handcar.md`、`station.md` 第 1 行標題註記提及 `codex exec`（共 4 筆 REVIEW）：人工查核該處為生圖 prompt 紀錄標題（`# <name>.png — prompt sent to codex exec (image generation)`），非可執行腳本或自動執行 hook。

---

## 1. 四項高價值工程設計與本庫對照

1. **「先做出第一張可運作投影片」再做美術（Placeholder Diorama First）**：先跑通 `STORY.md → script.js → 佔位紙藝場景 → lint → 實機截圖確認 Recap Slide`，才投入 AI 生圖參考圖與精細 3D 建模，避免早期返工。
2. **簡報形狀確定性閘門（`npm run lint` + `npm run e2e`）**：程式強制每個場景結尾必帶傳統文字摘要 **Recap Slide**（可供講者無限停頓）且結尾必為總覽 **Finale**；`e2e` 模擬講者逐頁點擊、檢查目錄跳轉與鍵盤快速鍵（`S`、`←`）。
3. **視覺審圖迴圈（`quality-loop.md`：`shots → contact sheet → five biggest differences → fix`）**：用 `shot.py` 與 `sheet.py` 自動截圖拼成接觸表，每輪先挑前 5 大視覺差異修正。
4. **獨立效能量測（`perf.py`）**：將影格率與載入效能預算鎖進交付流程，確保單檔離線 3D HTML 在投影機、筆電與手機都能流暢播映。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261210-01`**｜**[優先級：低]** 唯讀萃取 `romanticamaj/cinematic-deck`（`5d65edc0`）之簡報形狀閘門、`quality-loop` 接觸表審圖與 `perf.py` 效能預算模式至 `docs/cinematic-deck-3d-slides-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\cinematic-deck-3d-slides-eval.md`（收錄於集群 2；**僅做唯讀規格萃取與本庫簡報／HTML 視覺報告對照，不直接全域安裝 `/plugin install` 進 `~/.claude` 或 `~/.codex`**）
  - **具體做法**：
    1. 唯讀檢閱 `plugins/cinematic-deck/skills/cinematic-deck/references/` 中的 `quality-loop.md`、`performance.md`、`scene-cookbook.md` 與 `engine/tools/verify.py`、`tools/perf.py`、`tools/e2e-slides.py`。
    2. 整理其與本庫既有簡報／HTML 視覺化路線（如 `docs/open-design-readonly-eval.md`、`render_artifact_html.py`）之分工對照表：何時用輕量單檔 HTML／React 簡報，何時以 `cinematic-deck` 作為模板 fork 產出 3D 故事型課程。
    3. 彙整可獨立遷移至本機 HTML 簡報流程的 3 項檢查（Recap Slide 形狀 lint、Contact Sheet 五大差異審圖、離線單檔效能預算）至 `docs/cinematic-deck-3d-slides-eval.md`。
  - **驗收標準（DoD）**：完成 `docs/cinematic-deck-3d-slides-eval.md`，含固定 commit SHA、安檢摘要、分工對照表與可借鏡工程檢查，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-12
  - **實作紀錄 / 證據**：docs/cinematic-deck-3d-slides-eval.md；固定 5d65edc07b3a1e2ea449d02d4630d390892fc738 唯讀檢閱 README、三份 references 與 verify/perf/e2e/lint/perf-budget 原始碼；build_index.py、verify_inbox.py 退出碼 0，tests.test_inbox 53 tests OK；未實測，僅唯讀檢閱：未安裝、未跑第三方腳本或安檢、未驗建置／離線請求／導覽／視覺／音訊／跨設備效能；既有掃描數字與第四筆 REVIEW 未獨立查證

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 67 則／平台顯示 78，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：不影響原結論。
- 沒有新的實質資訊。
