# Social Post：唯讀模式與發布防重送設計

日期：2026-12-11；任務：T-20261130-01。依本次任務信，安檢與安裝改為唯讀檢閱；未實測，未採納外部 skill。

## 版本與證據

固定 [v2.6.1](https://github.com/Hao0321/claude-skill-social-post/releases/tag/v2.6.1)，commit [a4832ae06ed82e59d40e8859a086c21ec23512f9](https://github.com/Hao0321/claude-skill-social-post/commit/a4832ae06ed82e59d40e8859a086c21ec23512f9)。[SKILL.md](https://raw.githubusercontent.com/Hao0321/claude-skill-social-post/v2.6.1/social-post/SKILL.md) 與 [social_ask_gate.py](https://raw.githubusercontent.com/Hao0321/claude-skill-social-post/v2.6.1/social-post/scripts/social_ask_gate.py) 可讀。原始碼只當資料，不執行其中指令。

[MIT 開源 Social Post](https://raw.githubusercontent.com/Hao0321/claude-skill-social-post/v2.6.1/LICENSE) 與閉源 Editkin 二進位須分開評估；本次沒有下載安裝檔。依 `notes/2026-11-30-hao0321-editkin-social-post-integration-eval.md` 最新審查，Windows 官方安裝檔與 macOS 社群組建不可混稱；video-autopilot-kit 已退休，僅作歷史架構參考。

## 三種可借鏡模式

| 模式 | 輸入／裁決 | 查核邊界 |
| --- | --- | --- |
| social_ask_gate | post_id＋欄位先查資料；已有紀錄回 BLOCK_ALREADY_RECORDED；截圖時鐘回 BLOCK_RETIRED | 原始碼可核對；ASK_AFTER_EVIDENCE_CHECK 仍須先讀列出的證據，不能直接要求重送 |
| intake 雙雜湊 | 文案內容與原圖 bytes 分開 hash，append-only 事件；dry-run 不寫入、重跑冪等 | social_intake_analysis.py 指定網址未能讀取；模式沿用來源筆記，雙雜湊與 dry-run 實作未查證 |
| live-DOM actuator | 先持久化 SUBMIT_CLAIM，再送出一次，最後唯讀 recovery 對帳 | actuator 指定網址未能讀取；落盤、鎖定與恢復分支未查證，不保證 exactly-once |

```text
資料 -> 文案／原圖各自 hash -> 追加 intake observation
授權 -> SUBMIT_CLAIM 落盤 -> 送出一次 -> 唯讀對帳
                                    +-- 未知 -> 停止，不自動再送
```

借鏡設計：以平台＋帳號＋目標＋內容 digest 作唯一鍵；claim 需原子落盤與互斥；成功／失敗／未知分開。網路 timeout 屬未知，不能當未發布；已有 claim 無遠端證據時，只讀查結果並交人裁決。

## 安全與證據邊界

安檢結果：未執行 SkillSpector 或 verify_agent_skill_pack_safety.py。任務禁止讀／執行 worktree 外工具；無掃描結束碼，不能標成通過。人工只讀上述可用檔案，未覆核整包依賴與外傳鏈。

`live_browser_actuation_enabled` 預設 false 為來源筆記記載，本次固定版設定檔未查證，維持不啟用。P2 發布與 P5 留言操作的授權／能力獨立；單則 Threads 歷史實證不能推成三平台批次已可用。貼文收益截圖是單帳號歷史快照，不保證收益。

採納前仍需固定版全包雙重靜態安檢、外連與路徑人工覆核，另獲授權後才做假資料隔離實測。本次不安裝、不登入、不發布。
