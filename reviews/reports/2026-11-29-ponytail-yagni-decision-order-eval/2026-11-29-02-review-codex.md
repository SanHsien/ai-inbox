# 獨立審查報告：2026-11-29-ponytail-yagni-decision-order-eval

- reviewer: codex/gpt-6.1-sol@01a2265c-649f-7453-a2a6-83e8566205e8
- content_sha256: f95862e68a7d3afacd4c540947364e1cdf2714df20fc0fe1f9cc74c092a32abb
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2265c-649f-7453-a2a6-83e8566205e8

---
結論：`changes_requested`，共 **2 處更正**。未修改檔案，也未執行基準、安全測試或安裝器。

本報告對應指定內容雜湊 `f95862e68a7d3afacd4c540947364e1cdf2714df20fc0fe1f9cc74c092a32abb`。

### 1. 原始資料讀完度

**本次未完成 `source` 審查，從結果 scope 移除。**

原社群轉貼沒有網址，無法核對正文、圖片、留言計數與實際留言。保留作者的 `partial`，不將存取限制列為更正。作者圖片實際檢閱 0 張；留言未審，結果填 `-1`。

本次僅核對提供的固定 commit 官方文件節錄：README、MIT 授權及基準報告。規則檔部分只有網址，沒有正文；官方網頁讀取又受額度及網路限制，因此未能獨立確認六步規則、模式與指令。這些限制不列為筆記錯誤。

### 2. 事實查核

文件節錄可確認：

- MIT 授權、README 標示支援 20 種 Agent。
- 官方自報基準使用 Opus 5.5、39 個任務，各跑 5 次。
- 程式碼、時間、成本分別減少 53%、41%、26%。
- 需要測試的邏輯附測試比例為 98% 對 68%；整體注入 Bug 攔截比例為 66% 對 46%。

以上是**官方報告內容確認**，不是本次重現結果。[官方 README](https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/README.md)、[授權](https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/LICENSE)、[基準報告](https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/benchmarks/results/2026-10-07-agentic.md)

**更正 1：tokens 指標範圍寫錯。**  
第 0、1 節將減少 45% 寫成整體 tokens；詳細基準表列的是**輸出 tokens**。應同步改正，不能據此推論輸入、推理及總 tokens 都減少 45%。[基準報告](https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/benchmarks/results/2026-10-07-agentic.md)

以下尚無法獨立確認：v5.3.3 發布日期、當日 Stars、v4.10.0 歷史數據、日期選擇器行數、GPT-5.5 成本增幅，以及六項安全任務的完整逐項結果。這代表本次證據不足，不代表已證明筆記錯誤。

### 3. 證據分級

- **一手來源已確認**：上述官方文件所載的設定、彙總數據及授權。
- **二手來源**：筆記轉述的原社群內容；原文未取得。
- **推算／未查證**：跨模型普遍效果、成本增加的機制，以及結果能否推廣至其他專案。

**更正 2：核心結論超出測量範圍。**  
第 2 節把效果概括為不犧牲安全性與測試覆蓋。官方報告實際區分了有限品質任務與 21 個主要測量程式碼體積的任務；後者的交付或編譯成功不算品質結果。98% 衡量是否附測試，也不是測試覆蓋率。報告另列出隱私任務各組都只有 2/5 通過。

應改成：「官方自報基準中，受測品質項目的結果相近，需要測試的邏輯更常附有測試；尚不能推廣為普遍安全或覆蓋保證。」[基準報告](https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/benchmarks/results/2026-10-07-agentic.md)

### 4. 已完成任務的產出檔

**不在本次範圍。** 本篇沒有新增任務；引用的 `T-20261128-04` 目前未勾選完成，未審其產出檔。

下一步：作者修正上述兩處；原社群來源與未取得的官方內容另行補審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、1 節將減少 45% 的指標寫成 tokens，未限定輸出。",
      "problem": "詳細基準表的指標是 Output tokens，不能擴大為總 tokens。",
      "evidence": "https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/benchmarks/results/2026-10-07-agentic.md",
      "fix": "相關位置統一改為輸出 tokens 減少 45%，不推論總 tokens 的變化。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節將效果概括為不犧牲安全性與測試覆蓋。",
      "problem": "有限品質任務的結果及是否附測試的比例，不能證明普遍安全或測試覆蓋不下降；報告明確排除其餘 21 個任務作為品質結果，隱私任務各組也只有 2/5 通過。",
      "evidence": "https://raw.githubusercontent.com/DietrichGebert/ponytail/7801d061243d7b753bad0e0b3c057cd250b11755/benchmarks/results/2026-10-07-agentic.md",
      "fix": "限定為官方自報基準中的受測結果，說明 98% 是需要測試的邏輯附測試比例，並保留品質評估範圍及失敗案例。"
    }
  ],
  "task_impact": []
}
```
