# 獨立審查報告：2026-11-25-google-aqua-adk-recipes-ambient-quality-eval

- reviewer: codex/gpt-6.1-sol@01a22554-288d-7b33-815c-971d29cc6de4
- content_sha256: 63eaa422889bbb614894ac35d04c3c54e3fd7bc52596315b2377425bb18f2633
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22554-288d-7b33-815c-971d29cc6de4

---
結論：`changes_requested`，共 2 處更正。已完成 `facts`、`evidence` 審查，未修改任何檔案。

內容雜湊與指定值一致：`63eaa422889bbb614894ac35d04c3c54e3fd7bc52596315b2377425bb18f2633`。

### 1. 原始資料讀完度

不在本次範圍。沿用作者的 `source_review: full`；本輪未檢視圖片、留言。

網頁讀取受帳號額度限制，本輪依提供的官方網頁、README、AGENTS.md 與 GitHub API 原件查核。InfoQ 的署名與刊登日期未重新確認，不因此列為筆記錯誤。

### 2. 事實查核

官方一手資料可確認：

- 三種遙測來源、五階段管線、最多採樣 1,000 個會話、每群最多核驗 3 份完整紀錄，以及 14 天未再出現後自動結案。[Google 官方文章](https://developers.googleblog.com/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/)
- 實驗確為同批 32 次腳本重放；1,583 spans、42 條觀測、9 個候選群、6 個確認問題，以及 `15 → 2`、`7 → 0`、`5 → 13` 均相符。這些是官方公布的實驗結果，本輪未獨立重現。[同篇官方文章](https://developers.googleblog.com/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/)
- Apache-2.0、11 個核心 Python 配方及相關維護技能均有資料支持。配方數以 tree SHA `252a57c445f26e4ded6401c5f3de90e4987ddc09` 核對。[官方 README](https://github.com/google/adk-recipes/blob/main/README.md)、[版本樹](https://api.github.com/repos/google/adk-recipes/git/trees/252a57c445f26e4ded6401c5f3de90e4987ddc09?recursive=1)
- 維護技能與配方須分開 PR，以及模型替換要求，確實寫在 AGENTS.md。模型棄用在此僅確認為「該 repo 的規範」，不是另外查證平台生命週期。[官方 AGENTS.md](https://github.com/google/adk-recipes/blob/main/AGENTS.md)

**更正 1：根因引用規則缺少適用條件。**

第 0 節第 4 點把檔案路徑、行號寫成所有根因的必要條件。官方另有外部依賴、交接或檢索資料造成故障的情況：這時歸因到追蹤步驟，不提出程式碼差異。

建議改為：根因位於自身程式碼時，引用部署快照的有效路徑與行號；位於外部時，引用相關追蹤步驟。[官方根因分析說明](https://developers.googleblog.com/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/)

### 3. 證據分級

- **一手來源已確認**：上述架構、參數、官方實驗數字、授權、目錄結構與維護規範。
- **二手來源**：InfoQ 的轉述；核心技術主張已另外對照 Google 原文。
- **推算／未查證**：對本 repo 的適用性屬作者評估；歷史星數尚無足夠證據。

**更正 2：10,674 星缺少可核對的歷史快照。**

提供的 API 原件顯示 10,710 星，不能用來證實或推翻分析日的 10,674 星。問題是歷史數字缺少日期與快照佐證，並非已證明數字錯誤。

建議刪除精確星數，或補上對應日期的保存證據；不可直接拿目前數字替換。[官方 API](https://api.github.com/repos/google/adk-recipes)

### 4. 已完成任務產出檔

不在本次範圍。筆記列出的 `T-20261125-01`、`T-20261125-02` 均未完成，本輪不審產出檔。

下一步由整合者修正上述兩處，再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節第 4 點將部署快照的檔案路徑及行號列為所有根因的必要引用。",
      "problem": "官方區分自身程式碼與外部原因；外部依賴、交接或檢索資料造成的故障可歸因到追蹤步驟，不提出程式碼差異。",
      "evidence": "https://developers.googleblog.com/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/",
      "fix": "補上適用條件：自身程式碼問題引用快照路徑與行號；外部原因引用相關追蹤步驟。"
    },
    {
      "kind": "evidence",
      "claim": "開源倉庫資訊列出 10,674 stars。",
      "problem": "缺少對應日期的歷史快照。提供的 API 原件顯示 10,710，不能據此確認或否定分析日的數字。",
      "evidence": "https://api.github.com/repos/google/adk-recipes",
      "fix": "刪除精確星數，或附上具有日期的歷史快照；不要以目前星數替換歷史數字。"
    }
  ],
  "task_impact": []
}
```
