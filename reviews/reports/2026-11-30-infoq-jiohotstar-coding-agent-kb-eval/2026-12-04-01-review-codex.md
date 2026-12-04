# 獨立審查報告：2026-11-30-infoq-jiohotstar-coding-agent-kb-eval

- reviewer: codex/gpt-6.1-sol@01a24028-9ffe-7870-939e-d86104b49514
- content_sha256: 4fe0f8090b72e7f70b91cc51ce51e9f4c950ec6009c2033226dc465cc25e5878
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24028-9ffe-7870-939e-d86104b49514

---
結論：`changes_requested`，共 2 處更正。分析內容雜湊與指定值一致；未修改任何檔案。目前工作樹沒有這篇的審查紀錄，無法核對先前退修；修訂日期為 `2026-11-30`。

1. **原始資料讀完度（source）**

   已重開中英文正文及 JioHotstar 原文。中文頁面的 3 張圖片皆無法載入，評論區計數與內容也未取得；實際看過圖片 0 張、留言 0 則。提供的文字節錄僅作交叉核對，不算原文全讀。

   因此本次移除 `source` 範圍，保留作者的 `full` 聲明，不把存取限制列為更正。圖表峰值與零留言聲明未完成獨立驗證。

2. **事實查核（facts）**

   六種方案、Claude Sonnet、評測子集與主要質性結論，均有 [JioHotstar 一手報告](https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727)支持。原文另限定：SWE-bench 共選 24 題，Sourcebot 使用 v4，內部問答主要比較 Sourcebot MCP 與 GitHub MCP。不能理解為六種工具都參加每項評測。

   **更正 1：AGPL 排除理由過度概括。**  
   筆記因 Repowise 採 AGPL，便判定只適合觀察、不宜商用工作流，並據此排除整合。[官方 LICENSE 第 2、13 節](https://github.com/repowise-dev/repowise/blob/main/LICENSE)分別規範執行權利及修改後的遠端互動義務，並非一律禁止商用。應區分執行、修改、散布與整合方式；若仍排除，寫成本機採用政策。

   五個專案的連結與主要定位可核對；筆記標示的歷史 Stars、更新日、閱讀數與精確發布時間，缺少當日快照，未獨立確認，也未用今日數字判錯。

3. **證據分級（evidence）**

   - **一手已確認**：JioHotstar 自述的實驗設計與結果、官方倉庫功能及授權。
   - **二手來源**：Siddharth、Tarun 的意見目前只由 InfoQ 轉述確認，未讀到 LinkedIn 原串。
   - **推論／未查證**：將外部實驗套用成本機成本優勢、歷史動態數字與圖片讀值。

   **更正 2：本機成本優勢未經實測。**  
   筆記稱本機維持檔案搜尋「具成本優勢」，但 [JioHotstar 報告](https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727)僅支持特定配置、子集下的結果，未測本機環境。應改為採用假設，待同模型、同任務比較後再確認。

4. **任務影響（task_impact）**

   唯一任務 `T-20261130-02` 尚未完成；要求的 `docs/coding-agent-retrieval-routing.md` 不存在，沒有已完成產出可追查。

   任務步驟 2 沿用 AGPL 排除前提，整合者應同步修正。此為未完成任務的規格問題，不列入已完成產出的 `task_impact`。本次未執行驗收指令，也不將任務判為通過。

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
      "claim": "第 1 節及任務步驟 2 因 AGPL 授權排除 Repowise 的整合與商用工作流用途。",
      "problem": "將 AGPL 過度概括為用途禁令，未區分執行、修改、散布及整合方式。",
      "evidence": "https://github.com/repowise-dev/repowise/blob/main/LICENSE",
      "fix": "依 LICENSE 第 2、13 節說明適用條件；若仍排除，標為本機採用政策，同步修正任務步驟 2。"
    },
    {
      "kind": "evidence",
      "claim": "第 1 節把本機維持檔案搜尋基線描述為具成本優勢。",
      "problem": "外部評測未測本機模型、任務與工具配置，不能直接證成本機成本優勢。",
      "evidence": "https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727",
      "fix": "改標為依外部子集結果提出的採用假設；本機優勢須經同模型、同任務比較確認。"
    }
  ],
  "task_impact": []
}
```
