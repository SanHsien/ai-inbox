---
id: "2026-11-29-agent-video-edit-and-design-md-eval"
title: "LINE 舊筆記精選：Agent 剪輯（video-use）、DESIGN.md 規格庫與 VoxCPM2 開源語音評估"
source_url: "https://github.com/browser-use/video-use"
source_platform: "LINE 歷史筆記 / GitHub"
author: "社群分享（browser-use / VoltAgent / OpenBMB）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "來源為使用者 2026-04 至 2026-05 LINE 歷史筆記彙整；已透過 GitHub API 核對 browser-use/video-use、chenisan/13SoulMU、VoltAgent/awesome-design-md 之即時星數、授權與說明，並查證 tools.wingzero.tw/article/sn/3876 對應 VoxCPM2。"
tags:
  - video-use
  - design-md
  - voxcpm2
  - ai-video
  - generative-ui
status: pending
cluster: 2
cluster_role: "影音與設計規格"
short_title: "video-use與DESIGN.md"
---

# LINE 舊筆記精選：Agent 剪輯（video-use）、DESIGN.md 規格庫與 VoxCPM2 開源語音評估

- **來源連結**：[`browser-use/video-use`](https://github.com/browser-use/video-use) ｜ [`chenisan/13SoulMU`](https://github.com/chenisan/13SoulMU) ｜ [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) ｜ [`getdesign.md`](https://getdesign.md/) ｜ [VoxCPM2 介紹（wingzero.tw）](https://tools.wingzero.tw/article/sn/3876)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（轉貼整理 `2026-04-10`、`04-17`、`05-01`、`05-23` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`🔴 未做 (Pending)`

---

## 0. 原始資料盤點

- **官方倉庫與來源即時核對（`2026-11-29`）**：
  | 專案 / 工具 | 倉庫 / 連結 | 授權 / 星數 | 核心定位 |
  | :--- | :--- | :--- | :--- |
  | `video-use` | [`browser-use/video-use`](https://github.com/browser-use/video-use) | `MIT` / `31,724` stars | Edit videos with coding agents：讀素材資料夾、剪廢片與冗詞、補字幕、調色、音訊淡入淡出與動畫 overlay 輸出 `final.mp4` |
  | `13SoulMU` | [`chenisan/13SoulMU`](https://github.com/chenisan/13SoulMU) | 無明確授權 / `6` stars | AI-powered vertical video editor for 9:16 Reels（社群註記具 MCP 可接 Claude Code） |
  | `awesome-design-md` | [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) | `MIT` / `129,669` stars | 彙整知名品牌設計系統之 `DESIGN.md`（搭配 `getdesign.md`），放進專案即讓 Coding Agent 依規格生成一致 UI |
  | `VoxCPM2` | [wingzero.tw #3876](https://tools.wingzero.tw/article/sn/3876) | 開源模型（OpenBMB / 清華） | 短音訊聲音複製、純文字描述生成聲音、多語言 TTS 與情緒控制，可本機零成本部署 |
- **對分析的影響**：確認 `video-use`（31.7k stars）與 `awesome-design-md`（129.6k stars）皆為 MIT 高星活躍專案，與 `SanHsien/code-as-video-studio` 及前端 Generative UI 工作流高度互補；`13SoulMU` 僅 6 stars 且無明確授權，僅作備查不採納。

---

## 1. 核心內容摘要（5W1H 初篩）

- **What（三大非 OpenClaw 高價值工具方向）**：
  1. **Agent 接管剪輯決策（`video-use`）**：不同於 Remotion「用程式碼從零渲染畫面」，`video-use` 讓 Coding Agent 讀取真實影片／圖片／音訊素材，自主執行粗剪、去口水詞、補字幕、調色與音訊轉場，直接輸出成片。
  2. **機器可讀的設計系統（`DESIGN.md`）**：將顏色、字體、間距、元件樣式與整體視覺風格寫成結構化 `DESIGN.md`（「Prompt 決定做什麼，`DESIGN.md` 決定長什麼樣」），解決 AI 生成前端缺乏設計一致性的老問題。
  3. **本機開源語音複製（`VoxCPM2`）**：以短音訊還原音色、口音、情感與語速，或以自然語言描述從零捏聲，作為 ElevenLabs 等月費 SaaS 的本機替代方案。
- **Why（解決痛點）**：補齊「素材剪輯（`video-use`）」、「UI 視覺一致性（`DESIGN.md`）」與「本機零月費配音（`VoxCPM2`）」三塊內容與前端生產力拼圖。
- **How（整合概念）**：
  ```text
  前端 UI 開發：Prompt（功能需求） + DESIGN.md（視覺規格） ──▶ 一致風格介面
  影音剪輯管線：原始素材 + VoxCPM2 本機配音 ──▶ video-use Agent 粗剪/字幕/調色 ──▶ final.mp4
  ```
- **Key Metrics / Numbers**：`browser-use/video-use` `31,724` stars（MIT）；`VoltAgent/awesome-design-md` `129,669` stars（MIT）。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `SanHsien/code-as-video-studio`：現有偏重 Remotion / 程式化渲染；`browser-use/video-use` 展示的「素材理解＋去冗詞＋自動剪輯」可補強實拍／混合素材後製路線。
  - 前端專案與 `generative_ui`：可評估導入精簡版 `DESIGN.md` 範本取代散落於 Prompt 的零碎風格描述。
- **安全與授權閘門**：`video-use` 與 `awesome-design-md` 皆為 MIT，仍須先經唯讀檢閱與 `verify_agent_skill_pack_safety.py` 檢查；`13SoulMU` 無授權檔不納入採納清單。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261129-03`**｜**[優先級：中]** 唯讀檢閱 `browser-use/video-use`（MIT）、`VoltAgent/awesome-design-md`（MIT）與 `alchaincyf/huashu-design`（MIT），評估導入 `code-as-video-studio` 與 `DESIGN.md`／品牌資產協議範本並產出 `docs/video-use-and-design-md-eval.md`（已併入 `T-20261129-06`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\video-use-and-design-md-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `browser-use/video-use` 的核心剪輯工具鏈（ffmpeg / 字幕 / 去冗詞架構）與 Windows 11 相容性，評估可借鏡至 `SanHsien/code-as-video-studio` 的模組。
    2. 唯讀抽查 `VoltAgent/awesome-design-md` 的 `DESIGN.md` 結構，並併入原 `T-20261129-06` 唯讀檢閱 `alchaincyf/huashu-design`（MIT，31.2k stars）之 `SKILL.md`、Brand Asset Protocol 與 92 風格樣張架構（不執行安裝腳本），整理適用於本機前端／簡報專案的精簡 `DESIGN.md` 範本草案。
  - **驗收標準（DoD）**：產出 `docs/video-use-and-design-md-eval.md`，包含 `video-use` 架構拆解、Windows 11 可行性評估、`huashu-design` 安全掃描與風格架構評析及 `DESIGN.md` 範本結構，且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：
  - **實作紀錄 / 證據**：
