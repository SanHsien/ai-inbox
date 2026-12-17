# 獨立審查報告：2026-10-18-desktop-sense-local-screen-context

- reviewer: codex/gpt-6.1-sol@01a283a8-2f0e-7142-ae0a-750a42a5f68b
- content_sha256: 200c98e010816df4a4a6a36cb67c8227cee4b45b9e98cba1c08dfbdf3cc91223
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a283a8-2f0e-7142-ae0a-750a42a5f68b

---
結論：**changes_requested，3 項 Blocking（影響核心安全判斷）**。內容雜湊與派工值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。**沿用作者的 `full`；本次未檢視圖片與留言。

2. **事實查核：發現三項重要錯誤。**
   - **資料外送界線寫錯**：第 0、1.3 節把關閉背景分析、研究或切換本機模型，等同畫面資料完全留在本機。但上下文仍會經 Hook（對話附加機制）交給 coding assistant；要求代理讀截圖時，圖片仍可能送往其供應商。應分開描述背景分析與代理對話兩條路徑。[官方說明](https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio)
   - **沙盒旗標並非強制**：第 1.3 節聲稱一定啟用 `--safe-mode`、`--restricted`；原始碼先檢查 CLI 支援度，只加入支援的旗標。不能據此保證所有版本都有相同隔離效果。[原始碼](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py#L189-L199)、[條件加入旗標](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py#L321-L340)
   - **截圖週期寫錯**：架構圖的 20 分鐘是定期背景分析週期；擷取另有每 3 秒檢查、停留時間與畫面變化門檻。這會影響對常駐擷取頻率與隱私風險的判斷。[設定](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/config.py)、[擷取邏輯](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/daemon.py#L267-L313)

3. **證據分級：**
   - **一手來源已確認**：MIT 授權、工具整合方式、增量上下文設計，以及上述原始碼行為。
   - **作者自行描述，非獨立實測**：Token 用量、費用估計與示範成效。筆記已揭露缺乏第三方驗證，數字宜持續標明為作者估計。[官方 README](https://github.com/angletech2026-arch/desktop-sense)
   - **推算／未查證**：第 0 節由示範通知推定雲端分析確實執行，證據不足；本機後端也能產生通知。此項列 Minor（非阻擋），建議改為「示範呈現通知，未確認後端」。[分析器實作](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py)

4. **任務影響：**
   - `T-20261018-05`：標示不做，沒有完成產出需追查。
   - `T-20261018-06`：已讀搬移後的[規範](C:/GitHub/agent-safety-checks/docs/multimodal-screen-privacy-spec.md)、[參考實作](C:/GitHub/agent-safety-checks/tools/screen_privacy.py)及[測試](C:/GitHub/agent-safety-checks/tests/test_screen_privacy.py)。規範第 1 節將來源稱為「經過生產驗證」，目前證據不足以支持，應改成作者提供的設計與實作。此外，規範已明載無障礙樹部分只是未驗證示意，不能把其單元測試視為完整三層防護已實測。僅回報，交由整合者處理。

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
      "claim": "第 0、1.3 節把關閉 analyzer/research 或切換本機模型，等同畫面資料完全不離開本機。",
      "problem": "這些設定只控制背景分析與研究；Hook 上下文仍交給 coding assistant，代理讀取截圖時也可能送往其供應商。",
      "evidence": "https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio",
      "fix": "分開說明背景分析與代理對話的資料流；完全本機還須確認代理後端及截圖讀取行為。"
    },
    {
      "kind": "fact",
      "claim": "第 1.3 節宣稱背景分析器強制啟用 --safe-mode 與 --restricted。",
      "problem": "程式先探測 CLI 支援度，只在支援時加入旗標，並非無條件強制。",
      "evidence": "https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py#L189-L199 ; https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py#L321-L340",
      "fix": "改為支援時啟用，並分別交代空白工作目錄、工具限制與旗標的作用，刪除跨版本隔離保證。"
    },
    {
      "kind": "fact",
      "claim": "第 1.1 節架構圖把本機擷取標示為每 20 分鐘或錯誤即時捕獲。",
      "problem": "20 分鐘是定期背景分析週期；擷取另依每 3 秒檢查、視窗停留與畫面變化門檻執行。",
      "evidence": "https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/config.py ; https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/daemon.py#L267-L313",
      "fix": "把擷取與分析畫成不同階段，分別標示各自觸發條件。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261018-06",
      "file": "C:/GitHub/agent-safety-checks/docs/multimodal-screen-privacy-spec.md",
      "issue": "第 1 節把來源架構描述為經過生產驗證，缺乏相應證據；應改為作者提供的設計與實作。文件已明載無障礙樹部分未提供參考實作、未經測試，不能將單元測試通過解讀為完整三層防護已驗證。"
    }
  ]
}
```
