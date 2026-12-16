# 獨立審查報告：2026-11-07-rohitg00-ai-engineering-from-scratch-curriculum-evaluation

- reviewer: codex/gpt-6.1-sol@01a28065-70b9-7701-b98b-6f48a7ad9dbb
- content_sha256: 114adf11f63956d3a279c38d921c42faf3dce874b067c51692732eb9e3cf1c42
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28065-70b9-7701-b98b-6f48a7ad9dbb

---
結論：`changes_requested`，有 2 項會影響使用決策或實作的錯誤。全程未修改檔案。

已用 repo 的內容雜湊算法確認，筆記與指定雜湊一致；審查結束時仍一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言。`source_review` 依要求保留作者聲明 `full`，不代表本次重新驗證。

2. **事實查核：2 項 Blocking**

   - **Token 計算前提錯誤。**筆記把上游 Trace 專案描述成扣除父子重複 Token；但上游規格明定 Token 是各 Span 自身用量，參考實作直接加總，只有時間才扣除子區間聯集。這項差異已影響完成的工具。[專案規格](https://raw.githubusercontent.com/rohitg00/ai-engineering-from-scratch/main/projects/agent-trace-debugger/project.json)、[參考實作](https://raw.githubusercontent.com/rohitg00/ai-engineering-from-scratch/main/projects/agent-trace-debugger/solution/main.ts)

   - **安裝行為描述錯誤。**筆記稱安裝指令必然一次裝入全部技能；官方工具提供互動選擇、指定單一技能與專案安裝，全部安裝另有選項。因此「必然塞入全部、影響每次對話」不能當成不安裝的既定前提。[官方說明](https://github.com/vercel-labs/skills)、[安裝選項](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

   其餘主要結構可對上：20 階段、542 課、MIT、六冊分組，以及繁中 `site: true`、未啟用 `ci`。[官方教材](https://github.com/rohitg00/ai-engineering-from-scratch)、[六冊配置](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/book)、[語系設定](https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/languages.json)

   限制：歷史精確星數、當時 18 個技能的完整清單及部分版本檔案未能獨立核實，不因此判錯。

3. **證據分級**

   - 一手確認：上述教材結構、語系設定、Token 規格與安裝選項。
   - 貢獻者回報：[Issue #585](https://github.com/rohitg00/ai-engineering-from-scratch/issues/585) 確實列有課文錯誤，但 Issue 尚未關閉不能證明每項目前都未修。建議寫成「貢獻者回報多項問題，修復狀態需逐項核對」；這屬 Minor。
   - 推算／未查證：啟動描述空間的實際成本、歷史星數。筆記已把部分成本推論標出，仍應修正前述「全部安裝」的錯誤前提。
   - 繁中翻譯 PR 自述為 AI 翻譯與獨立 AI 審查，筆記有保留此來源性質。[PR #564](https://github.com/rohitg00/ai-engineering-from-scratch/pull/564)

4. **已完成任務產出**

   唯一任務 `T-20261107-01` 已完成，工具及測試已搬至 `agent-safety-checks`；兩檔均已讀取。

   [工具第 319 行](/C:/GitHub/agent-safety-checks/tools/verify_tool_call_firewall.py:319) 用數值大小推測父層是否含子層 Token，與上游資料定義不同。唯讀最小案例實測：

   ```text
   各 Span 自身用量：父 100、子 40
   正確合計：140
   本機工具：100
   ```

   [既有測試第 160 行](/C:/GitHub/agent-safety-checks/tests/test_verify_tool_call_firewall.py:160) 只涵蓋父層包含子層的資料，未涵蓋上游的自身用量語意。下一步由整合者修正筆記，明確區分兩種 Token 格式，再補對應測試；本次只回報。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2 節將 agent-trace-debugger 描述為會扣除父子重複計算的 Token，第 4 節據此要求實作 Token 去重。",
      "problem": "上游明定 Token 為各 Span 自身用量，參考實作直接加總；扣除子 Span 的操作適用於時間。筆記混淆兩者，已導致本機工具對此語意的資料少算。",
      "evidence": "https://raw.githubusercontent.com/rohitg00/ai-engineering-from-scratch/main/projects/agent-trace-debugger/project.json ; https://raw.githubusercontent.com/rohitg00/ai-engineering-from-scratch/main/projects/agent-trace-debugger/solution/main.ts ; C:/GitHub/agent-safety-checks/tools/verify_tool_call_firewall.py:319",
      "fix": "修正上游功能描述；明確區分自身用量與包含子層的累計用量，不以數值大小自動猜測。同步檢討已完成工具及測試。"
    },
    {
      "kind": "fact",
      "claim": "第 1、3 節稱安裝指令會一次裝入全部 18 個技能，佔用每個 session 的啟動描述空間。",
      "problem": "官方安裝工具提供互動選擇、指定技能及專案安裝；全部安裝另有選項。把全部安裝及跨對話影響視為必然行為，會誤導技能採用決策。",
      "evidence": "https://github.com/vercel-labs/skills ; https://github.com/vercel-labs/skills/blob/main/docs/commands.md",
      "fix": "改寫為依實際選取技能、安裝範圍與主機載入方式評估成本；保留不預裝的偏好，但移除必然全部安裝的理由。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261107-01",
      "file": "C:/GitHub/agent-safety-checks/tools/verify_tool_call_firewall.py",
      "issue": "analyze_trace_spans 第 319–322 行依數值大小決定是否扣除子層 Token；對父自身 100、子自身 40 的輸入，實測回傳 100，正確合計應為 140。"
    },
    {
      "task": "T-20261107-01",
      "file": "C:/GitHub/agent-safety-checks/tests/test_verify_tool_call_firewall.py",
      "issue": "第 160 行起的測試以父層包含子層 Token 為前提，未涵蓋上游各 Span 自身用量的資料語意。"
    }
  ]
}
```
