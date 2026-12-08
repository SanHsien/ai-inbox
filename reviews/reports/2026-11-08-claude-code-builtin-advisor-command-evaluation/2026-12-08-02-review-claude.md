# 獨立審查報告：2026-11-08-claude-code-builtin-advisor-command-evaluation

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 0ef3a8b941ba519ab110bc9acfd2573918bb1e1431fd43a8fd52777e5ed7097e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立複審報告：2026-11-08-claude-code-builtin-advisor-command-evaluation

- 審查範圍：facts, evidence, task_impact（不含 source）
- 審查日期：2026-12-08
- 類型：修訂後複審。只核對前次報告 `reviews/reports/2026-11-08-claude-code-builtin-advisor-command-evaluation/2026-12-07-01-review-claude.md` 的退修項，以及修訂 commit `acec469` 改到的地方。

## 1. 原始資料讀完度（source）

不在本次範圍。

## 2. 事實查核（facts）

### 前次 blocking 項目：對照表寫本機 doctrine「fable 預設禁用」

**已修正。**

第 2 節對照表的本機欄改成以下兩點，並註明「原寫預設禁用已過時」：
- `10-model-dispatch.md` 允許子 agent 依任務選用 `fable`，週額度緊時改用 `opus`。
- `claude-3p.md` 規定不為了混搭架構自動改用 Fable。

我比對了現行檔案，內容相符：
- `~/.claude/doctrine/10-model-dispatch.md` 第 19 行：`fable` 是 Agent tool 的合法 `model` 值，「任務難度需要就填，週額度吃緊時改用 `opus`」。第 10、67 行也把 fable 列為可選模型。
- `agent-advisor` repo 的 `claude/plugins/agent-advisor-claude/skills/orchestration/references/claude-3p.md`：第 16 行寫「不為混搭架構自動改用 Fable 或舊版本」；第 10 行寫「Anthropic server-side advisor 預設不開啟」。

第 3 節結論也同步改了，現在寫「針對原生 `/advisor` 預設關閉與不為混搭自動改用 `fable` 訂立邊界」。這和上面兩個檔案一致，不再宣稱 fable 預設禁用。

### 修訂改動處的其他項目

- **對照表「Fable 額度風險」原生欄**：改成「部分將 Fable 計入 usage credits 的方案…其他方案計入方案用量上限」。前次 minor 已處理。這和 `docs/claude-advisor-cost-check.md` 第 28、37 行引用的官方 CC 頁 Cost 段相符（https://code.claude.com/docs/en/advisor#cost）。
- **「顧問呼叫成本」列，以及第 0 節第 4 點**：從「未查證」改成「官方文件已證實」。內容和 `docs/claude-advisor-cost-check.md` 第 27、36、37 行相符：
  - Claude Code 裡顧問讀對話不快取。
  - API 端的 `caching` 參數預設是 `null`。
  - 顧問 token 以顧問模型的費率計。
  - 官方出處：https://code.claude.com/docs/en/advisor#impact-on-prompt-caching
  - 前次 minor 已處理。

修訂處沒有發現新的事實錯誤。

## 3. 證據分級（evidence）

- 前次指出把一手已確認的事實低標成「未查證」，這次已經改正。
- 本機制度的描述現在和實際檔案一致，沒有把過時資訊寫成事實。
- 沒有新的分級問題。

## 4. 已完成任務的產出檔（task_impact）

- T-20261108-07 `docs/claude-advisor-cost-check.md`：這次修訂沒有改到它。它的內容和筆記的新寫法一致，沒有建立在錯誤前提上。
- 本篇沒有其他任務受影響。

## 結論

前次唯一的 blocking 項已正確修正，兩個 minor 也一起處理了。修訂處沒有新錯誤，給 `pass`。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
