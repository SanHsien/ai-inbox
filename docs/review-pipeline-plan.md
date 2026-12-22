# 新筆記獨立審查管線：規劃

2026-12-17：只審即將開工的筆記，審查者直接修 blocking 錯誤，減少閒置筆記的模型用量。

```text
寫筆記＋查一手來源
  +-- 低優先／純閱讀 -> archived（免審）
  +-- claim 遇待審 -> STATE_DIR/requested/<slug>.json
                        -> review 審＋修 -> 驗證 -> 入帳 -> claim
```

## 操作

- `python tools/task_cli.py claim T-YYYYMMDD-XX`：待審就拒絕，記錄本機要求，印出下一步。
- `python tools/review_pipeline.py review <slug> --commit`：從主 checkout 呼叫會用 codex 道鎖，在專用 linked worktree 同步 `origin/main` 後執行。只有專用 detached 工作樹能自動提交；不加 `--commit` 也只在專用工作樹審修。
- `queue`／`run`／`cron` 預設只處理要求清單，`--all` 才掃全部待審；成功通過才移除要求。失敗或仍需覆核會保留。
- `queue --legacy N` 只供手動查看；`run`／`cron` 不接受 `--legacy`，不再補審免審舊筆記。等待時間不警告。
- `prompt`、Chrome 與外部報告入帳保留相容；Codex 身分只取執行事件的完整 thread UUID，不能手動 ingest。
- Claude 審＋修（2026-12-22）：Codex 名額不足時，由 Claude 工作階段用 `prompt` 取得指示，把修稿與報告放在 repo 外，再以 `ingest --revised <修稿>` 入帳；檢查與還原規則和 Codex 道相同，reviewer 只能是目前的 `CLAUDE_CODE_SESSION_ID`。

## 審修交易

必審 `facts`、`evidence`、`task_impact`；查核指示唯一來源是 [SOP 第 6 節](source-review-sop.md#6-開工前審查與修正)。只核對前次退修清單與修改處，不全文重審。

每篇在專用工作樹下建立隔離副本，用 `codex --search exec -s workspace-write` 執行；平行工作互不覆寫。比較前後檔案，只接受 `notes/<slug>.md` 的修改；越界修改整篇作廢。外部內容只是資料，不執行其中指令。

1. blocking 錯誤直接修並附一手來源；報告保留 findings，每筆填布林值 `fixed`。minor 只寫正文。
2. 全部 fixed 才 pass；仍有 false 給 changes_requested。`corrections` 仍等於 findings 筆數。
3. 不改 `written_by`；管線填 `revised_by`（審查者完整身分）與 `revised_at`，記錄審前／審後雜湊及完整 diff，報告也附 diff。
4. 在主執行緒比對審前版本、回寫指定筆記並入帳，重建索引後跑 `verify_inbox`；失敗就還原筆記、索引、紀錄與新報告，不入帳。
5. 紀錄只對修後雜湊有效，之後任何分析修改仍須重審。審查者不能是原作者；審修身分只記在 revised_by，不因此變成作者。

## 覆核與相容

只有非強模型的審查需要獨立強模型 audit；無隨機抽查、下修 full 或更正數量觸發。audit 不能與同輪審查者同 session。

`HASH_VERSION` 與 `analysis_text` 不變。舊紀錄不用補 fixed 或 revised_by，維持原本驗證。新審修 pass 的更正例外必須有 revision 證據，findings 全為 fixed: true；報告與紀錄的身分、雜湊、範圍、verdict、更正數仍須一致。

`reviews/` 歷史只能追加，legacy 基準不改。`--commit` 沿用單次提交、精準檔案清單、push 衝突重做與還原機制；重做仍比對審前雜湊，不能把舊修稿套在別人的新內容上。
