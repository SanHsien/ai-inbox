# 獨立審查報告：2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval

- reviewer: codex/gpt-6.1-sol@01a269d1-afed-76f1-a4f7-1912778edfdd
- content_sha256: 02af37fe43767d3d11d74dfe3d894bd5653728ed7dc3ef6330feb0fbdde9ca50
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a269d1-afed-76f1-a4f7-1912778edfdd

---
結論：`changes_requested`，有 **1 項 blocking 證據誤讀**，且已影響相關產出文件。未修改任何檔案；審查前後內容雜湊均與派審值一致。

### 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `partial`；未檢視圖片、未讀留言。

### 2. 事實查核

**未完整完成，不列入本次完成範圍。** Medium、數位時代及 T客邦四篇無法讀取，因此無法核對影片行號、原稿程式錯字與食譜細節；不因讀不到而判作者有錯。

局部已確認：

- Gmail 分頁修復及節點版本 `1.4` 門檻，有[官方 PR](https://github.com/n8n-io/n8n/pull/37261)支持。
- Zeabur 年底停運，有[官方公告](https://zeabur.com/blogs/zeabur-is-shutting-down)支持。
- LINE 回覆權杖須儘速使用，一分鐘後不保證有效，有[官方規格](https://developers.line.biz/en/reference/messaging-api/nojs/#send-reply-message)支持。

### 3. 證據分級

- **一手已確認**：上述版本修復、停運公告與 LINE 限制；Darks 專案的 MIT 授權及免費核心模板亦有[作者 repo](https://github.com/DarksChen/n8n-learning-site)支持。
- **二手來源**：Darrell 的預覽站測試、雷蒙的群發與 BCC 經驗，應維持作者經驗的定位。
- **未查證**：影片精確數字、巢狀迴圈特定接線公式、本機工作流節點數及 T客邦原稿錯字。

**Blocking：第 3 節第 4 點把個案升級經驗誤寫成根因。**

`Unknown error` 的根因是錯誤訊息解析缺陷，不是版本不同步本身。Darrell 記錄的是主程式升級後，舊 Runner 仍未取得修復；[官方修復 PR](https://github.com/n8n-io/n8n/pull/36820)與 [2.38.1 發行紀錄](https://github.com/n8n-io/n8n/releases/tag/n8n%402.38.1)均將其列為程式缺陷修復。

```text
舊版解析缺陷 → 原始錯誤訊息被遮蔽
舊 Runner 未更新 → 修復尚未生效
```

建議分開寫根因與升級要求；Runner 同版要求本身有[官方文件](https://docs.n8n.io/hosting/configuration/task-runners/)支持。

Minor：Telegram 的「免費無限額度」宜補上速率限制，避免被理解為無限吞吐量；[官方 FAQ](https://core.telegram.org/bots/faq#my-bot-is-hitting-limits-how-do-i-avoid-this)有明列限制，不另計更正。

### 4. 任務與產出影響

本篇無直接任務。引用的已完成任務 `T-20261206-12`，產出為 `docs/n8n-selfhosted-upgrade-and-oauth-checklist.md`。

已開啟檢查：第 1 節「外部 Task Runner 鎖步升級」同樣把版本不同步寫成錯誤訊息被吞的原因。應同步修正因果說明，保留同版升級要求，交整合者處理。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第3節第4點將非標準錯誤訊息被遮蔽歸因於外部 Task Runner 版本不同步。",
      "problem": "把舊 Runner 尚未取得修復的個案，誤寫成缺陷根因。官方修復針對錯誤訊息解析邏輯，並非版本不同步本身。",
      "evidence": "https://github.com/n8n-io/n8n/pull/36820 ; https://www.darrelltw.com/n8n-update-log/",
      "fix": "改為舊版錯誤解析可能遮蔽原始訊息，2.38.1 已修復；使用外部 Runner 時須同步升級，才能取得修復。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261206-12",
      "file": "docs/n8n-selfhosted-upgrade-and-oauth-checklist.md",
      "issue": "第1節外部 Task Runner 鎖步升級列沿用錯誤因果，將版本不同步說成訊息被遮蔽的原因；應改述解析缺陷與舊 Runner 未取得修復，保留同版要求。"
    }
  ]
}
```
