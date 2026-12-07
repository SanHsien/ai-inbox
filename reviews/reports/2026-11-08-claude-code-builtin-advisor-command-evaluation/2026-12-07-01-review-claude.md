# 獨立審查報告：2026-11-08-claude-code-builtin-advisor-command-evaluation

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 60b70f5a394e11cc9ddc8f3474a56e0411e7ef828027e556ed5e09765f5c86af
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-11-08-claude-code-builtin-advisor-command-evaluation

- 審查範圍：`facts`、`evidence`、`task_impact`（`source` 不在本次範圍，source_review 照抄作者聲明 `full`）
- 審查日：2026-12-07
- 依據的一手來源：
  - Claude Code 文件 [Escalate hard decisions with the advisor tool](https://code.claude.com/docs/en/advisor)
  - Claude API 文件 [Advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool)（`docs.claude.com` 舊網址 302 轉到這裡）
  - [Claude Code commands](https://code.claude.com/docs/en/commands)
  - 本機 `SanHsien/agent-advisor` repo（`claude/plugins/agent-advisor-claude/skills/orchestration/references/`）、`~/.claude/doctrine/10-model-dispatch.md`

## 1. 原始資料讀完度（source）

不在本次範圍。

## 2. 事實查核（facts）

| 筆記主張 | 官方／實際 | 判定 |
| :--- | :--- | :--- |
| `/advisor opus|sonnet|fable`、`/advisor off`、不帶參數查看 | CC 頁：三個別名 `fable`／`opus`／`sonnet`；`/advisor off`；無參數在終端開選單、在非互動介面印出目前設定 | 正確 |
| CLI `claude --advisor opus` | CC 頁 Use the `--advisor` flag | 正確 |
| 設定 `"advisorModel": "opus"` | CC 頁 Set `advisorModel` in settings | 正確 |
| beta `advisor-tool-2026-03-01`、型別 `advisor_20260301` | API 頁 | 正確 |
| 同一次推論請求內呼叫顧問 | API 頁：在單一 `/v1/messages` 請求內完成（`pause_turn` 例外） | 正確 |
| 顧問輸出 400–700 tokens | API 頁：400–700 文字 token，含思考約 1,400–1,800 | 正確（圖中寫「400~700 字」，單位小瑕疵，minor） |
| 顧問位階須 ≥ 主模型 | CC 頁 Choose an advisor model：advisor must rank at or above main model | 正確 |
| 由主模型（Executor）決定何時呼叫；畫面顯示 `Advising` → `Reviewed` | CC 頁 When Claude consults／What you see | 正確 |
| 顧問讀完整對話 | CC 頁、API 頁 How it works | 正確 |
| 3P gateway 未必支援 | CC 頁 Requirements：要看 gateway 是否原樣轉送 | 正確 |
| 本機 `cost-policy.md` 第 12 行引文 | 檔案第 12 行文字相符 | 正確 |
| 本機 `claude-3p.md` 第 10、16 行引文 | 第 10 行相符；第 16 行現為「使用者選定的 effort」，筆記引文是「Opus 5.5／中偏好」，屬檔案後續改字，語意未變 | minor |
| **對照表「Fable 額度風險」本機欄：`10-model-dispatch.md` 明訂 `fable` 需額外點數、預設禁用、不自動混搭** | 現行 `~/.claude/doctrine/10-model-dispatch.md` 第 19 行把 `fable` 列為 Agent tool `model` 合法值，任務需要就填、週額度緊才改 `opus`；第 10、67 行也把 fable 列為可選子 agent 模型。找不到「預設禁用」 | **錯誤（blocking）**，見 findings |
| 對照表「Fable 額度風險」原生欄：每次觸發皆消耗額外點數（Credits） | CC 頁 Cost／Fable advisor and usage credits：只有「Fable 用量扣 usage credits 的方案」才扣 credits，其他方案算進方案用量上限；未同意扣 credits 前甚至存不了 Fable 顧問 | 過度概括，minor（建議加「部分方案」） |
| 主會話「較小模型（如 sonnet）」 | 官方也接受 Opus 主＋Opus 顧問、Fable 主＋Fable 顧問；Sonnet 主只是常見組合 | 「如」字已示例，minor |

## 3. 證據分級（evidence）

- 第 0 節「對分析的影響」第 4 點與第 2 節對照表「顧問呼叫成本」列仍寫「沒有快取」為留言說法、**未查證**。已完成的 `T-20261108-07` 與 CC 頁 [Impact on prompt caching](https://code.claude.com/docs/en/advisor#impact-on-prompt-caching) 已證實（Claude Code 內顧問讀對話不快取；API 端 `caching` 預設 `null` 可自行開）。這是把一手已確認的事實低標成未查證，語氣過時，不誤導方向，列 minor：建議改成「官方文件證實（見 `docs/claude-advisor-cost-check.md`）」。
- 第 2 節本機欄「`fable` 預設禁用」寫成事實語氣，但現行檔案不支持，已列為 finding。
- 其餘官方功能描述均可對到一手文件；留言內容在第 0、3 節都標明是單一使用者經驗，分級得當。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261108-07`（done）：
  - `docs/claude-advisor-cost-check.md`：三個問題的結論（完整對話、Claude Code 不快取／API 預設關、以顧問模型費率計）與本次重讀官方兩頁一致；Fable credits 寫「部分方案」正確。未受錯誤前提影響。
  - `SanHsien/agent-advisor` commit `5ab3b22` 存在，`cost-policy.md` 第 13 行可 grep 到「顧問呼叫成本隨對話長度成長」警語，內容與官方一致。未受影響。
- 本筆記沒有其他任務。task_impact 無項目。

## 5. 結論

一筆 blocking：第 2 節對照表把本機 doctrine 寫成「fable 預設禁用」，與現行檔案不符；第 3 節結論「已針對 fable 點數消耗訂立明確邊界」也建立在這句上。其餘為 minor。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "第 2 節對照表「Fable 額度風險」本機欄：10-model-dispatch.md 明訂 fable 需額外點數，預設禁用，不自動混搭（第 3 節結論亦稱已對 fable 點數消耗訂立明確邊界）", "problem": "現行 doctrine 第 19 行把 fable 列為 Agent tool model 合法值，任務需要就用、週額度緊才改 opus；第 10、67 行也把 fable 列為可選模型，沒有「預設禁用」。筆記對本機規則的描述過時，會誤導派工判斷", "evidence": "~/.claude/doctrine/10-model-dispatch.md 第 10、19、67 行；agent-advisor claude-3p.md 第 16 行（只寫不為混搭自動改用 Fable）", "fix": "改為：doctrine 允許子 agent 依任務選 fable（吃 Fable 週額度，緊時改 opus）；claude-3p.md 規定不為混搭自動改用 Fable。第 3 節結論同步改寫，不再稱 fable 預設禁用"}], "task_impact": []}
```
