---
id: "2026-12-21-mia-dev-0930-muse-12-skills-4-new-repos-eval"
title: "Mia（@mia_dev_0930）《Muse 值得裝的 12 個技能》盤點：8 個既收錄去重與 4 個新倉庫實測掃描（anatomy / gsap / blender / motion-design）"
source_url: "https://www.threads.com/@mia_dev_0930/post/DgwRqhukS3H"
source_urls:
  - "https://www.threads.com/@mia_dev_0930/post/DgwRqhukS3H"
  - "https://skills.wheresryan.sh/anatomy"
  - "https://github.com/wheresryan22/anatomy"
  - "https://github.com/greensock/gsap-skills"
  - "https://github.com/LottieFiles/motion-design-skill"
  - "https://github.com/EL4CTEO/blender-skills"
source_platform: "Threads"
author: "Mia (@mia_dev_0930)"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 1
source_replies: 7
source_review_note: "2026-12-21 透過瀏覽器完整讀取主貼文（DgwRqhukS3H，2026-12-10 12:18 UTC+8，含 26 秒展示影片）、2 則自回（DgwSIaQkWn9、DgwSUt9kRHh）與可見社群留言；實查 skills.wheresryan.sh/anatomy 頁面並溯源至 github.com/wheresryan22/anatomy；對 4 個新倉庫以 gh api 查驗中繼資料並執行 shallow clone（-c core.hooksPath=NUL -c core.symlinks=false）與 verify_agent_skill_pack_safety.py --pack 靜態掃描，掃描後已刪除暫存目錄。"
status: archived
cluster: 1
cluster_role: "Muse12技能盤點"
short_title: "Muse 12技能與4新倉庫掃描"
tags:
  - muse-bot
  - meta-muse
  - agent-skills
  - motion-design
  - gsap
  - blender
  - anatomy-svg
  - security-audit
---

# Mia（@mia_dev_0930）《Muse 值得裝的 12 個技能》盤點：8 個既收錄去重與 4 個新倉庫實測掃描

- **來源貼文**：[Threads `@mia_dev_0930`（`DgwRqhukS3H`）](https://www.threads.com/@mia_dev_0930/post/DgwRqhukS3H)（`2026-12-10 12:18 UTC+8`，8,082 瀏覽／74 讚／9 留言／8 轉發／268 分享）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（其中 8 個技能與既有筆記重複；4 個新開源倉庫已完成中繼資料查核與靜態安全掃描存檔，不另開重複待辦）
- **相關交叉參照**：
  - [`notes/2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md`](2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)（`anthropics/skills`、`coreyhaines31/marketingskills`、`obra/superpowers`）
  - [`notes/2026-12-20-fb-3d-video-skills-codex-infographic-eval.md`](2026-12-20-fb-3d-video-skills-codex-infographic-eval.md)（`remotion-dev/skills`）
  - [`notes/2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md`](2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md)（`nextlevelbuilder/ui-ux-pro-max-skill`）
  - [`notes/2026-11-13-hujiaxi-claude-code-artifacts-slides-canva-killer.md`](2026-11-13-hujiaxi-claude-code-artifacts-slides-canva-killer.md)（`anthropics/skills` 內 `pptx`）

---

## 0. 貼文 12 項技能去重盤點

原貼轉述「日本 AI 新聞帳號」整理之 12 個免費公開技能（主貼文 4 項 + 自回 ① 4 項 + 自回 ② 4 項），並附 26 秒展示影片（標示 `Muse Skill Awards 2026`、`pptx`、`320ms cubic-bezier(.2,.8,.2,1)` 緩動曲線）。

### A. 既有筆記已覆蓋（8 項，不重複建檔）
| # | 技能 | 來源 | 既有筆記 / 2026-12-21 `gh api` 複核 |
| --- | --- | --- | --- |
| 1 | `Remotion` | `remotion-dev/skills` | `2026-12-20-fb-3d-video-skills-codex-infographic-eval.md`（`9,853` stars，`license: null`） |
| 2 | `frontend-design` | `anthropics/skills` | `2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md` |
| 3 | `pptx` | `anthropics/skills` | `2026-11-13-hujiaxi-claude-code-artifacts-slides-canva-killer.md` |
| 4 | `copywriting` | `coreyhaines31/marketingskills` | `2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md` |
| 5 | `canvas-design` | `anthropics/skills` | `2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md` |
| 6 | `ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | `2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md`（`165,964` stars，MIT，`pushed_at: 2026-12-20`） |
| 7 | `webapp-testing` | `anthropics/skills` | `anthropics/skills` 官方集合 |
| 8 | `algorithmic-art` | `anthropics/skills` | `2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md` |

### B. 本篇新增之 4 個開源倉庫（實查 + 靜態安全掃描）
| # | 技能 / 倉庫 | Stars / License / HEAD | 最後更新 | `verify_agent_skill_pack_safety.py --pack` 結果 | 人工判讀 |
| --- | --- | --- | --- | --- | --- |
| 9 | [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills) | `20,210` / `MIT` / `aed9cfd` | `2026-07-29` | **`EXIT=1`（`FAIL 1`、`REVIEW 1`、`UNSCANNED 0`，掃 59 檔）** | `FAIL [INSTALL-EXEC]`：`examples/nuxt/package.json` 的 `scripts.postinstall` 為 `nuxt prepare`（Nuxt 官方範例專案標準腳本，非遠端執行）；`REVIEW` 為 `.git/hooks/pre-receive.sample` |
| 10 | [`LottieFiles/motion-design-skill`](https://github.com/LottieFiles/motion-design-skill) | `4,807` / `MIT` / `d77a9fc` | `2026-11-23` | **`EXIT=0` `[PASS]`（`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`，掃 36 檔）** | 僅 `.git/hooks/pre-receive.sample` 為 Git 預設範本；定位為通用動態設計原則（timing / easing / choreography / Disney 動畫原則） |
| 11 | [`EL4CTEO/blender-skills`](https://github.com/EL4CTEO/blender-skills) | `6,911` / `MIT` / `164b01d` | `2026-12-16` | **`EXIT=2` `[INCOMPLETE]`（`FAIL 0`、`REVIEW 2`、`UNSCANNED 61`，掃 249 檔）** | `REVIEW` 為 `.git/hooks/pre-receive.sample` 與 `tests/test_core.py:28` 的 `exec(compile(code, ...))`（用於執行 markdown 內 Python 範例片段）；未掃描 61 檔為展示圖影、字型與 2 個 `.blend` 二進位檔（`.blend` 需保持 Blender 禁用自動執行腳本） |
| 12 | [`wheresryan22/anatomy`](https://github.com/wheresryan22/anatomy)（貼文連結為 [`skills.wheresryan.sh/anatomy`](https://skills.wheresryan.sh/anatomy)） | `32,021` / `MIT` / `1482e84` | `2026-10-18` | **`EXIT=2` `[INCOMPLETE]`（`FAIL 0`、`REVIEW 2`、`UNSCANNED 18`，掃 170 檔）** | `REVIEW [BYPASS]`：`README.md:187` 提及 Codex `--sandbox danger-full-access`，原文列為第 4 順位的最後手段並註明「lifts every limit for that session, so keep it for projects you trust」（建議改用 `on-request` 或獨立終端跑 `node scripts/capture.mjs`）；未掃描 18 檔為 `.webp`/`.pdf`/`.png` 範例資產。非 GitHub 介紹頁另含同源頁面瀏覽統計腳本（`/bea994b7094a8e9f/script.js`）與 `anatomy-figures` npm 套件說明 |

---

## 1. 社群留言重點與風險提醒

- **作者本人亦未逐項實測**：主貼文寫明「台灣還沒看到人實測，裝之前先叫 Muse 檢查有沒有要密碼、或把資料傳出去的指令」；留言 `@xx198183`、`@iamorange1024` 皆追問作者是否親自測過（尤其是 Remotion 字幕與節奏）。
- **攻擊面警示**：`@techstarterweb` 提醒「技能裝越多，門開得越大」；`@iamorange1024` 表示第三方技能僅存成檔案而非隨意安裝，遇到需 API key 者直接跳過。
- **廣告留言略過**：`@chenyuan1981` 於留言區推廣 Muse 推薦碼（`muse.ai/join`，代碼 `8GKBPP`），與技能評估無關，不予採用。

---

## 2. 採納決議

- **維持 `archived`**：4 個新倉庫均為 MIT 授權、各有明確垂直領域（GSAP、動態設計原則、Blender 5.3、等距機械圖解 SVG），**目前無立即專案需求，不預裝進全域環境**；日後若做互動圖解／動效／3D 流程再依本筆記的掃描結果與 commit hash 局部取用參考檔（避免直接執行 `npx skills add` 或在開啟自動腳本的 Blender 中打開不明 `.blend`）。
- **沙盒原則**：採用 `wheresryan22/anatomy` 產出的驗證腳本時，**不採納**其 `README.md:187` 提及的 `--sandbox danger-full-access`。
