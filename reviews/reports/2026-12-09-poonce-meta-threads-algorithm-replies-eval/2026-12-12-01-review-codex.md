# 獨立審查報告：2026-12-09-poonce-meta-threads-algorithm-replies-eval

- reviewer: codex/gpt-6.1-sol@01a268ad-187a-7840-96fa-e7c4b9f170e5
- content_sha256: 783ae18a1444ce22e1f5af09cd4e0f14f522687d84678f19cba380b4fcb9a16e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a268ad-187a-7840-96fa-e7c4b9f170e5

---
結論：**changes_requested**。發現 2 項核心證據問題：將未公開的回覆權重、單一主題策略寫成官方規則。未修改任何檔案；依 repo 規則計算的內容雜湊與指定值相符。

### 1. 原始資料讀完度

**不在本次範圍**。未讀取原貼文圖片、留言及互動計數；沿用作者聲明 `partial`，不重新判定。圖片數填本次實際查看的 `0`，留言數填 `-1`。

### 2. 事實查核

已確認：

- 回覆可獨立推薦給未追蹤回覆者或原作者的人。
- 官方鼓勵補充細節、第一手經驗與不同觀點。
- 推薦會綜合互動、停留、略過及隱藏等預測，並接受興趣回饋。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
- Following 以時間排序呈現追蹤帳號內容。[Meta 產品公告](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/amp/)
- Dear Algo 確為官方功能。[Meta 功能公告](https://about.fb.com/news/2026/02/threads-dear-algo/)

需要更正：

1. **回覆權重無法查證。**官方鼓勵有內容的回覆，但未公布罐頭附和接近零權重，也未以這篇推薦說明證實自動化風險。筆記據此宣稱先前風險判斷獲官方證實，超出證據。
2. **單一主題規則無法查證。**官方建議內容具體、使用相關社群或主題標籤，未說帳號必須維持單一領域，亦未證實混合主題會破壞整體分發。[兩項查核依據](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)

### 3. 證據分級

- **一手來源已確認**：上述推薦機制、回覆曝光及使用者控制功能。
- **二手來源**：PoOnce 的經營策略、留言者的個人經驗；本次未重驗其原始內容。
- **推算／未查證**：罐頭回覆的具體權重、混合主題造成帳號分發受損，以及由此推導的自動化風險結論。

`50/50` 時間分配與 `60–120` 字已標示為作者建議，這部分無須更正。首頁點擊等細項的官方透明度頁面本次無法讀取，不據此判筆記錯誤。

### 4. 已完成任務的產出檔

本篇為 `archived`，**沒有任務 ID 或已完成任務產出檔**，因此 `task_impact` 為空。交叉引用的筆記不等於本篇任務產出。

下一步：整合者修正兩項官方歸因，再只核對修訂差異。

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
      "kind": "evidence",
      "claim": "第 0 節將罐頭附和描述為幾乎無權重，第 1 節據此認定自動巡邏回覆的風險判斷獲官方證實。",
      "problem": "官方只鼓勵能推進討論的回覆，未公開罐頭回覆的具體權重；該推薦說明亦不足以證實自動化風險。筆記將推論寫成官方機制。",
      "evidence": "https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/",
      "fix": "保留官方鼓勵實質回覆的結論；將罐頭回覆權重列為未查證推論。自動化風險須另附官方依據，並移除已獲證實的說法。"
    },
    {
      "kind": "evidence",
      "claim": "第 0 節將單一領域經營及混合主題破壞分發列為官方核對結果，第 1 節再要求維持單一垂直主題。",
      "problem": "官方說明支持貼文與讀者興趣配對及使用相關主題標籤，未證實帳號必須維持單一領域，或混合主題會損害整體分發。這會誤導後續內容工具的設計前提。",
      "evidence": "https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/",
      "fix": "將單一主題策略標為作者建議或待驗證假設；官方結論限於內容具體、主題相關及個人化興趣配對。"
    }
  ],
  "task_impact": []
}
```
