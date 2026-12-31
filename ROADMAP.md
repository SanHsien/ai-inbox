# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。
> 筆記、任務與資產數量以自動產生的索引為準。遠端狀態請按下列版本核對。

## 現況

本庫是個人 AI 情報筆記與跨 Agent 任務總管。請從 [待辦與近期筆記](README.md)、[歷史索引](docs/ARCHIVE_INDEX.md)、[主題集群](docs/CLUSTERS.md) 與 [工具和資產](docs/CATALOG.md) 查目前清單。修改筆記後執行 `python tools/build_index.py` 和 `python tools/verify_inbox.py`。

2026-12-27 核對 `1d4c02f` 時，[CI Contract Verification](https://github.com/SanHsien/ai-inbox/actions/runs/52063491154) 和 [CodeQL](https://github.com/SanHsien/ai-inbox/actions/runs/52063491144) 均成功，開放中的 issue 和 PR 都是 0。第五代交接的 12 項任務已結案，詳見[覆核紀錄](REVIEW.md)。2026-12-25 記錄的 Dependabot 和 Code scanning 告警均為 0，main 已關閉強制推送。依賴檔豁免見 `.github/dependabot.yml`。

### 開工前審查

`claim` 遇到待審筆記會先登記需求。以 `python tools/review_pipeline.py queue` 查看本機已登記項目，依 [審查程序](docs/source-review-sop.md) 審修後再認領或結案。非強模型的結果另需強模型覆核。MiniMax 連結修正已於 `9a65100` 通過複審。

## 近期：可以直接動手
| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做
| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 剩餘 `partial` 筆記 | 找到原始貼文的新線索（作者帳號、轉貼、搜尋引擎收錄）、K-harness 重新公開、文首題圖恢復截取，或補齊影片畫面截圖與需登入之社群回覆 | 2026-12-23 已完成 8 篇來源找回與登入態留言／影格補讀（`6c6f5d5`、`d8b86bd`、`eb268bd`）；當時 `source_review: partial` 共 81 篇，涵蓋來源查無／404、跨域 iframe 阻擋、需登入留言區／隱藏回覆與未觀看介紹影片等情形。不整批補讀，只在某篇要開工或取得新線索時處理；補讀完整來源或取得新線索後依 SOP 第 3 節改為 `full`（若要開工再按需送審），`verify_inbox.py` 通過（現行清單以 `rg -n "source_review: partial" notes/` 為準） | Claude Opus | [重審 SOP](docs/source-review-sop.md) 第 5 節、[本輪修正](REVIEW.md#18-三篇筆記-fix-道修正2026-11-25)、`6c6f5d5`、`d8b86bd`、`eb268bd` |
| Windows 常駐 Agent 人工設定與恢復驗收 | 維護者確定要部署，已確認既有排程 owner、登入前提與本機回復管道 | 基準階段的唯讀摘要、睡眠原值與 unknown 項釐清已於 2026-11-19 做完（工具原本讀不到睡眠值的錯已修）。剩下都要維護者在場：基準的 owner 核對、保存工作、本機回復方式；外網、鎖屏、登出、重啟、有界限觀察另需第二台裝置。分別記結果與限制，不以一次成功稱 24×7 穩定 | 維護者 | [維運規格](docs/windows-24x7-agent-ops-spec.md)的人工驗收表、[唯讀證據](docs/evidence/windows-agent-ops-readonly-check.md) 2026-11-19 一節 |
| 重新確認 `av>=14,<17` 固定版本是否還需要 | `faster-whisper` 發布高於 1.2.1 的版本（2026-12-25 `pip index versions faster-whisper` 最新仍為 1.2.1） | 2026-11-27 已在乾淨 venv 以 `av` 19.0.2 實跑 `tools/video_transcript.py`：exit 0，執行期 patch 有效；未 patch 的 `decode_audio()` 仍報 `metadata_errors` 錯，故 pin 保留給直接使用 `faster-whisper` 的情境，說明已更新於 `docs/video-transcript-howto.md`。新版 `faster-whisper` 發布後，在乾淨 venv 不經 patch 直接呼叫 `decode_audio()`，通過就刪 pin 與 patch | Claude Sonnet | `2ce397d`、`docs/video-transcript-howto.md` 陷阱表；freshness 深掃報告（2026-10-28）「未處理／留意」 |
| 新增依賴宣告檔時改用 dependency-freshness workflow | repo 新增 requirements／pyproject，或 `assets/inbox-band-mod` 補上 package.json | 加上含 `check_dependency_freshness` 的 workflow，並在同一 commit 刪掉 `.github/dependabot.yml:3` 的 `fleet-waiver`；`python -m fleet_ops audit`（repo-fleet-ops）該 repo freshness 欄不再是 `w` | Claude Sonnet | `.github/dependabot.yml:3`；freshness 深掃報告（2026-10-28） |

## 刻意不做
| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 審查紀錄加簽章（SSH／GPG） | 能推 main 的 agent 都拿得到本機金鑰，簽章擋不了它們，只多一層維護；現行做法是報告檔、內容雜湊與 git 歷史留痕 | 審查改由本機以外、金鑰不共用的服務執行 |
| 把文件類 `verify_*` 擴充成段落限定的關鍵字驗證 | 關鍵字型裁判可被打亂行序繞過，已決定改做能攔真錯誤的檢查 | `docs/external-judge-audit.md` 第 5 節的前提改變 |
| 改工具的 emoji 輸出以相容 cp950 | 只影響本機非 UTF-8 終端，CI 為 UTF-8；本機以 `PYTHONUTF8=1` 即可 | 維護者要在非 UTF-8 終端日常執行這些工具 |
| 為了讓稽核欄位變綠而加沒有保護作用的 workflow | 沒有依賴宣告檔，freshness 以 waiver 登記才是誠實表達 | 出現依賴宣告檔（見中期） |
| 為 `verify_story_structure.py` 的非預期輸入型別加完整錯誤訊息 | 退出碼本來就是 1，只影響訊息 | 有人在自動化流程中依賴其錯誤訊息文字 |
| pii-guard 隔離動態驗證 | [唯讀評估](docs/pii-guard-readonly-assessment.md)的裁決是暫不採納，不採納就不需要驗證（2026-12-31 決定） | 決定要採用 pii-guard；屆時依評估第 8 節只用假資料驗證 |
| target-story 編輯器匯出檔轉成驗證器輸入 | 沒有人在用這條流程（2026-12-31 決定） | 實際要用編輯器產出、再交給 `tools/verify_story_structure.py` 檢查時 |
| 把剩下的工具各自獨立成 repo，包括 `generate_dod_verifier.py` | 目前只有本 repo 的文件與測試引用；它依賴 `build_index`、`task_cli`，拆開後兩邊都要維護（2026-12-31 決定） | 有另一個 repo 真的要用它 |
| 為單一技巧新建或 fork repo | 艦隊已有 123 個 repo，每個都要維護；新做法優先補進既有 repo（2026-12-31 決定） | 維護者指定，或有明確、會持續使用的需求 |

## 維護方式

自有 repo，直推 `main`，無 release 節奏；改動前跑 `python -m unittest discover -s tests` 與 `python tools/verify_inbox.py`（與 CI 相同）。動到 `assets/shader-hero-demo/` 或 `templates/zero-build-hero-injector-skill.md` 時，另外設 `AI_INBOX_BROWSER_TESTS=1` 跑瀏覽器端到端測試（需 Playwright；CI 不跑這部分）。GitHub Actions 版本由 Dependabot 追蹤；新筆記照 `AGENTS.md` 流程進 `notes/`。
