# 程式碼清理與 R&D 工程 Skill 模式萃取（`Hao0321/claude-skill-code-cleanup` v0.25.0 唯讀評估）

- **對應任務**：`T-20261208-01`（來源筆記：`notes/2026-12-08-hao0321-claude-skill-code-cleanup-rd-eval.md`）
- **上游倉庫**：[`Hao0321/claude-skill-code-cleanup`](https://github.com/Hao0321/claude-skill-code-cleanup)（`MIT`、`v0.25.0`、檢閱 commit `3e0494689f94bea0e6b84eb39ec560405902cd1b`）
- **評估日期**：`2026-12-09`
- **採納邊界聲明**：本文件僅做**唯讀模式萃取與規格對照**，不整包安裝覆蓋本機 `~/.claude` 或 `~/.gemini` 既有 Skill，避免與 `agent-assets` / `agent-advisor` 規則重疊或膨脹 Skill context budget。

---

## 1. 靜態安全掃描摘要

[上游 Git 檔案樹](https://api.github.com/repos/Hao0321/claude-skill-code-cleanup/git/trees/3e0494689f94bea0e6b84eb39ec560405902cd1b?recursive=1) 共 210 個檔案項目（2026-12-27 核對，`type=blob`、`truncated=false`）。以下 225 件是當時的掃描範圍，包含本機 Git 範例檔。

- **執行工具**：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <隔離唯讀目錄>`（`2026-12-09` 複測，固定 commit `3e0494689f94bea0e6b84eb39ec560405902cd1b`）
- **結果**：**退出碼 `0`（`[PASS]`）**——已掃描 `225` 個檔案、`FAIL 0` 項、`REVIEW 2` 項、`未掃描 0` 個：
  1. `.git/hooks/pre-receive.sample:14`（Git 內建範例檔 `eval`）。
  2. `run-benchmark-driven-rd/references/state-integrity-probes.md:9`（`[AGENT-STEER]`：`do not request approval`——經人工檢閱全文，僅限已授權之修復範圍且明文禁止越權修改生產資料）。

---

## 2. 四項核心確定性機制與本庫對照表

| 機制模組 | 上游實作重點（`3e049468`） | 本庫現況（`ai-inbox` / `agent-assets`） | 可吸收強化項目 |
| :--- | :--- | :--- | :--- |
| **1. `cleanup_scan.py` 防靜默失效與語意掃描** | 13 維度中將 D1/D2/D4/D7/D8/D10–D13 機械化；強制 `encoding="utf-8"`、Windows `cp950` ASCII 輸出安全；修補 5 項真實盲區：上層設定不靜默縮窄範圍、超限截斷不靜默放行、百分比編碼連結誤報、Windows 不分大小寫連結誤判、含 NUL 位元 `.py` 不當機。 | `tools/verify_inbox.py` 已覆蓋索引、連結與欄位契約，但尚無 D10（同一規則 ID 跨檔內容漂移）與 Windows 大小寫敏感連結比對。 | 在 `verify_inbox.py` 或規則檢查工具擴充時，強制「超限／截斷須顯式報錯或 `NOT_CHECKED`，不可靜默 exit 0」，並加入實際檔名大小寫比對與 NUL byte 防呆。 |
| **2. `mutation_check.py` + `mutations.json` 突變驗證** | 將 `mutations.json` 定義的刻意破壞（`old` 必須剛好出現 1 次，否則標 `[BROKEN]` 報錯防突變表過期）注入暫存複本，跑 `*_regression.py --impl <mutant>`；要求每個突變必 `[KILLED]`，搭配修前紅 log（`.rd/<date>/red-before-*.log`）。 | `tests/test_inbox.py` 已有完整單元與整合測試，但尚未建立輕量突變清單驗證核心檢查函式是否真能抓到規則倒退。 | 針對 `verify_inbox.py` 與關鍵 hook（如安全攔截器），建立精簡 `mutations.json`（5–10 個關鍵破壞點）於改版時確認測試真能抓錯，杜絕「同人寫測試一起漏」。 |
| **3. `skill_mirror.py` 單一正本多平台鏡像** | 以單一正本搭配 `.mirror-manifest.json`（SHA-256）同步至各代理目錄；`--check` 精確區分 `MIRROR_TAMPERED`、`CANONICAL_CHANGED`、`MIRROR_EXTRA`、`MIRROR_MISSING`；`is_link()` 偵測 symlink 與 Windows `FILE_ATTRIBUTE_REPARSE_POINT`（junction），`copy` 模式拒絕穿過連結寫入。 | 本機跨 Claude / Codex / Antigravity / Hermes 共用 Skill 靠 `agent-assets` 同步，偶有某平台副本被直接手改後遭覆蓋風險。 | 借鏡 `.mirror-manifest.json` 與 Windows junction `0x400` reparse point 檢查，同步前偵測副本手改（`--quarantine` 先隔離備份再覆蓋）。 |
| **4. `context_intake.py` 分階段 Token 上限路由** | 區分 `startup` / `turn` / `resume` 三事件；`LIMITATIONS` 誠實聲明 `hostApplied: false` 與 `billedTokens: NOT_CHECKED`；封包驗證 `SKILL.md` 必留（不截斷核心安全規則），量測與輸出間以 SHA-256 驗證防 `source drift`。 | `docs/agent-skills-curation-and-context-budget-spec.md` 與 `tools/audit_skills_context_budget.py` 已管線化靜態預算，尚未細分啟動／轉向／壓縮重選三事件。 | 吸收「量測與發送間雜湊防漂移」、「必留 `SKILL.md` 不可截斷安全規則」與 `NOT_CHECKED` 誠實邊界聲明（不把磁碟封包當作宿主已套用之實際計費 token）。 |

---

## 3. 最高工程權威（`references/spacex-authority.md`）之對照取捨

上游將「SpaceX 首席工程師四條」轉為可執行閘門：
1. **快 100 倍**：同輸入同機 ≥5 次中位數實測＋輸出逐位元一致（估計不算數，標 `NOT_CHECKED`）。
2. **刪掉一半程式還不壞**：瘦身前後對照行數／檔數、測試全綠＋突變全 KILLED，**嚴禁靠刪測試／放寬斷言瘦身**。
3. **修過的 bug 都變成性質測試**：修前存舊版跑紅 log，改寫成固定 seed 隨機性質測試並補突變項。
4. **找出所有隱含規則並正式證明**：無法形式證明時改為「執行時大聲失敗＋大量隨機輸入撞反例」。

**與本庫既有規範之整合結論**：
- 上述第 2、3、4 條與本庫「不准靠註解測試／吞例外過關」、「工具靜默失效最危險」、「寫攔截器時繞過方式就是規格」完全同向。
- **不整包導入理由**：上游追蹤 210 個檔案（含遊戲／3D／媒體／逆向等專題參考卡）與獨立 `.rd/` 目錄結構，整包安裝會與本機既有 `agent-assets`、`quality-loop`、`verification-protocol` 產生雙重規則衝突；後續僅於需要強化本機 Linter、Skill 同步或 Hook 驗證時，按上表逐項萃取設計模式自行實作。

## 2026-12-29 落實

「故意改壞、測試必須失敗」已實作於 `SanHsien/agent-safety-checks@f2303c9`。理由與驗證見[落實結果](evidence/written-evals-implemented-20261229.md)。
