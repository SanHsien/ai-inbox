# 獨立審查報告：2026-10-28-karpathy-claude-md-four-rules-engineering-hardening

- reviewer: codex/gpt-6.1-sol@01a280ea-a06f-70d1-bb89-c89e4535273a
- content_sha256: 64dbafff111fc27553117f39f469be0efaf9b945c8394194a284f27ac304c5ea
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280ea-a06f-70d1-bb89-c89e4535273a

---
結論：`changes_requested`。發現 4 項會誤導工具能力或實作前提的問題。全程未修改檔案；審查前後內容雜湊均符合指定值。

### 1. 原始資料讀完度

不在本次範圍。Threads 無法開啟，未檢視圖片與留言；依要求保留作者聲明 `full`，不因此列更正。

### 2. 事實查核

已確認專案是依 Karpathy 觀察整理，並非本人撰寫。[官方 README](https://github.com/multica-ai/andrej-karpathy-skills)

發現以下問題：

1. **把尚未實作的檢查器寫成現有防線。** 第 2.2 節稱有 AST（程式語法結構）檢查器，但[已完成規格第 3 節](docs/karpathy-rules-mechanical-hardening-spec.md)明載尚未實作。
2. **誇大 8KB 工具的範圍與阻擋能力。** [原始碼](tools/audit_skills_context_budget.py)檢查技能檔本文，並非所有提示詞及模組；本文超標預設是警告，需 `--strict` 才以失敗結束。

另有名稱小錯：第四原則正式名稱是 `Goal-Driven Execution`。單純名稱修正列 Minor，不另計更正。[固定版本原文](https://raw.githubusercontent.com/multica-ai/andrej-karpathy-skills/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)

### 3. 證據分級

- **一手已確認：** 四條規則及專案出處；本機工具的檢查範圍、參數與結束碼。
- **二手轉述：** Threads 留言與 Karpathy 貼文內容。本次未取得 X 原文，不對其逐字內容下結論。
- **未查證卻寫成定論：** 50K／100K token 後必然忘記規則，沒有實驗出處；[規格第 1.3 節](docs/karpathy-rules-mechanical-hardening-spec.md)已明載未驗證。
- **能力保證不成立：** 第 2 節稱機械防線永不失效，但[工具原始碼](tools/audit_surgical_diff.py)僅檢查指定範圍、數量與部分變更特徵；[規格第 4.3 節](docs/karpathy-rules-mechanical-hardening-spec.md)亦明載無法判斷範圍內改動是否正確。

後兩項影響核心工程結論，列為 Blocking。

### 4. 已完成任務產出

三項均已開檔檢查：

- `T-20261028-01`：[規格](docs/karpathy-rules-mechanical-hardening-spec.md)已排除上述錯誤前提；但筆記完成紀錄稱 token 數字已標未驗證，與筆記正文不符，應同步修正。
- `T-20261028-02`：[工具](tools/audit_surgical_diff.py)與[測試](tests/test_audit_surgical_diff.py)存在。工具提供有限檢查，未發現承襲全面保證的問題。本次未重跑測試。
- `T-20261028-03`：[範本](templates/karpathy-hardened-agents-md.md)明示規則不是保證，也為缺少 hook 的情況保留說明，未發現上述錯誤前提延伸到產出。

下一步：整合者修正筆記的四項問題與完成紀錄，再針對改動複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2.2 節把 AST 空殼檢查器列為現有機械防線。",
      "problem": "已完成規格明載本 repo 尚未實作該檢查器，筆記混淆規劃與已發布功能。",
      "evidence": "docs/karpathy-rules-mechanical-hardening-spec.md 第 3 節硬閘門對照矩陣",
      "fix": "改成尚未實作的建議，明確區分現有工具與規劃。"
    },
    {
      "kind": "fact",
      "claim": "第 2.2 節稱預算審計器嚴密控制所有提示詞與模組在 8KB 內。",
      "problem": "工具檢查技能檔本文等指定項目；8192 位元組是預設政策值，本文超標預設只警告，需 --strict 才將警告視為失敗。",
      "evidence": "tools/audit_skills_context_budget.py：檔頭、DEFAULT_MAX_BODY_BYTES、main 的 --strict 與 failed 判斷",
      "fix": "改述實際檢查範圍、可設定門檻與預設警告行為；需要阻擋時明列 --strict 及接入方式。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節將 50K／100K token 描述為遺忘 Surgical Changes 的門檻。",
      "problem": "未提供可核對的實驗條件或一手數據；任務產出已明載這些數字未驗證，筆記仍以確定語氣陳述。",
      "evidence": "docs/karpathy-rules-mechanical-hardening-spec.md 第 1.3 節；notes/2026-10-28-karpathy-claude-md-four-rules-engineering-hardening.md 第 2 節及 T-20261028-01 完成紀錄",
      "fix": "刪除數字門檻或明標未驗證；將上下文衰減寫成待驗證風險，並同步完成紀錄。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節把機械防線描述為永不失效的保證。",
      "problem": "現有工具只檢查可量測的部分，不能判斷範圍內修改是否正確；通過檢查亦不代表測試或驗收標準充分。這項保證會誤導驗收設計。",
      "evidence": "tools/audit_surgical_diff.py 的 audit 函式；docs/karpathy-rules-mechanical-hardening-spec.md 第 2 節及第 4.3 節",
      "fix": "改為降低特定失誤風險的有限檢查，列明涵蓋範圍、接入條件與無法驗證的項目。"
    }
  ],
  "task_impact": []
}
```
