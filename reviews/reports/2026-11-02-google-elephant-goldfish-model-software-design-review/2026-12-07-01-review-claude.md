# 獨立審查報告：2026-11-02-google-elephant-goldfish-model-software-design-review

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 64ec7b7f41fd4e7aefaee5e7cafdba94b588a2a820eb441ab696c0de37f14a7e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-11-02-google-elephant-goldfish-model-software-design-review

- 審查範圍：facts、evidence、task_impact（`source` 不在本次範圍）
- 一手來源：`google/elephant-goldfish-model` GitHub repo（用 `gh api` 讀 repo 中繼資料、現行 README、`403d888` 版 README、`skills/` 目錄、`skills/egm-review/SKILL.md`）
- 結論：**changes_requested**，blocking 更正 1 處（第 4 節殘留「Google 官方開源」）；其他是 minor。

## 1. 原始資料讀完度（source）

不在本次範圍。`source_review` 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 筆記主張 | 查核結果 | 出處 |
|---|---|---|
| repo 是 `google/elephant-goldfish-model`，網站 egm.dev，Apache-2.0 | 相符（homepage=https://egm.dev，license=Apache-2.0） | https://github.com/google/elephant-goldfish-model |
| README 註明不是 Google 官方支援的產品 | 相符：README 末段寫 not an officially supported Google product | https://github.com/google/elephant-goldfish-model/blob/main/README.md |
| repo 建立於 2026-09-13 | 相符（created_at 2026-09-13T16:31:06Z） | GitHub API `repos/google/elephant-goldfish-model` |
| 2026-11-16 約 2 萬星 | 有標查詢日期，可接受；2026-12-07 查為 25,675 | 同上 |
| 核心哲學 "Design with an elephant. Review with a goldfish." | 相符（README 標語） | README |
| 三角色（大象、金魚、你）與各自的上下文範圍 | 相符（README「How it works」表） | README |
| 三個平台的安裝指令（agy、claude、codex） | 逐字相符 | README Install 段 |
| 七個技能（Brainstorm、Draft、Review、Resolve、Bootstrap、Review-loop、Drift-report） | 以筆記撰寫時的上游 `403d888`（2026-10-30）為準相符；上游在 2026-11-18（commit `70406c4`）新增第 8 個技能 `egm-lite`。屬時效差，minor | `gh api repos/google/elephant-goldfish-model/contents/skills?ref=403d888` 與現行 `skills/` |
| Draft 每寫完一節暫停在對話中確認 | 相符（README：pausing after each section） | README |
| Review 平台不支援 fresh subagent 就終止 | 相符（README：If your agent cannot create them, EGM stops the review；SKILL.md 第 28 行同義） | README、`skills/egm-review/SKILL.md` |
| 審查是 Stage 5～9 五階段（2.4 節已加註更正） | 相符（SKILL.md：Stage 5→6→7→8→9） | `skills/egm-review/SKILL.md@403d888` |
| 小而明確的 bug 修復不必用它 | 相符（`403d888` 版 README：For a small, clear bug fix, use your normal coding workflow） | README@403d888 |
| 核准規格存 `docs/designs/` | 相符（README 指向 getting_started 說明存於 `docs/designs/`） | README |
| Dave Rensin 是原始文章作者 | 相符（README Learn more 列其 Medium 文章） | README |
| Dave Rensin「Google 傑出工程師」 | 筆記已標「未查證」，處理正確；二手報導有此說法，Google Research 有其人員頁 https://www.research.google/people/davidrensin/ ，未逐字核對頭銜 | — |
| 10 月 22 日公開宣布 | 筆記寫明出處是貼文與外部文章（二手），處理正確；二手報導日期說法不一 | https://betanews.com/article/google-open-sources-its-elephant-goldfish-model-plugin-for-ai-coding/ |
| **第 4 節開頭「為將 Google 官方開源之 Elephant-Goldfish Model …」** | **錯誤殘留**：上游明寫非官方支援產品；筆記第 0 節自稱已把內文「官方開源」都改成「Google 開源」，但此句未改 | README 末段；筆記第 63 行、第 189 行 |

## 3. 證據分級（evidence）

- 一手已確認：上表「相符」各項。
- 二手：10 月 22 日宣布日（aiposthub、媒體報導）、「金魚也會看錯」提醒（外部文章）、Meta AI 機器人回覆（筆記已標「非作者或專案方說法，僅供參考」）。筆記都有寫出處，分級正確。
- 推算／語氣過強（minor，不計入 corrections）：
  - 第 38 行「每日支撐數千名 Google 工程師」：上游 `403d888` 版 README 只說 Thousands of Google engineers use EGM，「每日」是加上去的；且這句在現行 README 已拿掉。建議改「上游 README（10-30 版）自述數千名 Google 工程師使用」。
  - 第 83 行「將 Google 內部成熟的設計審查體系轉化為…」與第 85 行「嚴格物理切分」：上游無此說法，屬推論，建議標為推論或刪。
  - 圖中「此時才允許調用 Coding Agent」：與第 0 節自己的更正（上游無硬閘門）語氣不一致，建議改「建議此時才實作」。
  - 七個技能可補註「`403d888` 時為七個，2026-11-18 起上游另有 `egm-lite`」。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261102-04` → `docs/elephant-goldfish-model-spec.md`：對照 `403d888` 寫成；已更正五階段名稱、非官方支援、無硬閘門。未建立在錯誤前提上。七個技能清單在該版正確，之後上游新增 `egm-lite`（第 27 行「與上游 `skills/` 目錄一致」已過時，屬時效差，僅回報）。
- `T-20261102-06` → `templates/egm-workflow-prompts.md`：第 9 行「上游已把七個流程做成技能」以 `403d888` 為準正確；現行上游有 8 個技能（多 `egm-lite`），僅回報。
- `T-20261102-05`：標為不做，無產出檔。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "第 4 節：為將 Google 官方開源之 Elephant-Goldfish Model 軟體設計審查體系納入工程落地", "problem": "上游 README 寫明 This is not an officially supported Google product；筆記第 0 節自稱已把內文「官方開源」改成「Google 開源」，此句漏改，與上游及自身更正矛盾", "evidence": "https://github.com/google/elephant-goldfish-model/blob/main/README.md（License 段）；notes/2026-11-02-google-elephant-goldfish-model-software-design-review.md 第 63、189 行", "fix": "改為「為將 Google 開源（放在 google 組織下、非官方支援產品）的 Elephant-Goldfish Model…」"}], "task_impact": [{"task": "T-20261102-04", "file": "docs/elephant-goldfish-model-spec.md", "issue": "第 27 行「名單與上游 skills/ 目錄一致」以 403d888 為準正確；上游 2026-11-18 起新增 egm-lite，現已不一致（時效差，非錯誤前提）"}, {"task": "T-20261102-06", "file": "templates/egm-workflow-prompts.md", "issue": "第 9 行「上游已把七個流程做成技能」；現行上游有 8 個技能（多 egm-lite），時效差"}]}
```
