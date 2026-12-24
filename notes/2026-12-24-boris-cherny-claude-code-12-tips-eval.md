---
id: "2026-12-24-boris-cherny-claude-code-12-tips-eval"
title: "Boris Cherny（@boris_cherny）《2026 年底我怎麼用 Claude Code（12 點）》一手串文＋蕭上農導讀整併"
source_url: "https://www.threads.com/@boris_cherny/post/DhTZKwek_om"
source_urls:
  - "https://www.threads.com/@boris_cherny/post/DhTZKwek_om"
  - "https://www.facebook.com/hinet/posts/pfbid02ZvSxEMugkbwrPyCFLsBxYRpvLvXe4TiqNd1woZyuDVd1QPgnx6XDT2EF55hcspmul"
  - "https://claude.com/resources/articles/auto-mode-default-in-claude-code"
  - "https://claude.dev/blog/solving-code-review-at-anthropic/"
  - "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"
source_platform: "Threads / Facebook"
author: "Boris Cherny (@boris_cherny) / 蕭上農（中文導讀）"
analyzed_at: "2026-12-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-24"
source_images: 4
source_replies: 33
source_review_note: "2026-12-24 並行讀取 Boris Cherny Threads 一手主串文（DhTZKwek_om，2026-12-24 03:36 UTC+8，77 萬瀏覽／8,225 讚／383 留言，完整 12 點＋2 則作者補充＋3 張截圖）與蕭上農 Facebook 導讀（10164381513928318，783 讚／345 分享，補齊 Anthropic 部落格 auto mode 89% vs 13.6% 數據與 3 輪審查止損脈絡）；外連部落格原文未另逐一開啟。"
status: archived
cluster: 1
cluster_role: "CC12點新流程"
short_title: "Boris 2026底ClaudeCode12點"
tags:
  - claude-code
  - boris-cherny
  - opus-5-6
  - auto-mode
  - verify-skill
  - cloud-routines
  - code-review
---

# Boris Cherny（`@boris_cherny`）《2026 年底我怎麼用 Claude Code（12 點）》

- **一手來源**：[Threads `@boris_cherny`（`DhTZKwek_om`）](https://www.threads.com/@boris_cherny/post/DhTZKwek_om)（`2026-12-24 03:36 UTC+8`，`77 萬` 瀏覽／`8,225` 讚／`383` 留言／`701` 轉發／`6,335` 分享）
- **中文導讀**：[Facebook 蕭上農（`hinet`）](https://www.facebook.com/hinet/posts/pfbid02ZvSxEMugkbwrPyCFLsBxYRpvLvXe4TiqNd1woZyuDVd1QPgnx6XDT2EF55hcspmul)（`783` 讚／`345` 分享；留言區被指出未附原文出處）
- **分析日期**：`2026-12-24`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（官方產品負責人的工作流演進快照；與本機既有多代理、驗證與 3 輪止損規範高度一致，不另開重複待辦）
- **相關交叉參照**：
  - [`notes/2026-12-08-rain-snoopy-anthropic-skills-hobbling-eval.md`](2026-12-08-rain-snoopy-anthropic-skills-hobbling-eval.md)（Boris Cherny 談 Skills 殘害效應與定期消融測試）
  - [`notes/2026-12-23-liishygo-desktop-agent-mutual-chat-eval.md`](2026-12-23-liishygo-desktop-agent-mutual-chat-eval.md)（退回兩次止損規則對照）

---

## 0. Boris Cherny 12 點新工作流總覽

1. **95% 用 `Projects`、5% 用 Slack `Tag`**：從桌面版 `Code` 分頁建立 `Projects`，不再開多個終端機分頁手動切 repo；由 Claude 自行調度 subagents，需要人類決策時才上報（很少再用 CLI，但同事偏好各異）。
2. **全面跑在雲端（`Cloud`）**：避開筆電必須長開、多份 worktree 清理與平行 `tsc` 當機；僅有修 Wi-Fi、清硬碟等本機任務留在地端。
3. **全程用 `auto mode`**：由第二個 Claude 審核工具呼叫是否放行，誤擋再跑 `/permissions` 調整。蕭上農導讀引述 Anthropic 自發表測試（`1,053` 名受測者）：明顯危險指令人類僅擋下 `13.6%`（平常核准率 `97%`），`auto mode` 擋下 `89%`（仍約每 9 條放行 1 條）。
4. **給 Claude 自我驗證的方法（一年來唯一不變的核心）**：附圖公開 `.claude/skills/verify/SKILL.md` 三步驟：
   1. 建置：`bun run build`
   2. 刻意弄壞它（奇怪／超大輸入、做到一半按 `Escape`、連跑兩次、`--resume`、`-p`、關閉 flag）
   3. 回報跑了什麼與結果，失敗附錯誤訊息。
5. **大量使用 `Routines` 排程維運**：每週自動清 dead code、fuzzing 找 crash、inline 已上線實驗、最佳化 CI 速度與 bundle size、更新文件。
6. **交代結果、別過度微管理**：從「跑 5 次記 `results.txt` 再開代理逐條確認」改成高層指令（「從 CI 找出 flaky tests 並徹底修好根因，每週做一次」）。
7. **補齊工具與 MCP 上下文**：固定接上 GitHub、Datadog、Slack、BigQuery、Google Docs，減少因缺脈絡造成的誤判。
8. **把原則與威脅模型寫進 repo**：試驗放置 `docs/PRODUCT.md`、`docs/DESIGN.md`、`docs/SECURITY.md`；特別指出寫明威脅模型可避免 Claude 預設最壞情況而過度保守。
9. **自動化 Code Review、Stewarding 與核准**：Anthropic 多數 PR 審查與收尾由 Claude 完成（導讀引述 `claude.dev/blog/solving-code-review-at-anthropic/`：6–9 月合併量翻倍以上、revert 比例降逾 `40%`），並依風險分三級（低風險文件免人審／一般產品 1 人審／高風險 2 人審）；曾發生一夜互審逾 50 輪，後訂下**「審到第 3 輪未完就退回作者重新設計」**。
10. **目標量化持續優化**：搭配第 4 點驗證，直接給數字目標（如 CI p90 `<5 分鐘`、點擊載入 `<500ms`）。
11. **要求互動圖解與解說影片**：理解新 codebase 或複雜系統時請 Claude 產出 artifacts／影片，並放進 PR 供團隊討論。
12. **刻意把要求放大一號**：別停留在舊模型的能力假設（如 `Opus 4` vs **`Opus 5.6`**）；做不到就過 1–2 個月再試一次。

- **作者留言補充（模型 Effort 選擇）**：Boris 幾乎所有任務都用 **`Opus 5.6 · Medium`**（附 `anthropic.com/claude-opus-5-6-and-sonnet-5-6`），指出 TTC 曲線中 `medium` 能力已逼近 `high` 但成本更低；僅在做複雜影片或遊戲等高度視覺細節任務才開高 effort。

---

## 1. 社群留言關鍵反例與現實落差

- **Token 成本與方案門檻**：Threads 多名網友（`@mrmartan`、`@julia.starun` 等）質疑 `Projects`＋雲端＋`Routines` 極度消耗 Token，是建立在 Anthropic 內部幾乎無額度壓力的條件上。
- **雲端環境驗證與介面落差**：`@danledanle` 指出雲端會話測 App／網頁仍須連回本機裝置；`@itshannahcarol` 回報自己的 `Code` 分頁尚無 `Projects` 選項。
- **復原與測試網前提**：蕭上農提醒 Anthropic 能放心「少看程式」靠的是成熟 CI、自動審查與快速回滾能力，一般個人開發者直接照抄全自動放行未必得到相同結果。
- **「3 輪止損」與本機收斂**：FB 留言 `劉浩子` 印證多 AI 討論約 3 輪未收斂就須由人介入；本機已有 `verify` 實測原則與固定上限規範，維持 `archived` 存參。
