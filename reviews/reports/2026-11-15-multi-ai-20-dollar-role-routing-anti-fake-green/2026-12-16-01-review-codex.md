# 獨立審查報告：2026-11-15-multi-ai-20-dollar-role-routing-anti-fake-green

- reviewer: codex/gpt-6.1-sol@01a27ec3-d277-7e32-96f1-a2cee6262613
- content_sha256: 9f8f4c4ff65c785c7eb213c1693a97793d573bc35e052832b43d11cf9268bd04
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 2；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a27ec3-d277-7e32-96f1-a2cee6262613

---
結論：`changes_requested`。發現 2 項影響採納判斷的證據問題；未修改任何檔案。依 repo 算法核對，內容雜湊與派工一致。

### 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `unavailable`；未讀作者圖片或留言，不因此列更正。

### 2. 事實查核

- **API 五倍價差成立，但限指定舊模型及輸入／輸出單價。** GPT-6 Astra 為 $10／$50，GPT-6.1 Sol 為 $2／$10；不能換算成訂閱耗額倍率或分工省額效果。[Astra 官方模型頁](https://developers.openai.com/api/docs/models/gpt-6-astra)、[Sol 官方模型頁](https://developers.openai.com/api/docs/models/gpt-6.1-sol)。
- **角色路由與 relay 功能有一手資料支持。** 四種路由、預設 solo，以及跨機派工、本地複驗、問答、隔離工作樹與回流升級，均有維護者文件記載；本次未執行功能實測。[Agent Advisor](https://github.com/SanHsien/agent-advisor/blob/main/claude/README.md)、[Agent Relay](https://github.com/SanHsien/agent-relay#功能地圖)。
- **防假綠能力寫得過滿，須更正。** 筆記將禁止註解測試、回傳假資料概括為已實作的 Hook 閘門。官方列出的能力主要是證據對帳、測試與提交指令串接檢查，並明示可能漏判；已讀原始碼也明示只檢查指令形狀。這不足以支持上述語意層的攔截能力。[官方能力與限制](https://github.com/SanHsien/harness-guard#5-個-guardrail-hooks)、本機原始碼 `C:/GitHub/harness-guard/hooks/test-gate-guard/claude-code/test_gate_guard.py`。

### 3. 證據分級

省額比例、Token 分布與防假綠效果，已清楚標為社群宣稱；沒有原始來源或量測，不當成實證，這部分可接受。

**第 2.1 節仍須更正：** 共用額度與模型耗額差異有官方依據，但無法推出整套三階路由必然更耐用。官方明示耗額取決於任務大小、複雜度及上下文；筆記沒有同任務、同驗收條件並計入返工的比較。應降為待驗證推論。[官方用量說明](https://learn.chatgpt.com/docs/pricing#included-usage)。

### 4. 已完成任務產出

唯一任務為 `T-20261115-06`。已讀 `docs/model-burn-rate-routing-matrix.md` 第 0、10 節，並確認 `87d0d1a`、`442d073` 的提交紀錄。

產出具備三個書面案例、full 例外、返工成本公式與交接清單，也明寫未跑 benchmark。第 10.7 節排除護欄實作查核，第 10.5 節保留省額限制，未發現上述錯誤前提直接污染這些內容。`task_impact` 為空；整合者應先修筆記兩處，再聚焦複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 2.1 節把限制 Astra 使用的三階路由寫成已確定較耐用。",
      "problem": "官方計價與共用額度說明只能支持模型耗額不同，不能證明加入拆解、交接、重審及失敗救援後，整套流程必然更省額；缺少同任務對照。",
      "evidence": "https://learn.chatgpt.com/docs/pricing#included-usage ; docs/model-burn-rate-routing-matrix.md 第 10.5 節",
      "fix": "保留共用額度的官方事實，把路由省額效果改標為待驗證推論，並說明需計入交接、返工、重審及救援成本。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節把禁止註解測試與回傳假資料列為 harness-guard 已實作的 Hook 能力。",
      "problem": "維護者公開能力表與已讀指令閘門原始碼支持證據對帳及特定指令模式攔截，未支持對註解測試或假資料的通用語意檢測。此敘述會使採納者高估現有防假綠覆蓋。",
      "evidence": "https://github.com/SanHsien/harness-guard#5-個-guardrail-hooks ; C:/GitHub/harness-guard/hooks/test-gate-guard/claude-code/test_gate_guard.py",
      "fix": "改列已確認的具體攔截能力與漏判限制；若要保留其他能力，補上對應 Hook 原始碼與測試證據，否則標為流程規範或未查證。"
    }
  ],
  "task_impact": []
}
```
