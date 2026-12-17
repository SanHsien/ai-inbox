# 獨立審查報告：2026-10-31-nvidia-nemotron-3-5-transcribe-prompt-guided-asr

- reviewer: codex/gpt-6.1-sol@01a28238-37fd-7ea0-a222-0f585eef0f95
- content_sha256: 85cbbe97bcfb38ab72f433f254e27f383bedb1fa8d6bfcd5a1ecbb31529afdfe
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28238-37fd-7ea0-a222-0f585eef0f95

---
結論：`pass`。前次四項退修均已修正；任務產出仍有一項舊說法，另列供整合者處理。未修改任何檔案。

本次僅複審前次退修與修改處。依 repo 計算的內容雜湊符合派審值：`85cbbe97bcfb38ab72f433f254e27f383bedb1fa8d6bfcd5a1ecbb31529afdfe`。

1. **原始資料讀完度**  
   不在本次範圍。未檢視 Threads 圖片與留言；`source_review` 沿用作者聲明 `full`。

2. **事實查核**
   - 已區分整體約 34B／4.3B 活躍與語言主幹約 31.6B／3.5B 活躍，不再將 4.3B 全算成專家權重。
   - 已說明一小時錄音仍經內部分塊處理。
   - 已將去贅字用途改為文字整理，明確排除直接產出乾淨音檔。以上符合[官方技術報告第 7 頁](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=7)與[官方模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)。

3. **證據分級**  
   已撤除 Mamba-2 造成數倍加速的因果主張，並交代效能比較須附測試條件；八人支援也已補一手依據，與重疊發言準確度分開。[架構依據](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=8)、[八人支援及限制](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=37)。本次未發現新增阻擋問題。

4. **任務與產出**
   - `T-20261031-34`：已讀產出 `docs/nvidia-nemotron-transcribe-pipeline-spec.md`。第 2 節仍否定八人支援，前次回報尚未修正；依指示只列入 `task_impact`，不計入更正數。
   - `T-20261031-35`、`T-20261031-36`：均標為「不做」，所列產出不存在，沒有已完成產出可查。

下一步：整合者更新規格文件的八人支援說明，保留準確度須實測的限制。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": [
    {
      "task": "T-20261031-34",
      "file": "docs/nvidia-nemotron-transcribe-pipeline-spec.md",
      "issue": "第 2 節仍以四個範例標籤及模型卡未保證為由，否定最多八人支援。官方技術報告第 37 頁已明載最多支援八位說話人，應更新此結論，但不得延伸為八人同時搶話皆能精確辨識。來源：https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=37"
    }
  ]
}
```
