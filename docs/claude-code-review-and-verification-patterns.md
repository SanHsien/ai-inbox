# Claude Code 審查收斂與基線隔離實務：Anthropic 原文對照與 `review-pipeline-plan` 補強評估

> **定位**：收錄於知識圖譜集群 1，統整 Anthropic 兩篇一手工程文章之審查與驗證設計，逐項對照本庫 [`review-pipeline-plan.md`](review-pipeline-plan.md) 與 [`review-pipeline-postmortem.md`](review-pipeline-postmortem.md)，並提供可直接落地於多 Agent 倉庫的兩套獨立範本。  
> **來源筆記**：[`2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md`](../notes/2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md)（`T-20261206-03`）。  
> **安全紅線**：僅作架構與治理規範對照，**嚴禁導入來源中文轉載文末出現之未驗證第三方中轉 API（`code.ai80.vip`）或相關設定**。

---

## 1. Anthropic 兩篇一手原文工程設計清單

以下核對自 Anthropic 官方原文 [`How the Claude Code team does code review`](https://claude.dev/blog/solving-code-review-at-anthropic/)（原文 A）與姊妹篇 [`How the Claude Code team thinks about verification`](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)（原文 B）：

1. **多層防線（6 層檢查＋底層 `fast rollback`；中文導讀 `woshipm` 合稱 7 層）**：
   - `verification`（本地開發前實測）→ `required CI` → `AI review` → `security review` → `human approval` → `merge queue + feature flags`，搭配最底層的 `fast rollback`（與事故回歸進每日 Eval）。
2. **3 輪收斂機制（對抗 50 輪無效互審與 59% 重複舊碼）**：
   - 曾有 CLI PR 在作者與審查 Agent 間來回超過 `50` 輪；`git blame` 追查發現約 `59%` 的問題自第一輪起就存在同一段舊碼。
   - **收斂規則**：(a) 審查超過 **3 輪**仍未通過，審查者請作者退一步重想做法（`step back`）；(b) 後續審查**只審增量 diff**，不重複翻舊帳；(c) 要求作者**同類問題一次修完**；(d) 禁止審查者提出重複意見。
3. **三級問題分類（降低退修雜訊）**：
   - 明確區分 **`Important`**（實質缺陷／阻塞）、**`Nit`**（風格或小改善）與 **`Pre-existing`**（既有歷史債，非本次 PR 引入），避免修改局部程式碼時被迫順手重構整份舊檔。
4. **風險分級與一手人工核准門檻**：
   - **Low**：僅自動門禁。
   - **Medium**：需 `1` 人核准。
   - **CI workflow 與 CODEOWNERS 敏感路徑**（`auth`、`billing`、`CI/release workflow`、`installer` 等）：原文明載 `always need a person`，即**至少 `1` 名人類核准**（註：中文導讀 `woshipm` 稱「CI 敏感路徑需 2 人」屬二手說法，應以一手原文為準）。
   - **High（最高風險程式碼＋少數固定指定路徑）**：需 **`2` 人核准**。
   - **共通原則**（出自原文 A）：Agent 的核准**永遠不抵人類名額**（`An agent's approval never counts as a person's`），且新 commit 推入即作廢舊核准。
5. **Commit 驗證戳記與三態 Gate（原文 B）**：
   - 三態漸進模式：`off`／`observe`／`enforce`。在 `enforce` 模式下缺少 `/code-review` 或 `/verify` 會阻擋 commit，但設有逃生門（同一工作階段被擋 `2` 次後第 `3` 次附 `explanation` 放行，避免死鎖），並在 commit 打上驗證方式戳記（含 `"none"`）。
6. **基線隔離與三層測試原則（原文 B）**：
   - **驗證者不可被待測變更竄改（`Changes can't modify their own checks`）**：Code Review 強制讀取 **base/default branch 上的 `REVIEW.md`**，而非讀取 PR 分支內被修改過的版本。
   - **三類核心測試**：**E2E 測試**、**Property 測試**（往返／不變量／冪等／對等模型）與 **Differential 測試**（以舊系統為 oracle）。
   - **兩套獨立審查輸入機制**：`REVIEW.md`（由 code owners 撰寫審查重點）與 **39 項 Reliability Checklist**（依可從 diff 讀出的觸發條件篩選，每次命中 `3–10` 項）為分開運作的兩套機制，不可混為一談。

---

## 2. 對照本庫 `review-pipeline-plan.md` 現況：已實作 vs 4 項待補強

依據 [`review-pipeline-plan.md`](review-pipeline-plan.md) 與 [`review-pipeline-postmortem.md`](review-pipeline-postmortem.md)（14 天 `237.7M` Codex tokens 復盤後之 2026-12-05 精簡版）：

### 2.1 本庫已實作項目
| 能力 | 本庫對應實作 | 效果 |
| --- | --- | --- |
| **風險分級納管** | 僅有未完成有效待辦的筆記走獨立審查；純閱讀／`archived` 免審 | 消除 41.8% 花在無待辦筆記的審查浪費 |
| **單道收斂與增量複審** | 預設 `codex` 單道核心 3-scope（`facts`/`evidence`/`task_impact`）；複審只對前次退修清單與 diff | 切斷 Chrome/Codex 共用全文雜湊的乒乓迴圈 |
| **Blocking vs Minor 分級** | Blocking 才寫入 `findings` 退修；Minor 記在報告正文直接 `pass` | 止血「僅 1–2 處小瑕疵佔 65.9% 退修」的過度防禦 |
| **不可竄改紀錄與稽核** | `reviews/<slug>.json` 只追加驗證、`AI_INBOX_REVIEW_BASE` 保護、非作者獨立審查 | 防止作者自審放行與事後偷改舊紀錄 |

### 2.2 4 項待補強改進評估（可評估導入 `review-pipeline-plan.md`）

| 編號 | 待補強項目 | 與 Anthropic 原文對照 | 導入本庫之建議做法 |
| --- | --- | --- | --- |
| **1** | **3 輪硬上限升級人工** | 原文為「超過 3 輪請作者退一步重想做法（`step back`）」；本庫延伸設計為超過 3 輪直接升級人工決策。 | 在 `tools/review_pipeline.py` 與派審提示詞加入輪次檢查：同一 slug 對同類退修進入第 3 輪仍未通過時標記須人工介入手動拆解或降範圍，不自動重排第 4 輪。 |
| **2** | **`Pre-existing` 標籤隔離** | 原文區分 `Important` / `Nit` / `Pre-existing`。 | 審查報告對「舊筆記遺留段落」或「非本次 diff 引入的舊文瑕疵」強制標註 `[Pre-existing]`（歸 Minor，不擋該輪 `pass`），防止作者因微調任務欄位被迫重寫整篇舊筆記。 |
| **3** | **Base-Branch 驗證規則保護** | 原文 B `Changes can't modify their own checks`。 | 當 PR／分支同時修改筆記與 `tools/verify_inbox.py`、`tools/review_ledger.py` 或 `REVIEW.md` 時，CI 與本地複審應優先以 `origin/main` 基準分支的驗證器／規則對照檢查，或要求獨立人工核准工具規則變更。 |
| **4** | **從歷史 `task_impact` 建立回歸 Eval 抽樣組** | 原文每日以歷史事故 PR＋乾淨對照組跑審查器測 recall 與誤報率。 | 從 `review-pipeline-postmortem.md` 統計出的 `159` 條高價值 `fact` 與 `49` 項 `task_impact` 案例抽取 15–20 篇代表性樣本作為離線回歸集；每次調整審查 Prompt 前先跑樣本，確認召回不退化且不重新爆增 Minor 退修。 |

---

## 3. 兩套獨立可複用範本（對齊全域 `REVIEW.md` 與 `receiving-code-review`）

依 Anthropic 原文 B，**`REVIEW.md`（給審查者的 repo 長駐規則）** 與 **Diff-Triggered Reliability Checklist（依本次 diff 條件動態命中的工程檢核）** 必須**分開維護**。

### 3.1 範本 A：`REVIEW.md` 精簡寫法範本（置於專案根目錄、以 Base Branch 為準）

```markdown
# REVIEW.md — 專案審查基準（以 main 分支版本為準）

> 本檔與驗證腳本不得在同一個功能分支內被放寬後自審放行；修改本檔須獨立審查。

## 1. 本庫高風險與必審焦點（Code Owners 關注點）
- **權限／身分／金流／CI Workflow**：凡改動 auth、billing、RLS/權限邊界、`.github/workflows/*`、安裝與發布腳本，必須人類實質覆核（AI 審查不計入人類核准名額）。
- **行為契約與安全閘門**：確認錯誤時 Fail-Closed（不可靜默放行或吞掉例外）、無未授權外連與硬編碼密鑰／真實帳號路徑。

## 2. 降噪與收斂規則
- **只阻斷實質缺陷（Important / Blocking）**：僅核心事實錯誤、安全漏洞、資料毀損風險或違反介面契約可擋合併；純風格／命名建議標為 `Nit`（每輪最多 3 條），不阻斷合併。
- **隔離既有歷史債（`Pre-existing`）**：非本次 diff 引入的舊問題標記為 `Pre-existing`，另案處理，不要求作者在無關任務順手重構。
- **證據強制要求**：每條 Blocking 意見必須附 `檔案:行號` 與實測／一手出處；禁止無根據猜測。
- **3 輪停損**：同一問題修審來回達 3 輪仍未收斂時，停止細部修補，退回重新檢討設計方向或由維護者拍板。

## 3. 明確跳過路徑（不浪費審查額度）
- 自動產出檔（如 `README.md` 生成區塊、`docs/ARCHIVE_INDEX.md`、`dist/`、lockfile 內容細節）。
- 已標記封存或純測試 fixture 靜態資料（除非異動其解析器）。

## 4. 已知缺陷追蹤（修 bug 必回註）
- 修復本檔列出之問題後，須於對應項目標註修復 `commit SHA` 與日期，避免後續接手者重複排查。
```

### 3.2 範本 B：獨立 Diff-Triggered Reliability Checklist（依 Diff 條件篩選 3–10 項）

使用方式：開審前先檢視本次 `git diff` 命中的**變動特徵**（不限於檔案路徑，亦含程式碼結構與依賴變動），僅挑出命中的 `3–10` 項執行逐項核對：

| 觸發條件（從本次 Diff 讀出） | 必檢核項目 | 驗證證據要求 |
| --- | --- | --- |
| **觸及 CLI / Hook / 驗證腳本** | 是否存在引號／空白路徑／大小寫／編碼繞過案例？失敗時是否顯式報錯而非靜默放行？ | 至少 1 個「應攔下」與 1 個「應放行」回歸測試通過 |
| **觸及外部網路 / API / Subprocess** | 是否設合理 timeout、檢查真實 exit code（無管線遮罩）、並防範命令注入與 SSRF？ | 附上失敗重試或錯誤碼處理測試／實跑紀錄 |
| **觸及資料庫 / Migration / RLS** | 新表或查詢是否啟用最小權限與參數化綁定？遷移是否可重複執行或有明確回滾路徑？ | 貼出遷移檔與權限測試輸出 |
| **觸及金流 / Webhook / 狀態機** | 價格是否於伺服器端重算？Webhook 是否驗證 raw body 簽名並具冪等性？ | 貼出簽名失敗 400 與重複回調 200 測試 |
| **觸及檔案讀寫 / Temp / 跨平台路徑** | Windows 原生路徑（反斜線、UTF-8 BOM、CRLF、權限鎖）是否相容？有無真實帳號家目錄外洩？ | 在目標平台實跑測試並掃描追蹤檔 |
| **觸及環境變數 / 憑證讀取 / Log 輸出** | 機密是否只留於安全通道、不進 log／stdout／錯誤堆疊？有無 `NEXT_PUBLIC_` 誤暴露？ | 檢查錯誤日誌與前端建置產物無敏感欄位 |
| **觸及前端渲染 / 匯出（HTML/CSV/PDF）** | 使用者輸入是否經過輸出編碼（Stored XSS）？CSV 匯出是否防範 `=+-@` 公式注入？ | 附上無害標記字元轉義測試結果 |
| **觸及既有測試檔案修改** | 修改斷言或放寬門檻是否取得授權，而非為了讓失敗測試「過關」而修改規格？ | Diff 逐行確認測試意圖未被削弱 |
| **觸及依賴／第三方 Skill／MCP 引入** | 是否先經唯讀安全掃描（無遠端執行腳本、無非預期的 Hook／MCP 外連）並鎖定版本？ | 附上靜態安全檢查結果（exit 0 與人工複核項） |
| **觸及設定／CI Workflow／權限邊界** | 是否由獨立人員覆核？新改動是否未順手修改同一 PR 的驗證基準檔（Base-Branch Isolation）？ | 核對變更檔案清單與人類審查確認紀錄 |
