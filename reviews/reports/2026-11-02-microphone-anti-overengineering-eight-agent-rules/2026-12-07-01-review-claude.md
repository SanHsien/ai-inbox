# 獨立審查報告：2026-11-02-microphone-anti-overengineering-eight-agent-rules

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: a22ca04fd3f4b663edf9905a1e8db19369aa826ba146317f8abe480fb8a514a6
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-11-02-microphone-anti-overengineering-eight-agent-rules

- 審查範圍：facts, evidence, task_impact（不含 source）
- 審查日期：2026-12-07
- 雜湊附註：本機以 `sha256sum` 算出的筆記檔雜湊是 `b75d1ebd…`，和工作說明給的 `a22ca04f…` 不同。可能是計算方式不同（換行字元或只算本文），也可能是筆記有改動。請入帳時自行比對；若比對失敗，本審查作廢。

## 1. 原始資料讀完度（source）

不在本次範圍。補充：未登入讀取貼文只看得到截斷的標題。標題內容是作者受不了 Codex 過度設計，請 Claude 寫了給 agent 的 8 條規則。8 條全文與留言都讀不到。依規定不下修作者的 `full`。

## 2. 事實查核（facts）

| 主張 | 查核結果 | 出處 |
|---|---|---|
| 粉專名「麥克風的市場求生手冊」 | 一手確認 | https://www.facebook.com/100044633940228/posts/1648280996669683/ |
| 帳號 `@mktsurvivalkit` | 一手確認：該網址解析到同名粉專 | https://www.facebook.com/mktsurvivalkit |
| 只點名 Codex 過度設計，請 Claude 寫 8 條規則 | 一手確認：與貼文標題一致 | 同上貼文網址 |
| 8 條白話規則的逐句內容、發布日 2026-10-31、7 則留言內容 | 無法查證：未登入時讀不到全文、時間戳與留言 | — |
| Claude Code 有 PreToolUse hook，可擋高風險動作 | 一手確認：exit 2 或 `permissionDecision: deny` 可擋下工具呼叫 | https://code.claude.com/docs/en/hooks |
| 留言中的設定「不是 Claude Code 實際 hooks 格式」 | 無法查證：讀不到那則留言。官方格式是 event → matcher → hooks[type: command]，可供整合者比對 | 同上 |
| 貝佐斯單向門／雙向門 | 屬於二手資料：多份轉述指向 2015／2016 年致股東信。筆記第 2 節已標成分析者的延伸 | https://fortune.com/2016/04/05/amazons-bezos-shareholder-letter/ |
| Rule of Three | 屬於二手資料：一般歸給 Don Roberts，由 Fowler 在《Refactoring》推廣。筆記已標為延伸 | https://en.wikipedia.org/wiki/Rule_of_three_(computer_programming) |
| 「調試成本暴增 10 倍」 | 無一手來源。筆記已標為分析者延伸 | — |
| T-20261102-11「支援掃描 Git diff 或檔案變更行數」，且任務標為完成 | **錯誤**：工具只接受 `--lines` 整數和 `--audit-rule-file`，沒有任何讀取 git diff 的程式碼（沒有 subprocess，也沒有 diff 解析） | `tools/verify_agent_lean_rules.py` 第 104–126 行 |

## 3. 證據分級（evidence）

- 第 2 節有開頭註記，說明病灶名稱與類比屬於分析者延伸，處理得當。
- Minor 1：第 1 節寫「台灣知名科技與投資觀察者」，表頭寫「知名投資與工程觀察粉專」。這是未查證的身分描述卻用事實語氣。產出檔 `docs/anti-overengineering-agent-rules-spec.md` 第 9 行已經因為同樣理由更正過，筆記卻沒同步。建議改成只寫粉專名稱。
- Minor 2：第 2.6 節用粗體加引號寫「想加一條新規則，必須先嘗試刪掉一條舊規則」，讀起來像原文引句。白話原文其實是「要你同意，還要說明能不能順便刪掉一條舊的」。第 2 節雖已註明是延伸，仍建議拿掉引號。
- Minor 3：第 2.3 節把「會壞資料」擴大成也包含「安全漏洞」。這屬於延伸，第 2 節已有註記。
- 第 0 段寫「已完成任務的三個產出檔重審後沒有發現與原文衝突的事實錯誤」，與下方 task_impact 的觀察不符（模板第 6 條漏了「要你同意」）。這點列在 task_impact，不計入更正數。

## 4. 已完成任務的產出檔（task_impact）

- T-20261102-10 `docs/anti-overengineering-agent-rules-spec.md`：前提正確，延伸部分已標註，沒發現錯誤前提。
- T-20261102-11 `tools/verify_agent_lean_rules.py`、`tests/test_verify_agent_lean_rules.py`：
  - 執行 `python -m unittest tests.test_verify_agent_lean_rules`，9 個測試全數通過。
  - 但這個工具只能檢查呼叫者自己填入的行數，不能掃描 git diff。筆記任務描述把這項能力寫成已完成，與程式不符（見 findings）。
- T-20261102-12 `templates/anti-overengineering-agent-prompt.md`：
  - 中文版和英文版的第 6 條都漏了原文的「要你同意」。原文要求新增規則或關卡須經使用者同意，模板只寫「先評估能否廢除舊規則」。
  - 英文版第 2 條寫成「Keep individual changes under 300 lines」，語氣比原文的「超過要先說明理由」更硬。
  - 英文版第 4 條把 Rule of Three 寫得像是原規則的一部分。
  - 以上只回報，由整合者處理。

## 結論

核心事實都對：作者、粉專、對象是 Codex、由 Claude 撰寫。有 1 處 blocking：已完成任務聲稱支援 git diff 掃描，與程式不符。其餘都是 minor。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "T-20261102-11 具體做法：支援掃描 Git diff 或檔案變更行數（任務標為已完成）", "problem": "工具只接受 --lines 整數與 --audit-rule-file，沒有讀取或解析 git diff 的程式碼；已完成狀態誇大了產出能力", "evidence": "tools/verify_agent_lean_rules.py 第 104-126 行（main 只有 --lines/--reason/--audit-rule-file）", "fix": "改成「依呼叫者提供的變更行數（--lines）判斷是否超過 300 行」，或另開任務實作 git diff 掃描"}], "task_impact": [{"task": "T-20261102-12", "file": "templates/anti-overengineering-agent-prompt.md", "issue": "中英文第 6 條漏了原文的「新增規則／關卡要你同意」；英文第 2 條「Keep individual changes under 300 lines」比原文的「超過先說明理由」更硬；英文第 4 條把 Rule of Three 寫得像原規則"}, {"task": "T-20261102-11", "file": "tools/verify_agent_lean_rules.py", "issue": "筆記與 docs/ARCHIVE_INDEX.md 描述的 git diff 掃描能力並不存在，只有 --lines 參數"}]}
```
