# 獨立審查報告：2026-10-26-github-trending-agent-skills-benchmark

- reviewer: codex/gpt-6.1-sol@01a280f5-73ab-7a71-b60f-817a5eb327dd
- content_sha256: 02de2ff5bb140f6385d389fe1e498a4ee0ae67e0b73fc86e5b015a3ae56926a4
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280f5-73ab-7a71-b60f-817a5eb327dd

---
結論：`changes_requested`，共 3 項核心更正。全程唯讀，未修改檔案；依 repo 的內容雜湊算法核對，結果與指定值一致。

1. **原始資料讀完度**

   不在本次範圍。未重讀 Threads 圖片與留言；`source_review` 沿用作者聲明 `full`，不代表本次重新確認。

2. **事實查核**

   - **Skill 不保證確定執行。** 第 1.1 節把技能目錄描述成能強制 Agent 遵守流程。官方規格定義的是指令與資源格式；腳本可選，仍須由 Agent 選取並執行。應改成提供可重用流程，執行結果須另行驗證。[開放標準](https://agentskills.io/specification)
   - **React 技能的功能認錯。** 第 2.1 節把 `vercel-react-best-practices` 寫成整合 Playwright、能操作網頁驗證渲染。官方技能提供 React／Next.js 效能規則，沒有這套瀏覽器測試流程。應將 Playwright 列為另外搭配的工具，刪除品質保證。[官方技能原文](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md)
   - **啟動成本與退化效果缺乏依據。** 第 2.2 節不能由數十個技能直接推出上萬 tokens，也不能無實驗就斷言遵從度顯著下降。官方模型區分：

     ```text
     啟動 -> 中繼資料，約 100 tokens／技能
     觸發 -> 技能本文
     需要 -> 附屬資源
     ```

     應依實際中繼資料估算，將注意力與衝突效果標為待驗證風險。[官方載入模型](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work)

3. **證據分級**

   - **一手已確認**：四個 repo 的身分與 MIT 授權；`grill-me`、`grill-with-docs` 是不同技能，後者另外呼叫文件建模技能。[grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md)、[grill-with-docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md)
   - **二手轉述**：週報記憶、尾牙提問及網友使用心得，筆記已有歸屬作者／留言者；本次未重現。
   - **推算／未查證**：歷史星數未取得當日快照；效能改善與退化沒有對照實驗。8 KiB 是本庫政策，不是官方上限。上述三項核心問題列入 findings；其餘不因本次無法重查而退修。

4. **已完成任務產出**

   四項均已開啟檢視：

   - `T-20261026-17`：規範第 2、10 節已澄清成本及實驗限制，但第 8 節仍建議常駐超標時搬到第 3 層。第 3 層仍是可發現的個人技能庫，僅延後本文載入不會消除中繼資料成本，須修正。
   - `T-20261026-18`：工具與測試已區分常駐中繼資料及觸發本文，未見沿用上述錯誤前提。
   - `T-20261026-19`：範本將 8 KiB 標為本庫政策，未見沿用上述錯誤前提。
   - `T-20261026-36`：規範第 11、12 節已區分實際四包與原分類，亦標明未重現作者實測，未見新增的受影響項目。

下一步由整合者修正筆記三處及規範第 8 節，再只核對修訂差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1.1 節將 Skill 描述為能強制 Agent 確定執行流程。",
      "problem": "技能標準定義指令與資源格式，腳本為選用項目，沒有提供模型必定遵循流程的執行保證。",
      "evidence": "https://agentskills.io/specification",
      "fix": "改為技能提供可重用指令及選用腳本；是否遵循及結果是否正確，須由執行環境與驗證確認。"
    },
    {
      "kind": "fact",
      "claim": "第 2.1 節將 vercel-react-best-practices 描述為整合 Playwright 並能操作網頁驗證渲染。",
      "problem": "官方技能內容是 React 與 Next.js 效能規則，並未提供所述的瀏覽器端對端測試流程，也不能保證程式碼品質。",
      "evidence": "https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md",
      "fix": "保留效能規則功能，將 Playwright 改列為可另行搭配的驗證工具，刪除品質保證。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.2 節由數十個技能推導啟動即消耗上萬 tokens，並斷言遵從度顯著下降。",
      "problem": "官方模型約為每技能 100 tokens 的中繼資料成本，本文在觸發後載入；筆記沒有支持該數量與退化效果的量測。產出規範第 2、10 節也已明確指出限制。",
      "evidence": "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work ; docs/agent-skills-curation-and-context-budget-spec.md:39 ; docs/agent-skills-curation-and-context-budget-spec.md:214",
      "fix": "分開說明中繼資料、觸發本文與資源成本；數字依實際內容估算，遵從度與衝突效果改標為尚未量測的風險。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261026-17",
      "file": "docs/agent-skills-curation-and-context-budget-spec.md",
      "issue": "第 8 節第 195 行將搬到第 3 層列為降低常駐總量的方法，但第 4 節的第 3 層仍是可發現的個人技能庫；只延後本文載入不會移除中繼資料成本。應要求縮短描述、限制發現範圍或停用後重新估算。"
    }
  ]
}
```
