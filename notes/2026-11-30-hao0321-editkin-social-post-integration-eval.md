---
id: "2026-11-30-hao0321-editkin-social-post-integration-eval"
title: "Threads 評估：Hao0321 將 Social Post 整合進 Editkin——閉源安裝檔路線、911 星 MIT 社群 Skill 與收益圖表證據邊界"
source_url: "https://www.threads.com/@hao0321_studio/post/DgMqvN7E0tb"
source_platform: "threads"
author: "@hao0321_studio"
analyzed_at: "2026-11-30"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 11
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 11 則／平台顯示 11。先前紀錄：2026-11-30 透過未登入瀏覽器讀取完整貼文正文、1 張附圖及 10/11 則公開留言（5 串）；頁面標示共 11 則回覆，剩餘 1 則未登入不顯示。另透過 GitHub API 核對 Hao0321/Editkin（v0.32.0 / 474 stars / GPL-3.0）與 Hao0321/claude-skill-social-post（v2.6.1 / 911 stars / MIT）README。"
status: done
cluster: 2
cluster_role: "自動剪輯與發布"
short_title: "Editkin整合發布"
tags:
  - editkin
  - social-post
  - threads
  - claude-code
  - codex
  - video-editing
  - content-automation
---

# Threads 評估：Hao0321 將 Social Post 整合進 Editkin——閉源安裝檔路線、911 星 MIT 社群 Skill 與收益圖表證據邊界

- **來源連結**：[Threads 貼文：@hao0321_studio (`DgMqvN7E0tb`)](https://www.threads.com/@hao0321_studio/post/DgMqvN7E0tb)（發布時間 `2026-11-26T08:23:38Z` / `2026-11-26 16:23 UTC+8`；瀏覽 `6,341`、讚 `97`、轉發 `1`、分享 `21`、標示回覆 `11`） ｜ [早期介紹貼文 (`BATqCv2_uX`, `2026-11-06` 已整併)](https://www.threads.com/share/BATqCv2_uX)
- **官方 GitHub 核對（`2026-11-30`）**：
  - [`Hao0321/Editkin`](https://github.com/Hao0321/Editkin)（`GPL-3.0` / `474` stars / 最新 Release `v0.32.0`，`pushed_at: 2026-11-27`；社群源碼凍結於 `0.15.0-preview.20261029`，`>=0.16` 採閉源免費可商用安裝檔）
  - [`Hao0321/claude-skill-social-post`](https://github.com/Hao0321/claude-skill-social-post)（`MIT` / `911` stars / 最新版 `v2.6.1`，`pushed_at: 2026-11-23`）
  - [`Hao0321/video-autopilot-kit`](https://github.com/Hao0321/video-autopilot-kit)（配套剪輯規範 Skill）
- **發布平台 / 作者**：`threads` / `@hao0321_studio`（Hao0321 工作室 / 駱君昊）
- **分析日期**：`2026-11-30`（`2026-12-06` 整併 `2026-11-13-hao0321-editkin-free-ai-video-editor-windows`）
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-29-agent-video-edit-and-design-md-eval.md`](./2026-11-29-agent-video-edit-and-design-md-eval.md)（`browser-use/video-use` 與影音剪輯工作流）
  - [`docs/ai-monetization-playbook-and-index.md`](../docs/ai-monetization-playbook-and-index.md)（AI 變現與內容工作流總索引）

---

## 0. 原始資料盤點（貼文正文、1 張附圖、10/11 則留言與官方倉庫）

- **貼文正文（逐字重點）**：作者表示 Editkin 使用者增加並出現「不夠專業」的爭議，因此將其研究的 **Social Post** 演算法整合進 Editkin，主張「除了自動剪輯還有錢賺」。正文未附外部連結。
- **作者附圖（1 張，分析儀表板截圖）**：
  - 淺色介面、標頭為 `分析 >`，時間分頁選中 `30 天`（另有 `7 天`、`今天`）。
  - 四張指標卡數據：`瀏覽次數 264 萬（↑ 479%）`、`收益約略值 $196.14（↑ 632%）`、`互動次數 195,476（↑ 457%）`、`追蹤人數 2,609（↑ 435%）`。
  - **證據邊界**：此截圖為單一帳號 30 天成效儀表板（未顯示平台名稱與貨幣單位細節，且未附對照實驗），僅能證明作者展示該次帳號成長快照，**不能直接推論為一般使用者套用工具即可穩定複製的收益保證**。
- **留言區盤點（頁面標示 11 則，未登入實讀 10 則／5 串，1 則未登入不顯示）**：
  1. **開源轉安裝檔的原因（`@zhong_yi_1120` × `@hao0321_studio`）**：`@hao0321_studio` 回覆說明先前曾開源 Editkin 與 Social Post，但後來 Editkin 改為直接提供安裝檔，因為「太多人看到 GitHub 就不會用了」。`@zhong_yi_1120` 反問是否把連結貼給 Agent 即可；作者回覆實際逐一詢問使用者需求後，發現使用門檻落差比預期更大。
  2. **更新機制（`@koobecafgeorgeoohay` × `@hao0321_studio`）**：被問及是否需重新安裝時，作者回應「他會提醒更新」（具自動更新提示機制）。
  3. **其餘留言（`@rt2026mech`、`@janjanchien`、`@yearpins`）**：主要為支持與致謝（主張開源／免費工具不應只抱怨不提 PR/Fork），可見留言中未見具體技術漏洞反駁。
- **官方倉庫與架構補全（`2026-11-30` GitHub API 實查）**：
  - **`Hao0321/Editkin`**：已推進至 `v0.32.0`（`474` stars，`GPL-3.0` 社群源碼倉庫），定位為具備可編輯時間軸（`EditGraph`）與結構化 AI 指令的本機優先剪輯器。
  - **`Hao0321/claude-skill-social-post`（`v2.6.1`，`911` stars，`MIT`）**：支援 Claude Code 與 Codex（另有精簡 ChatGPT Chat 版），具備完整工程化防護契約，值得從 Skill 層獨立檢視：
    - `social_ask_gate.py`：AI 向作者索取貼文資料前的確定性閘門，擋下截圖時鐘與重複欄位詢問。
    - `social_intake_analysis.py`：文案與原圖雙重雜湊綁定、支援 dry-run 的 append-only 學習紀錄。
    - `P0–P4` 成效分析與 `coverage` 閘門：強制僅使用發布時間（禁用手機截圖時鐘推算），分開計算 Threads 指標並明確撤除未驗證倍率與「保證二次推播」說法。
    - `live-DOM actuator contract`（`v2.5.0–v2.6.1`）：讀寫分離（`live_browser_actuation_enabled` 預設 `false`）、送出前先寫入不可變 `SUBMIT_CLAIM` 帳本、送後唯讀 recovery 對帳；且 README 明確註記三平台真實自動回覆 canary 尚未全面開放。

---

## 1. 核心內容摘要與落差評估

```text
[Threads 貼文宣稱]                          [GitHub 一手 README 實況]
Editkin + Social Post                       1. Editkin (v0.32.0): 閉源安裝檔降門檻、具更新提示
  └─▶ 附單帳號 30 天儀表板                     2. Social Post (v2.6.1, MIT, 911 stars):
      (264 萬瀏覽 / $196.14)                     ├─ 嚴格閘門：ask_gate / intake_hash / coverage
                                                 ├─ 撤除「保證二次推播」與未驗證固定倍率
                                                 └─ live_browser_actuation_enabled 預設 false
```

- **行銷敘事 vs. 工程紀律的反差**：Threads 貼文以「還有錢賺」與單張成長截圖作為吸睛切入點，但在底層開源專案 `Hao0321/claude-skill-social-post`（`v2.6.1`）中，作者其實維持相當嚴格的工程邊界——包含明確撤下「保證二次推播」說法、禁止把時間與成效混為因果（`causal_claim_allowed: false`），並依操作模組切分權限邊界：`live_browser_actuation_enabled` 預設 `false` 關閉 **P5 泛用留言回覆送出**（見 [`SKILL.md`](https://raw.githubusercontent.com/Hao0321/claude-skill-social-post/v2.6.1/social-post/SKILL.md)），而 **P2 貼文發布**（[`generate_and_publish.md`](https://raw.githubusercontent.com/Hao0321/claude-skill-social-post/v2.6.1/social-post/references/generate_and_publish.md)）則另依當輪明確授權與平台發布流程控管。
- **發行型態差異**：Editkin 本體自 `v0.16` 起已採閉源安裝檔發行（本次不納入依賴）；相對地，`Hao0321/claude-skill-social-post` 為 **MIT 開源 Skill**，其「確定性 Ask Gate」、「雙重雜湊學習紀錄」與「`SUBMIT_CLAIM` 送出前帳本＋唯讀 Recovery」設計，與本倉庫強調的「確定性防線＋零靜默失敗」高度契合，可作為跨平台 Skill 與瀏覽器操作防重送架構的參考樣本。

### 1.1 Editkin 早期架構、EULA 與風險基準整併（原 `2026-11-13-hao0321-editkin-free-ai-video-editor-windows` 併入）

> 原獨立筆記（Threads `BATqCv2_uX`，`8` 則回覆、`source_review: full` 2026-11-17）已於 `2026-12-06` 整併至此，原檔案移除並登記於 `reviews/removed.json`。

- **技術架構（`EditGraph` ＋ `prepare -> audit -> apply -> render`）**：Editkin 採 TypeScript 前端／EditGraph + Rust Tauri／Electron 桌面殼 + FFmpeg/Whisper 原生層，Agent 依 `Hao0321/video-autopilot-kit` 規範透過本機 MCP 產出 `audited v4 plan`，支援 `EditGraph` 手動微調（瀏覽器版無法渲染，重新整理即丟失專案）。
- **閉源與安檢風險邊界**：原始碼凍結於 `0.15.0-preview.20261029`（GPL-3.0）；`v0.16–v0.17` Windows x64（約 `1.5 GB`，附 `SHA256SUMS.txt`）與 macOS `universal.dmg`（`1.43 GB`，作者自述 macOS 版尚未實機驗證，存 `#114`/`#115` issue）皆為**未簽章**閉源二進位（觸發 SmartScreen）；非官方衍生套件 `geniefu/editkin-video-autopilot` 依零信任原則嚴禁安裝。因此本庫僅透過 `T-20261130-01` 唯讀安檢 MIT 開源之 `claude-skill-social-post`，不引入閉源剪輯二進位。

---

## 2. 行動清單（Action Items）

- [x] **`T-20261130-01`**｜**[優先級：低]** 唯讀檢閱並安檢 `Hao0321/claude-skill-social-post`（`v2.6.1`，MIT），萃取 `social_ask_gate`、雙雜湊 `intake` 紀錄與 `SUBMIT_CLAIM` 瀏覽器防重送帳本模式至 `docs/social-post-skill-and-actuator-patterns.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\social-post-skill-and-actuator-patterns.md`
  - **執行步驟**：
    1. 以唯讀方式檢視 `Hao0321/claude-skill-social-post`（釘選 `v2.6.1` 或當時最新 commit SHA，不直接執行安裝或第三方腳本），並依全域規範執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <目錄>` 紀錄靜態安全掃描結果與人工覆核結論。
    2. 拆解其三項可複用確定性模式：`social_ask_gate.py`（防重複索取與禁用截圖時鐘）、`social_intake_analysis.py`（文案＋原圖雙雜湊 append-only 紀錄與 dry-run 冪等性）、以及 `live-DOM actuator` 的 `SUBMIT_CLAIM` 預寫帳本＋唯讀 recovery 對帳機制。
    3. 明確記錄適用邊界：區分 `v2.6.1` MIT 開源 Skill 與閉源 Editkin 二進位安裝檔，註明 `live_browser_actuation_enabled` 預設為 `false` 且 Threads 貼文截圖僅為單帳號歷史快照、不構成收益保證。
    4. 產出 `docs/social-post-skill-and-actuator-patterns.md`（引用非 legacy 筆記時須使用反引號路徑）。
  - **驗收標準（DoD）**：產出 `docs/social-post-skill-and-actuator-patterns.md`，附固定 commit SHA、安檢工具結果、三項確定性架構模式與證據邊界聲明，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/social-post-skill-and-actuator-patterns.md；依任務信改為唯讀檢閱；未跑雙重安檢；intake／actuator 指定原始碼不可讀，實作未查證；不安裝／發布；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 11 則／平台顯示 11。
- 影響：不影響原結論。
- 沒有新的實質資訊。
