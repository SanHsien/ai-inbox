# 獨立審查報告：2026-11-15-pi-hybrid-harness-codex-claude-antigravity

- reviewer: codex/gpt-6.1-sol@01a27eb8-f1ad-74a1-b18d-688a6eef8249
- content_sha256: ac281a42572427f8529d02ac65515a3c30b212fa64f7e1bea7b4a0389733ee63
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a27eb8-f1ad-74a1-b18d-688a6eef8249

---
結論：**changes_requested**。有 2 處證據越界，其中 1 處已影響完成任務的產出。全程未修改檔案。

依 repo 的審查雜湊算法，開始與結束皆符合派工值：
`ac281a42572427f8529d02ac65515a3c30b212fa64f7e1bea7b4a0389733ee63`。

1. **原始資料讀完度：不在本次範圍**

   照抄作者聲明 `partial`。本次未檢視圖片，不覆核留言數。K-harness 原始頁面與索引目前無法開啟；不把存取失敗列為筆記錯誤。

2. **事實查核**

   Pi 的四種執行模式、SDK、Windows 可選 PowerShell，以及 project trust 不等於隔離，均有官方文件支持。[執行模式](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/cli-integration.md)、[Windows](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/windows.md)、[安全邊界](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/security.md)。

   Anthropic 官方也區分原版 Claude Code 登入與第三方應用代用訂閱憑證，支持筆記不將訂閱 token 直接接進 Pi 的保守方向。[官方規範](https://code.claude.com/docs/en/legal-and-compliance#authentication-and-credential-use)。

   固定 commit 的文件及 K-harness 中繼資料未能讀取，因此未確認其歷史版本、相依數量與日期；不以現行文件推定舊版行為。

3. **證據分級：2 處 Blocking**

   - **K-harness 是否使用 Pi**：第 0 節由相依清單未列 Pi，進一步斷定其架構未使用 Pi。即使清單正確，也只能證明該快照未列相關套件，無法排除外部程序、內嵌或其他整合方式。這影響核心專案架構識別，應改為「是否使用 Pi 未查證」。依據：[筆記第 0 節](notes/2026-11-15-pi-hybrid-harness-codex-claude-antigravity.md)。
   - **Windows 隔離可用性**：筆記將個別使用者的部署失敗，擴大成 Windows 全面沒有可用組合，並作為不採納理由。原留言明確受企業部署限制；同串另有 Windows VM 使用回報，官方亦區分整體 VM 隔離與工具層隔離。應限縮為特定組合的使用者回報，其他方案未驗證。[討論來源](https://github.com/earendil-works/pi/issues/7547)、[官方安全文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/security.md)。

4. **任務影響**

   - `T-20261115-01`：已完成，已讀取 [評估文件](docs/pi-hybrid-harness-readonly-assessment.md)。第 49、63 行沿用 Windows 沒有可用組合的概括結論，需同步限縮；不代表必須改變暫不採納的決策。
   - `T-20261115-02`：狀態為不做，無完成產出可查。

下一步由整合者修正上述兩點及受影響文件，再針對改動複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第0節依相依清單未列Pi，斷定K-harness未使用Pi。",
      "problem": "相依清單缺項不足以排除外部程序、內嵌或其他整合方式；原始碼不可讀時不能確定其架構。這影響核心專案識別。",
      "evidence": "notes/2026-11-15-pi-hybrid-harness-codex-claude-antigravity.md，第0節第二輪盤點與對分析的影響第6點",
      "fix": "保留相依快照未列Pi的觀察，將是否使用Pi改為未查證，勿斷定兩者實作架構不同。"
    },
    {
      "kind": "evidence",
      "claim": "第0節將Windows缺乏可用的權限與沙盒組合列為不採納理由。",
      "problem": "個別使用者在特定企業限制與工具組合下的失敗，被擴大為整個Windows平台的不可用結論；來源不足以支持此實作前提。",
      "evidence": "https://github.com/earendil-works/pi/issues/7547 ; https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/security.md",
      "fix": "限縮為使用者測試的特定組合未成功；分開說明Pi無內建權限系統、工具層隔離及整體VM隔離，其他方案標為未驗證。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261115-01",
      "file": "docs/pi-hybrid-harness-readonly-assessment.md",
      "issue": "第49行與第63行將特定使用者部署失敗概括為Windows沒有可用的權限與沙盒組合，並作為不採納理由，需同步限縮證據範圍。"
    }
  ]
}
```
