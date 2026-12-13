# 獨立審查報告：2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval

- reviewer: codex/gpt-6.1-sol@01a26f9e-db7b-7c32-a5b0-8db68cc372f1
- content_sha256: ccf61d6b38d2566a147826dba959bc9a257e1fce6b8b1eb5baf937cc1f4a6cc3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a26f9e-db7b-7c32-a5b0-8db68cc372f1

---
結論：`pass`。前次 1 項 blocking 已修正，相關產出也已同步；未修改任何檔案。本次僅複審前次退修與修改處，不代表全文重新查核。

依 repo 入帳算法核對，審查前後內容雜湊均符合派審值：
`ccf61d6b38d2566a147826dba959bc9a257e1fce6b8b1eb5baf937cc1f4a6cc3`

1. **原始資料讀完度**
   
   不在本次範圍。沿用作者聲明 `partial`；未檢視圖片、未讀留言。

2. **事實查核**
   
   筆記第 3 節第 4 點已分開說明解析缺陷與 Runner 升級要求，符合[官方修復 PR #36820](https://github.com/n8n-io/n8n/pull/36820)、[2.38.1 發行紀錄](https://github.com/n8n-io/n8n/releases/tag/n8n%402.38.1)及[官方同版要求](https://docs.n8n.io/hosting/configuration/task-runners/)。

   ```text
   舊版解析缺陷 → 原始錯誤被遮蔽
   舊 Runner 未更新 → 尚未取得修復
   ```

   Telegram 已補上發送速率限制，符合[官方 FAQ](https://core.telegram.org/bots/faq#my-bot-is-hitting-limits-how-do-i-avoid-this)；前次 minor 已處理。

3. **證據分級**
   
   解析缺陷、修復版本及同版要求有官方一手證據。Darrell 的升級經驗已明確標為個案，與[作者實測紀錄](https://www.darrelltw.com/n8n-update-log/)一致，未再將個案誤寫成缺陷根因。無剩餘 blocking。

4. **任務與產出影響**
   
   本篇無直接任務。已檢查引用的已完成任務 `T-20261206-12`，產出 `docs/n8n-selfhosted-upgrade-and-oauth-checklist.md` 第 1 節對應列已同步修正，保留 Runner 同版要求，無須再回報受影響項目。

下一步：由整合者入帳本報告。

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
