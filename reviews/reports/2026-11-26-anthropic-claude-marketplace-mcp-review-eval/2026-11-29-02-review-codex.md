# 獨立審查報告：2026-11-26-anthropic-claude-marketplace-mcp-review-eval

- reviewer: codex/gpt-6.1-sol@01a22518-6755-7aa1-966e-7f2f7d0a36bf
- content_sha256: 8606bd024077b68d6889de6be2e28cff295ac15e341f7f46732014746336caaa
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22518-6755-7aa1-966e-7f2f7d0a36bf

---
結論：**changes_requested，1 處更正**。已完成 `facts`、`evidence`、`task_impact`；`source` 留待補審。未修改任何檔案，筆記內容雜湊與派審值一致。

### 1. 原始資料讀完度（source）

已重讀官方公告、Marketplace 目錄與 MCP 審查文件。X 貼文回傳 403，無法核對圖片、留言及互動數。

筆記記載貼文計數 272 則、作者讀到 2 則；本次實際讀到 0 則，未檢視作者圖片。依本次規則，**移除 `source` 範圍、保留作者 `full` 聲明**，不因存取限制列更正。須由 Chrome 道補審。

### 2. 事實查核（facts）

已確認：

- 官方公告日期為 2026-09-23，宣稱提供逾 2,000 項 connectors／plugins；CodeRabbit、Power Digital、ThoughtSpot 案例相符。[官方公告](https://claude.com/resources/articles/claude-marketplace)
- 產品目錄目前列 48 項，Linked Billing 篩選列 19 項；承諾額度採購為有限預覽，Linked Billing 為 Beta，兩者機制不同。[產品目錄與 FAQ](https://claude.com/marketplace/agents-products)、[Linked Billing 目錄](https://claude.com/marketplace/agents-products?howYouPay=linkedBilling)
- Linked Billing 的直接計費資格、核准角色、合作夥伴組織執行，以及 ZDR／HIPAA／FERPA／CMEK 邊界，與官方文件相符。[官方文件](https://platform.claude.com/docs/en/manage-claude/oauth-apps/linked-billing)
- MCP 讀寫分離、工具標註、防注入與 Community／Verified 審查機制大致相符。[官方審查清單](https://claude.com/docs/connectors/building/review-criteria)

**更正 1：生成類連接器禁令漏寫允許例外。**

筆記第 0.3 節將 AI 影音圖片生成連接器概括列為不接受；官方同節另允許產生示意圖、圖表及 UI 模型稿的設計工具。省略例外會擴大禁止範圍。應補上例外，並明確限定這是該目錄的上架政策。[官方規則](https://claude.com/docs/connectors/building/review-criteria#unsupported-use-cases)

### 3. 證據分級（evidence）

- **一手來源已確認**：公告、採購機制、Linked Billing 邊界與 MCP 審查規則，見上述官方連結。
- **二手來源**：本次未採用新聞轉述或網友說法作為判定依據。
- **歷史快照未獨立確認**：11 月 26 日目錄精確數量、X 互動數及留言內容。現行 connectors／plugins 已變為 1,229／547，不能倒推原紀錄錯誤。[現行目錄](https://claude.com/marketplace/connectors-plugins)

### 4. 任務影響（task_impact）

本篇只有 `T-20261126-02`，仍未完成，沒有已完成任務產出需要追修。

已開啟目標檔 `docs/claude-code-domain-skill-packs-and-mcp-audit.md`，未見本篇新增規則。整合者執行任務時應納入上述例外；本次不修改產出檔。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0.3 節將 AI 影音圖片生成類連接器概括列為不接受。",
      "problem": "漏寫官方允許產生示意圖、圖表及 UI 模型稿之設計工具的例外，擴大了禁止範圍。",
      "evidence": "https://claude.com/docs/connectors/building/review-criteria#unsupported-use-cases",
      "fix": "補上設計工具例外，並註明這是 Claude connector 目錄的上架政策。"
    }
  ],
  "task_impact": []
}
```
