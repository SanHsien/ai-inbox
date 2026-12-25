---
id: "2026-12-21-frankchen-agy-headless-subagent-pitfalls-eval"
title: "Frank（haunchen）《把 Antigravity CLI 作為 Claude Code 子代理》實測：gemini-plugin-cc 掃描、Hydrogen/Neon 基準與 6 個 headless 靜默坑"
source_url: "https://frankchen.tw/claude-code-antigravity-cli-subagent/"
source_urls:
  - "https://frankchen.tw/claude-code-antigravity-cli-subagent/"
  - "https://github.com/haunchen/gemini-plugin-cc"
source_platform: "frankchen.tw / GitHub"
author: "Frank (@haunchen)"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 0
source_replies: 0
source_review_note: "2026-12-21 依貼文線索主動檢索並定位 haunchen/gemini-plugin-cc（MIT、HEAD a728e8c、pushed_at 2026-12-21）與作者文章 frankchen.tw/claude-code-antigravity-cli-subagent/（2026-12-03）；完整讀取文章重點、倉庫 README.md 與 docs/specs/gemini-review.md（D17–D33），並執行 verify_agent_skill_pack_safety.py --pack 靜態掃描，完成後刪除暫存目錄。"
status: archived
cluster: 1
cluster_role: "agy無頭六坑實測"
short_title: "agy-p六坑與Hydrogen/Neon實測"
tags:
  - antigravity
  - agy
  - headless-cli
  - claude-code
  - code-review
  - gemini-4
  - security-audit
---

# Frank（`haunchen`）《把 Antigravity CLI 作為 Claude Code 子代理》實測與 `gemini-plugin-cc` 掃描

- **作者文章**：[`frankchen.tw/claude-code-antigravity-cli-subagent/`](https://frankchen.tw/claude-code-antigravity-cli-subagent/)（`2026-12-03`，Windows 11、`agy 1.5.22`、`Claude Code 2.1.335` 實測）
- **開源倉庫**：[`haunchen/gemini-plugin-cc`](https://github.com/haunchen/gemini-plugin-cc)（`1` star、`MIT`、HEAD `a728e8c`、`pushed_at: 2026-12-21`）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（條款第 6 條本身已於前篇結案；本篇補齊 `agy -p` 在 Windows 實戰的 6 個靜默坑與模型選型基準，不預裝插件）
- **相關交叉參照**：
  - [`notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md`](2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md)（Antigravity ToS 第 6 條官方核對與 `T-20261202-02` 已結案）
  - [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md)（本機派工政策與 Desktop 可見對話偏好）

---

## 0. `haunchen/gemini-plugin-cc@a728e8c` 安全掃描

- **`verify_agent_skill_pack_safety.py --pack` 結果**：**`EXIT=0` `[PASS]`（`FAIL 0`、`REVIEW 28`、`UNSCANNED 0`，掃 116 檔）**
  - `REVIEW [AUTO-HOOK]`（需留意）：`plugins/gemini/.claude-plugin/plugin.json` 含 2 個 `SessionStart` command hook（`check-agent-version.sh`）；`plugins/gemini-images/.claude-plugin/plugin.json` 含 1 個 `PreToolUse` command hook（`intercept-image-read.sh`）。
  - 其餘 `REVIEW` 項為說明文件／規格書提及 `--dangerously-skip-permissions`（強調即便開啟也不影響唯讀工具白名單）與 `eval/test-cases/*.diff` 測試案例字串，以及 Git 預設 `.git/hooks/pre-receive.sample`。
- **工具限制重點**：唯讀 agent 白名單僅含 `view_file` 與 `find_by_name`（無 shell、無寫入、無 MCP）；但作者明載 `--add-dir` 僅設工作區而不圍籬讀寫邊界（`gemini-implement` 的寫入範圍仍無硬性圍欄）。

---

## 1. 6 個 `agy -p` headless 模式不會報錯的坑（Windows 11 實測）

1. **自動拒絕權限仍回 `status: "SUCCESS"` 且 `exit 0`**：未核准動作（例如 hook 觸發 MCP 工具）會被靜默拒絕，回傳 `response: ""` 與 `denied_actions`；無拒絕時該欄位會省略而非 `[]`。腳本須同時驗三關：`.status == "SUCCESS"`、`(.denied_actions // []) | length == 0`、`.response | length > 0`。
2. **未帶 `--mode` 預設為 `auto`（會直接跑 shell）**：自 `agy 1.5.7` 起不帶 `--mode` 會執行 `git status`／`rm -f` 等指令；**唯讀審查必加 `--mode plan`**。
3. **`--disable-slash-commands` 會靜默失效 `--mode plan`**：兩者並用會解除唯讀保護且無警告（實測直接建檔 `hello.txt`）。
4. **模型代號幾乎每月下架**：`3.6-flash-high`／`3.7-flash-high`／`3.1-pro-high` 在 `1.5.3` 移除，`3.8-flash-high` 在 `1.5.20` 移除；每次升級後須重跑 `agy models`。
5. **拼錯或未安裝的 `--agent` 不報錯**：`exit 0` 並吐出一般無結構文字；腳本必須自行檢查必要標題（如 `## Verdict:`）。
6. **逾時預設 `0s`（永不超時）**：建議顯式加 `--print-timeout 300s`；超時會以未文件化 exit code `3` 結束且 `response` 為空（無部分輸出）。
- **另註**：`-p` 參數須緊跟 prompt 字串（`agy -p --model X "..."` 會把 `--model` 當成 prompt）；`--json-schema` 搭配 `--agent` 會被無聲忽略（實測回 Markdown 重複 4 次）；`agy` 會拒答明示為「安全性稽核」的 `/gemini:security-review`（17/20 被拒），但一般 `/gemini:review` 仍會回報 SQL injection。

---

## 2. 模型選型基準（作者固定 51 缺陷 recall eval 與單檔實測）

| 模型（slug） | 51 缺陷 Recall | 虛構（fabrication） | 平均延遲 | 選型定位 |
| --- | --- | --- | --- | --- |
| `gemini-4-argon-high` | `23/51` | `21/21` | — | 不採用（漏報過多） |
| **`gemini-4-hydrogen-high`**（插件預設） | `36/51` (`71%`) | `21/21` | **約 `31s`** | 收尾常駐預設；主套件 `13/13` |
| `gemini-4-hydrogen-xhigh` | `38/51` | `21/21` | 約 `96s` | 多花 3 倍時間，提升落於變異內 |
| **`gemini-4-neon-high`**（`--model pro`） | **`39/51` (`76%`)** | `21/21` | 約 `73s` | 深度二審（主套件 `12/13`，`--expose-gc` 誤報 HIGH） |
| `gemini-4-neon-xhigh` | `38/51` | `21/21` | 約 `188s` | 不採用（較慢且未多抓） |
| `gemini-4-carbon-high` | `39/51` | `21/21` | 約 `270s` | 不採用（逐題與 Neon high 相同但慢 3.4–3.7 倍，且多過度升級） |

- **單檔實測（`eval/agy-provider.js` 258 行）**：`hydrogen-low`（中位數 `9.4s`）漏抓 UTF-8 Buffer 截斷亂碼與型別檢查順序；**`neon-low`（中位數 `24.3s`）抓全 4 個真 bug**，適合手動二審。另引用社群回報自 `1.5.17` 起自訂 agent 額度消耗約為預設 agent 的 4 倍。

---

## 3. 歸檔決議

- **維持 `archived`**：補齊本機若以 `agy -p` 串接跨工具審查時的**防靜默失敗檢核清單**（`--mode plan`、`--print-timeout 300s`、三段 `jq` 驗證、禁搭 `--disable-slash-commands`）與實測模型基準；不預裝含 `SessionStart` / `PreToolUse` command hook 的第三方插件。
