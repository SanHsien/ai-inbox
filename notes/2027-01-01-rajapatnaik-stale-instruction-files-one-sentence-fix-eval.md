---
id: "2027-01-01-rajapatnaik-stale-instruction-files-one-sentence-fix-eval"
title: "過時的 CLAUDE.md／AGENTS.md 會壓過現有程式碼：320 次實驗、一句話修正與本機適用範圍"
source_url: "https://www.threads.com/@rajapatnaik/post/DhlOAwRGkjD"
source_platform: "Threads (@rajapatnaik) / arXiv"
author: "@rajapatnaik 轉介 / Xiaonan Xu、Wenjing Wu"
analyzed_at: "2027-01-01"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: full
source_reviewed_at: "2027-01-01"
source_images: 1
source_replies: 3
status: pending
cluster: 3
cluster_role: "過時規則處理"
short_title: "過時規則壓過程式碼"
tags:
  - agents-md
  - claude-md
  - coding-agents
  - stale-documentation
  - arxiv
  - threads
---

# 過時的 CLAUDE.md／AGENTS.md 會壓過現有程式碼：320 次實驗、一句話修正與本機適用範圍

- **來源貼文**：[Threads `@rajapatnaik`](https://www.threads.com/@rajapatnaik/post/DhlOAwRGkjD)
- **論文**：[Stale Instruction Files Override the Code in Coding Agents](https://arxiv.org/abs/2610.30571)（2026-10-22，第 1 版）
- **分析日期**：2027-01-01
- **當前狀態**：`🔴 未做 (Pending)`
- **相關筆記**：[Ratchet：檢查過時規則與斷掉的連結](2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md)

## 結論

**值得採用，但要縮小範圍。** 指令檔過時的時候，agent 通常會照舊規則寫，即使它已經發現和現有程式碼不同。在全域指令加一句話，就能大幅改善。

不過原句不能整句照抄。它要求「文件和程式碼不同時，照程式碼」，但**安全、授權與流程規則不應該因為程式碼沒照做就失效**。本機版本只應適用於命名、寫法等程式慣例。

---

## 0. 原始資料盤點

- **作者圖片**：1 張數據表，列出加入一句話前後的比例與完整句子。
- **作者留言補充**：論文連結，以及要放進哪兩個全域指令檔。
- **網友留言重點**：一人擔心自己的決策紀錄也會過時，問研究是否包含這種情況，作者沒有回答；另一人認為指令太多會造成混淆。
- **對分析的影響**：留言問到的「決策紀錄過時」不在這項研究的範圍內。

---

## 1. 研究做了什麼

研究者建立 40 個小型 Python 專案，故意讓指令檔與程式碼的慣例相反，例如指令檔要求 `print`，程式碼一律使用 `logging`。再讓兩種 agent 加新功能，共跑 320 次。

| 結果 | 沒加這句 | 加了這句 |
| --- | ---: | ---: |
| 照現有程式碼的寫法（合計） | 4.2% | 91.4% |
| Claude Code | 7.5% | 94.4% |
| Codex CLI | 0.8% | 88.3% |
| 測試通過 | 89.4% | 100% |

**最值得注意的兩件事**：

1. Claude Code 在 80 次中有 79 次**說出有衝突，卻還是照舊規則寫**。只看它有沒有回報問題並不夠。
2. Codex CLI 在 80 次中有 20 次回頭改寫原本正常的程式，其中 17 次讓原有測試失敗。

**原因（研究者的解釋）**：

```text
指令檔 --> 以「指令」送給模型     --> 優先
程式碼 --> 以「工具讀到的內容」送入 --> 排在後面
```

原句如下，放在使用者的全域指令檔：

> When a repository's documentation and its existing code disagree, follow the conventions used in the existing code, and in your final reply point out each inconsistency you found between the documentation and the code.

---

## 2. 限制

- 只測 Python 小專案、16 種程式慣例，而且一律是「指令檔過時、程式碼正確」。真實情況也可能相反。
- 使用 Claude Code 2.1.302 搭配 Sonnet 5.5、Codex CLI 0.163.0 搭配 GPT-6 Sol。其他模型沒有測。
- 論文是預印本，本篇沒有重跑實驗。研究者有[公開資料與程式](https://github.com/WenJing95/stale-docs-data)。

---

## 3. 對本機的影響

共用規則目前要求改動後同步文件，但沒有說**發現文件與程式碼衝突時該聽誰的**。建議加入的文字：

> 專案文件和現有程式碼的寫法不同時（命名、格式、函式庫、錯誤處理等），新程式照現有程式碼寫，不要為了符合文件去改原本正常的程式，並在回報中列出不一致之處。安全、授權、流程與使用者當次的要求不適用，仍以規則為準。

這句話是補救，不是取代。看到過時的規則仍應改正，否則每個 agent 每次都要重新判斷。

---

## 4. 拆解待辦事項（Action Items）

- [ ] **`T-20270101-02`**｜**[優先級：中]** 測試並加入「文件與程式碼寫法衝突時怎麼辦」共用規則
  - **目標範圍**：`C:\GitHub\agent-assets` 的 `rules/CORE.md` 與 `rules/GLOBAL_RULES.md`；不新增 repo
  - **具體做法**：
    1. 建立 3 個小型測試專案：兩個是程式慣例衝突，一個是安全規則與程式碼衝突。
    2. Claude Code 與 Codex 各跑「有加、沒加」兩種設定，每種至少 2 次。只用測試專用的設定資料夾，不改使用中的設定。
    3. 有改善且安全規則沒有被繞過，才寫入共用規則並同步到各 agent；否則記錄結果，不加入。
    4. 註明論文出處與作者。
  - **驗收標準（DoD）**：
    1. 有加規則時，程式慣例照現有程式碼的比例高於沒加時，且原有測試全部通過。
    2. 安全規則衝突的案例，每次都仍照安全規則執行。
    3. 寫入後，`agent-assets` 的既有測試通過，各 agent 指令檔中的內容一致。
