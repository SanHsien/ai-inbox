# 獨立審查報告：2026-11-01-vercel-labs-agent-desktop-accessibility-tree-computer-use

- reviewer: codex/gpt-6.1-sol@01a28079-25fe-7f42-b337-b68c89320b26
- content_sha256: 42583ddd240258708d9b75cd02f32d33641169f1045f6d71058875a978f900b7
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28079-25fe-7f42-b337-b68c89320b26

---
結論：`changes_requested`，有 2 項 blocking 問題。已審完 `facts、evidence、task_impact`，未修改檔案。審查前後依 repo 算法計算的內容雜湊均符合指定值。

### 1. 原始資料讀完度

不在本次範圍。未重新檢視社群圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次驗證了讀完度。

### 2. 事實查核

已確認 Rust、三平台無障礙 API、C library、60／56 指令數、命名空間 Ref、預設背景操作與 PowerShell 引號要求符合筆記使用的 [v1.0.2 文件](https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/README.md)。[GitHub API](https://api.github.com/repos/vercel-labs/agent-desktop) 也確認建立日為 2026-02-19。

**Blocking：平台支援狀態寫反。** 第 0 段兩處把 Windows Shell surfaces 說成規劃中；v1.0.2 官方表實際列 macOS 為 Planned、Windows 為 Yes。[Windows 平台文件](https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/skills/agent-desktop-windows/SKILL.md) 也列出已支援的系統介面及限制。這會誤導功能選型，應更正。

Minor：Linux 支援確於 v1.0.0 加入，但 [CHANGELOG](https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/CHANGELOG.md) 標示日期為 2026-10-27；筆記寫 10-28，應標明時區或沿用官方日期。

### 3. 證據分級

**Blocking：撤回的效能數字仍留在架構圖。** 正文已說明缺乏出處，架構圖卻仍把約 1,500 降至約 100 tokens、節省逾 90% 當成確定成果。這是核心成本效益主張，且已流入操作模板。應刪除固定數字，改為依應用與樹大小實測。

其餘分級：

- **一手確認**：上述官方介面、命令及平台能力。
- **二手轉述**：630 ms、83 refs、133～170 ms 等數字已有註明轉介者實測，本次未獨立重現。
- **未查證**：加入 Vercel 的時間、發布當日星數與提交統計，以及 fork 的全部 CI、3,400+ 測試和全域部署成果。指定 fork commit 本次無法讀取，不據此認定筆記錯誤。
- Meta AI 回覆已標示為機器人內容，本次未將它當證據。

### 4. 已完成任務產出

三項任務均已勾選完成，相關檔案已讀：

- **T-20261101-13** — `docs/agent-desktop-computer-use-spec.md`：效能表已撤回固定數字，但開頭仍沿用錯誤的 Windows Planned 說法。第 7 節宣稱完整驗證，也超出下述模擬測試能證明的範圍。
- **T-20261101-14** — `tools/verify_a11y_tree_snapshot.py`、`tests/test_verify_a11y_tree_snapshot.py`：模擬器僅接受三種 delivery、兩種 retry，且把 click、set-value、toggle 的已驗證送達標為 safe。官方合約另有 unknown、delivery_uncertain，並規定已送達結果為 unsafe。此外，實作沒有多視窗歧義攔截分支，13 項測試也沒有對應測試。依據：[JSON 合約](https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/docs/json-output.md)。
- **T-20261101-15** — `templates/agent-desktop-skill-prompt.md`：第 4 節仍宣稱節省 95%，範例仍寫約 40／60 tokens；第 3 節流程也漏處理 retry 為 unknown 的情形，應依官方合約禁止自動重試。

以上產出問題只回報，由整合者修正；不另計入 corrections。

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
      "kind": "evidence",
      "claim": "第 2 節架構圖把約 1500 降至約 100 tokens、節省逾 90% 列為成果。",
      "problem": "正文已撤回這組無來源數字，架構圖仍以確定語氣呈現，並流入已完成模板，會誤導成本評估。",
      "evidence": "notes/2026-11-01-vercel-labs-agent-desktop-accessibility-tree-computer-use.md 第 0 段、第 2 節架構圖及第 2.3 節；templates/agent-desktop-skill-prompt.md 第 4 節；https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/README.md",
      "fix": "刪除圖中的固定 token 數字與節省比例，改寫為可減少截圖輸入、實際成本須依應用與樹大小量測；同步修正模板。"
    },
    {
      "kind": "fact",
      "claim": "第 0 段把 Windows Shell surfaces 列為規劃中。",
      "problem": "v1.0.2 官方支援表列 macOS 為 Planned、Windows 為 Yes；筆記對調平台，影響功能選型。",
      "evidence": "https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/README.md#platform-support；https://raw.githubusercontent.com/vercel-labs/agent-desktop/v1.0.2/skills/agent-desktop-windows/SKILL.md",
      "fix": "更正 Windows 已支援、macOS 當時規劃中，並保留 Windows 各 surface 的限制；圖卡轉述與官方能力分開標示。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261101-13",
      "file": "docs/agent-desktop-computer-use-spec.md",
      "issue": "開頭複查段仍稱 Windows Shell surfaces 為 Planned；第 7 節的完整驗證宣告超出現有模擬測試能證明的範圍。"
    },
    {
      "task": "T-20261101-14",
      "file": "tools/verify_a11y_tree_snapshot.py",
      "issue": "Disposition 缺少官方 unknown、delivery_uncertain 狀態；click、set-value、toggle 將 delivered_verified 配為 safe，與 v1.0.2 合約不符；沒有多視窗歧義攔截實作。"
    },
    {
      "task": "T-20261101-14",
      "file": "tests/test_verify_a11y_tree_snapshot.py",
      "issue": "測試將已驗證送達可安全重試當成預期；13 項測試沒有多視窗歧義攔截案例，不能證明該項覆蓋完成。"
    },
    {
      "task": "T-20261101-15",
      "file": "templates/agent-desktop-skill-prompt.md",
      "issue": "第 4 節仍保留無來源的節省 95% 與約 40／60 tokens；第 3 節重試流程漏處理 unknown，應明確禁止自動重試。"
    }
  ]
}
```
