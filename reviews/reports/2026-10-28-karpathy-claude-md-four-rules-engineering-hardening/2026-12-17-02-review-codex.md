# 獨立審查報告：2026-10-28-karpathy-claude-md-four-rules-engineering-hardening

- reviewer: codex/gpt-6.1-sol@01a2822e-4d94-7690-95c8-28347b0d63b5
- content_sha256: 150cc88c39c4a62cfed8dba72d34cbe6cf267a43006b0e49fea6e11deb28c7f6
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2822e-4d94-7690-95c8-28347b0d63b5

---
結論：`pass`。前次四項退修均已修正，未發現仍需退修的問題。依入帳程式計算的內容雜湊符合指定值；全程未修改檔案。

1. **原始資料讀完度**

   不在本次範圍。未檢視 Threads 圖片及留言；`source_review` 保留作者聲明 `full`，不代表本次重新確認讀完度。

2. **事實查核**

   - AST（程式語法結構）檢查器已明標「尚未實作」，符合[規格第 3 節](docs/karpathy-rules-mechanical-hardening-spec.md)。
   - 8KB 工具已正確說明檢查範圍、可設定門檻，以及預設警告、加 `--strict` 才將警告視為失敗的行為，符合[原始碼](tools/audit_skills_context_budget.py)。
   - 輕微問題：第四原則仍稱 `Goal-Driven Verification`，原專案名稱為 `Goal-Driven Execution`。依前次分級，不列退修。[固定版本原文](https://raw.githubusercontent.com/multica-ai/andrej-karpathy-skills/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)

3. **證據分級**

   - 50K／100K token 已明標「未驗證」，不再當成確定的遺忘門檻。
   - 已移除機械檢查永不失效的保證，補上接入條件、涵蓋範圍及通過不代表修改正確的限制，符合[工具原始碼](tools/audit_surgical_diff.py)與[規格第 4.3 節](docs/karpathy-rules-mechanical-hardening-spec.md)。
   - Threads 引述仍屬二手資料；本次未重新查核其內容。

4. **已完成任務產出**

   - `T-20261028-01`：[規格](docs/karpathy-rules-mechanical-hardening-spec.md)與修訂後筆記對上述四項問題已一致；完成紀錄的數字標註也已與正文一致。
   - `T-20261028-02`：已讀[工具](tools/audit_surgical_diff.py)與[測試檔](tests/test_audit_surgical_diff.py)，未發現上述錯誤前提延伸至產出。本次未重跑測試。
   - `T-20261028-03`：[範本](templates/karpathy-hardened-agents-md.md)明示規則不是保證，並保留未接入檢查時的限制，無須因本次退修另改產出。

本次複審通過，可由整合者入帳；原則名稱可順手修正。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
