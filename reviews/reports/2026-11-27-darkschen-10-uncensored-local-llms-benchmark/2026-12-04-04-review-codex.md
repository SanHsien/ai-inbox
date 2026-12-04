# 獨立審查報告：2026-11-27-darkschen-10-uncensored-local-llms-benchmark

- reviewer: codex/gpt-6.1-sol@01a24165-89ac-7ef3-80b9-9bcac82e6a90
- content_sha256: 1a7ae33511696ea4742a356b4f4dd2cd78dd57c7a10dbd2c8a2bdfae6b705bab
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a24165-89ac-7ef3-80b9-9bcac82e6a90

---
結論：`changes_requested`，**1 處更正**。內容雜湊符合指定值；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `partial`。本次未讀 Facebook 原文、作者圖片與留言；涉及留言原意、測速截圖及貼文日期的內容，需 Chrome 道補讀。

2. **事實查核**

   最近退修的兩項已修正：

   - RTX 4070 Ti SUPER 已標為 16GB，符合 [NVIDIA 官方規格](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/)。
   - Nemotron 已區分貼文所測 GGUF 配置與官方 vLLM 影片輸入支援，符合 [NVIDIA 模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB/blob/main/README.md)。

   主要架構數字可核對：[Qwen](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/README.md) 為 125B 主模型、6B 啟用參數；[Occamy](https://huggingface.co/Accio-Lab/occamy-1.0) 為 35B／3B，基於 Qwen3.6；[Hy4 Strata](https://huggingface.co/strata-engine/Hy4-Flash-Strata) 列有 64GiB RAM 搭配 8GiB GPU 的配置。這些資料不能獨立證實 Facebook 測速結果。

3. **證據分級：1 處更正**

   **F1：簡稱仍把配置數當成模型數。** 筆記第 19 行的 `short_title` 仍為「10款無審查地端模型實測」，與正文六種模型、十組配置不符；README 第 742 行也沿用此簡稱。請改為「六種模型、十組量化配置實測」，再重產索引。

   出處：[筆記](notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md)、[README](README.md)。

   其餘證據分級：

   - **一手來源已確認**：上述架構、顯卡規格與部署支援。
   - **二手來源**：測速、品質排序、解題數與團隊使用回報；目前已標示作者實測或主觀意見。
   - **未獨立確認**：本機 27 檔下載及 SHA-256 校驗。`C:\AgentData\uncensored-open-models\MANIFEST.md` 受沙箱限制無法讀取，不因此列錯。先前的 Strata 清單全面性說法、品質推薦語氣與下載即代表可運行的問題，正文均已限縮。

4. **已完成任務產出**

   本篇為 `archived`，沒有 `T-...` 任務或對應 DoD。第四節只記錄下載與校驗，明載尚未驗證載入、記憶體與生成；沒有可列入 `task_impact` 的任務產出。

下一步：整合者修正簡稱並重產 README；社群原文與留言另由 Chrome 道補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "frontmatter 的 short_title 仍稱十款無審查地端模型。",
      "problem": "正文已確認為六種模型、十組量化配置，簡稱仍混淆模型數與配置數，且 README 知識圖譜沿用此簡稱。",
      "evidence": "notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md:19；README.md:742",
      "fix": "將 short_title 改為六種模型、十組量化配置實測，再用 build_index.py 重產 README。"
    }
  ],
  "task_impact": []
}
```
