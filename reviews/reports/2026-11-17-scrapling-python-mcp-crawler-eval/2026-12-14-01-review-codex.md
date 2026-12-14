# 獨立審查報告：2026-11-17-scrapling-python-mcp-crawler-eval

- reviewer: codex/gpt-6.1-sol@01a27409-f538-7982-ba89-6fe440d9fd53
- content_sha256: 72ea3cccfde3e16bc528a119cfcaeab3cb947353ccbb1913b6b5170461903829
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-14
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a27409-f538-7982-ba89-6fe440d9fd53

---
結論：**pass，無 Blocking 問題**。依 repo 規則計算的內容雜湊與指定值一致，審查期間筆記未變動；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Threads 圖片與留言，`source_review` 照抄作者聲明 `full`，不代表本次重新驗證。

2. **事實查核：通過。**
   - 作者 Karim Shoair、Python ≥3.10、版本 0.5.1 與 BSD-3-Clause 授權均符合官方資料。[套件設定](https://raw.githubusercontent.com/D4Vinci/Scrapling/2998c9ebba52ef6116f0a483c7d2f21908250024/pyproject.toml)、[授權](https://raw.githubusercontent.com/D4Vinci/Scrapling/2998c9ebba52ef6116f0a483c7d2f21908250024/LICENSE)。
   - 筆記已正確更正留言錯誤：MCP 自 v0.3（2025-09-01）提供；受測版本的 `StealthyFetcher` 使用 Chromium。[版本紀錄](https://scrapling.readthedocs.io/en/latest/changelog.html#v0-3)、[原始碼](https://raw.githubusercontent.com/D4Vinci/Scrapling/2998c9ebba52ef6116f0a483c7d2f21908250024/scrapling/fetchers/stealth_chrome.py)。
   - Markdown 輸出與預設 Chrome 指紋偽裝可由 MCP 原始碼確認；筆記未把過盾成功當成實測結果。[MCP 原始碼](https://github.com/D4Vinci/Scrapling/blob/2998c9ebba52ef6116f0a483c7d2f21908250024/scrapling/core/ai/server.py)。

3. **證據分級：通過。**
   - 一手確認：套件資訊、MCP 功能、瀏覽器底層與相似度重定位機制。
   - 二手轉述：貼文作者及網友的使用經驗，本次未重新核對留言。
   - 未查證：AI 留言的誤配比例、星數與下載量；筆記已明確排除其作為量測依據。
   
   Minor：建議刪減 AI 留言中的絕對斷言，例如大型電商必然封鎖；現文已註明未驗證，且未用來支持採用決策，不列退修。Adaptive 誤配風險另有本機測試紀錄，官方文件也列有錯配處理說明。[官方 Adaptive 文件](https://scrapling.readthedocs.io/en/latest/parsing/adaptive.html#wrong-elements-matched)。

4. **任務影響：通過。**  
   唯一任務 `T-20261117-01` 已標為不做。已讀取 `docs/scrapling-windows-eval.md`：文件清楚區分函式庫轉 Markdown、MCP 啟動與工具列舉，明載未經 MCP 呼叫抓取、未測瀏覽器及過盾，沒有冒稱達成完整 DoD。未發現須回報的錯誤前提；本次未重跑歷史實測。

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
