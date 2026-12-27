# 獨立審查報告：2026-11-25-google-procedural-graphs-self-evolving-agents

- reviewer: codex/gpt-6.2-sol@01a2b713-170e-77b0-b08d-8b601373fd20
- content_sha256: 97d3001cb7930820453767a0d35bca652a0452e03dcc1a6cd1fe265e1c4ff110
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b713-170e-77b0-b08d-8b601373fd20

---
## 本次修改範圍

```diff
--- notes/2026-11-25-google-procedural-graphs-self-evolving-agents.md
+++ notes/2026-11-25-google-procedural-graphs-self-evolving-agents.md
@@ -7,9 +7,9 @@
 analyzed_at: "2026-11-25"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a23d20-c4c8-7d13-b053-b31eb3a691ed; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
-revised_at: "2026-12-23"
+revised_at: "2026-12-27"
 source_review: partial
-revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
+revised_by: "codex/gpt-6.2-sol@01a2b713-170e-77b0-b08d-8b601373fd20"
 source_images: 0
 source_replies: 0
 source_reviewed_at: "2026-12-23"
@@ -51,7 +51,8 @@
   2. **驗證集守門（Validation Gating）**：先套用候選修改並做結構檢查，通過才在保留的驗證集上實測，**分數持平或提升才接受**。結構不合格的候選直接拒絕。[論文 §3.3](https://arxiv.org/html/2609.09153v1#S3.SS3)、[附錄 B.6](https://arxiv.org/html/2609.09153v1#A2.SS6)
   3. **拒絕記憶（Rejection Memory）**：記錄未通過結構檢查或被驗證集退回的候選修訂，避免未來演化迴圈重複提出相同的錯誤改法。附錄 E.2 的第五輪因結構檢查未通過而跳過驗證。[論文附錄 E.2](https://arxiv.org/html/2609.09153v1#A5.SS2)
 - **EnterpriseArena 實測數據（132 個月新創企業 CFO 長程模擬，2026-11-28 依審查拆開測試集與驗證集指標）**：
-  - 依 [論文附錄 C.1](https://arxiv.org/html/2609.09153v1#A3.SS1) 與 [附錄 E／E.1](https://arxiv.org/html/2609.09153v1#A5)：Gemini 3.5 Flash 透過自我修正工作指南學會提前預測現金流耗盡時間並及早融資，**最終回傳圖譜在測試集上的模擬公司存活率由 0% 提升至 85%（17/20 次）**；而在**第 2 輪演化之驗證集**（該輪驗證存活率為 **80%**）上，每月**平均環境資訊工具呼叫次數（`Tools/Mo`）**由 `17.23` 次降至 `3.08` 次（降幅 **81.8%**——依附錄 C.1 定義，`Tools/Mo` 僅計環境資訊查詢工具呼叫，排除記憶操作與改變狀態的動作，不可解讀為整個代理的總工具呼叫降幅）。
+  - 依 [論文附錄 C.1](https://arxiv.org/html/2609.09153v1#A3.SS1) 與 [附錄 E／E.1](https://arxiv.org/html/2609.09153v1#A5)：Gemini 3.5 Flash 透過自我修正工作指南學會提前預測現金流耗盡時間並及早融資。依 2026-12-23 補讀紀錄，§5.4 的 20／20／20 配置歷經十輪自演化後，回傳圖譜在該配置測試集的存活率為 **85%（17/20 次）**。§5.2 的 50 回合主比較中，Gemini 3.5 Flash 加 PG 的完整存活率為 **0%**。[論文 §5.4](https://arxiv.org/html/2609.09153v1#S5.SS4)、[論文 §5.2](https://arxiv.org/html/2609.09153v1#S5.SS2)
+  - 在 §5.4 小配置的**第 2 輪演化之驗證集**（該輪驗證存活率為 **80%**）上，每月**平均環境資訊工具呼叫次數（`Tools/Mo`）**由 `17.23` 次降至 `3.08` 次（降幅 **81.8%**——依附錄 C.1 定義，`Tools/Mo` 僅計環境資訊查詢工具呼叫，排除記憶操作與改變狀態的動作，不可解讀為整個代理的總工具呼叫降幅）。
 - **已知代價**：執行期每次決策須額外查詢圖譜並呼叫導引模型，會增加單步 Token 與延遲開銷（須靠長程任務減少空轉來攤平）。
 
 ---
```

1. **來源**　不在本次範圍。
2. **事實**　前審已核對結構檢查、拒絕記憶與 `Tools/Mo` 口徑。本輪提出一處修訂，把正文的 85% 綁定十輪小配置，並列補讀紀錄所載的主比較結果。附件缺少新增數字的原表，`facts` 未列完成。[論文 §5.4](https://arxiv.org/html/2609.09153v1#S5.SS4)、[論文 §5.2](https://arxiv.org/html/2609.09153v1#S5.SS2)
3. **證據**　新增工具量、Token 增幅及 21/24 排名屬補讀轉述。`17.23→3.08` 直接換算約降 82.1%，前審所載 81.8% 的計法待核。量測限於環境資訊查詢。[附錄 C.1](https://arxiv.org/html/2609.09153v1#A3.SS1)、[表 3](https://arxiv.org/html/2609.09153v1#S5.SS5)
4. **任務影響**　所附 `908bae2` 快照顯示，`T-20261125-04` 的三項機制對照已收錄於 `docs/harness2-recursive-agent-harnessing-spec.md` 第 6 節。規格新增了由導引模型抽取子圖的分工，附件只支持模型轉譯子圖。本地效益仍待實測，驗證器通過僅見歷史回報。筆記正文的待辦標示滯後。審前雜湊未重算。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": -1,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "最終回傳圖譜在測試集上的模擬公司存活率由 0% 提升至 85%（17/20 次）",
      "problem": "正文未標明 85% 所屬的十輪小配置，且所附資料未交代原句起點 0% 的基線配置。補讀紀錄另載 50 回合主比較的完整存活率為 0%。",
      "evidence": "https://arxiv.org/html/2609.09153v1#S5.SS4、https://arxiv.org/html/2609.09153v1#S5.SS2",
      "fix": "提供精確替換，將 85% 綁定 §5.4 小配置的測試集，依補讀紀錄並列 §5.2 主比較，另句交代第 2 輪驗證集。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261125-04",
      "file": "docs/harness2-recursive-agent-harnessing-spec.md",
      "issue": "第 6 節寫成由導引模型抽取 2-hop 子圖。所附筆記只支持導引模型讀取子圖並轉為提示，抽取責任尚未核實。"
    },
    {
      "task": "T-20261125-04",
      "file": "docs/harness2-recursive-agent-harnessing-spec.md",
      "issue": "第 6 節的單步成本例列出 17.23→3.08 與 81.8%。列值換算約為 82.1%，論文回報值的計法待核。該指標只量環境資訊查詢，整體成本能否攤平仍待實測。"
    }
  ]
}
```
