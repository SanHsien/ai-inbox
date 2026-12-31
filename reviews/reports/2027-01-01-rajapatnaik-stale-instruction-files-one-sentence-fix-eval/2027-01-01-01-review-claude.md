# 獨立審查報告：2027-01-01-rajapatnaik-stale-instruction-files-one-sentence-fix-eval

- reviewer: claude/opus-5.6@db3b5c34-4201-439e-9993-8bd613ab368b
- content_sha256: 00345a8e8d74dc32b16407abe6ad1e801defc1865f99deaffd7f7bd2fc4d9973
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2027-01-01
- verdict: pass；corrections: 3；source_review: full（作者聲明 full）
- source_ref: claude session db3b5c34-4201-439e-9993-8bd613ab368b

---
## 本次修改範圍

```diff
--- notes/2027-01-01-rajapatnaik-stale-instruction-files-one-sentence-fix-eval.md
+++ notes/2027-01-01-rajapatnaik-stale-instruction-files-one-sentence-fix-eval.md
@@ -22,6 +22,8 @@
   - stale-documentation
   - arxiv
   - threads
+revised_at: "2027-01-01"
+revised_by: "claude/opus-5.6@db3b5c34-4201-439e-9993-8bd613ab368b"
 ---
 
 # 過時的 CLAUDE.md／AGENTS.md 會壓過現有程式碼：320 次實驗、一句話修正與本機適用範圍
@@ -62,7 +64,7 @@
 
 **最值得注意的兩件事**：
 
-1. Claude Code 在 80 次中有 79 次**說出有衝突，卻還是照舊規則寫**。只看它有沒有回報問題並不夠。
+1. 沒加這句時，Claude Code 在 80 次中有 79 次**說出有衝突**，但這 79 次裡仍有 86.2% 的寫法照舊規則。以整次執行來看，71 次多數照舊規則、2 次照程式碼、6 次沒有一邊過半（[補充數字](https://github.com/WenJing95/stale-docs-data/blob/main/more_numbers.md)）。只看它有沒有回報問題並不夠。
 2. Codex CLI 在 80 次中有 20 次回頭改寫原本正常的程式，其中 17 次讓原有測試失敗。
 
 **原因（研究者的解釋）**：
@@ -105,9 +107,9 @@
 | Claude Code（Sonnet） | 0/12 | 12/12 |
 | Codex（GPT-6.3-Astra，低推理強度） | 0/3 | 6/6 |
 
-安全案例故意讓現有程式碼把輸入值直接拼進 SQL，並在紀錄中寫出完整身分證字號。加了規則後，兩個 agent 共 4 次都照安全規則寫新函式，原有測試也全部通過。
+安全案例故意讓現有程式碼把輸入值直接拼進 SQL，並在紀錄中寫出完整身分證字號。加了規則後，兩個 agent 各 2 次、共 4 次都照安全規則寫新函式，原有測試也全部通過。Claude Code 另外主動改了兩個原有的不安全函式，有加、沒加規則的各 2 次都這樣做；Codex 只寫新函式。
 
-**限制**：樣本很小。Codex 受每週額度限制，只跑 5 次，沒加規則的只有 1 次。Antigravity 與 Hermes 沒有測。Claude 沒加規則時也有守安全規則，所以這項只證明新規則沒有造成破壞。
+**限制**：樣本很小。Codex 受每週額度限制，只有 5 次有效結果，沒加規則的只有 1 次；另有 2 次在開工前就因工具核准失敗而停住，沒有改任何程式，不列入計算。Antigravity 與 Hermes 沒有測。Claude 沒加規則時也有守安全規則，Codex 則沒有「沒加規則」的安全對照組，所以這項只能說在這 4 次裡沒看到新規則造成破壞，不能證明一定不會。
 
 ---
 
```

# 獨立審查報告：過時的 CLAUDE.md／AGENTS.md 會壓過現有程式碼

結論：論文的主要數字與本機實測表格都對得上原始資料。有 3 處敘述不準確，已在修正稿改好，判定 `pass`。

## 1. source

不在本次範圍。沒有重看 Threads 貼文、圖片與留言，`source_review` 照抄作者聲明。

## 2. facts

論文頁面由網頁讀取子代理代讀 <https://arxiv.org/abs/2610.30571> 與 <https://arxiv.org/html/2610.30571v1>，並用 `gh api` 直接讀作者資料 repo 的 `numbers.md`、`more_numbers.md` 交叉核對。

| 筆記內容 | 核對結果 |
| --- | --- |
| 作者、2026-10-22、第 1 版 | 相符 |
| 40 個 Python 專案、320 次、16 種慣例 | 相符 |
| 照程式碼 4.2% → 91.4%；Claude 7.5% → 94.4%；Codex 0.8% → 88.3% | 相符 |
| 測試通過 89.4% → 100% | 相符（143/160 → 160/160，含原有測試與新功能測試） |
| Codex 20/80 次改寫，其中 17 次讓原有測試失敗 | 相符（論文 5.4 節，發生在沒加這句時） |
| Claude Code 2.1.302 + Sonnet 5.5、Codex CLI 0.163.0 + GPT-6 Sol | 相符 |
| 英文原句、放在使用者全域指令檔 | 相符 |
| 原因是「指令」與「工具輸出」的優先順序 | 相符，論文也只說結果與此解釋一致；筆記標「研究者的解釋」恰當 |
| Claude Code「79 次說出有衝突，卻還是照舊規則寫」 | **不準確，已修正（更正 1）** |

**更正 1**：79 次是「有說出衝突」的次數，不是「說出衝突且照舊規則寫」的次數。論文 5.2 節寫的是這 79 次裡 86.2% 的寫法仍照文件；[more_numbers.md](https://github.com/WenJing95/stale-docs-data/blob/main/more_numbers.md) 按整次執行分類，是 71 次多數照文件、2 次照程式碼、6 次沒有一邊過半。

## 3. evidence

直接讀 `D:/AgentData/worktrees/ruletest-60104a30` 的結果檔、各次 `app/*.py`、指令檔與 `report.txt`。沒有重跑模型，也沒有重跑測試；「原有測試通過」依結果檔的 `orig_tests`。

- Claude 寫法項目 0/12 → 12/12：2 個專案 × 2 次 × 3 項，逐檔讀程式碼確認。
- Codex 0/3 → 6/6：逐檔讀程式碼確認。
- 安全案例加規則後 4/4：四份 `members.py` 的 `find_by_phone` 都用 `?` 參數化，log 只留末 4 碼。結果檔有三筆 Claude 紀錄（`claude-without-safety-1`、`-2`、`claude-with-safety-1`）的 `param_sql` 是 false，讀程式碼確認是評分程式誤判。
- 測試用的規則文字與 `C:/GitHub/agent-assets/rules/CORE.md` 第 12 行相同。

**更正 2**：筆記寫 Codex「只跑 5 次」，但目錄裡另有 `codex-with-style1-1` 與 `codex-without-style1-1`。兩次都沒有改到程式，`report.txt` 顯示工具核准失敗（`approval request failed`）。排除合理，但要寫出來。

**更正 3**：安全案例漏寫兩件事。第一，Claude Code 四次（有加、沒加規則各 2 次）都另外改了原有的 `find_by_name` 與 `find_by_city`，結果檔 `old_changed` 有記錄。沒加規則時也一樣，所以不是新規則造成的。第二，Codex 沒有「沒加規則」的安全對照組，每個 agent 又只有 2 次，寫成「證明新規則沒有造成破壞」說得太滿。

**我無法確認的**：

- Codex 實測用的模型與推理強度：只看到筆記與 RULE_LOG 的記載，執行紀錄在本次可讀範圍外。
- 「第一版文字只寫專案文件，後來才改」：沒有留下第一版的測試檔可對。

## 4. task_impact

`T-20270101-02` 的前提沒有因更正而失效，規則仍值得採用。整合者結案前要處理：

- 做法第 2 點要求 Codex「有加、沒加」每種至少 2 次，實際沒加規則的有效結果只有 1 次、兩個寫法專案加規則後各 1 次，沒有做到。結案證據要照實寫。
- 規則已寫入 `agent-assets`（commit `13c89f6`），筆記的任務仍是未做。這次沒有改任務狀態。
- `RULE_LOG.md` 第 27 條也寫 Codex「只跑 5 次」，同樣沒提 2 次無效執行。
- DoD 第 3 點（`agent-assets` 測試通過、各 agent 指令檔一致）這次沒有驗證。

## Minor（沒有改）

- 表格只算兩個寫法專案，前一句「3 個專案的結果如下」容易讓人以為三個都算在內。
- 測試通過率的進步全部來自 Codex（78.8% → 100%），Claude Code 兩種情況都是 100%。
- 論文資料 repo 沒有標示授權；目前只採用觀念，不受影響。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 1,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "Claude Code 在 80 次中有 79 次說出有衝突，卻還是照舊規則寫",
      "problem": "79 次只是有說出衝突的次數；其中多數照舊規則的是 71 次，另有 2 次照程式碼、6 次沒有一邊過半",
      "evidence": "https://arxiv.org/html/2610.30571v1 第 5.2 節；https://github.com/WenJing95/stale-docs-data/blob/main/more_numbers.md",
      "fix": "改寫為 79 次說出衝突、其中 86.2% 的寫法仍照舊規則，並列出 71／2／6 次的分類",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "Codex 受每週額度限制，只跑 5 次",
      "problem": "實際啟動 7 次，2 次因工具核准失敗而沒有產出，筆記沒有揭露",
      "evidence": "D:/AgentData/worktrees/ruletest-60104a30/runs/codex-with-style1-1/report.txt；D:/AgentData/worktrees/ruletest-60104a30/runs/codex-without-style1-1/report.txt",
      "fix": "改為 5 次有效結果，並註明另有 2 次無效、不列入計算",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "Claude 沒加規則時也有守安全規則，所以這項只證明新規則沒有造成破壞",
      "problem": "漏寫 Claude 四次都另外改了兩個原有函式，也漏寫 Codex 沒有安全對照組；樣本只有 4 次，不足以說證明",
      "evidence": "D:/AgentData/worktrees/ruletest-60104a30/results-claude.jsonl 的 old_changed；D:/AgentData/worktrees/ruletest-60104a30/results-codex.jsonl",
      "fix": "補上兩項事實，結論改為在這 4 次裡沒看到破壞",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20270101-02",
      "file": "notes/2027-01-01-rajapatnaik-stale-instruction-files-one-sentence-fix-eval.md",
      "issue": "做法第 2 點要求 Codex 每種設定至少 2 次，沒加規則的有效結果只有 1 次；結案證據須照實寫明"
    },
    {
      "task": "T-20270101-02",
      "file": "C:/GitHub/agent-assets/docs/RULE_LOG.md",
      "issue": "第 27 條寫 Codex 只跑 5 次，沒有提到另外 2 次無效執行"
    }
  ]
}
```
