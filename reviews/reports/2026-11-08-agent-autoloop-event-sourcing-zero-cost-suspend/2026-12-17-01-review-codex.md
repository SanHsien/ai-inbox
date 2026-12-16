# 獨立審查報告：2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend

- reviewer: codex/gpt-6.1-sol@01a28013-c016-71e3-a9fa-eea73942bafd
- content_sha256: e9465a848bbcb60b50f8a98590765de2ab8766fb5d44358d1d1f58d8f0ebf7a0
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28013-c016-71e3-a9fa-eea73942bafd

---
結論：`changes_requested`，共 2 項 Blocking。已完成 `facts`、`evidence`、`task_impact` 審查，未修改檔案。審查前後的內容雜湊均與派工值一致。

1. **原始資料讀完度**

   不在本次範圍。未重讀 Threads 圖片與留言；`source_review` 依要求保留作者聲明 `full`，不代表本次確認讀完。

2. **事實查核**

   - **F1：原生 Windows 首次支援版本寫錯。**筆記第 0、1 節將起點寫成 v1.6.1；官方公告顯示，v1.6.0 已新增原生 Windows 支援，v1.6.1 修正中文路徑、背景服務等問題。應區分「首次支援」與「後續修正」。[v1.6.0 公告](https://github.com/KKKKhazix/agent-autoloop/releases/tag/v1.6.0)、[v1.6.1 公告](https://github.com/KKKKhazix/agent-autoloop/releases/tag/v1.6.1)
   - **F2：把跳數不清零誤解成每次加一，已影響產出。**筆記任務完成紀錄宣稱跳數必須為父節點加一；上游實際只有回執產生的新事件加一，人工回答與定時複查保留原跳數。v1.6.1 對應程式碼與目前版本皆如此。[歷史程式碼](https://github.com/KKKKhazix/agent-autoloop/blob/5627573/kernel/decide.ts)、[目前程式碼](https://github.com/KKKKhazix/agent-autoloop/blob/main/kernel/decide.ts)

   ```text
   回執產生新事件：n -> n+1
   ask / later 續接：n -> n
   ```

   MIT 授權、Node 24 以上及零外部執行期依賴有[官方套件設定](https://github.com/KKKKhazix/agent-autoloop/blob/main/package.json)支持。等待期間退出的是 Agent，中台仍常駐；筆記正文已有區分。[官方 README](https://github.com/KKKKhazix/agent-autoloop#内核的四个机制)

3. **證據分級**

   - **一手來源已確認**：上述版本差異、跳數規則、事件拒收控制欄位，以及 PR 零檢出與 MCP 自我批准風險。[事件校驗](https://github.com/KKKKhazix/agent-autoloop/blob/main/protocol/validate.ts)、[PR 審查程式碼](https://github.com/KKKKhazix/agent-autoloop/blob/main/plugins/delivery/review.ts)、[安全文件](https://github.com/KKKKhazix/agent-autoloop/blob/main/SECURITY.md)
   - **一手自述，未獨立重現**：59.94 MB RSS、模擬與強殺測試數字；筆記對記憶體數字已有適當標註。[官方量測說明](https://github.com/KKKKhazix/agent-autoloop#实测性能)
   - **二手來源**：其他使用者的 Windows 閉環與 WSL 記憶體回報，不代表通用保證。
   - **未查證**：歷史星數、Fork 數與 2026-11-14 的 2,057 行統計，本次未取得對應快照，不宣稱已確認，也不因無法重現而退修。

4. **已完成任務產出**

   本篇只有已完成任務 `T-20261108-02`，三個產出均已讀取：

   - `docs/agent-autoloop-event-sourcing-and-ttl-spec.md:30`：將 `ask`／`later` 也納入強制加一。
   - `tools/verify_autoloop_dispatch_guard.py:160`：`check_hop_chain` 因此誤拒合法續接；唯讀呼叫確認，`2 -> 2` 經 `ask` 或 `later` 均被判違規。
   - `tests/test_verify_autoloop_dispatch_guard.py:44`：固定要求加一，未涵蓋合法保留跳數的案例。

   下一步由整合者修筆記版本敘述，並將上游跳數規則與本庫額外政策分清楚，再同步規格、驗證器及測試。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、1 節將原生 Windows 首次支援版本寫成 v1.6.1。",
      "problem": "官方 v1.6.0 已新增原生 Windows 支援；v1.6.1 是後續修正版。",
      "evidence": "https://github.com/KKKKhazix/agent-autoloop/releases/tag/v1.6.0 ; https://github.com/KKKKhazix/agent-autoloop/releases/tag/v1.6.1",
      "fix": "改為自 v1.6.0 支援原生 Windows，v1.6.1 修正中文路徑與背景服務等問題。"
    },
    {
      "kind": "fact",
      "claim": "第 4 節實作紀錄將 hop 必須為 parent+1 列為正確契約，產出套用至 ask／later。",
      "problem": "上游只有回執衍生新事件加一；人工回答與定時複查保留跳數。現有產出會誤拒上游合法續接。",
      "evidence": "https://github.com/KKKKhazix/agent-autoloop/blob/5627573/kernel/decide.ts ; https://github.com/KKKKhazix/agent-autoloop/blob/main/kernel/decide.ts ; tools/verify_autoloop_dispatch_guard.py:160",
      "fix": "區分衍生事件加一與 ask／later 保留跳數。若保留更嚴格規則，須明標本庫額外政策，不宣稱它是上游契約。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261108-02",
      "file": "docs/agent-autoloop-event-sourcing-and-ttl-spec.md",
      "issue": "第 30 行要求包括 ask／later 在內的相鄰節點一律加一，與上游續接語意不同。"
    },
    {
      "task": "T-20261108-02",
      "file": "tools/verify_autoloop_dispatch_guard.py",
      "issue": "check_hop_chain 不依 via 區分續接與衍生事件，誤拒 ask／later 保留跳數；內建正常範例也採錯誤加一模型。"
    },
    {
      "task": "T-20261108-02",
      "file": "tests/test_verify_autoloop_dispatch_guard.py",
      "issue": "test_hops_require_parent_plus_one 固定要求加一，缺少 ask／later 保留跳數應通過的案例。"
    }
  ]
}
```
