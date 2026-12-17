# 獨立審查報告：2026-10-26-chatgpt-6-1-gpt-work-codex-skills-practitioner-guide

- reviewer: codex/gpt-6.1-sol@01a28140-9156-7773-a4c9-2c2f93bf1e50
- content_sha256: 9f6b89d9034a0729d5ff1e0c50ffec57a3865591e7259ca309f07752a1f1cf9c
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28140-9156-7773-a4c9-2c2f93bf1e50

---
結論：`changes_requested`，共 4 項 Blocking（影響採用決策的錯誤）。未修改任何檔案；依 repo 的內容雜湊算法，結果與指定值一致。

1. **原始資料讀完度：不在本次範圍。** YouTube 來源本輪無法開啟，未重新觀看影片、圖片或留言；不因此否定作者聲明，`source_review` 保留 `full`。

2. **事實查核：發現兩項問題。**
   - 第 2.1 節把 Skills 描述為必須手動呼叫。官方支援明確呼叫與隱含選用，不能以此作為導入 `AGENTS.md` 的必要前提。[官方 Skills 文件](https://learn.chatgpt.com/docs/build-skills)
   - 第 2.3 節把 Buzz 私有部署描述為能突破限流。Buzz 提供通訊與自架 relay（訊息中繼站）；模型額度仍由供應商計算。應改為支援狀態通知與恢復流程。[Buzz README](https://github.com/block/buzz)、[Codex 用量說明](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)

3. **證據分級：發現兩項問題。**
   - 第 2.5 節把 Sol／Astra／Luna 的耗額數字當成實測基準，但[關聯筆記](notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md)已明寫來源與量測紀錄未留存。這些屬「未查證觀察」，不足以支持固定路由建議。
   - 同節宣稱快取可節省八成以上，缺少命中率、模型價格、寫入與輸出成本條件。官方確認的是符合條件之快取輸入折扣，不能直接推成整體成本或訂閱額度節省。[官方快取文件](https://developers.openai.com/api/docs/guides/prompt-caching)

4. **任務影響：兩份已完成產出均已開啟。**
   - `T-20261026-29`：[起步手冊](docs/codex-skills-agents-bootstrap-guide.md)已記載隱含呼叫，沒有沿用「必須手動」的錯誤前提。另有版本更新事項：現行 Codex CLI 自 0.176.0 起，初始技能清單預設省略描述；文件宜標清適用版本。
   - `T-20261026-30`：[3D 橋接規格](docs/3d-gui-agent-control-bridge.md)第 1 節把觀眾遭拒的根因定為缺少橋接層，但未提供當時工具、權限與環境證據。只能列為可能原因；雙軌方案本身仍可保留。
   - `T-20261026-31` 已標示不做，沒有已完成產出需要追查。

下一步：由整合者修正四項前提及產出中的因果斷言，再只複審改動處。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2.1 節將官方 Skills 描述為必須手動呼叫。",
      "problem": "官方支援隱含選用；此描述誤導 AGENTS.md 與 Skills 的功能分工。",
      "evidence": "https://learn.chatgpt.com/docs/build-skills",
      "fix": "說明 Skills 支援明確與隱含呼叫；AGENTS.md 用於專案規範，不以手動呼叫限制為導入理由。"
    },
    {
      "kind": "fact",
      "claim": "第 2.3 節將 Buzz 私有化常駐描述為能突破桌面端限流。",
      "problem": "自架訊息中繼站不會取消模型供應商的帳號額度；心跳通知只能改善狀態可見性。",
      "evidence": "https://github.com/block/buzz ; https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan",
      "fix": "改為支援常駐通訊、額度通知與恢復流程，明寫模型呼叫仍受供應商限制。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.5 節以 Sol、Astra、Luna 的耗額數字作為實測路由基準。",
      "problem": "關聯筆記明載來源與量測紀錄未留存，本篇仍將其寫成可直接採用的實測基準。",
      "evidence": "notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md 第 0 節",
      "fix": "標為單一來源、未能複核的觀察；撤除固定耗額與穩定運行保證，待補量測條件後再制定路由。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.5 節宣稱將靜態規範前置即可節省八成以上重複 Token 成本。",
      "problem": "未提供命中率與成本計算；快取輸入折扣不能直接等同整體成本或訂閱額度節省。",
      "evidence": "https://developers.openai.com/api/docs/guides/prompt-caching",
      "fix": "改為條件式效益，區分快取輸入、未快取輸入、寫入與輸出成本；沒有量測時移除固定節省比例。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261026-30",
      "file": "docs/3d-gui-agent-control-bridge.md",
      "issue": "第 1 節把觀眾遭拒的根因定為缺少橋接層，但沒有當時工具、權限與環境證據；應改為可能原因，保留雙軌方案。"
    }
  ]
}
```
