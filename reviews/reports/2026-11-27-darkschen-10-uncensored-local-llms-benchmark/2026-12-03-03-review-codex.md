# 獨立審查報告：2026-11-27-darkschen-10-uncensored-local-llms-benchmark

- reviewer: codex/gpt-6.1-sol@01a23c3a-848b-70f0-b3be-6cb41be22078
- content_sha256: ad33a7cf1e72be53db825acd1419dd7367308bbaf83b0ec3b8c33b9defb489be
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a23c3a-848b-70f0-b3be-6cb41be22078

---
結論：`changes_requested`，共 **2 處更正**。內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `partial`。本次未讀 Facebook 圖片與留言；留言中的推薦、實測及 LM Studio 行為，需 Chrome 道補讀，不據此判定作者有錯。

2. **事實查核：2 處更正**

   - **顯卡容量錯誤**：第二節把 RTX 4070 Ti SUPER 列為 12GB 配置範例；官方規格為 **16GB**。請改用 RTX 4070／4070 Ti 作為 12GB 範例，或另標 4070 Ti SUPER 為 16GB。[NVIDIA 官方規格](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/)
   - **引擎限制寫得過度絕對**：第二節把 Nemotron 影片理解限定使用 `llama.cpp`，但 NVIDIA 官方另提供 **vLLM 的影片輸入設定**。請限縮為貼文所測 GGUF 配置的做法，勿延伸成整個模型的必要條件；這也不代表 BoldingBuilds 的 GGUF 可直接交給 vLLM。[NVIDIA 官方模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB/blob/main/README.md)

   其他主要架構主張可對上：Qwen 為 125B、每次啟用 6B；Occamy 基於 Qwen3.6-35B-A3B；Hy4 Strata 提供 64GiB RAM 搭配 8GiB GPU 的配置。[Qwen 模型卡](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/README.md)、[Occamy 模型卡](https://huggingface.co/Accio-Lab/occamy-1.0/blob/main/README.md)、[Strata 配置說明](https://huggingface.co/strata-engine/Hy4-Flash-Strata)

3. **證據分級**

   - **一手來源已確認**：上述模型架構、硬體規格與官方部署方式。
   - **二手來源**：測速表、品質排序、22 題過 16 題、四道程式題全過及團隊使用回報。筆記已有標明作者實測或主觀意見，維持此等級。
   - **本次未查證**：本機 27 檔下載與 SHA-256 校驗紀錄。指定的 `C:\AgentData\uncensored-open-models\MANIFEST.md` 受沙箱限制無法讀取；這是審查存取限制，不列更正。部分模型庫頁面也無法取得，不判定其不存在。

4. **已完成任務產出**

   筆記為 `archived`，沒有 `T-...` 任務，也沒有可逐項追查的已完成任務產出。第四節下載紀錄已明示尚未驗證推論，未把下載成功混同為可用性驗收。`task_impact` 為空。

下一步：整合者修正上述兩處後再送審；圖片與留言另由 Chrome 道處理。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第二節將 RTX 4070 Ti SUPER 列為 12GB GPU 配置範例。",
      "problem": "NVIDIA 官方規格為 16GB，與筆記的容量分類不符。",
      "evidence": "https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/",
      "fix": "改用 RTX 4070 或 RTX 4070 Ti 作為 12GB 範例，或另標 RTX 4070 Ti SUPER 為 16GB。"
    },
    {
      "kind": "fact",
      "claim": "第二節將 Nemotron 3.5 Bolt 的影片理解引擎限定為 llama.cpp。",
      "problem": "NVIDIA 官方另提供 vLLM 的影片輸入部署範例；原句未限定權重格式及貼文實測環境，形成過度絕對的限制。",
      "evidence": "https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB/blob/main/README.md",
      "fix": "限縮為貼文作者測試該 GGUF 配置時採用 llama.cpp；其他格式依官方支援選擇引擎，勿推定該社群 GGUF 可直接用於 vLLM。"
    }
  ],
  "task_impact": []
}
```
