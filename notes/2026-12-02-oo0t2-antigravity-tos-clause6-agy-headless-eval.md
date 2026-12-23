---
id: "2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval"
title: "Threads 評估：Antigravity 2026-12-01 更新服務條款第 6 條——允許 agy -p 無頭模式與跨 Harness 呼叫，仍禁 OAuth 抽離與原始模型代理"
source_url: "https://www.threads.com/@oo0t2/post/DgZG4MaoOvB"
source_platform: "threads"
author: "0t2 (@oo0t2)"
analyzed_at: "2026-12-02"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 3
source_replies: 20
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 20 則／平台顯示 20。先前紀錄：2026-12-02 透過未登入瀏覽器讀取完整主貼文、1 張主文附圖（Varun Mohan X 貼文截圖）、2 張留言附圖（Antigravity ToS 第 6 條中英對照截圖、帳號停權錯誤截圖）及 17/21 則可見回覆；剩餘 4 則未登入不顯示。圖內提及之 X 原文（x.com/_mohansolo/status/2127598572006744189）待任務階段直接開啟官方條款頁與 X 核對。"
status: done
cluster: 1
cluster_role: "AGY條款第6條更新"
short_title: "AGY條款允許agy-p"
tags:
  - antigravity
  - agy
  - tos
  - headless-cli
  - agent-client-protocol
  - oauth
  - threads
---

# Threads 評估：Antigravity 2026-12-01 更新服務條款第 6 條——允許 agy -p 無頭模式與跨 Harness 呼叫，仍禁 OAuth 抽離與原始模型代理

- **來源貼文**：[Threads 0t2 (`DgZG4MaoOvB`)](https://www.threads.com/@oo0t2/post/DgZG4MaoOvB)（原分享連結 `https://www.threads.com/share/BAMCMp9wiE`；發布時間 `2026-12-01 12:20 UTC+8`；瀏覽 `1.5 萬`、讚 `172`、回覆 `21`、轉發 `8`、分享 `75`；作者首則回覆附 Varun Mohan X 公告連結 `https://x.com/_mohansolo/status/2127598572006744189`）
- **官方一手文件核對（`2026-12-04` 確認現行頁面文字）**：[Antigravity Terms of Service 第 6 條](https://antigravity.google/terms) ｜ [Antigravity FAQ（headless / 跨 harness / 共用帳戶條款）](https://antigravity.google/docs/faq#can-i-use-antigravity-cli-headless-mode-from-another-harness-or-share-accounts)（註：官方條款頁面未標示最後更新日期，因此「`2026-12-01` 修訂日期」與 Varun Mohan X 公告內容仍列為社群截圖轉述，待直接核對原 X 公告）
- **發布平台 / 作者**：`threads` / `0t2 (@oo0t2)`
- **分析日期**：`2026-12-02`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md)（Antigravity 派工守則與禁止轉送代理政策）
  - [`docs/agy-fast-io-and-codebase-memory-audit.md`](../docs/agy-fast-io-and-codebase-memory-audit.md)（禁止經 API／OAuth 消耗 Antigravity 訂閱額度邊界）
  - [`notes/2026-11-20-antigravity-gemini4-neon-12-prompts-eval.md`](./2026-11-20-antigravity-gemini4-neon-12-prompts-eval.md)（Antigravity Harness 與 Varun Mohan 背景）

---

## 0. 原始資料盤點（貼文、3 張截圖與 17/21 則留言）

- **貼文核心**：作者表示先前因看到 X 封號案例與舊版 TOS/FAQ 限制，遲遲不敢把 `agy -p` 串入 `multica`；在 `2026-12-01` 看到 Varun Mohan 公告更新 Antigravity 服務條款後，確認官方背書允許外部 harness 呼叫。
- **3 張截圖完整內容**：
  1. **主貼文附圖（Varun Mohan `@_mohansolo` `2026-12-01 11:00 UTC+8` X 貼文截圖，28.7 萬瀏覽）**：公告已更新 Antigravity 服務條款，明確允許開發人員從其他 harness 調用 AGY harness；並澄清違規**只會影響 Antigravity 存取（且提供重新啟用申訴途徑）**，**不會影響更廣泛的 Google 帳戶**。
  2. **作者回覆附圖（Antigravity ToS 第 6 條中英對照截圖）**：
     - **明確禁止的三項行為**：
       - **(a) 抽離憑證**：在官方 Antigravity runtime 以外的第三方軟體／服務中直接使用 Antigravity 提供的權益或憑證（如 OAuth token）。
       - **(b) 改裝為原始模型代理**：修改或規避 Antigravity runtime，或將 Antigravity harness 改作外部代理循環或推論後端的原始模型代理（raw model proxy）。
       - **(c) 共用／轉售**：在多位使用者之間分享、集中（pooling）或轉售個人權益。
     - **明確允許（However... is permitted）的介面**：透過官方支援介面執行**未經修改的** Antigravity harness——包含以第三方 UI 包裝（例如透過 Agent Client Protocol / `ACP`）、**從另一個 harness 將其作為工具或子代理呼叫**、**以無頭模式使用 Antigravity CLI（`agy -p`）**，或使用支援的自訂與擴充機制（自訂代理、MCP servers、skills、rules、hooks、plugins、支援的 prompt extensions）。
  3. **網友 `@grim_reaper19222` 附圖**：顯示帳號遭停權錯誤畫面（`This service has been disabled in this account for violation of Terms of Service. Please submit an appeal...`，Error ID `d116bd29-...`）。
- **留言區重點（`17/21` 則可見；4 則未登入不顯示）**：
  - `@oo0t2` 回覆 `@valjeanli` 解釋先前是禁止個人透過工具調用 `agy -p`（僅企業版或固定 CI 流程）；回覆 `@andykoalaking`（問能否讓 Grok Bot 調用）時建議「先讓子彈飛幾天看有無災情」；回覆 `@grim_reaper19222` 與 `@iamjojo1225` 建議立即提出申訴；`@isabella_0710c` 提醒應記錄本次官方更新日期與適用範圍，避免後續與舊版 FAQ 混淆。

---

## 1. 對現有系統的啟發與規範對齊

```text
[Antigravity 條款第 6 條現行邊界（2026-12-04 一手官網與 FAQ 確認；2026-12-01 更新日為截圖轉述）]
  ├── 明確禁止（官方 ToS 紅線不變）
  │     ├── (a) 抽離 OAuth token / 權益憑證至第三方程式
  │     ├── (b) 修改／繞過 runtime 或作為原始模型代理 (raw model proxy)
  │     └── (c) 多人共用／轉售個人額度
  └── 明確放行（未修改之官方執行環境）
        ├── 從其他 harness 作為子代理／工具呼叫
        ├── 無頭模式 Antigravity CLI (agy -p)
        └── 第三方 UI 包裝 (ACP) 與官方擴充（MCP / Skills / Rules / Hooks / Plugins）
```

- **證據分級與規範對齊（「官方條款紅線」vs「本機派工偏好」）**：
  - **一手來源已確認（`2026-12-04` 核對 [官方條款第 6 條](https://antigravity.google/terms) 與 [官方 FAQ](https://antigravity.google/docs/faq#can-i-use-antigravity-cli-headless-mode-from-another-harness-or-share-accounts)）**：現行官方條款確實禁止憑證抽離、修改／繞過 runtime、raw model proxy 及帳號共用／轉售，同時明確允許未修改 runtime 下的 `agy -p` 無頭模式、ACP、跨 harness 工具／子代理呼叫與支援擴充；違規亦僅暫停 Antigravity 存取（提供申訴管道，不影響其他 Google 帳戶服務）。
  - **仍待核實之轉述項目**：官方條款頁未標更新日期，故 `2026-12-01` 修訂時間點與 Varun Mohan X 貼文全文仍暫列為社群截圖轉述（待於 `T-20261202-02` 開啟 X 原公告查證）。
  - **本機派工文件調整方向**：本倉庫 [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md) 目前寫著「不使用 `agy -p`，也不經本機轉送代理去消耗訂閱額度」。經核對現行條款後，「禁止經 OAuth 抽離／raw model proxy」確屬不可觸碰的官方紅線，而「`agy -p` 無頭呼叫與跨 harness 子代理呼叫」在未修改 runtime 下屬現行條款允許介面——「只開 Desktop 左側欄可見對話」應明確改標為**維護者操作可見性偏好（維護者政策不會自動因條款放行而解除，須另經決策調整）**，避免與官方條款禁令混淆。

---

## 2. 行動清單（Action Items）

- [x] **`T-20261202-02`**｜**[優先級：中]** 查證 Antigravity 官方服務條款第 6 條並整合多 Worktree SPEC／Commit／PR 審查契約更新 `docs/multi-agent-parallel-dispatch-spec.md`（承接原 `T-20261206-09` 合併範圍）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\multi-agent-parallel-dispatch-spec.md`（僅透過 GitHub API／唯讀文字整理 `deancourse/git-worktree-demo` 架構對照，不直接覆寫本機 `~/.gemini/config/skills/using-git-worktrees/` 或 Antigravity 全域工作流）
  - **執行步驟**：
    1. 直接讀取 Antigravity 官方最新 Terms of Service 網頁第 6 條原文與 Varun Mohan `2026-12-01` X 公告（`https://x.com/_mohansolo/status/2127598572006744189`），確認條款生效狀態、ACP／`agy -p` 允許清單與申訴／僅限 Antigravity 停權範圍聲明。
    2. 更新 `docs/multi-agent-parallel-dispatch-spec.md`（並檢視 `docs/agent-dispatch.md` 是否有過時條款引用）：明確將「禁止 OAuth 抽離／raw model proxy／共用額度」列為官方 ToS 紅線，將「未修改 runtime 下之 `agy -p` 與跨 harness 呼叫」標為官方允許範圍，而將「Desktop 可見對話優先」維持標註為維護者可見性設計偏好。
    3. （2026-12-06 併入原 `T-20261206-09`，見 `notes/2026-12-06-deanlin-git-worktree-agent-skills-collab-eval.md`）唯讀對照 `deancourse/git-worktree-demo`（`.agent/skills` 與 `exec-worktree-spec.md`），將「單分支單任務 `git-worktree-spec.md` + `pnpm` 省碟連結 + 本地合併解衝突再推（禁 GitHub 網頁盲改）」、「8 層優先級分組 Conventional Commit」與「純功能描述＋每模組附測試與截圖之 PR 審查範本」增補進多代理工作區隔離與交付章節（並區分互動確認與背景自動化邊界）。
    4. 引用非 legacy 筆記時須使用反引號路徑，並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：更新 `docs/multi-agent-parallel-dispatch-spec.md`，附官方條款查證日期與網址（清楚區分 ToS 紅線、合法呼叫介面與本機派工偏好），並完整納入多 Worktree SPEC／`pnpm` 省碟／本地解衝突與 Review 友善 PR 交付規範，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：docs/multi-agent-parallel-dispatch-spec.md 新增 2.1 條款邊界(2026-12-08 查官方 ToS/FAQ)與第 9 節 worktree 交付；X 公告 HTTP 402 未查證；未實測 agy/pnpm；verify_inbox 通過

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 20 則／平台顯示 20。
- 影響：補強原結論，未推翻。
- @akqazk 回覆 @grim_reaper19222：同樣莫名被鎖，申訴表單沒用
- @iamjojo1225 表示被誤鎖後申請解鎖一直沒下文，不知何時能人工解鎖
- @oo0t2 在串內自貼 Varun Mohan 的 X 原文連結（x.com/_mohansolo/status/2127598572006744189）
- 以上留言內容為個人說法，未另行查證。
