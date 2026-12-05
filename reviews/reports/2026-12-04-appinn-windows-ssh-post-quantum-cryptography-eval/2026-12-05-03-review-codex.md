# 獨立審查報告：2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval

- reviewer: codex/gpt-6.2-sol@01a24581-f082-7dd3-a738-da093de2851d
- content_sha256: 98ebd460dafcd40107b9518f6bfe4899b9854fc4fc13a01a6b2755eb356edfd6
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-05
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24581-f082-7dd3-a738-da093de2851d

---
# ai-inbox 獨立複審報告

**`pass`，阻擋問題 0 項。** 前次六項退修均已修正。審查前後的入帳雜湊皆為 `98ebd460dafcd40107b9518f6bfe4899b9854fc4fc13a01a6b2755eb356edfd6`，可交整合者入帳。[筆記](C:/temp/ai-inbox-source-fixes-20261205/notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md) · [前次報告](C:/temp/ai-inbox-source-fixes-20261205/reviews/reports/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval/2026-12-04-02-review-codex.md)

## 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `full`。本次判讀圖片 0 張，留言數填 `-1`。

## 2. 事實查核

- **SNTRUP 名稱已修正。** OpenSSH 9.0 預設採用帶 `@openssh.com` 的名稱，9.9 新增無後綴名稱。雙方須有共同啟用的完整名稱。[9.0 預設清單](https://github.com/openssh/openssh-portable/blob/V_9_0_P1/myproposal.h#L24-L36) · [9.9 發行說明](https://www.openssh.org/txt/release-9.9)
- **簽章邊界已修正。** 筆記已區分既有認證金鑰、10.4 的實驗性混合簽章、10.6 啟用的 `ssh-mldsa44-ed25519`，以及個別連線實際使用的簽章。[10.4 發行說明](https://www.openssh.org/txt/release-10.4) · [10.6 發行說明](https://www.openssh.org/txt/release-10.6)
- **金鑰交換（KEX）計數已修正。** 四個名稱對應三種混合式演算法。小幅措辭建議是在表格標明 `mlkem768nistp256-sha256` 屬支援清單，未列入上游 10.6p1 預設清單。[演算法表](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/kex-names.c#L65-L80) · [預設清單](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/myproposal.h#L24-L38)

## 3. 證據分級

- **MSI 與 `PATH`。** 專案安裝指南是一手資料。修訂後將兩版並存列為可能情況，並將本機安裝後的路徑排序與內建版本保留情況標為待實測。[MSI 安裝指南](https://github.com/PowerShell/Win32-OpenSSH/wiki/Install-Win32-OpenSSH-Using-MSI)
- **Git 啟動的 SSH。** 覆寫順序有一手原始碼支持，本機檢查屬筆記作者回報。修訂版已標出 `GIT_SSH_COMMAND` 和 Git 實際啟動的 SSH 完整路徑是當時的證據缺口，並把確認執行檔列為後續判斷前提。[Git 原始碼](https://github.com/git/git/blob/v2.56.0/connect.c#L1096-L1105)
- **設定首選與實際協商。** 表格與流程圖已把 `ssh -G` 標為設定首選。實際協商須另以同一客戶端的 `kex: algorithm:` 連線紀錄確認，符合一手手冊說明。[OpenSSH 手冊](https://man.openbsd.org/ssh#G)

## 4. 已完成任務的產出檔

唯一任務 `T-20261204-01` 仍為待辦，指定產出為 `docs/windows-ssh-pqc-assessment.md`。修訂後的驗收條件已要求核對 Git 實際啟動的執行檔，並區分支援清單、設定首選與實際協商。[任務條目](C:/temp/ai-inbox-source-fixes-20261205/notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md:93)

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
