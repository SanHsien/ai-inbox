# 獨立審查報告：2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts

- reviewer: codex/gpt-6.1-sol@01a2363d-424b-76f2-81c0-c3e2dd05c2c4
- content_sha256: b62ef36dacc37379737d9cf88eb157aa32efe852767eb6e1fe6fcf7e537677c5
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-02
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2363d-424b-76f2-81c0-c3e2dd05c2c4

---
結論：`pass`，更正 0 處；僅涵蓋 `facts`、`evidence`、`task_impact`。原始來源完整度未審完，須另派補審。未修改任何檔案，內容雜湊與指定值一致。

1. **原始資料讀完度（source）**

   [數位時代原文](https://www.bnext.com.tw/article/93067/claude-17-advanced-tips-memory-projects-prompts)無法開啟，備援讀取也受限。未看到作者圖片，留言計數及留言內容均無法核對。

   依本次規則，移除 `source` 範圍，不列為更正；保留作者的 `full`，不代表本次確認。實際看過圖片 0 張、留言 0 則。

2. **事實查核（facts）**

   未發現需更正的主張：

   - 官方研究支持 Opus 5.5 得分由 `0.655` 升至 `0.838`；相對提升約 `27.94%`。筆記已限定為 Managed Agents 的 CL-Bench 資料庫任務，未外推一般聊天效果。寶可夢的檔案數、徽章數、單次取樣及 Opus 5.5 通關紀錄亦相符，筆記已明確排除檔案數的因果推論。[官方研究](https://www.anthropic.com/research/components-of-agent-memory)
   - Project 關閉 `Use account memory` 的隔離方式，以及 Google Workspace 側邊欄的測試版與方案限制，均有官方依據。[記憶文件](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)、[Workspace 文件](https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides)
   - 新整合介面的分支限制、特定安全檢查觸發模型切換，以及 Word／Excel／PDF 檔案生成，均可找到官方說明。[介面限制](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude?curius=1426)、[模型切換](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-5-or-opus-5-5)、[檔案生成](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
   - 回饋相關完整對話最長保留 5 年、可能用於訓練及使用前脫鉤身分，與商業方案官方條款相符；筆記也提醒個人方案另查。[隱私條款](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)

3. **證據分級（evidence）**

   分級適當，未發現把個人經驗升格為官方實證：

   - **一手確認**：研究數據、功能限制、隱私條款及防幻覺指引。
   - **二手轉述**：105→26 條記憶收斂、10 行摘要、反向提問、多樣性提示與清空自訂指令。
   - **未查證／待測**：上述建議的本機效果、編輯原提問與後續糾正的效果差異，以及 Hassid 個案是否由官方安全降級機制引起。

   筆記未宣稱提示技巧能完全消除幻覺，符合[官方指引](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)。Hassid 相關轉述的原文忠實度仍留待 `source` 補審。

4. **任務影響（task_impact）**

   `T-20261122-02` 已標「不做」，併入尚未完成的 `T-20261128-04`，本篇沒有已完成任務。

   另已讀取既有產出 `docs/agent-memory-and-prompting-best-practices.md`；與本次核對主張相關的段落保留案例、介面及待測限制，未發現由本次錯誤前提造成的影響。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
