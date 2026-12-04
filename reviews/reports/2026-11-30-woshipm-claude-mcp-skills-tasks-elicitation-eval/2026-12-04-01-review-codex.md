# 獨立審查報告：2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval

- reviewer: codex/gpt-6.1-sol@01a24025-8e45-7bd0-8e87-1fc270eb8cff
- content_sha256: 652a7a49dad359dbe53457990fda0e3b05f8ffb9b4251f90a8076657a1c0808d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24025-8e45-7bd0-8e87-1fc270eb8cff

---
**結論：`changes_requested`，共 2 處更正。** 全程唯讀，未修改檔案。

內容雜湊與派審值一致。本地未找到這篇的既有審查紀錄；`revised_at` 為 `2026-11-30`。Git 歷史因物件存取遭拒而無法核對，不能確認過往退修是否已處理。

### 1. 原始資料讀完度

已讀[原文](https://www.woshipm.com/ai/6501203.html)正文及留言：頁面計數 1 則，實讀 1 則，內容確實提出遠端技能更新與服務商綁定疑慮。

三張圖片均未成功開啟，未完成圖片查核。因此本次排除 `source` 範圍，保留作者聲明的 `full`，不將讀取限制列為筆記錯誤。

### 2. 事實查核

- Skills 公開測試、Tasks／Elicitation 在指定個人方案正式開放並向組織推送、File Uploads 即將推出，均有[官方公告](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)支持。
- 85% 數據屬於 **Tool Search 減少工具定義上下文**，不是 Skills 的獨立成效；筆記已標為轉述，但應補上上述官方出處。
- 時間軸、每月逾 7 億次 SDK 下載及統計涵蓋的 SDK，可由[官方兩週年文章](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)核對；下載量不代表使用者數。
- `9,797 stars` 與當日 `pushed_at` 缺少歷史快照，本次無法追溯確認；不以目前數值不同判定原紀錄錯誤。
- File Uploads 另有[實驗性擴充倉庫](https://github.com/modelcontextprotocol/experimental-ext-file-uploads)，後續治理文件應區分產品推出狀態與規格成熟度。

### 3. 證據分級與更正

**F1｜Tasks 的應用設計被寫成協議要求**

第 0 節第 2 項把四類業務紀錄及重試、冪等、回調寫成必備內容。這是文章的實作建議。[官方 Tasks 文件](https://modelcontextprotocol.io/extensions/tasks/overview)定義任務識別、生命週期、輪詢、結果及輸入處理，未要求保存完整 Agent 步驟或使用者已讀狀態；通知也是選用。

應改成「文章建議／本機治理要求」，與協議必要欄位分列。

**F2｜Elicitation 的治理建議被歸因為協議標準**

第 1 節把目標、參數、風險、有效期及回覆後版本重檢歸為 Elicitation 要求。[官方規格](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)規定資訊請求、表單與 URL 模式及安全要求，未將這整組設計訂為通用必備條件。

應標明為文章建議及本機加強措施。這些建議可保留，但不能宣稱協議本身已提供相同保證。

### 4. 任務影響

唯一任務 `T-20261130-03` 尚未完成；指定產物 `docs/mcp-skills-tasks-elicitation-governance.md` 不存在，沒有已完成產物可供驗收，也沒有錯誤結案。

執行步驟第 3 項沿用了上述兩處混淆，整合者應先修正證據分級，再產出治理文件。下一步另派可讀圖片的來源補審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0 節第 2 項將四類業務紀錄及逾時、重試、冪等、取消與回調列為 Tasks 必備要求。",
      "problem": "將二手文章的應用設計建議寫成協議要求；官方 Tasks 並未要求保存完整 Agent 步驟、業務回執或使用者已讀狀態，通知亦為選用。",
      "evidence": "https://modelcontextprotocol.io/extensions/tasks/overview",
      "fix": "將四類紀錄、重試、冪等與回調標為文章建議或本機治理要求，另列官方協議必要欄位與生命週期。"
    },
    {
      "kind": "evidence",
      "claim": "第 1 節將目標、參數、風險、有效期、版本重檢及禁止永久總授權歸因為 Elicitation 的協議設計標準。",
      "problem": "官方規格未將這整組治理措施訂為通用必備條件；筆記把文章建議提升為協議保證。",
      "evidence": "https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation",
      "fix": "明列為文章建議及本機加強措施，與官方 Elicitation 訊息格式、能力宣告及安全要求分開。"
    }
  ],
  "task_impact": []
}
```
