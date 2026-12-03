# 獨立審查報告：2026-11-29-agent-output-compression-and-ecc-ecosystem-eval

- reviewer: codex/gpt-6.1-sol@01a23c45-8318-75a0-9b6a-83eaaa532878
- content_sha256: b8defeac9380441f50b8444cf9d135f1f1238620ccd5d66253e9b7dec71fd085
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a23c45-8318-75a0-9b6a-83eaaa532878

---
結論：`changes_requested`，共 2 處更正。本次完成 `facts` 查核；`source` 因缺原始 LINE 內容而排除。未修改任何檔案，內容雜湊與指定值一致。

1. **原始資料讀完度**
   
   已開啟八個官方倉庫，但未取得 LINE 原文、圖片與留言。貼文計數未知；本次讀到原始圖片 0 張、留言 0 則。保留作者的 `partial`，不因審查者無法存取而列錯。

2. **事實查核**
   
   - **F1：bu-ketao 測試組數與百分比對不上。**筆記寫 10 組測試約省 72%；現行官方表列 14 組，合計由 8,853 降至 2,459 tokens，約省 72%。應改為作者公布的 14 組範例統計，或補上支持「10 組」的歷史版本；本次無法取得分析當日版本，不斷言當時內容。[官方測試表](https://github.com/notoriouslab/bu-ketao#實測結果)
   - **F2：ECC 的數量建議來源歸屬需修正。**筆記把少於 10 個 MCP 歸為社群經驗建議；官方 README 本身明列每專案少於 10 個 MCP、少於 80 個啟用工具。應寫成「官方操作建議，非平台硬性上限」，並補版本；目前證據不能確定該段何時加入。[官方 README](https://github.com/affaan-m/ECC#context-window-management)

   其他限制：歷史星數未取得當日 API 快照；agency-agents 的角色與部門數未取得對應版本，因此不以現行差異判錯。官方資料支持其餘專案的基本定位；這不等於已驗證 caveman 無外傳風險或還原功能正確。

3. **證據分級**
   
   不在本次範圍。上述測試數據只確認為作者公布，未獨立重現。

4. **已完成任務產出**
   
   不在本次範圍。筆記唯一任務 `T-20261129-05` 尚未完成，`task_impact` 留空。

下一步：整合者修正兩處來源描述並補版本，再送聚焦覆核；原始 LINE 資料另補審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 2,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "bu-ketao 的 10 組測試與約 72% 節省數據",
      "problem": "現行官方 README 的約 72% 是 14 組範例合計結果：8853 降至 2459 tokens。未取得支持筆記 10 組說法的歷史版本。",
      "evidence": "https://github.com/notoriouslab/bu-ketao#實測結果",
      "fix": "改為作者公布的 14 組範例合計約省 72%，註明版本及計算方式；若保留 10 組，須附對應歷史版本與統計。"
    },
    {
      "kind": "fact",
      "claim": "ECC 的少於 10 個 MCP 建議被歸為社群經驗",
      "problem": "官方 README 本身列出每專案少於 10 個 MCP、少於 80 個啟用工具的建議。非硬性限制的判斷可保留，但來源不應僅歸為社群轉述；本次未確認該段加入日期。",
      "evidence": "https://github.com/affaan-m/ECC#context-window-management",
      "fix": "改為官方 README 的操作建議，非平台硬性上限，分開說明 MCP 伺服器數與工具數，並補查證版本。"
    }
  ],
  "task_impact": []
}
```
