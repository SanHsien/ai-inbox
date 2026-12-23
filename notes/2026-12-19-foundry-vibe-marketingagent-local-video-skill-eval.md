---
id: "2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval"
title: "VibeFoundry（@foundry.vibe）《MarketingAgent 本地免費動畫影片 Skill》評估：HyperFrames 渲染、確定性 video.json 與英文限定邊界"
source_url: "https://www.threads.com/@foundry.vibe/post/DhAusA6CNZl"
source_urls:
  - "https://www.threads.com/share/EKOZddsJF"
  - "https://www.threads.com/@foundry.vibe/post/DhAusA6CNZl"
  - "https://github.com/avivgerz-hue/MarketingAgent"
source_platform: "Threads (@foundry.vibe)"
author: "VibeFoundry (@foundry.vibe)"
analyzed_at: "2026-12-19"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 2
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 2 則／平台顯示 2。先前紀錄：2026-12-19 透過已連線瀏覽器讀取主貼文（DhAusA6CNZl，2026-12-16 21:39 +08:00，709 瀏覽、10 讚、2 回覆但受系統隱藏未顯示）與 19.4 秒展示影片；並對 avivgerz-hue/MarketingAgent（main@2786691）完成唯讀 shallow clone、SKILL.md／doctor.ts／install.ps1／audio.md 檢閱及安全掃描。"
status: done
cluster: 2
cluster_role: "本地行銷影片CLI"
short_title: "MarketingAgent本地影片Skill"
tags:
  - video-editing
  - hyperframes
  - kokoro-tts
  - claude-code
  - codex
  - agent-skill
  - threads
revised_at: "2026-12-23"
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
---

# VibeFoundry（@foundry.vibe）《MarketingAgent 本地免費動畫影片 Skill》評估：HyperFrames 渲染、確定性 video.json 與英文限定邊界

- **來源串文**：[VibeFoundry Threads 主文（`DhAusA6CNZl`）](https://www.threads.com/@foundry.vibe/post/DhAusA6CNZl)（短網址 `https://www.threads.com/share/EKOZddsJF`，`2026-12-16 21:39 +08:00` 發表；`709` 瀏覽、`10` 讚、`2` 回覆未顯示、`14` 分享）
- **官方開源倉庫**：[`avivgerz-hue/MarketingAgent`](https://github.com/avivgerz-hue/MarketingAgent)（`MIT`、`3` stars、`0` forks、`main@2786691`，相依 `Node 22+`、`FFmpeg`、`Chrome/Chromium`、`uv` 選用音訊環境）
- **分析日期**：`2026-12-19`
- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261219-01`，低優先級）
- **相關交叉參照**：
  - [`notes/2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md`](2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md)（底層渲染引擎 `heygen-com/hyperframes` 與十大影片技能總覽）
  - [`notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`](2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md)（先看靜幀再過片之視覺驗收原則對照）

---

## 0. 架構設計與一手實碼查核

`MarketingAgent` 以 [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes) 為渲染底層，將「一句需求 → 3 方向分鏡板 → 確定性 `video.json` → 音訊混音 → 連絡圖／頻譜圖自檢」封裝為 `--json` 輸出的本地 CLI（支援 Claude Code、Codex、Cursor、Gemini CLI）：

| 層面 | 實碼規格與亮點（`SKILL.md`／`audio.md`） | 實查限制與「Not built yet」邊界 |
| --- | --- | --- |
| **確定性與版本補丁** | 動畫必須為時間的純函式（由 linter 強制）；`marketingagent edit "<request>"` 正式套用後，`video.json` 會存成完整快照加 JSON Patch，支援 `versions`／`diff`／`restore`；加 `--dry-run` 只預覽、[不寫入任何檔案](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/packages/cli/src/commands/edit.ts)。 | **不支援英文以外語言**：`SKILL.md` 的「Not built yet」明列。自備錄音（`audio/recorded/<id>.mp3`）也**不能**繞過：[強制對齊](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/align.py)用的是 PocketSphinx `en-us` 模型與英文音素，中文字轉不出可對齊的音素；內建字型也[只有 Latin 子集](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/docs/DECISIONS.md)。 |
| **本地音訊與視覺自檢** | 內建 `kokoro`（CPU TTS，約 `350 MB` 模型下載）、`procedural` 節拍配樂與 `mix` 分軌閃避；因 Agent 無法看聽影片，提供 `critique` 產出 `sheet.png`、`timeline.png`、`audio.png`（頻譜圖）與 `strips/` 自查（門檻 0 error 且平均 rubric ≥ 8.5/10；48 brief 平均 `84.7/100`）。 | GPU 語音／音樂（`chatterbox`、`acestep`）標註「已實作但**未在實機硬體測試**」；瀏覽器實機錄影（`capture`）從乾淨未登入 profile 啟動，**不支援登入後系統錄製**；亦無 Lottie 或角色側面動畫。 |

---

## 1. 唯讀安全掃描（`verify_agent_skill_pack_safety.py`）

2026-12-19 於隔離暫存區執行 `verify_agent_skill_pack_safety.py --pack`：
- **結果**：已掃描 `1,121` 個檔案，**`FAIL 5`、需人工審查 `15` 項、未掃描 `341` 個（`EXIT=1`）**。
- **人工覆核摘要**：
  1. `FAIL 5`：`README.md`（L30）、`skills/marketingagent/references/install.md`（L10、L16）之 `curl | sh` / `irm | iex` 安裝說明，以及 `packages/engine/src/doctor.ts`（L116–117）輸出的 `uv` 安裝建議字串（非自動執行）。人工檢視 `scripts/install.ps1`（59 行）確認會執行 `git clone`、`pnpm install --frozen-lockfile`、`pnpm build`、寫入使用者 `PATH`，最後還會跑 [`install-skill --agent all --scope user`](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/scripts/install.ps1)，把技能裝進所有 agent 的使用者層級。
  2. `UNSCANNED 341`：主要為內建字體檔（`.woff2`／`.ttf`）及靜態素材資源；`REVIEW` 項集中於 `docs/` 文件與 `packages/cli/test/*.test.ts` 的正常測試子程序呼叫。
  3. **採納守則**：若未來本機試用，嚴禁執行 `irm | iex` 一行流，須改採人工檢視後手動 `pnpm install --frozen-lockfile && pnpm build`。

---

## 2. 可執行待辦事項（Action Items）

- [x] **`T-20261219-01`**｜**[優先級：低]** 評估 `MarketingAgent` 的 `video.json` 確定性版控、聯絡圖／頻譜圖自檢（`critique`／`inspect`）架構，撰寫比較與中文配音整合評估至 `docs/marketingagent-critique-and-video-json-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\marketingagent-critique-and-video-json-eval.md`（收錄於集群 2；純唯讀規格評估，不在本機執行全域安裝或下載 `350 MB` 模型）
  - **具體做法**：
    1. 檢視 `avivgerz-hue/MarketingAgent@2786691` 的 `critique` 評分準則與連絡圖／頻譜輸出設計，對照 [`notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`](2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md) 的 0.5 秒抽幀驗收模式。
    2. 評估以本機既有 `edge-tts`／台灣華語語音搭配 `MarketingAgent` 的 `audio/recorded/` 強制對齊模式，能否補足其原生「僅限英語」缺口（已知對齊模型只有 `en-us`，要評估的是不經對齊的替代接法）。
  - **驗收標準（DoD）**：完成 `docs/marketingagent-critique-and-video-json-eval.md`，完整記錄確定性 `video.json`、`critique` 視覺／音訊檢驗模式與 `recorded` 中文配音對接可行性，未執行未授權安裝腳本，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-22
  - **實作紀錄 / 證據**：docs/marketingagent-critique-and-video-json-eval.md：video.json 版控、critique 與 0.5 秒抽幀比較、recorded 中文配音逐行追碼結論為不可行；唯讀核對 avivgerz-hue/MarketingAgent@2786691，未安裝或執行第三方程式

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 2 則／平台顯示 2。
- 影響：不影響原結論。
- 沒有新的實質資訊。
