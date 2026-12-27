---
id: "2026-11-29-casper-lu-director-work-claude-hooks-eval"
title: "Facebook「Claude Code 實戰 5 大踩坑與純 Python Hook 工具包 DIRECTOR-WORK」評估"
source_url: "https://www.facebook.com/groups/1224997379198346/posts/1461272285570853/"
source_platform: "Facebook (Claude Taiwan) / GitHub"
author: "Casper Lu"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-27"
source_review: full
revised_by: "codex/gpt-6.2-sol@01a2b715-b1f9-7573-a227-437aa1d819b4"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 15
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 15 則／平台顯示 15。先前紀錄：已讀取完整貼文、1 張附圖與 9/13 則可見留言（7 則主留言＋2 則回覆）；其餘 4 則留言與精確發佈時分秒因 Facebook 未登入限制未展開。"
tags:
  - claude-code
  - hooks
  - director-work
  - security
  - handoff
status: done
cluster: 1
cluster_role: "Hook防呆與交接"
short_title: "DIRECTOR-WORK防呆"
---

# Facebook「Claude Code 實戰 5 大踩坑與純 Python Hook 工具包 DIRECTOR-WORK」評估

- **來源連結**：[Casper Lu 於 Claude Taiwan 貼文](https://www.facebook.com/groups/1224997379198346/posts/1461272285570853/)（短分享網址 `https://www.facebook.com/share/p/16Rjvsstu6L/`；約 `2026-11-28`–`29` 發布，~314 互動、13 則留言、117 分享）
- **專案網站與倉庫**：[DIRECTOR-WORK 說明頁](https://scottpuppylu.github.io/DIRECTOR-WORK/) ｜ 基板 [`scottpuppylu/DIRECTOR-WORK`](https://github.com/scottpuppylu/DIRECTOR-WORK)（`v3.0.0`，`MIT`，`2026-11-28` 發布）
- **平台衍生版本**：[`cld-DIRECTOR-WORKER`](https://github.com/scottpuppylu/cld-DIRECTOR-WORKER)（`3.0.0-cld.1`）、[`cdx-DIRECTOR-WORKER`](https://github.com/scottpuppylu/cdx-DIRECTOR-WORKER)（`3.0.0-cdx.11`）、[`agy-DIRECTOR-WORKER`](https://github.com/scottpuppylu/agy-DIRECTOR-WORKER)（`3.0.0-agy.7`）、[`dsh-DIRECTOR-WORKER`](https://github.com/scottpuppylu/dsh-DIRECTOR-WORKER)（`3.0.0-ds.8`）
- **發布平台 / 作者**：`Facebook (Claude Taiwan)` / `Casper Lu`
- **分析日期**：`2026-11-29`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點

- **作者圖片**（`1/1` 張）：`DIRECTOR-WORK 系列` 深色官網截圖，呈現「基板（`DIRECTOR-WORK 3.0.0`）＋四平台衍生版（Claude Code、OpenAI Codex、Google Antigravity、DeepSeek）」架構與對應版本號。
- **網友留言重點**（未登入讀取 `9/13` 則）：
  - `羅玉娟` 與 `Howard Chen` 討論把大量 Skills 寫在 Chat 與在 Code 跑長專案的 Token／速度權衡（先在 Chat 寫好規格再交給 Code 執行，開新對話寫交接檔）。
  - `侯鐘堡` 認同重度使用後規則一多仍會遇到大專案混亂問題；`陳衍龍` 提問「審查部份是否會叫同一個 AI 問？」（尚未見作者回覆）。
- **官方 GitHub 實查**：
  - `scottpuppylu/DIRECTOR-WORK` 為 MIT 授權、純 Python 標準函式庫零外部相依實作，將規格與閘門文件拆為 `docs/01`–`14` 與 `templates/`（含 `.gitleaks.toml`、`GATE_FEASIBILITY.md`、`GATE_VERDICT.md`）。
  - `cld-DIRECTOR-WORKER` 實作 `adapters/claude/post_tool_hook.py`、`spec_gate_hook.py`、`hooks.py`、`GATE_RULES.json`；`agy-DIRECTOR-WORKER` 實作 `adapters/antigravity/hooks.antigravity.json`、`agy_hook_bridge.py`、`agy_guard.py`、`agy_audit.py` 與 `dw-blind-reviewer.md`。
- **對分析的影響**：透過實查確認 `DIRECTOR-WORK` 不只支援 Claude Code，已直接提供 Antigravity 適配器（`agy-DIRECTOR-WORKER`），其跨平台 Hook 橋接與單行程分派設計對本機多平台環境具備直接參考價值（採納前須先經安全掃描、只讀檢閱）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者與專案）**：`Casper Lu`（`scottpuppylu`），MIT 開源 `DIRECTOR-WORK 3.0.0` 作者。
- **What（五大實戰痛點與解法）**：
  1. **規則寫在 `CLAUDE.md` 會被遺忘**：改以專案層級 `.claude/settings.local.json` 掛 `PreToolUse` Hook 搭配 `"onFailure": "block"`（Claude Code `2.1.295+`），規格未鎖定前直接從工具層攔截改碼與派工；並將 `.claude/settings.local.json` 寫入 `.git/info/exclude` 避免污染團隊 `.gitignore`。
  2. **多支 `PostToolUse` Hook 造成工具呼叫延遲**：在 Claude Code 中將「操作稽核紀錄」、「輸出機密遮罩（透過平台 `updatedToolOutput` 介面）」與「防 Prompt Injection 掃描」收斂成**單一一支 `PostToolUse` Python 分派器**，僅啟動一次直譯器、讀一次 `stdin` 並合併回傳 `hookSpecificOutput`。需注意實作涵蓋範圍限制：依 [`tools/audit_log.py`](https://github.com/scottpuppylu/cld-DIRECTOR-WORKER/blob/main/tools/audit_log.py#L316-L326)，其 `masked_output()` **僅處理 `Bash` 工具的 `stdout`／`stderr`（檔頭亦明載 PowerShell 尚未驗證、保留原樣），其餘工具不經 `masked_output()` 遮罩**，不可將 Claude 平台介面支援等同於該工具包全面實作（另依 `agy-DIRECTOR-WORKER` README，Antigravity Hook 不支援 `updatedToolOutput`，改採執行前阻擋憑證讀取與稽核紀錄遮罩；實際攔截效果未驗證，且 Claude README 亦明示規格閘門屬護欄而非安全邊界）。
  3. **不可輕信「All Tests Passed」與單純 `git diff`**：驗收時聯集檢查「已提交＋暫存＋工作區＋未追蹤檔案」，並依設定條件提供兩種不同測試保護機制：**`scope_check.py`（[`#L228-L258`](https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/tools/scope_check.py#L228-L258)）**在設定有 `protected_tests` 或鎖定路徑時，允許既有測試檔尾端追加而禁止改舊測試；而 **`TESTS_LOCKED` 整檔雜湊檢查（[`safety_gate.py#L383-L419`](https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/tools/safety_gate.py#L383-L419)）**則要求檔案內容完全不變，連尾端追加都會失敗（若兩者皆未設定鎖定條件則無此限制）。同時比對 `PostToolUse` 真實指令紀錄，交付前甚至從 Git objects 匯出至暫存目錄乾淨重跑測試。
  4. **黑名單指令過濾永遠有繞過法**：採分層防護——`settings` 中用 `permissions.deny` 直接封鎖 `Read` 讀取 `.env*`、`*.pem`、`*.key`、`~/.ssh/**`，加上環境變數 `"CLAUDE_CODE_SUBPROCESS_ENV_SCRUB": "1"`，並以獨立 `git worktree` 隔離多 Agent 開發。
  5. **跨對話交接檔只掃過去沒讀懂**：嚴格限制狀態檔格式與大小檢查，且開局必讀文件鏈連同平台規則上限為 24 KB（註：提供文件僅支持狀態檔大小檢查與文件鏈 24 KB 上限，開局自動注入機制本身尚未取得實作證據，列為未確認）；並針對**變體發版前的換手測試**（固定版本範本 `templates/DIRECTOR_HANDOFF.md` 為 15 題至少答對 14 題，日常接手則先驗證交接資料並依恢復程序處理）設計「開卷考題」，本機 `T-20261129-02` 擬評估調整為 3–5 題作為新對話開工門檻（屬自行調整方案）。
- **Why（核心痛點）**：解決長對話遺忘規則、多支 Python Hook 累加延遲、AI 偷改斷言假報綠燈、黑名單繞過外洩機密，以及跨對話交接失真五大問題。
- **How（單行程分派與分層防線架構）**：
  ```text
  PreToolUse (onFailure: block) ──▶ 規格未鎖定禁止改碼/派工
       │
       ▼
  工具執行（permissions.deny + ENV_SCRUB=1 + git worktree 隔離）
       │
       ▼
  單一 PostToolUse 分派器（1 次 Python 行程）──▶ 稽核紀錄 + 機密遮罩 + Injection 掃描 ──▶ 合併 hookSpecificOutput
       │
       ▼
  交接與驗收 ──▶ Git objects 乾淨重跑測試 ＋ 交接驗證／變體發版開卷測試（日常開工檢核為本機擬議調整）
  ```
- **When & Where（適用場景）**：Claude Code / Antigravity / Codex 中大型長週期專案開發、多 Agent 派工與機密防護。
- **Key Metrics / Numbers**：純 Python 標準函式庫零外部相依；`DIRECTOR-WORK 3.0.0`；將 3 支 `PostToolUse` 腳本合併為 1 支單行程分派器以消除重複啟動直譯器延遲。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `C:\GitHub\agent-assets` 與全域 Hook / `verify_agent_skill_pack_safety.py`：本機環境已具備 `CLAIM-EVIDENCE GUARD` Stop hook 與 `agent-safety-checks`，但可借鏡「單行程 `PostToolUse` 分派器」降低多支 Python Hook 的啟動延遲，以及 `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1`、`permissions.deny` 與 `.git/info/exclude` 實務細節。
  - `~/.gemini/config/skills/agent-handoff/SKILL.md`：現行交接檔偏重結構化摘要，尚未引入「開卷檢核題」驗證新對話是否真正讀懂設計決策與禁區。
- **落差與採納判斷**：
  - **值得採納**：單行程 `PostToolUse` 分派器架構、`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` + `permissions.deny` 分層防禦、`.git/info/exclude` 本機設定隔離，以及交接開卷檢核題機制。
  - **安全把關**：屬外部第三方倉庫，**嚴禁未經檢驗直接安裝執行**；須先以 `SkillSpector` / `verify_agent_skill_pack_safety.py` 唯讀掃描並人工檢閱原始碼。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261129-01`**｜**[優先級：中]** 唯讀檢閱 `scottpuppylu/cld-DIRECTOR-WORKER` 與 `agy-DIRECTOR-WORKER` 之單行程 `PostToolUse` 分派器與安全設定，整理可採納項目至 `docs/director-work-hooks-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\director-work-hooks-eval.md`
  - **具體做法**：
    1. 唯讀檢視 `cld-DIRECTOR-WORKER`（`adapters/claude/post_tool_hook.py`、`spec_gate_hook.py`）與 `agy-DIRECTOR-WORKER`（`adapters/antigravity/agy_hook_bridge.py`、`hooks.antigravity.json`、`agy_guard.py`），必要時執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>` 掃描（不執行其安裝腳本）。
    2. 分列 Claude 與 Antigravity 平台能力與工具包實作限制（Claude 平台支援 `updatedToolOutput`，但 `cld-DIRECTOR-WORKER` 之 `masked_output()` 僅處理 `Bash` `stdout`/`stderr`，且檔頭明列 PowerShell 未驗證、其他工具略過；Antigravity 不支援 `updatedToolOutput`，改採執行前阻擋憑證讀取與稽核紀錄遮罩），評估「單行程 `PostToolUse` 分派器」、「`PreToolUse` + `onFailure: block`」、「`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1`」與「`permissions.deny` + `.git/info/exclude`」與本機現有 Hook 之差異及待驗證項目。
  - **驗收標準（DoD）**：產出 `docs/director-work-hooks-eval.md`，完整記錄檢閱檔案路徑、安全掃描結果與具體採納建議，且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：產出 docs/director-work-hooks-eval.md（含 cld/agy-DIRECTOR-WORKER 固定 SHA 唯讀檢閱、verify_agent_skill_pack_safety.py 掃描與平台限制對照）；verify_inbox.py 通過

- [x] **`T-20261129-02`**｜**[優先級：低]** 完成交接「開卷檢核題（Open-book Quiz）」與位元組上限的導入規格及模擬（`docs/director-work-hooks-eval.md` 第 4 節，規格尚待寫入 `agent-handoff` Skill）
  - **目標範圍**：`~/.gemini/config/skills/agent-handoff/SKILL.md`
  - **具體做法**：
    1. 唯讀參考 `scottpuppylu/DIRECTOR-WORK` 之 `docs/06_resume_lossless.md` 與 `templates/DIRECTOR_HANDOFF.md`。
    2. 評估在 `agent-handoff/SKILL.md` 兩階段彙整流程加入「交接檔核心區位元組上限」與「3–5 題開卷檢核題（本機擬議調整：明定題數、通過門檻、標準答案與測驗結果分存路徑，接手方須達標才准開工）」的可行性，決定採納設計或調整方式。
  - **驗收標準（DoD）**：產出 `docs/director-work-hooks-eval.md`（無論採納與否皆以此檔為共同驗收產物，記錄採納決定、`~/.gemini/config/skills/agent-handoff/SKILL.md` 變更證據或不採納理由、題數／通過門檻／答案與結果分存位置，以及一次模擬交接問答實測結果），且 `python tools/verify_inbox.py` 通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：於 docs/director-work-hooks-eval.md 第 4 節完成 Open-book Quiz 與`HANDOFF.md` 上限評估（核心接手區 8 KiB、含題目全檔 12 KiB，見 `docs/director-work-hooks-eval.md` 第 4.3 節）、題數/門檻/分存規格、未直改目錄外 Skill 之理由及 4/4 模擬實測；verify_inbox.py 通過

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 15 則／平台顯示 15。
- 影響：補強原結論，未推翻。
- 留言者：交接開卷考他改為先答三題（需求邊界、不能碰的檔案、驗收方式），答對才動手
- 留言者：建議 CLAUDE.md 用 @ 分層分類指向下游文件，再配合 hook
- 留言者：質疑已有 plan mode 是否還需要 hook（無人回覆）
- 留言者 問審查是否叫同一個 AI，可見留言中仍無作者回覆
- 以上留言內容為個人說法，未另行查證。
