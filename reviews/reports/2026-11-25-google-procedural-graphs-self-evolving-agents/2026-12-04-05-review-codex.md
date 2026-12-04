# 獨立審查報告：2026-11-25-google-procedural-graphs-self-evolving-agents

- reviewer: codex/gpt-6.1-sol@01a24045-60a5-7662-819d-b8f7c7831615
- content_sha256: 8143fe5ed1302928a44245652e1bb9a2ef7eb3e411fd9c7aab80c1bb3d05b693
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a24045-60a5-7662-819d-b8f7c7831615

---
結論：**changes_requested，1 筆更正**。內容雜湊與指定值相符，審查期間未變；未修改任何檔案。

1. **原始資料讀完度（source）**

   已開啟 arXiv 摘要與 HTML，核對相關正文、附錄及表格；另讀提供的來源節錄。六張論文圖未逐張檢視，節錄也不等於全文讀完，因此本次移除 `source` 範圍，保留作者的 `partial`，不列為錯誤。圖片實際檢視 0 張；arXiv 無貼文留言區，留言讀取 0 則。[來源頁](https://arxiv.org/abs/2609.09153)

2. **事實查核（facts）**

   最近退修的「結構檢查先於驗證集」及附錄 E／H 名稱均已修正。作者、機構、三元組、2-hop 導引、配對失敗回退全圖、拒絕記憶及持平接受機制均有來源支持。[PG 論文](https://arxiv.org/html/2609.09153v1#S3)、[Harness² 附錄 H](https://arxiv.org/html/2610.14224v1#A8)

   **更正 1：工具呼叫的統計範圍寫得過廣。** 第 0 節將每月指標稱為「全部工具呼叫」。附錄 C.1 明定 `Tools/Mo` 只計環境資訊工具，排除記憶操作及改變狀態的動作。應保留 17.23、3.08 與 81.8%，並補上這些排除項目，避免解讀為整個代理的總呼叫降幅。[指標定義](https://arxiv.org/html/2609.09153v1#A3.SS1)、[附錄 E.1](https://arxiv.org/html/2609.09153v1#A5.SS1)

3. **證據分級（evidence）**

   - **一手來源確認：** 最終圖譜測試集存活率 85%（17/20）；第二輪驗證集存活率 80%；表 3 的局部／全圖生成式導引比較。筆記已分清資料集與比較對象。[§5.4–5.5](https://arxiv.org/html/2609.09153v1#S5.SS4)
   - **二手來源：** 社群重實作的官方程式碼釋出說法，以及更換執行器後未量到提升的回報，均已標明第三方身分。[重實作 README](https://github.com/vikm2o/proceduralgraph)、[issue #201](https://github.com/google-research/harness2/issues/201)
   - **推算／待驗證：** 本地規則庫的效益已註明待實測，無新增更正。

4. **任務與驗收（task_impact）**

   唯一任務 `T-20261125-04` 尚未完成。已開啟 `docs/harness2-recursive-agent-harnessing-spec.md`，未見該任務要求的 PG 對照節；與待辦狀態一致，沒有已完成產出受本次更正影響。未執行驗證器，不宣稱 DoD 通過。

下一步：修正工具呼叫的統計範圍後再送審；來源圖片另補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節將每月 17.23 降至 3.08 的指標稱為全部工具呼叫次數。",
      "problem": "附錄 C.1 定義 Tools/Mo 只計環境資訊工具呼叫，排除記憶操作與改變狀態的動作；81.8% 不能解讀為代理總工具呼叫的降幅。",
      "evidence": "https://arxiv.org/html/2609.09153v1#A3.SS1 ; https://arxiv.org/html/2609.09153v1#A5.SS1",
      "fix": "改為每月平均環境資訊工具呼叫次數，註明排除記憶操作與改變狀態的動作，保留原數值及驗證集範圍。"
    }
  ],
  "task_impact": []
}
```
