# 獨立審查報告：2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine

- reviewer: codex/gpt-6.1-sol@01a28002-3145-7332-9eb0-248eeea2c1d1
- content_sha256: 4d935dca513b2fe3f8f5aa391a30da71345f3985d5549f24a629faccdb62ef44
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28002-3145-7332-9eb0-248eeea2c1d1

---
結論：`changes_requested`，有 2 項會誤導使用的核心問題。全程未修改檔案；結束時依 repo 算法重算的內容雜湊與派工值一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言；沿用作者聲明 `full`，不替作者重新背書。此次圖片數為 0，留言數填 -1。

2. **事實查核：2 項 Blocking**

   - **System One 運算方式混淆。**第 2.1 節把整個端點描述成「只做一次前向運算」。官方文件明確區分：

     ```text
     一般聊天模型 -> 共用輸入快取 -> 逐題、逐選項評分
     專用決策模型 -> 一次前向運算 -> 各選項機率
     ```

     兩者都不生成答案文字，但運算量與延遲不同。應把單次前向運算限定於 Laya、GLiNER2.5-Decide、Clef 原生決策路徑。[v2.1.0 System One 文件](https://github.com/JustVugg/colibri/blob/v2.1.0/docs/systemone.md#decision-engines)

   - **Flint 適配列混用下載方式、容量與架構。**第 4 節把 `Flint-40B` 列成下載 ID，並共用 Qwen 的容量與 DeltaNet 設定。v2.1.0 下載目錄沒有此 ID；Flint 應匯入 GGUF 或自行轉換。筆記引用測速使用的 UD-Q4_K_XL 為 **25.1 GB**，不是該列的 19–23 GB；Flint 是注意力架構，也不能套用 Qwen 的 DeltaNet 前提。應拆列並重算適配條件。[下載目錄](https://github.com/JustVugg/colibri/blob/v2.1.0/c/setup_catalog.py)、[Flint 架構、安裝與測速](https://github.com/JustVugg/colibri/blob/v2.1.0/docs/qwen36.md#flint)

   三層權重配置、GLM-5.2 的容量與速度、Jev 相容介面及 KV 暫存測速均有官方文件支持。這些是專案公布的測量，並非本次重測。[v2.1.0 README](https://github.com/JustVugg/colibri/blob/v2.1.0/README.md)

3. **證據分級：已審完**

   - **一手來源已確認**：上述架構、API 與官方測速。
   - **二手來源**：社群實測與 issue 使用者回報；筆記已有區別，也明示不採用 Meta AI 回答作證。
   - **推算／未查證**：RTX 3060 的 30–60+ tok/s、本機當時資源與歷史星數快照，本次未重現。3060 速度已有未實測標示，不另列 Blocking。
   - **Minor**：12 題總耗時除以題數所得的 13–57 ms，是平均每題耗時，不能直接當成單題請求延遲；末段的微秒級描述也應改正。[決策模型原始基準](https://github.com/JustVugg/colibri/blob/v2.1.0/README.md#which-model-for-my-machine)

4. **任務與產出影響：已審完**

   本篇已封存，沒有任務 ID，也沒有本篇已完成任務的產出檔。

   額外檢查引用本篇的 `T-20261122-05` 產出 `docs/system-one-decision-model-landscape.md`：第 2 節把 13–57 ms/題放在端到端／請求延遲列，應補明這是多題總耗時換算的平均值，並非單題端到端實測。只回報，由整合者處理。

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
      "claim": "第2.1節將System One端點概括為只做一次前向運算。",
      "problem": "一般聊天模型使用逐題、逐選項的機率評分；一次前向運算是專用決策模型的原生路徑。零文字生成不等於只有一次前向運算。",
      "evidence": "https://github.com/JustVugg/colibri/blob/v2.1.0/docs/systemone.md#decision-engines",
      "fix": "分開說明一般聊天模型的評分路徑與專用決策模型的單次前向運算路徑。"
    },
    {
      "kind": "fact",
      "claim": "第4節將Flint-40B列為下載ID，並共用19–23 GB容量及DeltaNet適配前提。",
      "problem": "v2.1.0下載目錄沒有Flint-40B；Flint需匯入GGUF或自行轉換。引用測速的UD-Q4_K_XL為25.1 GB，且Flint不具該列所述的Qwen DeltaNet架構。",
      "evidence": "https://github.com/JustVugg/colibri/blob/v2.1.0/c/setup_catalog.py ; https://github.com/JustVugg/colibri/blob/v2.1.0/docs/qwen36.md#flint",
      "fix": "將Flint拆成獨立列，指定量化檔、正確容量與匯入方式，移除DeltaNet前提，重新評估本機記憶體與速度。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261122-05",
      "file": "docs/system-one-decision-model-landscape.md",
      "issue": "第2節端到端／請求延遲列採用13–57 ms/題；這是12題總耗時換算的平均值，應與單題端到端請求延遲分開標示。"
    }
  ]
}
```
