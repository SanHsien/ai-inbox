---
id: "2026-12-06-deanlin-git-worktree-agent-skills-collab-eval"
title: "林鼎淵《Git Worktree 實戰×Agent Skills 協作體系》（含 31 分鐘 YouTube 實作影片逐字稿與技能原始碼核對）"
source_url: "https://medium.com/dean-lin/git-worktree-%E5%AF%A6%E6%88%B0-%E6%8C%87%E6%8F%AE-ai-agents-%E5%90%8C%E6%99%82%E9%81%8B%E4%BD%9C-%E6%90%AD%E9%85%8D-agent-skills-%E5%BB%BA%E7%AB%8B%E8%87%AA%E5%8B%95%E5%8C%96%E5%8D%94%E4%BD%9C%E9%AB%94%E7%B3%BB-b5b5244ae966"
video_url: "https://www.youtube.com/watch?v=1VuLTQidbPM"
github_repo: "https://github.com/deancourse/git-worktree-demo"
source_platform: "Medium (@dean-lin) ＋ YouTube (工程師下班有約) ＋ GitHub"
author: "林鼎淵 (Dean Lin)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 64
source_replies: 2
source_review_note: "2026-12-06 已透過瀏覽器完整讀取 Medium 原文全文（2026-02-24，377 Claps、1 則讀者留言 楊高竹＋1 則作者回覆，並確認 64 張實作截圖位置與說明），並以 yt-dlp --compat-options no-certifi 下載嵌入 YouTube 影片 1VuLTQidbPM（1,902 秒、23,925 次觀看）音訊再經 tools/video_transcript.py（RTX 3060 CUDA）轉寫 793 行逐字稿全文；同時直接讀取 GitHub deancourse/git-worktree-demo 之 .agent/skills（3 個技能）與 .agent/workflows/exec-worktree-spec.md。"
status: archived
cluster: 1
cluster_role: "Worktree協作"
short_title: "Git Worktree×Skills協作"
tags:
  - git-worktree
  - agent-skills
  - pnpm
  - code-review
  - pull-request
  - antigravity
  - multi-agent
---

# 林鼎淵《Git Worktree 實戰×Agent Skills 協作體系》（含 31 分鐘 YouTube 實作影片逐字稿與技能原始碼核對）

> [!NOTE] 資料來源：已完整讀取 Medium 文章全文與 64 張圖文說明、GitHub [`deancourse/git-worktree-demo`](https://github.com/deancourse/git-worktree-demo) 原始 Skill／Workflow 檔，並以 `tools/video_transcript.py`（`yt-dlp` 下載音訊＋`faster-whisper` RTX 3060 CUDA 轉寫）取得嵌入 YouTube 影片 [`1VuLTQidbPM`](https://www.youtube.com/watch?v=1VuLTQidbPM)（`1,902` 秒／`23,925` 觀看）`793` 行逐字稿。Whisper `small` 存在典型專有名詞誤聽（如 `Code Review`→`call your view/CookieView`、`Agent Skills`→`Agent Scale`、`pnpm`→`PNPN`、`Pull Request`→`PolyQuest`、`Antigravity`→`AntiGrabity`、`commits`→`comets/Carmie`、`Worktree`→`Ork Tree/Walktree`），均已依文章文字與倉庫原始碼對照還原；影片中亦未單獨重看動態畫面（操作細節由文章截圖對應）。

- **來源連結**：
  - Medium 文章（`2026-02-24`，`22 min read`，`377` Claps，`2` 則互動留言／回覆）：[【Git Worktree 實戰】指揮 AI Agents 同時運作，搭配 Agent Skills 建立自動化協作體系](https://medium.com/dean-lin/git-worktree-%E5%AF%A6%E6%88%B0-%E6%8C%87%E6%8F%AE-ai-agents-%E5%90%8C%E6%99%82%E9%81%8B%E4%BD%9C-%E6%90%AD%E9%85%8D-agent-skills-%E5%BB%BA%E7%AB%8B%E8%87%AA%E5%8B%95%E5%8C%96%E5%8D%94%E4%BD%9C%E9%AB%94%E7%B3%BB-b5b5244ae966)
  - 嵌入主示範影片：[`https://www.youtube.com/watch?v=1VuLTQidbPM`](https://www.youtube.com/watch?v=1VuLTQidbPM)（頻道：`工程師下班有約`，`31:42`，另文中推薦前導影片 [`xe00zJEtuMo`](https://youtu.be/xe00zJEtuMo) Agent Skills 與 [`5DEV_K0JauQ`](https://youtu.be/5DEV_K0JauQ) Node/Git）
  - 示範倉庫：[`deancourse/git-worktree-demo`](https://github.com/deancourse/git-worktree-demo)（反面範例 PR #1：`18` 檔案近千行變動塞入單一 commit）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 已封存 (Archived)`（衍生任務已併入 `T-20261202-02`）
- **相關交叉參照**：
  - [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md)（本庫多代理並行派工與工作區隔離規格）
  - 本機既有技能：`~/.gemini/config/skills/using-git-worktrees/SKILL.md`

---

## 0. 原始資料盤點（文章＋31 分鐘影片＋倉庫 `.agent/` 四支實作檔核對）

- **留言討論（`2` 則）**：讀者 `楊高竹` 質疑「看起來是把不少 IDE 有的功能再講一次」；作者 `林鼎淵` 回覆強調重點在「透過單一端到端範例串接每個開發協作環節（分支拆分→並行實作→原子化 Commit→統一格式 PR）」降低人工 Code Review 瓶頸。
- **YouTube 實作影片對比文章的口述細節（`1VuLTQidbPM` 逐字稿實測確認）**：
  - 影片開頭更明確指出企業導入 AI 後把 KPI 壓到 3 倍所衍生的三大潰堤：「放棄深度思考 → 放棄理解直接合併（Rubber-stamping）→ 責任感與理解力雙降」，核心主張「**當你按下同意的那一刻，所有錯誤必須由人類承擔**」。
  - 實作操作段（`08:13–29:56`）完整演示：在 Google Antigravity 開啟多個 Worktree 同時執行 `/exec-worktree-spec`，切換至 `Open Agent Manager` 以「轉圈中 vs 鈴鐺提示人工審批」追蹤進度；當三個分支（Cookie 彈窗、深淺色主題、QA 區）並行修改同一個 CSS 檔造成 GitHub merge conflict 時，明言「**不建議在 GitHub 網頁版線上解衝突**（無法驗證編譯與渲染結果）」，應回本地執行 `git fetch origin` + `git merge origin/master` + 用 `GitLens` 看誰動過該行後以 `chore: sync with master` 提交驗證再合回。
- **GitHub `.agent/` 四支檔案一手原始碼核對**：
  1. [`.agent/skills/git-worktree-design/SKILL.md`](https://github.com/deancourse/git-worktree-demo/blob/master/.agent/skills/git-worktree-design/SKILL.md)：先查 `git branch`／`git worktree list`／`git status --short` → 拆 feature branch 並自動預寫每個分支的 Spec 草案＋合併順序 → 用表格向人確認 `(Y/n)` → `git worktree add -b <branch> ../<project>-<feature>` → 依 lockfile 執行 `pnpm install`（強調每個 worktree 必須各自連結共用 store）→ 寫入 `<worktree_path>/git-worktree-spec.md`（目標、實作 checklist、驗收標準、技術約束、跨分支備註）。
  2. [`.agent/workflows/exec-worktree-spec.md`](https://github.com/deancourse/git-worktree-demo/blob/master/.agent/workflows/exec-worktree-spec.md)：斜線工作流 `/exec-worktree-spec` 讀取根目錄 `git-worktree-spec.md`，每完成一項就把 Spec 裡的 checklist 打勾 `[x]`，最後要求跑測試或開 dev server 驗證回報（原文步驟編號從 4 跳到 6 為原檔筆誤）。
  3. [`.agent/skills/git-smart-commit/SKILL.md`](https://github.com/deancourse/git-worktree-demo/blob/master/.agent/skills/git-smart-commit/SKILL.md)：按 8 層優先級（設定檔→資料層→元件連測試→頁面→樣式→工具→測試→文件；<5 行單檔併入鄰近組）拆成多組 conventional commit，先印計畫等 `(Y/n)` 再逐批 `git add` + `git commit`。
  4. [`.agent/skills/git-pr-description/SKILL.md`](https://github.com/deancourse/git-worktree-demo/blob/master/.agent/skills/git-worktree-demo/SKILL.md) ＋ `references/pr-template.md`：以 `git log master..HEAD` 與 `git diff master..HEAD` 產生 `Title`（≤72 字）＋`為什麼做／修改內容／測試步驟`（**硬規定禁止出現任何檔案路徑、URI 或 Markdown 連結，一律改寫為純功能描述，並要求每個改動模組至少對應一個測試案例與前端截圖**）。

---

## 1. 與本專案現有架構的對照與啟發

1. **對照本庫現有 Worktree 與並行規格的兩個具體補強點**：
   - 本庫已有 `using-git-worktrees` 與 [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md)，但缺少林鼎淵這套「**從需求拆分成 Per-Worktree Spec → `/exec-worktree-spec` 邊做邊勾 checklist → Smart Commit 分組計畫確認 → 無路徑純功能 PR 測試矩陣**」的審查友善（Review-friendly）閉環。
   - **特別值得借鏡的兩條契約**：
     - **(a) PR 描述禁止塞路徑、強迫按「模組＋測試情境」分組**（避免審查者陷入逐檔讀 diff 的認知過載，並可檢查每個模組都有驗證步驟）。
     - **(b) `pnpm` 硬連結快取配多 Worktree＋本地解衝突驗證**：在 Windows 11 上多 Worktree 跑 Node 專案時用 `pnpm` 避免多份 `node_modules` 爆碟，且合併衝突強制回本地 `fetch + merge + test` 不走 GitHub 網頁盲解。
2. **注意限制（不可照單全收之處）**：
   - `git-worktree-design` 與 `git-smart-commit` 在非互動／背景派工模式若寫死呼叫 IDE 限定工具 `notify_user` 卡住等 `(Y/n)` 會阻塞無人值守流程；導入跨工具規範時應區分「互動開發確認閘門」與「背景自動執行邊界」。

---

## 2. 拆解待辦事項（Action Items）

- [ ] **`T-20261206-09`**｜**[優先級：低]** 唯讀對照 `deancourse/git-worktree-demo` 之 `.agent/skills`（`git-worktree-design`／`git-smart-commit`／`git-pr-description`）與 `exec-worktree-spec.md`，補入多 Worktree SPEC、Commit 分群與 Review 友善 PR 契約至 `docs/multi-agent-parallel-dispatch-spec.md`
  - **狀態**：⚪ 不做（已併入 `T-20261202-02` 統一更新 `docs/multi-agent-parallel-dispatch-spec.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\multi-agent-parallel-dispatch-spec.md`（收錄於集群 1；僅透過 GitHub API／唯讀文字整理架構對照，不直接覆寫本機 `~/.gemini/config/skills/using-git-worktrees/` 或 Antigravity 全域工作流）
  - **具體做法**：
    1. 彙整「單分支單任務 Spec (`git-worktree-spec.md`)＋`pnpm` 省碟連結＋本地合併解衝突再推（禁 GitHub 網頁盲改）」作法進多代理工作區隔離章節。
    2. 評估導入「8 層優先級分組 Conventional Commit 計畫」與「純功能描述＋每模組附測試步驟與截圖之 PR 審查範本」作為交付標準。
  - **驗收標準（DoD）**：`docs/multi-agent-parallel-dispatch-spec.md` 完成上述增補且附來源檢閱註記，並通過 `python tools/verify_inbox.py`。
  - **完成日期**：
  - **實作紀錄 / 證據**：
