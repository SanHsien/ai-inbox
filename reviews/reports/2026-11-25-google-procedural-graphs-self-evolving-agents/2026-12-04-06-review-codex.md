# 獨立審查報告：2026-11-25-google-procedural-graphs-self-evolving-agents

- reviewer: codex/gpt-6.1-sol@01a24177-9a24-7650-9a32-b256b9f9e49b
- content_sha256: d1922f19fb17a037b453b2b16c213dfb313c55d8462f3cddfd106fce0010b3ba
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a24177-9a24-7650-9a32-b256b9f9e49b

---
結論：**pass，0 筆更正**。完成 `facts`、`evidence`、`task_impact`；`source` 未完整審完，移出範圍。未修改任何檔案。

內容雜湊符合指定值，審查期間未變：
`d1922f19fb17a037b453b2b16c213dfb313c55d8462f3cddfd106fce0010b3ba`

1. **原始資料讀完度（source）**

   已重新開啟 arXiv 摘要、HTML 正文與相關附錄，並核對提供的節錄；未逐張檢視六張論文圖，也未全文讀完。因此移除 `source`，保留作者聲明 `partial`，不列為錯誤。實際看圖 0 張；arXiv 無貼文留言區，讀取留言 0 則。[原始來源](https://arxiv.org/abs/2609.09153)

2. **事實查核（facts）**

   最近退修均已修正：

   - 驗證集執行前先做結構檢查；結構失敗也記入拒絕記憶。[附錄 B.6](https://arxiv.org/html/2609.09153v1#A2.SS6)
   - 附錄名稱已改為 PG 的 E／E.1 與 Harness² 的 H。
   - `Tools/Mo` 已限縮為環境資訊查詢，排除記憶操作與改變狀態的動作。[附錄 C.1](https://arxiv.org/html/2609.09153v1#A3.SS1)

   作者、機構、三元組、2-hop 導引及配對失敗回退全圖均相符。測試集 85% 與第二輪驗證集 80% 已分開；17.23 降至 3.08、降幅 81.8% 亦符合來源。[論文](https://arxiv.org/html/2609.09153v1#S3)、[附錄 E](https://arxiv.org/html/2609.09153v1#A5)

3. **證據分級（evidence）**

   - **一手確認：** 核心機制、上述數據，以及局部生成式導引相較全圖生成式導引的 Token 權衡。[表 3](https://arxiv.org/html/2609.09153v1#S5.SS5)
   - **二手轉述：** 社群重實作對官方程式碼釋出狀況的說法、Harness² 外部實測，筆記均已標明身分。[重實作 README](https://github.com/vikm2o/proceduralgraph)、[issue #201](https://github.com/google-research/harness2/issues/201)
   - **待驗證：** 本地規則庫效益已明寫待實測，未冒充論文結論。

4. **任務與產出（task_impact）**

   唯一任務 `T-20261125-04` 尚未完成。已讀 `docs/harness2-recursive-agent-harnessing-spec.md`，尚無要求的 PG 對照節，與待辦狀態一致。沒有已完成產出受影響；未執行驗證器，不宣稱 DoD 通過。

下一步：另補論文全文與六張圖的 `source` 審查。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
