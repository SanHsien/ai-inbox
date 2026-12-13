# 獨立審查報告：2026-11-19-elementalsouls-claude-bughunter-eval

- reviewer: codex/gpt-6.1-sol@01a26ec2-0b15-7ac0-a17f-1145c4e25a69
- content_sha256: b8415acd03834136ded49a2185943e2091459c6142a2fa3ff802a3d01dc12e5d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a26ec2-0b15-7ac0-a17f-1145c4e25a69

---
結論：`changes_requested`，1 項阻擋問題：授權描述漏掉技能與文件的 CC BY 4.0，會影響後續抽取清單的使用前提。

分析內容雜湊與派工值一致；審查期間未變動，未修改任何檔案。

### 1. 原始資料讀完度

不在本次範圍。未重新讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

### 2. 事實查核

以筆記指定的 `0e70a021e59d6875004e7a563f8511aca2ba3bc1` 為準：

- 官方 README 記載 83 個技能、24 類、企業平台攻防與七題驗證門檻，支持筆記後補的技能數修正。[固定版本 README](https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/0e70a021e59d6875004e7a563f8511aca2ba3bc1/README.md)
- 引擎確實使用 `--permission-mode bypassPermissions`；Windows 安裝程式預設寫入 PowerShell 啟動設定，支持不安裝的判斷。[引擎原始碼](https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/0e70a021e59d6875004e7a563f8511aca2ba3bc1/engine/agent.py)、[安裝原始碼](https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/0e70a021e59d6875004e7a563f8511aca2ba3bc1/scripts/install.ps1)
- **阻擋：授權描述不完整。** 筆記僅標示 MIT；官方授權說明區分程式碼 MIT、文件與技能內容 CC BY 4.0。固定版本也有獨立內容授權檔。這正是預計借用的資產，應補上授權區分。[官方 NOTICE](https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/main/NOTICE)、[固定版本 LICENSE-CONTENT](https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/0e70a021e59d6875004e7a563f8511aca2ba3bc1/LICENSE-CONTENT)

### 3. 證據分級

- **一手來源已確認**：專案身分、README 所列功能、上述程式碼行為與授權區分。
- **二手來源**：歷史 Trending 排名、當日星數與增量來自貼文及圖卡；本次未獨立確認。
- **推算／未查證**：681 是專案自行宣稱的整理規模，未逐條核算。筆記已明寫未查證，不另列阻擋；建議前段統一寫成「專案宣稱」。

### 4. 已完成任務的產出檔

已檢查 `T-20261119-01` 的 [安全審查報告](docs/claude-bughunter-security-audit.md)。

報告已正確區分兩種授權，並要求借用時註明來源；不受筆記的授權漏寫影響。其不安裝結論也有上述原始碼支持。歷史掃描數字未重新執行驗證，本次不補證完成紀錄。

下一步由整合者補正筆記授權描述，再針對該處複審。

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
      "claim": "官方 GitHub 條目僅標示 MIT License",
      "problem": "未區分程式碼與技能、文件的授權，會誤導後續抽取純文字清單的使用前提。",
      "evidence": "https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/main/NOTICE ; https://raw.githubusercontent.com/elementalsouls/Claude-BugHunter/0e70a021e59d6875004e7a563f8511aca2ba3bc1/LICENSE-CONTENT ; docs/claude-bughunter-security-audit.md 第1、4節",
      "fix": "改為程式碼採 MIT，文件與技能內容採 CC BY 4.0；借用內容時保留來源、授權及修改標示。"
    }
  ],
  "task_impact": []
}
```
