---
id: "2026-11-29-agent-video-edit-and-design-md-eval"
title: "LINE 舊筆記精選：Agent 剪輯（video-use）、DESIGN.md 規格庫與 VoxCPM2 開源語音評估"
source_url: "https://github.com/browser-use/video-use"
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_platform: "LINE 歷史筆記 / GitHub"
author: "社群分享（browser-use / VoltAgent / OpenBMB）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-carbon@a0879aa5-b724-462f-85af-927f1df4b5f1; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2027-01-01"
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
status: done
cluster: 2
cluster_role: "影音與設計規格"
short_title: "video-use與DESIGN.md"
---

# LINE 舊筆記精選：Agent 剪輯（video-use）、DESIGN.md 規格庫與 VoxCPM2 開源語音評估

- **來源連結**：[`browser-use/video-use`](https://github.com/browser-use/video-use) ｜ [`chenisan/13SoulMU`](https://github.com/chenisan/13SoulMU) ｜ [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) ｜ [`getdesign.md`](https://getdesign.md/) ｜ [VoxCPM2 介紹（wingzero.tw）](https://tools.wingzero.tw/articles/3876)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（轉貼整理 `2026-04-10`、`04-17`、`05-01`、`05-23` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點

- **官方倉庫與來源即時核對（`2026-11-29`）**：
  | 專案 / 工具 | 倉庫 / 連結 | 授權 / 星數 | 核心定位 |
  | :--- | :--- | :--- | :--- |
  | `video-use` | [`browser-use/video-use`](https://github.com/browser-use/video-use) | `MIT` / `31,724` stars | Edit videos with coding agents：讀素材資料夾、去冗詞、補字幕、調色、動畫覆蓋（含 Remotion）輸出 `final.mp4`；官方 README 明列預設語音轉寫依賴外部 **ElevenLabs Scribe API**（涉及音訊外傳與 API 費用） |
  | `13SoulMU` | [`chenisan/13SoulMU`](https://github.com/chenisan/13SoulMU) | 無明確授權 / `6` stars | AI-powered vertical video editor for 9:16 Reels（社群二手轉述稱具 MCP 可接 Claude Code，未查證） |
  | `awesome-design-md` | [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) | `MIT` / `129,669` stars | 彙整知名品牌設計規則之 `DESIGN.md`（搭配 `getdesign.md`）；註：倉庫文件雖宣告 MIT，但參照品牌之字型、商標與圖片權利仍歸原權利人，不可直接視為可任意沿用 |
  | `VoxCPM2` | [wingzero.tw #3876](https://tools.wingzero.tw/articles/3876) ／ [`OpenBMB/VoxCPM`](https://github.com/OpenBMB/VoxCPM) | `Apache-2.0`（OpenBMB / 清華） | 短音訊聲音複製、文字描述生成聲音與多語言 TTS；無模型授權月費，可本機推論（硬體、電力與維運成本另計，本機效能待實測） |
- **對分析的影響**：確認 `video-use`（31.7k stars）與 `awesome-design-md`（129.6k stars）皆為 MIT 高星活躍專案，與 `SanHsien/code-as-video-studio` 及前端 Generative UI 工作流高度互補；`13SoulMU` 僅 6 stars 且無明確授權，僅作備查不採納。

---

## 1. 核心內容摘要（5W1H 初篩）

- **What（三大非 OpenClaw 高價值工具方向）**：
  1. **Agent 接管剪輯決策（`video-use`）**：官方文件記載其可搭配 Remotion 等工具讀取影片／圖片／音訊素材，執行粗剪、去口水詞、補字幕、調色與動畫覆蓋；惟預設轉寫依賴外部 **ElevenLabs Scribe API**（需 API 金鑰、外部傳輸與計費），若要改接本機 Whisper 等轉寫替代方案仍屬待驗證構想。
  2. **機器可讀的設計系統（`DESIGN.md`）**：將顏色、字體、間距、元件樣式寫成結構化 `DESIGN.md`（「Prompt 決定做什麼，`DESIGN.md` 決定長什麼樣」），預期有助提升前端設計一致性（需區分 `DESIGN.md` 文件本身之 MIT 授權與第三方品牌字型／商標／圖片素材權利）。
  3. **本機開源語音生成（`VoxCPM2`）**：官方文件支持語音設計、短音訊複製與多語言 TTS（Apache-2.0，無模型授權月費，硬體與電力維運另計；注意 TTS 僅負責配音生成，不能直接替代 `video-use` 所需的輸入音訊轉寫）。
- **Why（解決痛點）**：評估「素材剪輯（`video-use`）」、「UI 視覺規格（`DESIGN.md`）」與「無授權月費本機配音（`VoxCPM2`）」三塊內容與前端生產力拼圖（整合效益與 Windows 11 實機可行性待驗證）。
- **How（整合評估概念，含外部依賴標示）**：
  ```text
  前端 UI 開發：Prompt（功能需求） + 自製/合規授權 DESIGN.md（不含未授權品牌商標字型） ──▶ 介面生成（一致性待實測）
  影音剪輯管線：原始素材 +（選配 VoxCPM2 配音）──▶ [轉寫：預設 ElevenLabs Scribe API / 本機替代待驗證] ──▶ video-use 剪輯/調色 ──▶ final.mp4
  ```
- **Key Metrics / Numbers**：`browser-use/video-use` `31,724` stars（MIT）；`VoltAgent/awesome-design-md` `129,669` stars（MIT）。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `SanHsien/code-as-video-studio`：現有偏重 Remotion / 程式化渲染；`browser-use/video-use` 展示的「素材理解＋去冗詞＋自動剪輯」可補強實拍／混合素材後製路線。
  - 前端專案與 `generative_ui`：可評估導入精簡版 `DESIGN.md` 範本取代散落於 Prompt 的零碎風格描述。
- **安全與授權閘門**：`video-use` 與 `awesome-design-md` 程式碼／文件雖宣告 MIT，仍須先經唯讀檢閱與 `verify_agent_skill_pack_safety.py` 檢查，且須將**倉庫 MIT 授權與第三方品牌字型、商標、圖片素材權利明確分開**（未確認授權之素材一律改用自製或已確認開源授權替代品）；`13SoulMU` 無授權檔不納入採納清單。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261129-03`**｜**[優先級：中]** 唯讀檢閱 `browser-use/video-use`（MIT）、`VoltAgent/awesome-design-md`（MIT）與 `alchaincyf/huashu-design`（MIT），評估導入 `code-as-video-studio` 與 `DESIGN.md`／品牌資產協議範本並產出 `docs/video-use-and-design-md-eval.md`（承接原 `T-20261129-06` 合併範圍）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\video-use-and-design-md-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `browser-use/video-use` 指定 commit 的核心剪輯工具鏈（ffmpeg / Remotion / 字幕 / 去冗詞架構）、預設 **ElevenLabs Scribe 轉寫依賴（API 需求、音訊資料外傳與費用）**、本機轉寫替代可行性及 Windows 11 相容性。
    2. 唯讀抽查 `VoltAgent/awesome-design-md` 的 `DESIGN.md` 結構，並承接原 `T-20261129-06` 唯讀檢閱 `alchaincyf/huashu-design` 指定版本之 `SKILL.md`、腳本／匯出依賴與 Brand Asset Protocol，**必做** `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>` 靜態掃描（不執行安裝腳本），且明確分開記錄倉庫 MIT 授權與第三方品牌字型／商標／圖片素材使用條款。
  - **驗收標準（DoD）**：產出 `docs/video-use-and-design-md-eval.md`，完整包含檢閱版本與檔案清單、`video-use` 外部轉寫依賴／資料流／成本與 Windows 11 評估、`huashu-design` 必做安全掃描結果（含工具、範圍、未掃描項目與人工檢閱限制）、倉庫授權 vs 第三方品牌素材權利邊界及自製合規 `DESIGN.md` 範本結構，且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：產出 docs/video-use-and-design-md-eval.md（含 video-use/awesome-design-md/huashu-design 固定 SHA 檢閱、ElevenLabs 轉寫與成本分析、huashu-design verify_agent_skill_pack_safety.py EXIT=2 安檢結果、MIT vs 第三方品牌素材權利邊界與自製合規 DESIGN.md 範本）；verify_inbox.py 通過

---

## 4. 補充：DESIGN.md 來源與設計工具更新（2027-01-01 併入）

- **來源**：[Threads `@shushant_lakhyani`](https://www.threads.com/@shushant_lakhyani/post/DhnSFmxBC8m)（12 秒影片，抽看 12 格）、[Threads `@dannystuart`](https://www.threads.com/@dannystuart/post/DhngX3ajCtF)（12 秒影片，抽看 12 格）；兩則的可見回覆都已讀完，沒有實測
- **為何併入**：第一則介紹的就是本篇評估過的 `awesome-design-md`，第二則列出同類資源。

| 資源 | 用途 | 2027-01-01 查證 |
| --- | --- | --- |
| [getdesign.md](https://getdesign.md)（[`awesome-design-md`](https://github.com/VoltAgent/awesome-design-md)） | 知名網站風格的 DESIGN.md | MIT、149,796 星；免費檔案之外，另賣 Pro 方案 |
| [Refero Styles](https://styles.refero.design) | 可搜尋的 DESIGN.md 風格庫 | 網站標示超過 2,000 種，仍是測試版 |
| [DialKit](https://dialkit.dev) | 在網頁上用滑桿調整動畫、間距與顏色 | [MIT](https://github.com/joshpuckett/dialkit)、1,574 星 |
| [UI Skills](https://www.ui-skills.com) | 給 agent 用的介面設計技能目錄 | [MIT](https://github.com/ibelick/ui-skills)、12,814 星；收錄的技能來自不同作者，要逐一檢查 |
| [Bencho](https://bencho.dev) | React 互動元件 | 部分免費，其餘付費 |
| [Vanta Supply](https://vanta.supply) | 動態背景與視覺素材 | 需加入會員，另有付費方案 |

**怎麼用**：

1. 先看 2～3 個風格，再寫自己的 DESIGN.md。**不要直接套用某個品牌**，商標、字型與圖片的權利不在 MIT 授權內。
2. DESIGN.md 能改善一致性，但不會自動做出好設計。內容、排版與手機版仍要人檢查。
3. DialKit 最值得日後試用：AI 做出初版後，人可以直接拉滑桿，不必反覆用文字說「再慢一點」。

**處置**：維持已完成，不安裝，不新增任務。有前端專案需要調整動畫時再試 DialKit。
