# 獨立審查報告：2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 19fb4995b0abb67f059e883f7084b672e8c40dd2e64d17a864702b1eb94574d9
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval

- 審查日期：2026-12-08
- 範圍：facts, evidence, task_impact（source 不在本次範圍）
- 內容雜湊：19fb4995b0abb67f059e883f7084b672e8c40dd2e64d17a864702b1eb94574d9

## 1. 原始資料讀完度（source）

不在本次範圍。順帶確認：woshipm 頁面作者「易安说AI」、日期 2026-10-19、可見 1 則留言（柠檬不酸）、文末確有 `code.ai80.vip` 中轉站設定，與筆記第 0 段一致。InfoQ 頁作者 Robert Krzaczyński、譯者 马可薇、2026-12-02，一致。

## 2. 事實查核（facts）

一手來源：
- A：https://claude.dev/blog/solving-code-review-at-anthropic/（作者 Addy Osmani, Morgan Westlee Lunt, Qing Wang；2026-10-15）
- B：https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification（作者 Addy Osmani；2026-11-16）

已確認正確（A）：約 90% 程式碼由 Claude 撰寫；6–9 月合併 PR >2x、revert 比例降 >40%；monorepo 每日變更 5 月約 2,500 → 9 月 >30,000；有效評論覆蓋 16% → 54%；65% → 78%、8.9% → 1.5%、2.08 → 1.32；CLI PR 隔夜 50 輪以上；git blame 約 59%；`Important / Nit / Pre-existing`；多 agent 搜尋＋另一組投票才發布；安全審查未結案阻擋合併；三輪後請作者退一步重想做法、後續只審 diff、不重複意見；Agent 核准不算人；新 commit 需重新核准；事故＋fix-forward＋revert 組成 eval 每日跑、乾淨 PR 當誤報對照；優先序「先抓真 bug、再減輪數」。圖 2 的層序（verification → required CI → AI review → security review → human approval → merge queue + flags → fast rollback）與 A 的圖 alt「Six layers of checks, with rollback under them」一致。

已確認正確（B）：commit gate `off / observe / enforce`；同 session 被擋兩次後下一次放行；戳記含 `none`；E2E／Property／Differential 三類測試；Code Review 從 base 或 default branch 讀 REVIEW.md（A 沒有這段，出處是 B）。

### Blocking 更正

1. **「`REVIEW.md` 配 `39` 項依 diff 路徑自動觸發的歷史事故檢核項」（第 0 段第 4 點）**：B 裡的 39 項是另一份 reliability checklist，不是 REVIEW.md 的內容；B 只說觸發條件「can be read from a diff」，沒說是檔案路徑。REVIEW.md 在 A 的定義是 code owners 寫的「這段程式碼審查要注意什麼」，在 B 是 reviewer 該注意的事項。兩者被合併成「REVIEW.md Diff-Trigger」，而這正是待辦第 3 步要產出的範本前提。出處：B、A。
2. **ASCII 圖「High & CI敏感路徑 (2人)」**：A 的 High 層是「highest-risk code, plus a small set of paths that always need two people」，CI workflow 檔只寫「always need a person」（CODEOWNERS 段：auth、billing、CI 與 release workflow、installer 需要一個人）。「CI 路徑要 2 人」是 woshipm 二手稿的寫法，筆記自稱已對一手原文卻照抄二手版本並寫成事實。出處：A；二手：https://www.woshipm.com/ai/6480372.html

### Minor（不計入 corrections）

- 標題與內文「7 層防線」：一手原文是「6 層檢查＋底下 rollback」，7 層是 woshipm 的算法。筆記第 0 段已把 6 層與 rollback 分開寫，建議標題註明「依 woshipm 分法」。
- 第 2 段第 3 點用英文小標 `Changes can't modify their own checks`，A 頁沒有這句；內容出自 B，建議註明出處是 B。
- 待辦寫「3 輪硬上限升級人工」：A 是 reviewer 請作者重想做法，不是升級給人。這是本庫自己的延伸設計，可以保留，但要標明不是 Anthropic 做法。

## 3. 證據分級（evidence）

- 一手已確認：上面列的數字、分級標籤、收斂規則、eval 做法、commit gate、base-branch REVIEW.md。
- 二手：「7 層」「CI 路徑 2 人」（woshipm）、InfoQ「每輪審查上限三輪」（簡化寫法）。
- 本庫數字（237.7M、單篇最高 13 次、65.9%、159 條 fact、49 項 task_impact）都對得上 `docs/review-pipeline-postmortem.md` 第 11、24、26、35、38 行。有一處用詞小落差：postmortem 寫「13 次」審查，筆記寫「13 輪」，不影響結論。
- 本庫 `review-pipeline-plan.md` 沒有輪數上限，`grep 上限` 無命中，筆記「尚缺」的判斷屬實。

二手寫成事實語氣的地方已在上面 Blocking 第 2 點列出。

## 4. 已完成任務產出檔（task_impact）

- `T-20261206-03` 狀態是 🔴 未做（README.md 第 58 行），`docs/claude-code-review-and-verification-patterns.md` 還不存在，所以沒有已完成的產出檔受影響。
- 待實作時的風險：具體做法第 3 步「`REVIEW.md` Diff-Trigger 精簡寫法範本」建立在 Blocking 第 1 點的錯誤前提上。實作者應把 REVIEW.md（code owners 寫的審查重點、限制 nit 數、列跳過路徑、要求檔案與行號證據）和 39 項 reliability checklist（依 diff 觸發，每次約 3–10 項）分開寫。approval 分級若要寫進範本，要改用一手版本（CI workflow 檔需要 1 人）。

## 結論

有 2 筆 Blocking：一處把兩個機制混成一個，而這個混淆會誤導待辦實作；另一處把二手來源的核准規則寫成事實。判定 changes_requested。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 2, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "REVIEW.md 配 39 項依 diff 路徑自動觸發的歷史事故檢核項，每次僅需檢查命中的 3–10 項", "problem": "39 項是一份獨立的 reliability checklist，不是 REVIEW.md 的內容；原文只說觸發條件可以從 diff 讀出，沒說是路徑。這導致待辦第 3 步的「REVIEW.md Diff-Trigger 範本」前提錯誤", "evidence": "https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification ; https://claude.dev/blog/solving-code-review-at-anthropic/", "fix": "改寫成：REVIEW.md（code owners 寫的審查重點）與 39 項 reliability checklist（依 diff 觸發，每次約 3–10 項）是兩個機制，出處 how-the-claude-code-team-thinks-about-verification；待辦第 3 步也照這個分法拆開"}, {"kind": "evidence", "claim": "ASCII 圖：High & CI敏感路徑 (2人)", "problem": "一手原文寫 CI workflow 檔 always need a person（一人），High 層是最高風險程式碼加上少數固定需要兩人的路徑；CI 要 2 人是 woshipm 二手稿的寫法，卻被寫成事實", "evidence": "https://claude.dev/blog/solving-code-review-at-anthropic/ ; https://www.woshipm.com/ai/6480372.html", "fix": "改成「High（最高風險程式碼＋少數指定路徑）2 人；CI workflow／owners 列為敏感的路徑至少 1 人」，或註明「CI 需 2 人」是 woshipm 二手說法"}], "task_impact": [{"task": "T-20261206-03", "file": "docs/claude-code-review-and-verification-patterns.md（尚未建立）", "issue": "具體做法第 3 步「REVIEW.md Diff-Trigger 精簡寫法範本」把 39 項 checklist 和 REVIEW.md 混在一起；任務還沒做，目前沒有產出檔受影響，實作前要先修正前提"}]}
```
