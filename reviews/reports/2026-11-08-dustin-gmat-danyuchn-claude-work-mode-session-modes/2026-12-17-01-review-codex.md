# 獨立審查報告：2026-11-08-dustin-gmat-danyuchn-claude-work-mode-session-modes

- reviewer: codex/gpt-6.1-sol@01a28008-a692-7ab3-b17d-ec5c27967eff
- content_sha256: 0bd484033a5ca316b0a00492b8f8e13c1d6332fda781f3c7d56569664a9f1e4f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28008-a692-7ab3-b17d-ec5c27967eff

---
結論：`changes_requested`，共 2 項 Blocking 問題。審查前後的內容雜湊均與指定值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片、影片或留言。`source_review` 依要求保留作者聲明 `full`，不代表本次重新確認；圖片數填 0、留言數填 -1。

2. **事實查核：完成，需更正 2 項**

   專案名稱、MIT 授權、模式可疊加、20,000 字元預設門檻、額度表設定與 gates 所需工具，均有[官方文件](https://github.com/danyuchn/claude-work-mode/blob/main/README.zh-TW.md)支持。

   **Blocking 1：第 3.1 節把減少重複注入寫成「零 Token 膨脹」。**  
   `takePending` 清除的是待送文字，沒有把已送內容從對話歷史移除。因此不能推導出後續沒有上下文成本或計費。現行程式另有定期提醒。應改成「避免每回合重複追加完整規則」，實際節省需量測。[tempo.ts](https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode/hooks/tempo.ts)；[Anthropic 計價文件](https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching)也明列快取讀取仍計費，但 API 費率不能直接換算訂閱週額度。

   **Blocking 2：第 2、4 節混淆提示規則與安全強制攔截。**  
   金流、不可復原刪除、對外操作列入待決清單，是 `autonomousText` 給模型的指示。內附 gates 檢查摘要文件、Git 操作及回覆格式，沒有通用攔截上述高風險操作。官方還要求真正硬停另行保留確認，不能據此宣稱已具完整安全保證。[模式文字](https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode/hooks/tempo.ts)；[閘門註冊](https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode-gates/hooks/hooks.json)；[安全邊界註解](https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode-gates/hooks/lib/tempo-auto.sh)。

3. **證據分級：完成**

   - **一手來源已確認**：上述程式機制、設定與授權。
   - **二手來源**：筆記轉述的作者成效百分比；已註明沒有量測方法，本次不另退修。
   - **推算／未查證**：零成本、模型一定自行修正，以及完整安全保證；其中影響核心架構判斷的兩項列入 findings。
   - Meta AI 回覆已明寫不能當一手證據；本次技術判斷另以原始碼核對。

4. **任務與產出影響：完成**

   本篇為 `archived`，沒有任務 ID，也沒有已完成任務產出需開啟查核。[全庫索引](docs/ARCHIVE_INDEX.md)同樣記為 0／0，`task_impact` 為空。下一步由整合者修正文案，再針對兩項改動複審。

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
      "claim": "第 3.1 節將單次注入描述為零 Token 膨脹，並以每輪計費作為比較前提。",
      "problem": "takePending 只清空待送佇列，不會移除對話歷史中的規則。避免重複追加不能推導出零上下文成本或零計費；現行版本另有定期提醒。",
      "evidence": "https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode/hooks/tempo.ts ; https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching",
      "fix": "改為避免每回合重複追加完整規則；區分注入次數、歷史上下文及快取計費，實際節省標為未量測。若描述歷史版本，補固定 commit。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節以硬閘門安全網描述高風險操作，第 4 節據此認定嚴格區分並保證安全透明。",
      "problem": "高風險操作列入待決清單是模型提示規則。內附閘門沒有通用攔截金流、不可復原刪除或對外操作；原始碼明示真正硬停不可使用 ask 轉 deny 的輔助機制。",
      "evidence": "https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode/hooks/tempo.ts ; https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode-gates/hooks/hooks.json ; https://github.com/danyuchn/claude-work-mode/blob/main/plugins/work-mode-gates/hooks/lib/tempo-auto.sh",
      "fix": "分開說明模型提示、選裝閘門與外部權限確認；刪除完整安全保證，明寫高風險操作仍需獨立權限與確認機制。"
    }
  ],
  "task_impact": []
}
```
