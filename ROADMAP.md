# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。
> 現況段的數字是 2026-12-25 依 `main`（`dd62671`）查的快照，開工前先重查 GitHub。

## 現況

2026-12-17：審查改為開工前要求、審＋修合一；取消隨機抽查、逾期警告與自動補審，只保留非強模型 audit。

public、非 fork 的個人 AI 情報筆記與跨 Agent 任務總管（2026-12-27 快照：`notes/` 349 篇、`tools/` 32 支 Python 工具（另 1 支 PowerShell 巡檢腳本）、`docs/` 147 份、`templates/` 26 份、`assets/` 7 組、`tests/` 40 支 Python 測試檔與 1 支 PowerShell 測試檔；任務數與狀態以 README 任務總表為準，現行 356 項任務：未做 12／進行中 0／已做 245／不做 99），維護者持續直推 main 新增筆記與任務。健康：open issue 0、open PR 0、Dependabot 告警 0、Code scanning 告警 0（皆 2026-12-25 以 `gh` 查），`CI Contract Verification`、`CodeQL` 最近一次皆 success（`c3076f8`）；沒有 release。`main` 已有分支保護（必要檢查：`Verify Notes & Task Dashboard Contract (windows-latest)`、`Analyze (python)`），`allow_force_pushes` 已於 2026-12-25 關閉為 `false`。獨立審查管線（2026-12-17 `8c0963f` 改為開工前按需審修合一；2026-12-25 `python tools/review_pipeline.py queue` 待派 1 項：`2026-11-15-audio-first-greenscreen-ai-commercial-pipeline`，Codex 額度用盡待恢復後重審）；來源重審統計：`full` 255 篇、`partial` 81 篇、`unavailable` 13 篇。`README.md` 的精簡摘要區塊（Active Queue、最近 10 篇、集群與產出物計數）以及 `docs/ARCHIVE_INDEX.md`、`docs/CLUSTERS.md`、`docs/CATALOG.md` 皆由 `tools/build_index.py` 自動生成，並由 `tools/verify_inbox.py` 執行契約、同步與覆蓋率校驗。沒有依賴宣告檔，freshness 以 `.github/dependabot.yml:3` 的 `fleet-waiver` 登記為刻意不適用。

## 近期：可以直接動手
| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做
| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 剩餘 `partial` 筆記 | 找到原始貼文的新線索（作者帳號、轉貼、搜尋引擎收錄）、K-harness 重新公開、文首題圖恢復截取，或補齊影片畫面截圖與需登入之社群回覆 | 2026-12-23 已完成 8 篇來源找回與登入態留言／影格補讀（`6c6f5d5`、`d8b86bd`、`eb268bd`）；現存 `source_review: partial` 共 81 篇，涵蓋來源查無／404、跨域 iframe 阻擋、需登入留言區／隱藏回覆與未觀看介紹影片等情形。補讀完整來源或取得新線索後依 SOP 第 3 節改為 `full`（若要開工再按需送審），`verify_inbox.py` 通過（現行清單以 `rg -n "source_review: partial" notes/` 為準） | Claude Opus | [重審 SOP](docs/source-review-sop.md) 第 5 節、[本輪修正](REVIEW.md#18-三篇筆記-fix-道修正2026-11-25)、`6c6f5d5`、`d8b86bd`、`eb268bd` |
| Windows 常駐 Agent 人工設定與恢復驗收 | 維護者確定要部署，已確認既有排程 owner、登入前提與本機回復管道 | 基準階段的唯讀摘要、睡眠原值與 unknown 項釐清已於 2026-11-19 做完（工具原本讀不到睡眠值的錯已修）。剩下都要維護者在場：基準的 owner 核對、保存工作、本機回復方式；外網、鎖屏、登出、重啟、有界限觀察另需第二台裝置。分別記結果與限制，不以一次成功稱 24×7 穩定 | 維護者 | [維運規格](docs/windows-24x7-agent-ops-spec.md)的人工驗收表、[唯讀證據](docs/evidence/windows-agent-ops-readonly-check.md) 2026-11-19 一節 |
| pii-guard 隔離動態驗證（採納條件） | 固定版本雙重靜態審計完成、SkillSpector 入口恢復，且另獲隔離實測授權 | 依評估第 8 節，只用一組假資料驗證 Windows ACL、離線／超時、Edit 與載入／既有 hook 相容性；遇停止條件即停，不改全域設定 | 維護者 | [唯讀評估](docs/pii-guard-readonly-assessment.md)（`T-20261115-17` 已於 2026-11-15 完成唯讀評估結案，裁決暫不採納） |
| 重新確認 `av>=14,<17` 固定版本是否還需要 | `faster-whisper` 發布高於 1.2.1 的版本（2026-12-25 `pip index versions faster-whisper` 最新仍為 1.2.1） | 2026-11-27 已在乾淨 venv 以 `av` 19.0.2 實跑 `tools/video_transcript.py`：exit 0，執行期 patch 有效；未 patch 的 `decode_audio()` 仍報 `metadata_errors` 錯，故 pin 保留給直接使用 `faster-whisper` 的情境，說明已更新於 `docs/video-transcript-howto.md`。新版 `faster-whisper` 發布後，在乾淨 venv 不經 patch 直接呼叫 `decode_audio()`，通過就刪 pin 與 patch | Claude Sonnet | `2ce397d`、`docs/video-transcript-howto.md` 陷阱表；freshness 深掃報告（2026-10-28）「未處理／留意」 |
| 新增依賴宣告檔時改用 dependency-freshness workflow | repo 新增 requirements／pyproject，或 `assets/inbox-band-mod` 補上 package.json | 加上含 `check_dependency_freshness` 的 workflow，並在同一 commit 刪掉 `.github/dependabot.yml:3` 的 `fleet-waiver`；`python -m fleet_ops audit`（repo-fleet-ops）該 repo freshness 欄不再是 `w` | Claude Sonnet | `.github/dependabot.yml:3`；freshness 深掃報告（2026-10-28） |
| 編輯器匯出 JSON 轉驗證器輸入的轉換工具 | 維護者決定要讓 target-story 編輯器與驗證器串成一條流程 | 新工具把 `assets/target-story-editor` 的匯出餵進 `tools/verify_story_structure.py` 且 exit 0（至少一份編輯器匯出檔）、並有一個測試以固定匯出檔釘住輸出；`docs/target-story-generative-ui-spec.md` 第 3 節改寫並有測試對照 | 維護者 | 深掃報告（2026-10-26）缺陷 9 與「刻意不修」 |
| 已審筆記 `MiniMax-AI` 連結修正後之獨立重審入帳 | Codex 額度恢復（提示 `2026-12-27 06:01` 後）或維護者改派其他審查道 | 連結已於 `dd62671` 由 `minimax-official/MiniMax` 修正為 `https://github.com/MiniMax-AI`（`CI Contract Verification` 與 `CodeQL` 皆 success）；重審要求已登記本機佇列。恢復後執行 `python tools/review_pipeline.py review 2026-11-15-audio-first-greenscreen-ai-commercial-pipeline --commit` 取得 `pass` 入帳後刪除此列 | Codex／維護者 | `dd62671`、[2026-12 外部連結巡檢證據](docs/evidence/external-refs-check-2026-12.md) |

## 刻意不做
| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 審查紀錄加簽章（SSH／GPG） | 能推 main 的 agent 都拿得到本機金鑰，簽章擋不了它們，只多一層維護；現行做法是報告檔、內容雜湊與 git 歷史留痕 | 審查改由本機以外、金鑰不共用的服務執行 |
| 把文件類 `verify_*` 擴充成段落限定的關鍵字驗證 | 關鍵字型裁判可被打亂行序繞過，已決定改做能攔真錯誤的檢查 | `docs/external-judge-audit.md` 第 5 節的前提改變 |
| 改工具的 emoji 輸出以相容 cp950 | 只影響本機非 UTF-8 終端，CI 為 UTF-8；本機以 `PYTHONUTF8=1` 即可 | 維護者要在非 UTF-8 終端日常執行這些工具 |
| 為了讓稽核欄位變綠而加沒有保護作用的 workflow | 沒有依賴宣告檔，freshness 以 waiver 登記才是誠實表達 | 出現依賴宣告檔（見中期） |
| 為 `verify_story_structure.py` 的非預期輸入型別加完整錯誤訊息 | 退出碼本來就是 1，只影響訊息 | 有人在自動化流程中依賴其錯誤訊息文字 |

## 維護方式

自有 repo，直推 `main`，無 release 節奏；改動前跑 `python -m unittest discover -s tests` 與 `python tools/verify_inbox.py`（與 CI 相同）。動到 `assets/shader-hero-demo/` 或 `templates/zero-build-hero-injector-skill.md` 時，另外設 `AI_INBOX_BROWSER_TESTS=1` 跑瀏覽器端到端測試（需 Playwright；CI 不跑這部分）。GitHub Actions 版本由 Dependabot 追蹤；新筆記照 `AGENTS.md` 流程進 `notes/`。
