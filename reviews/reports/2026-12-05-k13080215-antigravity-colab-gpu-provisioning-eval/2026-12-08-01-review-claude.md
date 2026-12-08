# 獨立審查報告：2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 9659df93904012f022302e89f84daf0f6f08e760ab08fd9fb1bb8304bbb936b3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval

- 審查範圍：facts, evidence, task_impact
- 審查日期：2026-12-08
- 結論：**changes_requested**（3 筆 blocking）

## 1. 原始資料讀完度（source）

不在本次範圍。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 主張 | 查核結果 | 出處 |
|------|----------|------|
| 官方 repo `googlecolab/google-colab-cli` 存在、Apache-2.0 | 正確 | https://github.com/googlecolab/google-colab-cli |
| 2026-06 Google Developers Blog 發布 | 正確（2026-06-05，〈Introducing the Google Colab CLI〉） | https://developers.googleblog.com/en/introducing-the-google-colab-cli/ |
| 指令寫成 `colab --gpu T4`／`A100` | **錯**：README 沒有頂層 `--gpu`；要用 `colab new --gpu A100`、`colab run --gpu T4 script.py` 或 `colab ssh --gpu …`。支援的 GPU 有 T4／L4／G4／H100／A100 | 同上 README |
| `colab exec`、`colab download`、`colab log` | 正確 | 同上 README |
| 能「在 Windows 11 實測」（待辦 T-20261205-07） | **前提錯**：README 寫明只支援 Linux／macOS，目前不支援 Windows | 同上 README；部落格報導亦同 |
| CLI 本身可排隊／重試 | 筆記沒說它能，所以不算錯；README 也沒寫重試或排隊功能，有界重試必須自己包 | 同上 README |
| 2026-12-02 Colab 內建 `agy` CLI，免費版也能用 | 二手來源一致，官方 Colab Medium 原文我讀不到 | https://dev.classmethod.jp/en/articles/colab-support-antigravity-cli/ 、https://alphasignal.ai/news/google-brings-antigravity-into-colab-so-ai-agents-run-your-code |
| 免費版最多 12 小時、Pro+ 最多 24 小時 | 正確 | https://research.google.com/colaboratory/faq.html |
| FAQ 禁止多帳號繞過限制、挖礦；免費版禁止繞過 Notebook UI 改用 Web UI | 正確；付費且 compute unit 餘額為正時解除免費版限制，這點也正確 | 同上 FAQ |
| FAQ／ToS 明列「隨機彈出 CAPTCHA」、「自動刷重連」、「無人監督刷機」 | **錯**：官方 FAQ 沒提 CAPTCHA，也沒有「自動刷重連」或「無人監督刷機」這兩條。CAPTCHA 只有社群回報 | 同上 FAQ |
| Google AI Pro 含約 200 Compute Units／月；T4 約 1.15 units/hr | 筆記已註明出自 aiposthub 與社群實測（二手）。200 CU 有多個二手來源一致，但找不到官方定價頁；1.15 units/hr 無法查證 | https://www.inside.com.tw/article/42497-google-ai-pro-colab-200-compute-units-a100-cli |

## 3. 證據分級（evidence）

- 一手來源已確認：repo 存在、授權、`exec`／`download`／`log` 指令、2026-06-05 部落格、12／24 小時上限、FAQ 禁止項（多帳號、挖礦、免費版繞過 UI 改用 Web UI）。
- 二手來源：2026-12-02 內建 `agy` 的公告內容、AI Pro 配發 200 CU、A100 熱門時段要排隊。
- 推算／未查證：`agy` 各方案可用的模型名（Hydrogen／Carbon／Neon／Orchestrator）。二手報導之間說法不一，我也讀不到官方原文。T4 1.15 units/hr 也屬此級。
- Blocking：第 0 段與第 31–34 行把 CAPTCHA 和「自動刷重連」寫成「Colab FAQ 明列」，屬於把社群說法寫成官方語氣（見 findings 第 3 筆）。
- Minor（不計入）：`agy` 模型分級應標成「二手報導，官方原文未核」；「AI Pro 已整合 Colab 進階運算額度」語氣偏肯定，建議補一句「官方定價頁未核」。另外 FAQ 規定，免費版且 compute unit 餘額不為正時不得用 SSH shell 遙控，而 CLI 有 `colab ssh`。這點建議寫進合規邊界表。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-07`：README 與筆記都標為 🔴 未做，`docs/google-colab-cli-gpu-workflow.md` 還不存在，所以目前沒有產出檔受影響。
- 不過這個待辦的前提需要修改，否則實作會直接卡住：
  - 標題與具體做法第 1 步寫「於 Windows 11 實測」，但官方不支援 Windows。應改成 WSL2／Linux／macOS 實測；若一定要在 Windows 原生環境跑，先寫明目前不支援。
  - 做法第 1 步與第 1 節的流程圖用了 `--gpu T4` 當頂層旗標，應改成 `colab new --gpu T4` 或 `colab run --gpu T4`。
- 相關：README 第 56 行的待辦列，以及 `docs/ARCHIVE_INDEX.md` 第 564 行 `T-20261206-01`（已併入本待辦），都沿用「Windows 11」前提。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 3, "scope": ["facts", "evidence", "task_impact"],
 "findings": [
  {"kind": "fact", "claim": "T-20261205-07：實測 google-colab-cli 於 Windows 11 申請 Colab GPU（含具體做法第 1 步「在 Windows 11 實測連線」）", "problem": "官方 README 寫明只支援 Linux 與 macOS，目前不支援 Windows；待辦前提無法照做", "evidence": "https://github.com/googlecolab/google-colab-cli", "fix": "改成在 WSL2、Linux 或 macOS 上實測，並在筆記註明官方目前不支援 Windows"},
  {"kind": "fact", "claim": "colab --gpu T4／A100（來源清單、第 1 節流程圖 colab --gpu T4、做法第 1 步）", "problem": "CLI 沒有頂層 --gpu 旗標；GPU 要透過子命令指定：colab new --gpu、colab run --gpu、colab ssh --gpu", "evidence": "https://github.com/googlecolab/google-colab-cli", "fix": "改成 colab new -s NAME --gpu T4 或 colab run --gpu T4 script.py；GPU 清單補上 L4、G4、H100"},
  {"kind": "evidence", "claim": "Google Colab FAQ / ToS：明確禁止……無人監督刷機，且隨機彈出 CAPTCHA 驗證；Colab FAQ 明列……「自動刷重連」", "problem": "官方 FAQ 沒提 CAPTCHA，也沒有「自動刷重連」或「無人監督刷機」條文；這些是社群說法，卻寫成官方語氣", "evidence": "https://research.google.com/colaboratory/faq.html", "fix": "官方條文只寫 FAQ 實際列出的項目（多帳號、挖礦、檔案或網頁服務；免費版的 SSH／遠端桌面、繞過 Notebook UI 改用 Web UI）；CAPTCHA 改標為社群回報（二手）"}
 ],
 "task_impact": [
  {"task": "T-20261205-07", "file": "docs/google-colab-cli-gpu-workflow.md（尚未建立）", "issue": "待辦標題與做法第 1 步的「Windows 11 實測」及 `colab --gpu T4` 語法建立在錯誤前提上，實作前要先修"},
  {"task": "T-20261205-07", "file": "README.md", "issue": "第 56 行待辦列寫「於 Windows 11 申請 Colab GPU」"}
 ]}
```
