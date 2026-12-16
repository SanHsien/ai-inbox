# 獨立審查報告：2026-11-07-github-copilot-fusion-model-routing-cascade-critique

- reviewer: codex/gpt-6.1-sol@01a28069-3ab0-7460-9cb0-d4d208e85c8b
- content_sha256: f1369bff7a55915f478266aeadb69c33ae57e81b69aa8b75bdaf0e41ba75a1c9
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28069-3ab0-7460-9cb0-d4d208e85c8b

---
結論：**pass**。未發現阻擋通過的錯誤。依 repo 的內容雜湊算法核對，結果與派工值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 貼文、圖片或留言。`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

2. **事實查核：通過**

   - Fusion 的三種流程、Standard／High／Max，以及 60 分、成本約半、時間減少約 40% 的廠商數字，均有[官方推出公告](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/)支持。
   - 逐模型計費、快取安排、平行審查、不自動啟動 subagent，以及捨棄草稿不還原檔案修改，符合[官方文件](https://docs.github.com/en/copilot/concepts/models/copilot-fusion)。
   - Switchyard 依工具活動升降模型、訊號不明時可詢問判斷模型，符合[NVIDIA 技術說明](https://developer.nvidia.com/blog/route-ai-agent-workloads-across-models-with-nvidia-nemo-switchyard)。
   - RouteLLM／FrugalGPT 的研究定位及其他路由工具的概括分類，與所列官方來源相符。

3. **證據分級：通過，有非阻擋提醒**

   廠商評測已註明未獨立驗證；網友經驗有署名；原因分析以推論呈現，沒有把個案當成普遍省費保證。

   以下列為 Minor，不計入更正：
   
   - 折扣截止日是歷史資訊；[現行官方文件](https://docs.github.com/en/copilot/concepts/models/copilot-fusion)已列為 **2026-12-31**。再次使用成本資訊前應更新，不能據此倒推原查證日寫錯。
   - 第 4 節的 Flash／Pro 對照應理解為當時環境；概念相近不表示與 Fusion 的執行流程完全相同。
   - `capable_hold_turns` 已明示行為未查證，沒有冒充驗證結果；現行 [Stage 文件](https://github.com/NVIDIA-NeMo/Switchyard/blob/main/docs/routing_algorithms/stage_router_routing.md)改列 `hold_turns`，日後實作須依版本核對。

4. **已完成任務與產出影響：通過**

   第 6 節明確不衍生任務，全文沒有本篇任務 ID，也沒有須驗收的完成產出。交叉引用文件不等於本篇產出，`task_impact` 為空。

已完成本次三個範圍的審查，可交由整合者入帳。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
