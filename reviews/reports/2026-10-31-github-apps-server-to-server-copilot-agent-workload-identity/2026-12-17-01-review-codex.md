# 獨立審查報告：2026-10-31-github-apps-server-to-server-copilot-agent-workload-identity

- reviewer: codex/gpt-6.1-sol@01a280d3-ddf1-7e83-aed5-b626e29dbd91
- content_sha256: 36939e0a904f66f228bb397721ffd42dc3508c50bafe95f9b003dd5c853747db
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280d3-ddf1-7e83-aed5-b626e29dbd91

---
結論：`changes_requested`，3 處 blocking 更正；另有 2 份任務產出需修正選用情境。未修改任何檔案。依 repo 的內容雜湊算法重算，與派工雜湊一致。

1. **原始資料讀完度：不在本次範圍。** 未讀 Threads 圖片與留言；沿用作者聲明 `full`，不代表本次重新確認。

2. **事實查核：核心發布資訊成立，但有兩項錯誤。**
   
   官方確認 2026-10-27 公開預覽、組織安裝 App、唯讀 Copilot Requests 權限與組織計費；安裝權杖有效一小時。[官方公告](https://github.blog/changelog/2026-10-27-github-copilot-supports-server-to-server-authentication/)、[權杖文件](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app)

   - 第 2.1 節把 `app_client_id` 放在 Audit Log；官方指定的用量歸屬查詢方式是 AI usage CSV。這會誤導稽核實作。[管理文件](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-app-copilot-access)
   - 第 1 節與比較表把 PAT 概括為全庫讀寫、外洩即取得使用者全部權限；fine-grained PAT 可限制儲存庫及權限，classic PAT 也受授權 scope 限制。應區分權杖類型與實際授權。[PAT 文件](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)

3. **證據分級：仍有一處實作指示未同步。**
   
   官方資訊屬一手確認；社群留言屬二手轉述，已失聯的留言不能當作已查證證據；夜間維護流程屬作者的工程建議。

   `T-20261031-25` 仍把環境變數注入與 `useLoggedInUser: false` 並列。官方明確指出此設定會停用環境變數憑證探測，須透過 `gitHubToken`／`github_token` 傳入；既有 runtime 才使用另一種環境變數配置。[SDK 認證文件](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/server-to-server-tokens)

4. **任務產出影響：已讀兩份完成產出。**
   
   - `T-20261031-25`：指南已正確處理 SDK 傳權杖與 CSV 歸屬；但第 7 節仍把非組織 repo 列為 App 選用情境，未交代必須另有組織安裝。
   - `T-20261031-27`：範本第 3.2 節同樣推薦非組織 repo，卻把 `github.repository_owner` 當作組織查安裝；個人 repo 會拿個人帳號查組織安裝，無法照此使用。應限定組織 repo，或明確分開組織安裝與 repo 寫入認證。[官方適用流程](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/server-to-server-tokens)
   - `T-20261031-26`：標示不做，沒有完成產出需查。

下一步由整合者修筆記與上述產出，再針對改動複審。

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
      "claim": "第 2.1 節時序圖將 app_client_id 歸於 Audit Log。",
      "problem": "官方指定以 AI usage CSV 的 app_client_id 識別 App 用量；圖中指示會誤導稽核實作，也與筆記比較表矛盾。",
      "evidence": "https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-app-copilot-access",
      "fix": "改為從 AI usage CSV 識別 App 用量；不要把用量歸屬欄位寫成 Audit Log 欄位。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節與第 2.2 節把 PAT 描述成全庫讀寫，外洩即取得使用者全部 GitHub 權限。",
      "problem": "忽略 fine-grained PAT 可限制儲存庫及細粒度權限；classic PAT 也受實際授權 scope 限制。這扭曲了最小權限比較的核心前提。",
      "evidence": "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens",
      "fix": "區分 classic 與 fine-grained PAT；說明外洩影響取決於實際授權，App 的主要差異另包括工作負載身分與組織用量歸屬。"
    },
    {
      "kind": "fact",
      "claim": "T-20261031-25 的具體做法仍將 useLoggedInUser: false 與 COPILOT_GITHUB_TOKEN 環境變數注入並列。",
      "problem": "此設定會停用自動憑證探測，包括環境變數權杖；照任務描述建立子 runtime 可能無法認證。",
      "evidence": "https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/server-to-server-tokens",
      "fix": "同步任務描述，要求以 gitHubToken 或 github_token 明確傳入；另行說明既有 runtime 的環境變數配置。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261031-25",
      "file": "docs/github-apps-s2s-copilot-workload-identity-guide.md",
      "issue": "第 7 節選用路線把非組織 repo 列為適用情境，卻未說明 Copilot 權杖仍須來自組織安裝；須限定情境或補齊分開配置。"
    },
    {
      "task": "T-20261031-27",
      "file": "templates/github-app-s2s-agent-workflow.md",
      "issue": "第 3.2 節推薦非組織 repo，片段卻將 APP_ORG 設為 github.repository_owner。個人 repo 的 owner 不是組織，不能依該值查組織安裝；須限定組織 repo，或分開組織安裝與 repo 寫入認證。"
    }
  ]
}
```
