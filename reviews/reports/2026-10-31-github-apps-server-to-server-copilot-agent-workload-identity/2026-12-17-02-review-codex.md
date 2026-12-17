# 獨立審查報告：2026-10-31-github-apps-server-to-server-copilot-agent-workload-identity

- reviewer: codex/gpt-6.1-sol@01a28233-d4b7-7083-b523-08e2000d8126
- content_sha256: 38b4ae06519470b15bbb17aa90a2956eeb58fd7cb539d78be042d9d64825d75b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28233-d4b7-7083-b523-08e2000d8126

---
結論：`pass`。前次三項退修均已修正；兩份任務產出的既有問題仍保留，列於 `task_impact`，不計入更正數。本次只複審退修項目與修改處，未修改檔案。

依 repo 算法重算內容雜湊，與派工值 `38b4ae06519470b15bbb17aa90a2956eeb58fd7cb539d78be042d9d64825d75b` 一致。

1. **原始資料讀完度：不在本次範圍。** 未讀 Threads 圖片及留言；沿用作者聲明 `full`，不代表本次重新確認。

2. **事實查核：前次兩項已修正。**
   - 第 2.1 節已將 `app_client_id` 用量歸屬改為查詢 AI usage CSV，符合[官方管理文件](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-app-copilot-access)。
   - 第 1、2.2 節已區分 PAT 類型，並說明外洩影響受實際授權限制，符合[官方 PAT 文件](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)。

3. **證據分級：前次認證指示已修正。**
   - `T-20261031-25` 已要求透過 `gitHubToken`／`github_token` 明確傳入權杖，並分開說明既有 runtime 的環境變數設定，符合[官方 SDK 文件](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/server-to-server-tokens)，屬一手確認。
   - 社群留言仍屬二手轉述；已無法核對的留言維持未查證，工程防線屬設計建議。

4. **任務產出影響：兩項前次問題尚未修正。**
   - `T-20261031-25`：已讀指南；第 7 節仍將非組織 repo 列為選用情境，缺少另設組織安裝的必要條件。
   - `T-20261031-27`：已讀範本；第 3.2 節仍推薦非組織 repo，卻以 `github.repository_owner` 查組織安裝。個人 repo 無法照此配置。官方要求 Copilot 權杖來自[組織安裝](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/server-to-server-tokens)。
   - `T-20261031-26`：標示不做，無完成產出需查。

下一步由整合者修正兩份產出的適用情境；本次筆記退修項目可放行。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": [
    {
      "task": "T-20261031-25",
      "file": "docs/github-apps-s2s-copilot-workload-identity-guide.md",
      "issue": "第 7 節仍將非組織 repo 列為 App 認證選用情境，未交代 Copilot 權杖必須另有組織安裝。應限定組織 repo，或補齊組織安裝與目標 repo 寫入認證的分開配置。"
    },
    {
      "task": "T-20261031-27",
      "file": "templates/github-app-s2s-agent-workflow.md",
      "issue": "第 3.2 節仍推薦非組織 repo，卻將 APP_ORG 設為 github.repository_owner。個人 repo 的 owner 不是組織，無法依此查組織安裝；應限定組織 repo，或分開配置組織安裝及 repo 寫入認證。"
    }
  ]
}
```
