# 獨立審查報告：2026-11-25-google-aqua-adk-recipes-ambient-quality-eval

- reviewer: codex/gpt-6.1-sol@01a22793-2e02-7440-9b8e-cd52f96b2a50
- content_sha256: fb3350b722a40fa3a320d07c16326450c514cd4b07c392dc32d56d742b8f2ef0
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22793-2e02-7440-9b8e-cd52f96b2a50

---
結論：`changes_requested`，前輪兩項更正仍未處理。未修改任何檔案。

內容雜湊與指定值一致：`fb3350b722a40fa3a320d07c16326450c514cd4b07c392dc32d56d742b8f2ef0`。

1. **原始資料讀完度（source）**

   網頁查證遇到帳號額度鎖定，已停止重試。本輪未取得 InfoQ 全文、兩張圖片及留言區；評論計數未知，實際看過圖片 0 張、讀到留言 0 則。

   因此移除本輪 `source` 範圍，保留作者的 `full` 聲明，不代表本輪已確認。前輪 source 通過紀錄不能取代本輪實際讀取。

2. **事實查核（facts）**

   已比對前輪退修、兩次修訂差異及提供的 Google 官方文章節錄：

   - 首輪與修正後均為受控腳本重放，已於 `914ab4c` 修正。32 次會話、1,583 個 spans，以及 `42 → 9 → 6`、`15 → 2`、`7 → 0`、`5 → 13` 與官方說明一致。
   - `90db797` 主要合併任務，未修正前輪留下的兩項問題。
   - **更正 1：根因引用規則仍過度概括。** 第 0 節第 4 點及第 1 節第 1 點，把源碼行號寫成所有根因的必要佐證。官方區分：自身程式碼問題引用快照路徑與行號；外部依賴、交接或檢索資料問題則歸因到追蹤步驟，不提出程式碼差異。應補上此條件。[Google 官方說明](https://developers.googleblog.com/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/)

   倉庫目錄、授權與維護技能規則沿用前輪查核紀錄，本輪未重新取得上游檔案，不宣稱為即時驗證。

3. **證據分級（evidence）**

   - **一手來源已確認**：官方文章節錄支持請求鏈路外執行、不自行改碼開 PR、五階段管線、採樣與核驗上限、14 天追蹤規則及上述實驗數字。實驗未由本輪重現。
   - **二手來源**：InfoQ 技術轉述；本輪未重新讀取。
   - **推算／未查證**：對本 repo 的適用性屬作者評估；歷史精確星數缺佐證。

   **更正 2：`10,674 stars` 仍缺日期與歷史快照。** 這不是已證明數字錯誤，而是無法確認。建議刪除精確星數，或附對應日期的保存證據；目前 API 數字不能證實過去數字。[官方 API](https://api.github.com/repos/google/adk-recipes)

4. **已完成任務產出（task_impact）**

   - `T-20261125-01`：未完成；預定產出 `docs/ambient-quality-agent-sidecar-spec.md` 目前不存在。
   - `T-20261125-02`：已關閉並併入第一項，並非完成。

   沒有已完成產出需要追修。第一項後續撰寫引用契約時，應納入更正 1 的內外部根因區分。

下一步：修正兩處後再審；本輪未放行 `source`。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節第 4 點及第 1 節第 1 點，將部署快照路徑與行號概括為所有根因的必要佐證。",
      "problem": "官方區分自身程式碼與外部原因；外部依賴、交接或檢索資料造成的問題可歸因到追蹤步驟，不提出程式碼差異。前輪更正仍未處理。",
      "evidence": "https://developers.googleblog.com/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/",
      "fix": "自身程式碼問題引用有效快照路徑及行號；外部原因引用相關追蹤步驟，並同步修正兩處敘述。"
    },
    {
      "kind": "evidence",
      "claim": "開源倉庫資訊列出 10,674 stars。",
      "problem": "未提供對應日期的歷史快照，仍無法確認此精確數字；目前 API 數字不能驗證分析日的星數。",
      "evidence": "https://api.github.com/repos/google/adk-recipes",
      "fix": "刪除精確星數，或補上具有日期的歷史快照。"
    }
  ],
  "task_impact": []
}
```
