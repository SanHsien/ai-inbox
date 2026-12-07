# 獨立審查報告：2026-10-18-multi-agent-factory-magpie-herdr-routing

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 60e888194679cba2f715c53f8e4dc428b3059efca5f593537a6d09f9de38ccbd
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-10-18-multi-agent-factory-magpie-herdr-routing

- 筆記：`notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md`（只讀，沒有改）
- 審查範圍：facts、evidence、task_impact
- 審查日：2026-12-07
- 結論：**changes_requested**，blocking 更正 1 處（ORCA／OrcaRouter 把兩個不相關的產品寫成一個工具，來源連結也是 404）；其餘都是 minor。

## 1. 原始資料讀完度（source）

不在本次範圍。source_review 照抄作者聲明 `partial`。

## 2. 事實查核（facts）

### 已確認無誤（一手來源）

| 筆記主張 | 結果 | 出處 |
|---|---|---|
| magpie 用 Go 寫、MIT 授權、官網 usemagpie.ai | 正確 | GitHub API `repos/yetone/magpie`（language=Go、license=MIT、homepage=https://usemagpie.ai） |
| herdr 用 Rust 寫、Apache-2.0、官網 herdr.dev | 正確 | GitHub API `repos/herdrdev/herdr`；https://github.com/herdrdev/herdr README（「one rust binary」、license 段） |
| 閘道 `127.0.0.1:3425`，四種協定互相轉譯 | 正確 | https://github.com/yetone/magpie README「How it fits together」 |
| 架構圖寫 fail-over／smart／pace | 架構圖本身確實只畫這三種 | `site/public/img/architecture.svg`（repo 內檔案） |
| 機密遮罩：送出前換佔位符、回來再還原，代價是模型看不到真值 | 正確 | magpie README「Privacy masking」 |
| 每日上報 1 次使用統計（隨機 ID、版本、系統、agent、供應商／模型） | 正確 | magpie README「Privacy」段 |
| 會讀本機各 agent 的登入檔與鑰匙圈來發現訂閱 | 正確（README 寫 Claude Code、Codex 的檔案與 Keychain，可關） | magpie README「Supported agents」上方說明 |
| Smart 路由：到期優先、90% 水位往後排、限流／失敗的往後排、快取值得留就黏住同帳號 | 大致正確 | magpie `docs/reference.md`（路由順序第 3、5、6 點；Quota first 90%／98% 門檻） |
| issue #606：經 magpie 用 Claude 訂閱走 `claude -p`、系統提示詞疊加、最多 6 個程序／閒置 1 小時、貢獻者實測 1.8–2 倍 | 正確 | https://github.com/yetone/magpie/issues/606（維護者 yetone 與貢獻者 Guuuu233 留言） |
| herdr 狀態 working／blocked／idle；agent 可透過 CLI 與 socket API 開 pane、互相下指令 | 正確 | herdr README（「never hunt for the stuck one」「agent-native」兩條） |
| herdr 有 Windows 安裝指令 | 正確 | herdr README「install」段 |

### Blocking 更正

1. **1.2 第 3 點「`ORCA` / `OrcaRouter`（智慧動態模型路由與多 Agent 開發環境）」與第 31 行來源連結 `https://github.com/orcarouter`**
   - 問題：這是兩個不同團隊的不同產品，筆記把它們寫成同一個工具的兩部分。
     - OrcaRouter 是 Continuum AI 的 LLM 路由服務／論文，官網 orcarouter.ai。出處：https://www.orcarouter.ai/it/blog/what-is-an-llm-router 、https://www.alphaxiv.org/abs/2605.30736
     - 用 git worktree 平行跑多個 coding agent 的 Orca 是 Stably 的 `stablyai/orca`（MIT，官網 orca.dev）。出處：https://github.com/stablyai/orca
   - 筆記放的 `github.com/orcarouter` 查 GitHub API `users/orcarouter` 回 404，連結無效。
   - 第 0 段引用的 `@lihuaizhi` 把「Orca」放在多 Agent 編排層，指的應是 stablyai/orca，不是 OrcaRouter。
   - 建議改法：拆成兩項。「OrcaRouter（Continuum AI，orcarouter.ai）：依 prompt 分流到不同模型的路由服務」與「Orca（stablyai/orca）：用 git worktree 隔離平行 agent 的桌面工作環境」。第 31 行連結換成上面兩個網址。

### Minor（不計入 corrections）

- 1.2 第 1 點把路由策略寫成「fail-over／smart／pace」：這是照架構圖寫的，但 README 與 reference 的實際模式是 `smart`、`order`、`rotate`、`usage`、`pace`、`weight`、`fast`。建議寫「架構圖列三種，實際模式見 README Routing groups 表」。
- 1.2 第 1 點「機密遮罩」沒寫**預設關閉**，要到 Settings → Privacy 打開（README 原文寫明）。建議補一句。
- 1.2 第 1 點把 Aider 列為例子，但 magpie README 的 Supported agents 清單沒有 Aider（任何能設 base URL 的工具都能接閘道，所以不算錯）。
- 1.2「混搭」寫 DeepSeek-V3/R1：README 現行範例是 `deepseek-v4-pro`。這是時間差，不算錯。
- 星數（3.7 萬／5.1 萬）是 11-16 的數字，12-07 查到 46,474／54,580。筆記已註明查詢日期。
- frontmatter `author` 與第 32 行把來源作者寫成「yetone & herdrdev 社群實戰者」，容易讓人以為原貼文是兩位工具作者寫的。原貼文作者其實不明。建議寫「原 Threads 作者不明；工具作者：yetone（magpie）、herdrdev（herdr）」。

## 3. 證據分級（evidence）

- 一手來源已確認：上表各項，以及第 0 段對 magpie README 圖片、herdr README 的描述。
- 二手來源：issue #606 的「1.8–2 倍」是單一貢獻者在改過的 0.1.660 上測的。筆記第 81 行有寫「樣本不大」，標示妥當。Minor 補充：同一 issue 後來有反例（isjiajia01 測到 `-p` 路徑約 $25–35／100%，接近互動式），維護者也說沒有自己的對照數據，不下結論。建議第 159 行「約為互動式的一半」補註「有反例，未定論」。
- 2.4 節 FB 貼文的說法：「Grok 端點只檢查標頭」、`@Solarian Felaray` 停權回報等，都已標明出自貼文或留言，屬二手，語氣可以接受。「75%~90% 快取節省」「掛起 20 秒重試」也已自己標成推估。
- 推算／未查證：1.1 的「集中資料中心與打卡」「Obsidian 交接單」「分派前查額度 hook」三支柱，在 1.1 與 2.1 用的是事實語氣（例如「精準揭示了一線實戰者」「對話中的做法」）。不過第 0 段（第 53、69 行）已明寫這三項找不到任何外部出處，所以列為 minor：建議在 1.1 框圖上方加一行「1、2、5 項無外部出處可對（見第 0 段）」。

## 4. 已完成任務的產出檔（task_impact）

| 任務 | 產出檔 | 檢查結果 |
|---|---|---|
| T-20261026-28 | `docs/grok-herdr-agents-bootstrap.md`（164 行） | 沒有提到 ORCA／OrcaRouter。第 56 行寫的 herdr 狀態 idle／working／blocked／done，與 README 加上示範影片的觀察一致。**不受影響** |
| T-20261018-15 | SanHsien/agent-relay `docs/reports/2026-10-20-windows-session-control.md` | 談 magpie 與 herdr 的部分與一手來源一致（Windows binary、預設掃登入檔可用 `MAGPIE_NO_ACCOUNTS=1` 關），沒有提到 ORCA。**不受影響** |
| T-20261018-16 | SanHsien/agent-relay `agent_relay/advisor.py`、`docs/evidence/2026-10-20-t16-advisor.md` | 依據的是「分派前查額度」的設計想法，不是對 magpie 或 ORCA 的事實主張。**不受影響** |
| T-20261031-46／47／48 | 未建立（標為不做） | 無產出檔 |

找到的錯誤前提沒有影響任何已完成產出。

```json
{"verdict": "changes_requested", "source_review": "partial", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "1.2 第 3 點「ORCA / OrcaRouter（智慧動態模型路由與多 Agent 開發環境）」及來源連結 https://github.com/orcarouter", "problem": "把兩個不同團隊的產品寫成同一工具：OrcaRouter 是 Continuum AI 的 LLM 路由服務（orcarouter.ai）；用 git worktree 隔離平行 agent 的是 Stably 的 stablyai/orca（orca.dev）。github.com/orcarouter 帳號不存在（GitHub API 404）", "evidence": "https://www.orcarouter.ai/it/blog/what-is-an-llm-router ; https://www.alphaxiv.org/abs/2605.30736 ; https://github.com/stablyai/orca", "fix": "拆成 OrcaRouter（Continuum AI，prompt 分流路由）與 Orca（stablyai/orca，worktree 平行 agent 工作環境）兩項，第 31 行連結改為上述官方網址"}], "task_impact": []}
```
