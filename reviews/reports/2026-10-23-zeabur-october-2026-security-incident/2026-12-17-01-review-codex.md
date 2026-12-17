# 獨立審查報告：2026-10-23-zeabur-october-2026-security-incident

- reviewer: codex/gpt-6.1-sol@01a28155-7505-70f1-8158-65732651fa2b
- content_sha256: 6dc3a87bacde0162c45395cb2d823c7535bdc55a0fecfe3c07717e9d45ad03bf
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28155-7505-70f1-8158-65732651fa2b

---
結論：**pass**。未發現筆記核心事實的 blocking 錯誤；已完成任務有一項驗收證據缺口，另列 `task_impact`，不計入更正數。全程未修改檔案。

內容雜湊已依 repo 的 `content_hash()` 核對，與指定值一致。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不表示本次重新確認讀完度。

2. **事實查核：通過。**  
   官方報告支持兩路入侵、明文長效憑證、9 區叢集、865 個資料庫執行紀錄、101 台／92 位使用者、50 台植入 SSH 金鑰，以及環境變數、帳號與權杖數量。日期、作者、GitHub App 檢查時窗及 Bedrock 呼叫失敗也相符。[官方初步報告](https://dash-new.zeabur.com/zh-TW/blogs/october-2026-security-incident)  
   停運及 12 月起分階段停止服務，有[官方遷移公告](https://zeabur.com/en-US/blogs/migration-refunds-and-security-claims)支持。

3. **證據分級：通過，兩項 minor。**

   - 官方調查屬一手來源；留言批評與盜刷回報已標為使用者說法，沒有當成付款資料外洩的證明。
   - 初始憑證來源與八月事件的關聯已保留不確定性。
   - 攻擊圖中的舊備份存取、舊 GCP 金鑰取得 root 密碼，可補上「研判」，與官方分級一致。
   - 第 0 段所述付款卡檢查缺項已過時：目前 `templates/platform-breach-response.md` 已補入，屬小幅同步問題。

4. **已完成任務的產出檔：全部讀取。**

   - **T-20261023-05**：`docs/zeabur-incident-credential-audit.md` 未提供 DoD 要求的登入控制台確認時間。本機掃描只能支持未找到使用跡象；`gh auth status` 也不能證明沒有 GitHub App 授權。摘要中排除異常 clone 的結論，未附對應稽核證據。GitHub 提供獨立的 [App 授權檢查](https://docs.github.com/en/apps/using-github-apps/reviewing-and-revoking-authorization-of-github-apps)，clone 則應查[適用的稽核紀錄](https://docs.github.com/en/code-security/reference/security-incident-response/investigation-areas)。交由整合者補證或限縮結論，本次不判定實際有使用或遭入侵。
   - **T-20261023-06**：已讀應變範本；五段齊全，付款卡提醒明確標為預防措施，未發現錯誤事件前提。
   - **T-20261025-03**：已讀驗證器與測試；它們檢查文件結構，不能證明帳號未使用或憑證安全。本次未執行測試，也未發現它們改寫事件事實。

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
      "task": "T-20261023-05",
      "file": "docs/zeabur-incident-credential-audit.md",
      "issue": "缺少 DoD 要求的登入控制台確認時間；本機掃描、gh auth status 與使用者事件清單不足以支持從未使用 Zeabur、沒有 GitHub App 授權及排除異常 clone 的結論。請補對應證據，或限縮為未找到使用跡象與無法確認。"
    }
  ]
}
```
