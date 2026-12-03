# 獨立審查報告：2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap

- reviewer: codex/gpt-6.1-sol@01a23c5b-b8ba-7390-9fc5-802d4e8f54e1
- content_sha256: a8363cb695a1b9e60647a55c1097bf5c874eb2d057e1f135ea0ca3b7fee63826
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a23c5b-b8ba-7390-9fc5-802d4e8f54e1

---
結論：`changes_requested`，共 **1 處更正**。本次完成 `facts`、`evidence`、`task_impact`；`source` 留待 Chrome 道補讀。未修改任何檔案。

內容雜湊已核對，與指定值一致，審查期間未變動。

1. **原始資料讀完度**

   已用人物、Grok、CRAP 與耗時關鍵字搜尋，並找到 [Uncle Bob 貼文](https://x.com/unclebobmartin/status/2098744156709441896)及 [Levelsio 貼文](https://x.com/levelsio/status/2099098086035382334)的候選原始連結，但無法讀取貼文、影片與留言。

   貼文留言計數未知；實際讀到作者圖片 0 張、留言 0 則。不能確認轉貼摘要是否完整，因此移除 `source` 範圍，保留作者的 `partial`，不將存取限制列為錯誤。

2. **事實查核**

   官方資料確認：

   - [SwarmForge](https://github.com/unclebob/swarm-forge)：使用 tmux、Git worktree 與角色交接。
   - [ub-mode](https://github.com/unclebob/ub-mode)：分階段工作，搭配確定性品質工具。
   - [crapper](https://github.com/unclebob/crapper)、[dryer](https://github.com/unclebob/dryer)、[mutator](https://github.com/unclebob/mutator)：用途與筆記所列 CRAP 公式相符。

   **更正 1：第 2 節將 worktree 當成權限隔離。**  
   Git worktree 分開工作目錄與部分狀態，但共用儲存庫資料，本身沒有建立存取權限邊界。建議改成「工作目錄與分支隔離」；若要主張權限隔離，須另附沙箱或作業系統權限設定證據。出處：[Git 官方說明](https://git-scm.com/docs/git-worktree#_description)、[共用狀態細節](https://git-scm.com/docs/git-worktree#_details)。

3. **證據分級**

   - **一手來源已確認**：上述工具用途、架構與公式。Uncle Bob 保留測試、CRAP 與變異測試的說法，也有[訪談主辦方文字紀錄](https://www.aviator.co/podcast/uncle-bob-martin-ai-clean-code)支持。
   - **二手來源**：3–4 小時對比 40 分鐘、相同模型、品質勝出及自行降到 CRAP < 6。筆記已標示未核實，本次沒有取得原始實驗產物。
   - **推算／未查證**：協調損耗的因果解釋、Levelsio 評論細節及 YC／QM 關聯。筆記已有保留語氣，不另列更正。

4. **已完成任務與產出檔**

   本篇已歸檔，沒有任務 ID，也沒有已完成任務或對應產出檔。`task_impact` 為空。下一步由整合者修正 worktree 用語，另派 Chrome 道補讀來源。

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
      "kind": "fact",
      "claim": "第 2 節將 worktree 列為權限隔離機制。",
      "problem": "Git worktree 分開工作目錄與部分狀態，但共用儲存庫資料，本身不建立存取權限邊界。",
      "evidence": "https://git-scm.com/docs/git-worktree#_description ; https://git-scm.com/docs/git-worktree#_details",
      "fix": "改為工作目錄與分支隔離；若要保留權限隔離的主張，另附沙箱或作業系統權限設定證據。"
    }
  ],
  "task_impact": []
}
```
