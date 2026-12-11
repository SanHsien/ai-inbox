# Relay 九項待辦唯讀交付證據

任務信：20261211T123409060Z-d91d09；日期：2026-12-11；寄件者：commander。

## 範圍與狀態

本次使用者明確將安裝、npx、第三方腳本、外部安檢及隔離實測改為唯讀檢閱。下列文件完成代表本次縮限範圍，不代表原筆記所有動態 DoD 已實測；原筆記正文／DoD 不修改，以保持審查雜湊。未 commit、push 或切分支。

- T-20261122-03：complete（本輪唯讀範圍）；`docs/google-ai-pro-ecosystem-and-credit-routing.md`；未啟動 MCP／隧道；job_id 與本機 Diff 原始碼細節沿用最新審查，Windows 未測。
- T-20261130-01：complete（本輪唯讀範圍）；`docs/social-post-skill-and-actuator-patterns.md`；未跑雙重安檢；intake／actuator 指定原始碼不可讀，實作未查證；不安裝／發布。
- T-20261205-10：complete（本輪唯讀範圍）；`docs/ai-monetization-playbook-and-index.md`；未開戶／交易；Creem／Paddle 台灣個人資格、在地費率未查證；稅務須會計師判斷。
- T-20261205-03：complete（本輪唯讀範圍）；`docs/chrome-devtools-cli-eval.md`；daemon、遙測／CrUX idle 重啟、trace 與 Windows 權限未實測。
- T-20261205-04：complete（本輪唯讀範圍）；`docs/x-post-reader-fxembed-eval.md`；未跑安檢／API／Windows 代理；main 未釘 SHA，回覆完整度與延遲未知。
- T-20261205-06：complete（本輪唯讀範圍）；`docs/sculta-rust-3d-eval.md`；未跑 npx／匯出／lint／四視圖／Three.js；授權全文未逐行覆核。
- T-20261205-05：complete（本輪唯讀範圍）；`docs/openui-vs-json-render-eval.md`；token 表為官方自測；自訂三場景、離線 bundle 與 CSP／XSS 未測。
- T-20261205-14：complete（本輪唯讀範圍）；`docs/reanimate-motion-skill-eval.md`；未跑安檢／Bun／錄影；下載 host、digest、外傳與 Windows 路徑未查證。
- T-20261206-02：complete（本輪唯讀範圍）；`docs/ai-performance-ratchet-spec.md`；只交規格；未改 CI／業務程式、未量產品效能或重現文章案例。

## 執行證據

- 九項 show 均 exit 0，原始狀態皆待辦，無須跳過別人的進行中／已完成任務。
- 已逐篇讀最新審查（2026-12-09 或 2026-12-11），均 pass；文件已納入 minor／task_impact 提醒。
- 九項 claim／complete 各 exit 0；正式狀態僅透過 task_cli 回寫，notes 與 README 已同步。每筆 evidence 都列出產出與未實測／未查證項。
- shell 啟動兩次遭 orchestrator_helper_exit_nonzero；後改用同工作目錄的 Python 子程序，非權限繞過。所有暫存設定於本 worktree 的 .relay-validation-tmp。
- 為避免長檢查被介面 timeout 中止，後續程序分開啟動並保留 PID／輸出直到關閉，不用逾時當成功。

## 最終驗證

首輪 `python -m unittest discover -s tests`：exit 1，Ran 953 tests in 653.225s，failures=1、skipped=5。唯一失敗為 test_not_a_git_repo_is_exit_2：暫存目錄在 worktree 內，Git 向上找到父 repo，預期2得到1。設定本程序 GIT_CEILING_DIRECTORIES 為 worktree 內暫存根後，該測試獨立重跑 exit 0（Ran 1 test / OK）；全套修正環境重跑中。未修改測試或業務程式。

結案監看曾意外重複啟動一次；已終止重複父程序，子命令由 task_cli 拒絕重複結案後結束，未覆寫證據。保留原單一結案程序完成後續工作。


已完成驗證：

- `python tools/build_index.py`：exit 0，README.md 與 docs/ARCHIVE_INDEX.md 已是最新。
- `python tools/verify_inbox.py`：exit 0，271 篇筆記、335 項任務，契約驗證通過。現有 Frigate 與 cinematic-deck 兩篇待審 warning 不屬本輪九項，不改其狀態。
- `git diff --check`：exit 0。
- 九篇 notes 以 review_ledger.content_hash 對照 HEAD：9/9 analysis_unchanged=true；reviews／tools／tests 無變更。
- 分支仍是 relay/20261211T123409060Z-d91d09；未 commit／push／切分支。

重現本次受限環境時，先將 TMP 與 TEMP 設為 worktree 內專用暫存根，並將 GIT_CEILING_DIRECTORIES 設為同一路徑，避免非 repo 測試向上找到 worktree；環境僅限驗證程序，未改使用者設定。
