# 獨立審查報告：2026-11-26-anthropic-small-business-cowork-trust-center

- reviewer: codex/gpt-6.2-sol@01a2457b-a9dc-7143-9ee2-1645162e6216
- content_sha256: 5cff1ce900a711617727d14d40a9ae8cb341f1d11dee12022941db8ed9a95766
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-05
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2457b-a9dc-7143-9ee2-1645162e6216

---
# 獨立複審｜Claude for Small Business 與 Anthropic Trust Center

**`pass`，0 項須退修。** 已核對前次四項退修與 `bc56991` 的筆記差異。複審前後的入帳雜湊均為 `5cff1ce900a711617727d14d40a9ae8cb341f1d11dee12022941db8ed9a95766`。未修改檔案。[前次退修報告](/C:/temp/ai-inbox-source-fixes-20261205/reviews/reports/2026-11-26-anthropic-small-business-cowork-trust-center/2026-11-29-02-review-codex.md)

## 1. 原始資料讀完度（`source`）

不在本次範圍。沿用作者的 `partial`。

## 2. 事實查核（`facts`）

- **工作流與整合數量**：2026-09-15 官方公告確認有 43 個工作流、27 項新增整合。37 個合作連接器是週報功能可用的清單。現稿已區分三個數字。[官方公告](https://claude.com/resources/articles/claude-for-small-business-launches-new-workflows-integrations-and-training-programs)
- **人工核准**：官方確認預設在發送、發文或付款前等待核准。使用者可調整核准頻率，也可授權潛客回覆工作流自行執行。現稿已把強制人工核准標為本專案建議。[官方公告](https://claude.com/resources/articles/claude-for-small-business-launches-new-workflows-integrations-and-training-programs)、[產品說明](https://claude.com/solutions/small-business)
- **ISO 42001 與合規分類**：年度第三方監督稽核適用於 AI 管理系統認證。現稿已把自願性的負責任擴展政策（RSP）分開，也已移除錯誤的六項計數，並按報告、認證、適用條件與授權分列。[官方 FAQ](https://trust.anthropic.com/faq?s=x9fqw5wvl0m3xrqey5u6wx)、[Trust Center 合規矩陣](https://trust.anthropic.com/)
- **本次修訂的資料保留與合約資格**：商業聊天通常從使用者刪除起算 30 天，標準 API 通常從收到輸入或產生輸出起算 30 天，兩者各有例外。現稿已補上符合資格的 Microsoft Foundry API，以及符合資格的 Enterprise 組織套用 HIPAA 設定後，本機 Claude Code 與 Cowork 即使未啟用零資料保留也可納入商業夥伴協議（BAA）。[資料保留政策](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)、[BAA 資格表](https://privacy.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers)、[本機功能發布說明](https://claude.com/changelog/hipaa-claude-code-cowork-local)

## 3. 證據分級（`evidence`）

上述產品數字、核准行為及合規條件均有官方一手資料。強制人工核准屬專案建議。核對的段落未把二手轉述或推算寫成官方結論。

## 4. 任務影響（`task_impact`）

`T-20261126-01` 是本篇唯一待辦，仍未勾選。已檢查目標檔，尚無此次待補的漏洞與 BAA 條件，因此沒有已完成產出受影響。整合者可按指定雜湊入帳。日後撰寫指引時，可把使用 Console API 金鑰的 Claude Code 所需的零資料保留條件，以及經 Foundry 執行 Claude Code 的排除條件分列，避免與 Foundry API 的資格混淆。[Windows 安全指引](/C:/temp/ai-inbox-source-fixes-20261205/docs/claude-security-guidance-windows-setup.md)、[BAA 資格表](https://privacy.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers)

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
