# 獨立審查報告：2026-11-20-antigravity-gemini4-neon-12-prompts-eval

- reviewer: codex/gpt-6.1-sol@01a260a9-8eee-7603-a061-e4b191e6f83e
- content_sha256: de25cbb7db8774e140b283e62156a74b0dcf20b1d5c7f321af9980f27a847f95
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-11
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a260a9-8eee-7603-a061-e4b191e6f83e

---
**結論：pass，無 blocking 更正。** 已依 repo 的內容雜湊算法確認，筆記版本與派審雜湊相符。未修改任何檔案。

### 1. 原始資料讀完度

不在本次範圍。已讀原文文字供事實比對，未逐張審圖或審查留言；`source_review` 照抄作者的 `full`，不代表本次重新認證。

### 2. 事實查核

- **模型基準相符**：GraphWalks 95.2%、CursorBench 65.4%、SWE-sweep 39.0%／12.8%，以及 Opus、Sol 對照數字，均與 [Neon 官方模型卡](https://deepmind.google/models/model-cards/gemini-4-neon/)一致。
- **評測限制寫對**：SWE-sweep 兩組框架與 GraphWalks 都是 Google 自測；Antigravity CLI 1.5.9 的子代理工具會影響比較，不能把差距全部歸因於模型。[官方評測方法](https://deepmind.google/models/evals-methodology/gemini-4-neon)
- **價格相符**：Neon 每百萬輸入／輸出 tokens 為 $3／$15，Hydrogen 為 $1.5／$7.5。[官方價格頁](https://aistudio.google.com/docs/pricing)
- **24%／19% 歸屬正確**：數字屬 Carbon＋Hydrogen；Neon 版公告沒有公布這組效果。[Hydrogen 公告](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/)、[Neon 公告](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/)
- **整併的知識工作數據相符**：GDP.pdf、AA-Briefcase、MKA，以及約 21／36 分鐘、110／57 tokens/s，均有 [Artificial Analysis 發布原文](https://artificialanalysis.ai/articles/gemini-4-neon-intelligence-gain/)支持。
- **插件識別正確**：agy-fast-io 是非官方規則插件；codebase-memory-mcp 的 Hybrid LSP 是內嵌型別解析，不啟動語言伺服器，筆記第 4 節已有澄清。[agy-fast-io](https://github.com/oil-oil/agy-fast-io)、[固定版本 README](https://github.com/DeusData/codebase-memory-mcp/blob/1111d9a9e1380a0429ef2250f63223706af6289a/README.md)

### 3. 證據分級

分級足以支持目前結論：

- 官方基準與廠商自測已有區分。
- JAZII 成本比較、封號警告與展示案例保留為社群來源。
- 幻覺率、訂閱額度換算、CLI 提速及本機設定覆蓋，已有未查證標示，未當成採納保證。
- 本次未能取得部分固定版本安全原始碼，因此不重新背書「正式版不對外連線」等完整安全結論；此讀取限制不列為筆記錯誤。

Minor：路由矩陣第 11.8.4 節仍描述來源筆記曾誤套 Neon 數字，建議補上「舊稿」以免與現行筆記混淆，不影響採納判斷。

### 4. 已完成任務產出

- **T-20261120-03**：已讀 `docs/model-burn-rate-routing-matrix.md` 相關章節。價格、兩種 SWE-sweep 框架與 Carbon 版節省數據都有分級及限制，未發現錯誤前提影響路由建議。
- **T-20261120-04**：已讀 `docs/agy-fast-io-and-codebase-memory-audit.md`。明載掃描結束碼 2／1、未掃描內容及未做動態驗證；結論是不直接安裝、限縮評估，沒有把掃描視為安全通過。

下一步可由整合者入帳本報告；無須 blocking 退修。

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
