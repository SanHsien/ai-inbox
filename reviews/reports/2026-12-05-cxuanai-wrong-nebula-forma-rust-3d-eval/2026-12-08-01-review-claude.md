# 獨立審查報告：2026-12-05-cxuanai-wrong-nebula-forma-rust-3d-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 09de19f8887e287e5b93d21aa07d36a4c3dba427ddbb80f966fb6957608088a3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-cxuanai-wrong-nebula-forma-rust-3d-eval

- 審查日：2026-12-08；範圍：facts、evidence、task_impact
- 內容雜湊（review_ledger.analysis_text）：`09de19f8…a3`，與派工一致

## 1. 原始資料讀完度（source）

不在本次範圍。Threads 貼文與留言未讀，沿用作者聲明 `full`。

## 2. 事實查核（facts）

以 `gh api repos/wrong-nebula/forma`（現已轉址到 `wrong-nebula/sculta`）、README 現版與 2026-12-05 當日版本（commit `d9c8741a`）、npm registry 核對：

| 筆記主張 | 結果 | 出處 |
|---|---|---|
| 倉庫 wrong-nebula/forma、GPL-3.0、建立 2026-12-02 | 確認（授權全文為 GPL-3.0-or-later，minor） | https://github.com/wrong-nebula/sculta（README License 段） |
| 8,815 stars / 714 forks | 屬寫作當時快照，無法回溯；現為 13,569 / 1,109，量級合理 | gh api |
| 定位為「headless Blender's 3D mesh modeling, boolean, and studio-preview workflow」 | 確認 | README 第 9 行 |
| 原生 ~1.7–1.8 MB、WASM ~0.8–0.99 MB、953 MB、~530× | 確認 | README 指標表 |
| 15.3 ms vs 1,306.8 ms、77–89× | 確認 | README 指標表 |
| tokens 84,551 vs 294,661、3.49×、最高 15.5× | 確認 | README 指標表 |
| 記憶體 ~6–14 MB vs 223 MB | 確認 | README 指標表 |
| MCP 4 工具、900 tokens | 確認（eval/inspect/tx/export，o200k） | README MCP 段 |
| Forma-Pipe、語義選擇器、lint 四類接觸（INTERSECTING/CONTACT/NEAR_GAP/DISJOINT） | 確認 | README Features |
| 匯出含 `.step`（平面多面體） | 12-05 版確認（faceted planar-face）；12-06 起加入 opt-in 解析 B-Rep STEP，現版 README 已改寫（minor，時效性） | commit `d9c8741a` README 第 28 行；現版 README Features |
| 無骨骼動畫、無 Cycles/EEVEE | 核心引擎確認；README 現另列同組織配套引擎 BoneDry（綁骨動畫）、Jolteon（打光算圖），屬補充（minor） | README「Cross-engine goal planner」段 |
| `npx -y forma-3d`、`forma lint` 指令 | **專案已於 2026-12-07 全面改名 Sculta**，npm `forma-3d` 已標 deprecated「Renamed to sculta-3d」，CLI 改為 `sculta` | commit「chore: full rename from Forma to Sculta…」（2026-12-07T13:30Z）、`npm view forma-3d deprecated`、https://www.npmjs.com/package/sculta-3d |

改名發生在筆記寫成之後，非作者錯誤；但待辦 T-20261205-06 的實作指令與產出檔名全建立在舊套件名上，照做會跑已棄用、不再更新的 `forma-3d`，屬「會誤導待辦實作的前提」，列為 blocking。

## 3. 證據分級（evidence）

- 一手已確認：上表 README／gh api／npm 各項。
- 筆記已註明效能數字為「專案自測基準」，語氣恰當。
- 「作為獨立 CLI 呼叫沒問題、內嵌閉源有 GPL 傳染義務」屬一般 GPL 解讀（推論），非專案官方說明；語氣尚可，minor。

## 4. 已完成任務產出（task_impact）

- T-20261205-06：未完成（`[ ]`），`docs/forma-rust-3d-eval.md` 不存在，無既有產出受影響。待辦本身的指令（`npx -y forma-3d`、`forma lint`）與目標檔名受改名影響，已列於 findings。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "執行方式／T-20261205-06：npx -y forma-3d、forma lint", "problem": "專案 2026-12-07 已全面改名 Sculta；npm forma-3d 標 deprecated（Renamed to sculta-3d），CLI 改名 sculta、倉庫轉址 wrong-nebula/sculta。待辦照做會測已棄用套件", "evidence": "https://www.npmjs.com/package/sculta-3d ；https://github.com/wrong-nebula/sculta （commit 2026-12-07 chore: full rename from Forma to Sculta）", "fix": "加註改名（Forma→Sculta，2026-12-07），待辦指令改 npx -y sculta-3d／sculta lint，倉庫連結改 wrong-nebula/sculta；產出檔名可視需要改 sculta"}], "task_impact": []}
```
