# 獨立審查報告：2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval

- reviewer: claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 3a47370cce3437cfa072aeb3b078340f1d72cbce6831c4d535ae8e91772508d8
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-22
- verdict: pass；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: claude session 60104a30-0ffe-4da1-8878-9a1360d7af5b

---
## 本次修改範圍

```diff
--- notes/2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval.md
+++ notes/2026-12-19-foundry-vibe-marketingagent-local-video-skill-eval.md
@@ -28,6 +28,8 @@
   - codex
   - agent-skill
   - threads
+revised_at: "2026-12-22"
+revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
 ---
 
 # VibeFoundry（@foundry.vibe）《MarketingAgent 本地免費動畫影片 Skill》評估：HyperFrames 渲染、確定性 video.json 與英文限定邊界
@@ -48,7 +50,7 @@
 
 | 層面 | 實碼規格與亮點（`SKILL.md`／`audio.md`） | 實查限制與「Not built yet」邊界 |
 | --- | --- | --- |
-| **確定性與版本補丁** | 動畫必須為時間的純函式（由 linter 強制）；每次 `marketingagent edit "<request>" --dry-run` 皆將 `video.json` 版控為 patch，支援 `versions`／`diff`／`restore`。 | **不支援英文以外語言**：`SKILL.md`（L163–166）明列目前僅支援英語，中文／其他語言須自備單句錄音放置 `audio/recorded/<id>.mp3` 強制對齊。 |
+| **確定性與版本補丁** | 動畫必須為時間的純函式（由 linter 強制）；`marketingagent edit "<request>"` 正式套用後，`video.json` 會存成完整快照加 JSON Patch，支援 `versions`／`diff`／`restore`；加 `--dry-run` 只預覽、[不寫入任何檔案](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/packages/cli/src/commands/edit.ts)。 | **不支援英文以外語言**：`SKILL.md` 的「Not built yet」明列。自備錄音（`audio/recorded/<id>.mp3`）也**不能**繞過：[強制對齊](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/align.py)用的是 PocketSphinx `en-us` 模型與英文音素，中文字轉不出可對齊的音素；內建字型也[只有 Latin 子集](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/docs/DECISIONS.md)。 |
 | **本地音訊與視覺自檢** | 內建 `kokoro`（CPU TTS，約 `350 MB` 模型下載）、`procedural` 節拍配樂與 `mix` 分軌閃避；因 Agent 無法看聽影片，提供 `critique` 產出 `sheet.png`、`timeline.png`、`audio.png`（頻譜圖）與 `strips/` 自查（門檻 0 error 且平均 rubric ≥ 8.5/10；48 brief 平均 `84.7/100`）。 | GPU 語音／音樂（`chatterbox`、`acestep`）標註「已實作但**未在實機硬體測試**」；瀏覽器實機錄影（`capture`）從乾淨未登入 profile 啟動，**不支援登入後系統錄製**；亦無 Lottie 或角色側面動畫。 |
 
 ---
@@ -58,7 +60,7 @@
 2026-12-19 於隔離暫存區執行 `verify_agent_skill_pack_safety.py --pack`：
 - **結果**：已掃描 `1,121` 個檔案，**`FAIL 5`、需人工審查 `15` 項、未掃描 `341` 個（`EXIT=1`）**。
 - **人工覆核摘要**：
-  1. `FAIL 5`：`README.md`（L30）、`skills/marketingagent/references/install.md`（L10、L16）之 `curl | sh` / `irm | iex` 安裝說明，以及 `packages/engine/src/doctor.ts`（L116–117）輸出的 `uv` 安裝建議字串（非自動執行）。人工檢視 `scripts/install.ps1`（59 行）確認僅執行 `git clone`、`pnpm install --frozen-lockfile`、`pnpm build` 與寫入使用者 `PATH`。
+  1. `FAIL 5`：`README.md`（L30）、`skills/marketingagent/references/install.md`（L10、L16）之 `curl | sh` / `irm | iex` 安裝說明，以及 `packages/engine/src/doctor.ts`（L116–117）輸出的 `uv` 安裝建議字串（非自動執行）。人工檢視 `scripts/install.ps1`（59 行）確認會執行 `git clone`、`pnpm install --frozen-lockfile`、`pnpm build`、寫入使用者 `PATH`，最後還會跑 [`install-skill --agent all --scope user`](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/scripts/install.ps1)，把技能裝進所有 agent 的使用者層級。
   2. `UNSCANNED 341`：主要為內建字體檔（`.woff2`／`.ttf`）及靜態素材資源；`REVIEW` 項集中於 `docs/` 文件與 `packages/cli/test/*.test.ts` 的正常測試子程序呼叫。
   3. **採納守則**：若未來本機試用，嚴禁執行 `irm | iex` 一行流，須改採人工檢視後手動 `pnpm install --frozen-lockfile && pnpm build`。
 
@@ -70,5 +72,5 @@
   - **目標範圍**：`C:\GitHub\ai-inbox\docs\marketingagent-critique-and-video-json-eval.md`（收錄於集群 2；純唯讀規格評估，不在本機執行全域安裝或下載 `350 MB` 模型）
   - **具體做法**：
     1. 檢視 `avivgerz-hue/MarketingAgent@2786691` 的 `critique` 評分準則與連絡圖／頻譜輸出設計，對照 [`notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`](2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md) 的 0.5 秒抽幀驗收模式。
-    2. 評估以本機既有 `edge-tts`／台灣華語語音搭配 `MarketingAgent` 的 `audio/recorded/` 強制對齊模式，是否能補足其原生「僅限英語」缺口。
+    2. 評估以本機既有 `edge-tts`／台灣華語語音搭配 `MarketingAgent` 的 `audio/recorded/` 強制對齊模式，能否補足其原生「僅限英語」缺口（已知對齊模型只有 `en-us`，要評估的是不經對齊的替代接法）。
   - **驗收標準（DoD）**：完成 `docs/marketingagent-critique-and-video-json-eval.md`，完整記錄確定性 `video.json`、`critique` 視覺／音訊檢驗模式與 `recorded` 中文配音對接可行性，未執行未授權安裝腳本，且 `python tools/verify_inbox.py` 驗證通過。
```

## 1. source
不在本次範圍（Threads 原文與影片未重看）。

## 2. facts
在 `avivgerz-hue/MarketingAgent@2786691` 的唯讀淺層副本核對，未執行任何第三方程式。HyperFrames 0.9.104 為渲染引擎、MIT、Node 22+、`critique` 產物、8.5 分門檻、48 個 brief 平均 84.7：相符。

更正三處：

1. `--dry-run` 不存版本（[edit.ts](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/packages/cli/src/commands/edit.ts)：「Show the concrete changes and write nothing」）。
2. 自備錄音不能讓中文可用：[align.py](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/align.py) 只載入 `en-us` 模型，音素表只有英文；[DECISIONS.md](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/docs/DECISIONS.md) 也寫明字型目前只有 Latin 子集。
3. [install.ps1](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/scripts/install.ps1) 最後會執行 `install-skill --agent all --scope user`，筆記漏列。

## 3. evidence
重跑安全掃描：`FAIL 5`、`REVIEW 15`、`UNSCANNED 341`，與筆記一致。`SKILL.md` 的「Not built yet」仍列著「Edits as versions」，與同檔流程第 12 步及程式碼矛盾，以程式碼為準。

## 4. task_impact
`T-20261219-01` 第 2 步原本假設中文錄音可以強制對齊，已在筆記內修正前提；任務仍可做，結論會是不能直接對接。

```json
{
 "verdict": "pass",
 "source_review": "partial",
 "source_images": 1,
 "source_replies": -1,
 "corrections": 3,
 "scope": [
  "facts",
  "evidence",
  "task_impact"
 ],
 "findings": [
  {
   "kind": "fact",
   "claim": "每次 edit --dry-run 皆將 video.json 版控為 patch",
   "problem": "--dry-run 不寫入任何檔案；正式套用才存版本",
   "evidence": "https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/packages/cli/src/commands/edit.ts",
   "fix": "改寫為套用後存快照加 JSON Patch，dry-run 只預覽",
   "fixed": true
  },
  {
   "kind": "fact",
   "claim": "中文／其他語言須自備單句錄音放置 audio/recorded/<id>.mp3 強制對齊",
   "problem": "強制對齊只有 en-us 聲學模型與英文音素表，中文錄音無法對齊；會誤導任務第 2 步",
   "evidence": "https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/align.py",
   "fix": "寫明自備錄音不能繞過語言限制，並修正任務做法的前提",
   "fixed": true
  },
  {
   "kind": "fact",
   "claim": "install.ps1 僅執行 git clone、pnpm install、pnpm build 與寫入使用者 PATH",
   "problem": "漏了最後的 install-skill --agent all --scope user，會改動所有 agent 的使用者層級技能",
   "evidence": "https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/scripts/install.ps1",
   "fix": "補上該步驟",
   "fixed": true
  }
 ],
 "task_impact": []
}
```
