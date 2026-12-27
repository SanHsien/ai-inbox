# 獨立審查報告：2026-12-26-google-gemini-demolab-4-skills-eval

- reviewer: codex/gpt-6.2-sol@01a2b5d7-0c6e-7d63-b588-4b23bd83100e
- content_sha256: cbfc926eb99682ccd0ab7fc1f2136d307ee9385f22d9ce05f339b5b212b0998b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5d7-0c6e-7d63-b588-4b23bd83100e

---
## 本次修改範圍

```diff
--- notes/2026-12-26-google-gemini-demolab-4-skills-eval.md
+++ notes/2026-12-26-google-gemini-demolab-4-skills-eval.md
@@ -13,7 +13,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "codex/gpt-6.2-sol@01a2b5ca-570c-71e0-b2c2-03b2daa20797"
+revised_by: "codex/gpt-6.2-sol@01a2b5d7-0c6e-7d63-b588-4b23bd83100e"
 revised_at: "2026-12-27"
 source_review: partial
 source_reviewed_at: "2026-12-26"
@@ -76,7 +76,8 @@
 - **靜態安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：**`PASS`（掃 37 檔，`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`）**；唯一 `REVIEW [DYNAMIC-EXEC]` 為 `.git/hooks/pre-receive.sample` 預設範本。另對全部 `.mjs`／`.py` 檢索 `child_process`、`subprocess`、`eval(`、`new Function` 皆為 **0 筆**，僅透過環境變數讀取 `GEMINI_API_KEY`／`GOOGLE_API_KEY`。
 - **Nano Banana 3 官方定價一手核對（`aistudio.google.com/docs/pricing`）**：
   - 免費層：**`Not available`**（確認須付費層 API Key，與影片提醒一致）。
-  - 付費層：文字／思考 `$7.50 / M` tokens、圖片 `$30.00 / M` tokens，官方換算每張約 **`$0.0336`（1K）**、**`$0.0504`（2K）**、**`$0.113`（4K）**、**`$0.3402`（8K）**（影片所稱「1K 約 3 美分、4K 約 11 美分」屬實）。
+  - **Standard 付費費率**以美元計。每百萬 tokens 的文字、圖片與影片輸入均為 `$1.50`，文字／思考輸出為 `$7.50`，圖片輸出為 `$30.00`。單張圖片的輸出費約為 **`$0.0336`（1K）**、**`$0.0504`（2K）**、**`$0.113`（4K）**、**`$0.3402`（8K）**。影片所稱 1K 約 3 美分、4K 約 11 美分，與圖片輸出費的概數相符。完整請求費用另依輸入、其他輸出與適用的工具用量計算。[Google 官方定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
+  - 官方定價表另列 **Batch 付費費率**。每百萬 tokens 的輸入為 `$0.75`，文字／思考輸出為 `$3.75`，圖片輸出為 `$15.00`。[Google 官方定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
 - **CQR 證據邊界**：
   - **官方盲測勝率僅供參考**：README 所列 `deep-research` `>90%`、`gemini-frontend-design` `67%`（對無技能）／`75%`（對熱門第三方技能）、`research-visuals` `78/80 = 97.5%`（對 Mermaid）與 DeepSearchQA `5/5`，**皆為官方內部自測，未公開評測題集與完整 prompt**；影片提及的「五模型重設計 Google 文件」第三方實測亦未在 README 附連結，本次未獨立重現。
   - **影片引用之 Muzli 實戰個案**（搜尋核對確有 `muz.li` 文章）：柴燒酸種麵包坊 *Salt & Ember* 約 49 分鐘、18 張圖生圖費約 `$2.36`（未含 coding agent 本身 Token 費用）。
```

**通過。** 1 項定價問題已附可套用更正。

1. **原始來源**不在本次範圍，沿用作者的 `partial`。
2. **事實**確認 Gemini 團隊的四項技能、Apache-2.0 授權，以及 Nano Banana 3 API 無免費層。原列四種解析度的金額均符合 Standard 圖片輸出費。修文補明輸入費與 Batch 費率。12 月 26 日的查價日期沿用作者紀錄。[DemoLab README](https://raw.githubusercontent.com/google-gemini/demolab/19edd061dae1c4d792928177b7b8a16f0de8e7b6/README.md)、[Google 官方定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
3. **證據**附稿已納入前次對靜態掃描、桌機對比抽樣與生圖降級條件的修正。README 勝率屬團隊自評，DeepSearchQA `5/5` 只涵蓋受測子集。混裝警示屬採用風險判斷。[前次審查](reviews/reports/2026-12-26-google-gemini-demolab-4-skills-eval/2026-12-27-01-review-codex.md)、[README 評測](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/README.md#performance)
4. **任務影響**定價更正不影響 `T-20261227-03` 的免金鑰方案。前次報告所記腳本預設 `1px` 與待辦的互動前後 `0px` 要求，仍是後續產出的驗收差異。[前次引用的 QA 腳本](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/tools/verify_visual_qa.py#L361-L394)

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "付費層文字／思考每百萬 tokens 7.50 美元、圖片 30 美元，並列出單張價格。",
      "problem": "所列金額適用於 Standard 輸出。原文以付費層統稱，容易讓讀者將輸出費當成完整請求費用，也未區分 Batch。",
      "evidence": "https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3",
      "fix": "標明 Standard 輸入與輸出費率，將單張金額限定為圖片輸出費，補列官方 Batch 費率。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-03",
      "file": "tools/verify_visual_qa.py",
      "issue": "依前次報告所引版本，腳本比較載入後的座標快照，位移與水平溢位預設容許 1px。待辦要求驗證互動切換前後指定元件的尺寸與位置差異為 0px。"
    }
  ]
}
```
