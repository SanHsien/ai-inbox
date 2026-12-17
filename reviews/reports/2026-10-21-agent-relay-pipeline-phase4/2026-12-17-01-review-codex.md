# 獨立審查報告：2026-10-21-agent-relay-pipeline-phase4

- reviewer: codex/gpt-6.1-sol@01a28162-7f19-78d3-8b8a-edb8e418a755
- content_sha256: 5b80c7fd02426dbeebaf887be766f36ee92f912cb54cf880bc93842a9bdf3001
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28162-7f19-78d3-8b8a-edb8e418a755

---
結論：**changes_requested**，有 3 處會誤導介面串接或安全、成本判斷。未修改任何檔案；審查前後內容雜湊均符合指定值。

1. **原始資料讀完度：不在本次範圍。** 沿用作者的 `full`；未檢查圖片與留言。

2. **事實查核：有 3 處需更正。**

   - **回信欄位錯誤**：第 3 節 T-08 寫成 `gate.log_sha256`，流程圖則寫 `gate.sha256`；實際是 `gate.logs[].sha256`，每筆另有 `phase`、`exit`。這會讓依筆記實作的解析器讀不到證據。[當時 SPEC](https://github.com/SanHsien/agent-relay/blob/aefead5/SPEC.md)
   - **推送限制說得過滿**：程式除了允許 `SanHsien` 的 GitHub repo，也允許收件端自行設定的 `dispatch.push_remotes`。不能把使用者政策寫成程式無例外的限制。[當時程式碼](https://github.com/SanHsien/agent-relay/blob/35dfb33/agent_relay/dispatch.py)
   - **工單數上限誤稱花費上限**：`daily_limit` 限制每日啟動的工單張數；用量回報沒有實作金額或 token 預算阻擋。T-09 標成花費上限已完成，會誤導成本控制。[當時 SPEC 第 15 節](https://github.com/SanHsien/agent-relay/blob/f535f11/SPEC.md)

3. **證據分級：已完成。** 原始碼與 SPEC 可確認介面及政策；8 份實測文件可確認維護者記錄過那些結果，本次沒有重跑。兩台實體機器驗收尚未完成，筆記已明確揭露，無須退修。網頁部分檔案無法讀取，改讀本機來源 repo，並以歷史 commit 核對上述差異。

4. **任務產出影響：已完成。** 已讀下列 8 份產出：

   - `T-20261021-03`：`docs/evidence/2026-10-21-t03-hermes.md`
   - `T-20261021-07`：`docs/evidence/2026-10-21-t07-signing.md`
   - `T-20261021-08`：`docs/evidence/2026-10-21-t08-base-result.md`
   - `T-20261021-05`：`docs/evidence/2026-10-21-t05-accept.md`
   - `T-20261021-04`：`docs/evidence/2026-10-21-t04-codex.md`
   - `T-20261021-09`：`docs/evidence/2026-10-21-t09-limits.md`
   - `T-20261021-10`：`docs/evidence/2026-10-21-t10-status.md`
   - `T-20261021-11`：`docs/evidence/2026-10-21-t11-gc.md`

   上述路徑均在 `SanHsien/agent-relay`。產出文件已保留正確欄位、遠端例外及每日工單數定義，未發現它們建立在這 3 處錯誤前提上；需修的是筆記。下一步由整合者修正後，僅核對差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "T-20261021-08 的結構化回信範例使用 gate:{status, log_sha256}；流程圖使用 gate.sha256。",
      "problem": "實際雜湊位於 gate.logs 陣列各項的 sha256，不存在上述兩種欄位路徑，會誤導回信解析器實作。",
      "evidence": "https://github.com/SanHsien/agent-relay/blob/aefead5/SPEC.md",
      "fix": "統一改為 gate:{status, logs:[{phase, exit, sha256}]}，雜湊路徑寫 gate.logs[].sha256。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節與 T-20261021-05 將推送目的地描述為只限 SanHsien 的 repo。",
      "problem": "push_allowed 也允許收件端 dispatch.push_remotes 明確列出的遠端；筆記把政策要求寫成無例外的程式限制。",
      "evidence": "https://github.com/SanHsien/agent-relay/blob/35dfb33/agent_relay/dispatch.py",
      "fix": "補明預設允許 SanHsien 的 GitHub repo，另有收件端 push_remotes 例外；使用者禁止推送上游的政策仍須遵守。"
    },
    {
      "kind": "fact",
      "claim": "T-20261021-09 將花費上限列為已完成能力。",
      "problem": "daily_limit 限制每日啟動的派工張數；用量回報不等於金額或 token 預算上限，無法據此保證花費不超標。",
      "evidence": "https://github.com/SanHsien/agent-relay/blob/f535f11/SPEC.md",
      "fix": "改稱並發、每日工單數上限與防重跑，並明寫尚無金額或 token 預算硬性限制。"
    }
  ],
  "task_impact": []
}
```
