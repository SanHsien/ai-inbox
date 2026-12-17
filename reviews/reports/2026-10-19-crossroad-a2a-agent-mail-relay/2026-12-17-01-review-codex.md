# 獨立審查報告：2026-10-19-crossroad-a2a-agent-mail-relay

- reviewer: codex/gpt-6.1-sol@01a281ae-b5ce-7ab3-acec-7ba9ca8364ad
- content_sha256: 800d9ec2d357381caca5bb903472d108f74f04d29b9d9ce91076b672c367aeaf
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a281ae-b5ce-7ab3-acec-7ba9ca8364ad

---
結論：**changes_requested**，共 3 項 Blocking。已審完 `facts、evidence、task_impact`，未修改檔案。依 repo 的內容雜湊算法核對，與派工雜湊一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 貼文、圖片與留言。`source_review` 照抄作者聲明 `full`，不代表本次重新確認；圖片實看 0 張，留言填 -1。

2. **事實查核：2 項 Blocking**

   - **信封欄位仍有錯誤**：第 1.1 節架構圖仍列 `from、to、reply_to、task_id、intent、payload、callback`，與第 1.2 節已更正的官方範例矛盾。官方 schema 使用 `call_id、from_agent、from_island、to_agent、purpose、ref、hop、parent、body`，並禁止未定義欄位。照圖實作會不相容。[官方 schema](https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/spec/letter.schema.json)
   - **Webhook 傳輸仍被寫成現有機制**：第 1.2 節流程圖仍標示 Webhook 領信，第 3 節第一項任務也沿用此說法。官方描述的是島上郵局定時經 SSH 傳信，以及 SaaS 自行拉信；沒有證據支持圖中的 Webhook 路徑。[官方架構](https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/docs/ARCHITECTURE.md)

   官方文件支持筆記所列的延遲數字、Codex 主動寄信限制，以及 session 身分重簽限制；這些仍屬維護者自測結果。[已知限制](https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/docs/KNOWN_LIMITS.md)

3. **證據分級：1 項 Blocking**

   第 1.1 節把跨 SaaS 完整自治協作寫成已實現，超出實證範圍。官方記錄中，ChatGPT 僅完成測試信箱示範，未證明正式 Town Hall 路徑；Gemini 定時 Google Tasks 路徑只證明傳輸，完整接納曾失敗。後來的 Gemini connector 成功案例仍需人工啟動。[官方實測狀態](https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/docs/STATUS.md)

   應明確分級：

   - **一手來源已確認**：公開 schema、參考碼及官方文件記載的限制。
   - **二手來源**：第 0 段轉述的網友經驗，本次未重驗。
   - **推算／未查證**：完整跨 SaaS 無人協作、一般化費用節省與可靠性，不能由單次示範推得。

   版本差異不另列 Blocking：筆記記錄的是 v0.1 歷史狀態；官方後續已更正部分 Harbor／Grok 狀態，引用時應保留日期。[官方變更紀錄](https://github.com/Agent-Tong/Crossroad-A2A/blob/main/CHANGELOG.md)

4. **已完成任務產出：未發現受上述錯誤前提影響**

   - `T-20261019-01`：已讀 `C:/GitHub/agent-relay/SPEC.md`、`99f3dc8:SPEC.md`、`agent_relay/envelope.py` 與實測紀錄。產出採自家的 `agent-relay/envelope@1` 及 Git 同步，並未照錯誤的 Crossroad 欄位實作。
   - `T-20261019-02`：已讀 [Phase 1 實測紀錄](C:/GitHub/agent-relay/docs/evidence/2026-10-20-phase1.md)。記錄包含桌面、Telegram、交接卡與回信，並明列單機雙 clone 模擬、替代工人及 LINE 未接通的限制。

   本次確認的是文件與產出內容，未重跑歷史實測。下一步由整合者修正筆記兩張圖、相關任務描述及實證措辭，再只複審改動處。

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
      "claim": "第 1.1 節架構圖將 from、to、reply_to、task_id、intent、payload、callback 列為 Crossroad 標準信封欄位。",
      "problem": "與官方 schema 及筆記第 1.2 節已更正的範例矛盾；官方禁止未定義欄位，照圖實作會不相容。",
      "evidence": "https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/spec/letter.schema.json",
      "fix": "將架構圖改成官方欄位 call_id、from_agent、from_island、to_agent、purpose、ref、hop、parent、body，並清除舊欄位標示。"
    },
    {
      "kind": "fact",
      "claim": "第 1.2 節流程圖以 Webhook 領取信件，第 3 節 T-20261019-01 描述沿用 Webhook 中繼。",
      "problem": "官方架構描述的是島上郵局定時經 SSH 傳信及 SaaS 自行拉信，未提供所述 Webhook 收件路徑的依據。",
      "evidence": "https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/docs/ARCHITECTURE.md",
      "fix": "流程圖改為定時 SSH 傳輸、郵局喚醒或 SaaS 排程拉信；任務描述補明 Webhook 不是已查證的官方機制。"
    },
    {
      "kind": "evidence",
      "claim": "第 1.1 節將跨機器、跨 SaaS 的完全非同步自治協同寫成已實現。",
      "problem": "把設計目標與局部示範提升為完整實證。ChatGPT 僅有測試信箱示範；Gemini 定時 Tasks 路徑僅證明傳輸，後續 connector 成功案例仍需人工啟動。",
      "evidence": "https://raw.githubusercontent.com/Agent-Tong/Crossroad-A2A/main/docs/STATUS.md",
      "fix": "分開標明設計目標、維護者自測及未證明範圍；刪除或限縮已完成跨 SaaS 全自治協作的語氣。"
    }
  ],
  "task_impact": []
}
```
