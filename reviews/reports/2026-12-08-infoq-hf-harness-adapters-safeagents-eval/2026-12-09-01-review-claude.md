# 獨立審查報告：2026-12-08-infoq-hf-harness-adapters-safeagents-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 4eea6bf1b045d2d3b9665570cd3a4d4414d234a41210ba81c1ef6d2a2534ec62
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-08-infoq-hf-harness-adapters-safeagents-eval

- 審查範圍：facts, evidence, task_impact
- 筆記內容雜湊（analysis_text）已重算比對：`4eea6bf1…2534ec62`，與派工一致，審查有效。
- 查證來源：InfoQ 中文原文 https://www.infoq.cn/article/bNUHmWs1JJWu6iAfz2wA 、Hugging Face 部落格 https://huggingface.co/blog/harness-adapters-at-scale 、`gh api` 唯讀讀取 `huggingface/safeagents`（commit `fbc06c774bc22c8f0cc2abd463bc07ecda9cd6cc`）與 `huggingface/Repo2RLEnv`。未安裝、未執行任何第三方程式。

## 1. 原始資料讀完度（source）

不在本次範圍，照抄作者聲明 `full`。順帶核對：InfoQ 頁面標示 1612 字、2026-12-08 發布、作者 Daniel Dominguez，與筆記一致；「平川」在頁面上沒有標「譯者」字樣，筆記寫成譯者屬合理推定（minor）。

## 2. 事實查核（facts）

| 筆記主張 | 核對結果 |
|---|---|
| 基座 `Qwen/Qwen3.8-27B` 凍結，Pi／OpenCode／Hermes Agent 三個 harness 各一個 LoRA | 符合（HF 部落格：Pi 1.5.2、OpenCode 2.2.7、Hermes Agent v0.22.6） |
| TRL `AsyncGRPOTrainer`、OpenEnv、Harbor；harness 與 vLLM 間代理記錄 token | 符合（HF 部落格） |
| 任務來自 SWE-smith、SWE-Gym、Repo2RLEnv（Tasksmith） | 符合（HF 部落格） |
| 每個適配器 2×B200、訓練關閉 thinking | 符合（HF 部落格、InfoQ） |
| Terminal-Bench 2.1 Pi：39%→55%、2.9K→1.5K tokens；合併權重略樂觀 | 符合（InfoQ；HF 部落格開頭數字相同，評估表為 40.0%→56.5%） |
| SWE-bench Pro hard-51 Pi：39.2%→64.7% | 符合（InfoQ；HF 部落格結果段） |
| `@MrNirmata` 指 Pi 專用 64% vs Super-Adapter 46% | 符合（InfoQ 引述社群評論） |
| AutomationBench 300 任務、接近基座 | 數字符合（HF 部落格：基座 23.0%、Pi 27.0% 等，作者稱差異在雜訊內） |
| 3 個 rank-32 拼成 rank-96、權重減半、6 組對中優於或持平開 thinking 基座 | 符合（HF 部落格：5 勝 1 平；InfoQ 同） |
| Pi 預設壓縮、51 次中 16 次觸發，Mario Zechner 澄清 | 符合（InfoQ 引 Zechner；HF 部落格本身無 16/51 這個數字，來源是 InfoQ 轉述） |
| 推理洩漏 | 符合（HF 部落格、InfoQ） |
| Agent Lightning v1.0 `arXiv:2608.17528`、SkyRL Harbor、verl、SkyRL-Gym、rLLM、ART | 符合（HF 部落格列 arXiv 2608.17528；InfoQ 列 SkyRL-Gym） |
| safeagents：Apache-2.0、HEAD `fbc06c77…`、461 stars | 授權與 commit 符合（`main` 仍為該 commit）；stars 審查時 462，屬時間變動 |
| Repo2RLEnv：Apache-2.0、833 stars | 授權符合；stars 審查時 845，屬時間變動 |
| safeagents 定位：本地代理、OpenAI Chat Completions 與 Anthropic Messages、串流、擋下改成文字提示 | 符合（README 第 3 行） |
| 14 種編碼代理＋OpenRouter、Windows PowerShell 安裝 | 符合（README 第 41、15–18 行；`docs/` 下 14 份 agent 指南＋openrouter.md） |
| 三階段：Request-only（未宣告工具、對話未出現的 host、不採計模型先前輸出、擋關 proxy／改 `~/.safeagents`／改 base URL） | 符合（README 第 47 行） |
| atif-scan 10–20 ms（M 系列）、預設 `high` 才擋、`medium` 記 WARN 並送下一關 | 符合（README 第 48–55 行） |
| Judge 只看使用者指令＋tool call＋findings，不看 agent 推理與工具結果，只能加擋 | 符合（README 第 53 行） |
| `--plugin MODULE:FACTORY`、`hf://OWNER/REPO`、`RegexDetector`＋`Allowance` | 符合（README 第 59–104 行） |
| 任務提及 `src/`、`scripts/install.ps1`、`docs/commands.md` | 三者在 commit `fbc06c77` 檔案樹中都存在 |

### Minor（不計入 corrections）

1. §0.A「AutomationBench……顯示適配器高度綁定特定 Harness 互動模式」：HF 部落格只說差異在雜訊範圍內（Hermes 可能例外），「高度綁定」是筆記作者推論，建議標成推論。出處：https://huggingface.co/blog/harness-adapters-at-scale
2. 「16／51 次觸發壓縮」出自 InfoQ 引述 Zechner，不在 HF 部落格內；建議註明出處是 InfoQ。
3. HF 部落格還提到訓練時 safeagents 在約 1.3M 次 tool call 中擋下 647 次（插件 `harness-hub/qwen-safeagents-plugin`），筆記沒收錄，評估時可補充，不算錯誤。
4. §1.2「能有效補齊 Hook 層……防線」是尚未實測的判斷，語氣可改成「可能補齊」，同段已寫「尚缺實測評估」，影響小。

## 3. 證據分級（evidence）

- 一手已確認：訓練設計、benchmark 數字、super-adapter、safeagents 三階段管線與擴充機制（HF 部落格、safeagents README）。
- 二手：MrNirmata 評論、Zechner 壓縮說明（經 InfoQ 轉述），筆記已標為社群討論／作者澄清。
- 推算：AutomationBench 的「高度綁定」解讀、對本機防線的效益判斷（見 minor）。

沒有 blocking 等級的證據分級錯誤。

## 4. 已完成任務的產出檔（task_impact)

- `T-20261208-03`：未勾選（pending）；`docs/safeagents-proxy-guard-eval.md` 不存在，`docs/claude-security-guidance-windows-setup.md` 也未提到 safeagents，無已完成產出可檢查。任務前提（commit、檔案路徑、三階段機制、PowerShell `irm | iex` 安裝方式）皆經一手核對無誤。

## 結論

核心事實皆有一手來源支持，無 blocking 錯誤，給 `pass`。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
