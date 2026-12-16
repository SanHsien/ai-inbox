# 獨立審查報告：2026-10-31-nvidia-nemotron-3-5-transcribe-prompt-guided-asr

- reviewer: codex/gpt-6.1-sol@01a28088-6353-7e42-a245-45bc63f9c0f8
- content_sha256: a2ab166101ca15645691f0f035c037d3c5432975e8e54d466b5d3b7be79f8787
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28088-6353-7e42-a245-45bc63f9c0f8

---
結論：`changes_requested`，4 項 blocking 更正。未修改任何檔案；審查前後的內容雜湊均與派審值相符。

1. **原始資料讀完度**：不在本次範圍。未檢視 Threads 圖片與留言；`source_review` 沿用作者聲明 `full`。

2. **事實查核**
   - 已確認模型名稱、34B 總參數、40 種語言、離線轉錄、提示詞控制、音訊問答及 Transformers 支援。[官方模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)
   - 須更正：將 4.3B 全算為活躍專家參數、宣稱無須分塊、宣稱提示詞能產出乾淨音訊，以及把數倍加速直接歸因於 Mamba。[模型架構與效能報告](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf)

3. **證據分級**
   - 一手已確認：官方技術報告第 37 頁明載最多支援 8 位說話人。因此不能僅憑模型卡範例的四個標籤，否定八人支援。
   - 二手轉述：Threads 的 Whisper 比較，筆記已有加註，本次不另退修。
   - 推算／未查證：Mamba 帶來數倍加速的因果說法，沒有對應比較實驗。[官方技術報告](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf)

4. **任務與產出**
   - `T-20261031-34`：已讀完整產出 `docs/nvidia-nemotron-transcribe-pipeline-spec.md`。大多已避開筆記錯誤；第 2 節對八人支援的否定須依技術報告更新。
   - `T-20261031-35`、`T-20261031-36`：均標為「不做」，所列產出不存在，沒有已完成產出可查。
   - 下一步：整合者修正下列四項，更新規格文件的八人支援說明，再做差異複審。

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
      "claim": "第 1、2 節將 4.3B 描述為每 token 活躍的專家參數。",
      "problem": "4.3B 是包含音訊編碼器等元件的整體活躍參數；語言主幹約為 3.5B，不能全算成專家權重。",
      "evidence": "https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=7",
      "fix": "區分整體 34B／4.3B 與語言主幹約 31.6B／3.5B，刪除僅調度 4.3B 專家權重的描述。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節將一小時輸入描述為無須分塊處理。",
      "problem": "可提交長錄音不代表內部不分塊；官方明載編碼器採分塊處理。",
      "evidence": "https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B#inputs",
      "fix": "改為可提交最長一小時錄音，但內部仍分塊編碼，且不是串流服務。"
    },
    {
      "kind": "fact",
      "claim": "第 4 節建議用提示詞去贅字，直接提取供聲音克隆使用的乾淨音訊。",
      "problem": "模型輸出為文字與選用的時間戳資料；文字去贅字不會修改音波，也不會輸出清理後的音檔。",
      "evidence": "https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B#outputs",
      "fix": "改為產出清理後文字；若要乾淨音訊，須另設音訊裁切或處理流程並驗證。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節將長錄音辨識數倍加速歸因於 Mamba-2。",
      "problem": "官方支持混合架構降低 KV cache，但查得的效能實驗涉及量化、推測解碼與服務設定，不能證明此處的 Mamba 因果與倍數。",
      "evidence": "https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=32",
      "fix": "保留架構特性，刪除數倍加速；若引用效能，附硬體、精度、解碼方式與比較基準。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261031-34",
      "file": "docs/nvidia-nemotron-transcribe-pipeline-spec.md",
      "issue": "第 2 節以四個範例標籤及模型卡缺少保證，否定八人支援。官方技術報告第 37 頁已明載最多八位說話人，須補充此依據；仍不可承諾八人同時發言皆能精準辨識。來源：https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf#page=37"
    }
  ]
}
```
