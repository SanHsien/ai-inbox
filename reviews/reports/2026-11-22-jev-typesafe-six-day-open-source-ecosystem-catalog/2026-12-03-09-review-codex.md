# 獨立審查報告：2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog

- reviewer: codex/gpt-6.1-sol@01a23bef-dde5-7121-820d-772412cb1ee6
- content_sha256: 717a01bcb9fdb171a7033d1c1ba58f25466b48834b04f4dbf20227e7ca07d1a3
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 1；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a23bef-dde5-7121-820d-772412cb1ee6

---
結論：`changes_requested`，共 1 處更正。本次只完成 `facts`；原始社群來源無法重開，`source` 留待補審。未修改任何檔案，內容雜湊與指定值一致。

1. **原始資料讀完度（source）**

   已開啟提供的 GitHub 網址，但它是分析庫，無法據此核對原貼文。另搜尋 Jev、1,528、六天及代表專案名，未找到可確認的原文；Facebook／Threads 站內搜尋與所引 X 貼文亦無法讀取。

   貼文留言計數未知；實際讀到原貼文圖片 0 張、留言 0 則。依交付規則，移除結果中的 `source` 範圍，保留作者的 `unavailable` 聲明，不列為更正。需 Chrome 道補讀。

2. **事實查核（facts）**

   **更正 F1：第 1 節將 Choice 稱為「多選分類」。** 官方定義是從候選集合選出**一個**選項，並回傳各選項機率；不是同一題可選多個標籤。建議改為「單選分類」，保留每題最多 255 個選項及可同批提出多題的說明。[官方 Choice 文件](https://docs.typesafe.ai/primitives/choice)

   其餘主要核對結果：

   - 輸出免費、255 選項上限、圖片支援與 Box 更新，可對上官方文件。[模型規格](https://docs.typesafe.ai/models)、[更新紀錄](https://docs.typesafe.ai/changelog)
   - 指令審核的 156 筆、9.8×／4.2×；完工檢查的 AUROC 0.976；Limpet 的弱效能限制，均有專案文件支持，筆記也有註明自測限制。[審核數據](https://github.com/anpicasso/hermes-jev-approvals/blob/main/docs/METRICS.md)、[jev-belay](https://github.com/valentynkit/jev-belay)、[Limpet](https://github.com/noplan-inc/limpet#thresholds)
   - 釣魚信的訓練／保留集區分、搜尋排序的模型裁判偏差，以及路由省約 60% 僅屬歷史模擬，記載符合來源。[釣魚信評測](https://github.com/anisselbd/jev-phishing-bench)、[搜尋評測](https://github.com/zhuyansen/jev-search-rerank-eval)、[路由模擬](https://github.com/0xNatoshi/jev-codex-router)
   - 剪枝門檻及短結果原樣保留的描述符合原始碼。[compact.ts](https://github.com/tamaratran/fast-jev-compaction/blob/main/src/compact.ts#L127-L132)

   限制：歷史星數、原貼文生態統計未獨立重建；Google 公告的比較圖無法讀取，因此圖中的精確評測數字未完成一手核對。Choice 現行範例已顯示 `output_tokens: 38`，但不能據此判定筆記記錄的舊範例 `34` 當時錯誤，不另列更正。

3. **證據分級（evidence）**

   不在本次範圍。

4. **已完成任務產出（task_impact）**

   不在本次範圍。筆記列出的 `T-20261122-05` 尚未勾選完成；本次不審產出檔。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 1,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節將 Choice 描述為「多選分類」",
      "problem": "官方 Choice 每題只選出一個選項；回傳全部選項的機率，不代表支援同題多標籤選取。",
      "evidence": "https://docs.typesafe.ai/primitives/choice",
      "fix": "改為「單選分類」，保留每題最多 255 個選項及同一請求可包含多道題目的說明。"
    }
  ],
  "task_impact": []
}
```
