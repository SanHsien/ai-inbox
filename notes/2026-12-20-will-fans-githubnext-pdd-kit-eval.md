---
id: "2026-12-20-will-fans-githubnext-pdd-kit-eval"
title: "Will 保哥《GitHub Next × Microsoft Research 釋出 PDD Kit（Proof-Driven Development）》評估：雙對抗審查、四級證據標籤與語言邊界"
source_url: "https://www.facebook.com/will.fans/posts/pfbid02KxYUjxxSvaULHmJYadsAB3K6gif5tYJSaRzGdzGWULVuStAdrE2rPjzYnJV2YSJtl"
source_urls:
  - "https://www.facebook.com/will.fans/posts/pfbid02KxYUjxxSvaULHmJYadsAB3K6gif5tYJSaRzGdzGWULVuStAdrE2rPjzYnJV2YSJtl"
  - "https://github.com/githubnext/pdd-kit"
source_platform: "Facebook (Will 保哥的技術交流中心)"
author: "Will 保哥 / GitHub Next & Microsoft Research"
analyzed_at: "2026-12-20"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-20"
source_images: 0
source_replies: 10
source_review_note: "2026-12-20 透過已登入瀏覽器完整讀取主貼文全文（272 心情、10 留言、63 分享）及全部 10/10 則留言；並對 githubnext/pdd-kit（main@6692088）完成唯讀 shallow clone、README.md 全文關鍵章節檢閱及安全掃描。"
status: done
cluster: 3
cluster_role: "PDD形式驗證套件"
short_title: "GitHubNext PDD Kit評估"
tags:
  - formal-verification
  - proof-driven-development
  - github-next
  - lean
  - verus
  - tla-plus
  - coding-agent
  - facebook
---

# Will 保哥《GitHub Next × Microsoft Research 釋出 PDD Kit（Proof-Driven Development）》評估：雙對抗審查、四級證據標籤與語言邊界

- **來源貼文**：[Will 保哥的技術交流中心 Facebook 貼文](https://www.facebook.com/will.fans/posts/pfbid02KxYUjxxSvaULHmJYadsAB3K6gif5tYJSaRzGdzGWULVuStAdrE2rPjzYnJV2YSJtl)（`272` 心情、`10` 則留言、`63` 次分享）
- **官方開源倉庫**：[`githubnext/pdd-kit`](https://github.com/githubnext/pdd-kit)（`MIT`、`333` stars、`17` forks、`main@6692088`）
- **分析日期**：`2026-12-20`
- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261220-01`，中優先級）
- **相關交叉參照**：
  - [`notes/2026-12-13-elderengineer-lean4-irs-accounting-formal-eval.md`](2026-12-13-elderengineer-lean4-irs-accounting-formal-eval.md)（`Lean 4` 形式化驗證規則導入實例對照）
  - [`notes/2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md`](2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md)（前置訪談澄清規格／意圖之降熵原則）

---

## 0. 核心架構與一手實碼查核（`githubnext/pdd-kit@6692088`）

PDD Kit 將形式化驗證（Formal Verification）包裝為可接入 10 種 Coding Agents（`claude`、`codex`、`copilot`、`droid`、`gemini`、`kiro`、`opencode`、`amp`、`atomic`、`pi`）的技能與 CLI 工具，主張「**確保 Spec 正確描述人類意圖，是使用者的唯一工作**」。

### 0.1 雙重獨立審查與對抗式證明閘門
- **`pdd-plan`（規劃與規格審查）**：先以白話追問邊界條件（如「滿 \$50 免運是否套用於 \$10 折價券扣抵後的 \$40？」），寫入規格後由 **Reviewer A + Reviewer B** 兩位獨立審查者同輪皆核准，才進入 `Status: ready to prove`。
- **`pdd-prove`（證明與對抗攻擊）**：實作並跑驗證器後，再派 **Adversary A + Adversary B** 兩位獨立對抗者嘗試找反例與規格漏洞；若確認是 spec 有錯，**禁止自動弱化規格（never weaken it）**，必須帶回交由人類重新核准，最後把驗證寫入 CI 並於 `plans/` 輸出結構化報告。

### 0.2 四級證據標籤與語言支援矩陣
| 報告標籤 | 定義 | 支援語言／證明後端 |
| --- | --- | --- |
| **`Proven`** | 在明確假設下，規格涵蓋之所有合法輸入皆獲數學證明 | `Lean`（Lean，新專案預設）、`Rust`（Verus）、`TypeScript`（LemmaScript）、`C` / `C#`（Pulse） |
| **`Tested`** | 通過特定範例測試 | 協定與狀態機：`TLA+` 模型檢查＋實作對比測試 |
| **`Trusted`** | 證明所依賴但未自行證明之外部函數／假設（TCB） | **缺口提醒**：官方內建清單**不含 `Python`** |
| **`Not applicable`** | 超出該份規格涵蓋範圍之屬性（如網頁載入速度） | 跨語言混用時須分別宣告範圍 |

---

## 1. 唯讀安全掃描（`verify_agent_skill_pack_safety.py`）

2026-12-20 於隔離暫存區執行 `verify_agent_skill_pack_safety.py --pack`：
- **結果**：已掃描 `4,008` 個檔案，**`FAIL 73`、需人工審查 `310` 項、未掃描 `20` 個（`EXIT=1`）**。
- **分類實查**：`FAIL 73` **全數為 `[REMOTE-EXEC]`**——其中 `67` 項集中於 10 個整合外掛 `README.md` 與 `docs/getting-started/installation.md` 中的一行式安裝指令（`curl|bash`、`irm|iex`），另為 `scripts/install.ps1`（2 項）、`packages/core/docs/ast-grep.md`（2 項）與測試檔（4 項）；`UNSCANNED 20` 為 `.github/assets/` 圖檔與大型 tree-sitter `parser.c`（> 5 MB）。
- **採納守則**：若未來本機試用，嚴禁執行 `irm|iex` 或 `curl|bash`，須檢視 `scripts/install.ps1` 後手動或採 `--minimal`／`--dry-run` 評估。

---

## 2. 可執行待辦事項（Action Items）

- [x] **`T-20261220-01`**｜**[優先級：中]** 評估 `githubnext/pdd-kit` 的雙對抗審查閘門、四級證據標籤與支援後端（Lean／Verus／LemmaScript／TLA+）對維護者專案的適用邊界，撰寫報告至 `docs/pdd-kit-formal-verification-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\pdd-kit-formal-verification-eval.md`（收錄於集群 3；純唯讀規範與適用性評估，不執行遠端安裝腳本）
  - **具體做法**：
    1. 分析 `githubnext/pdd-kit@6692088` 的 `pdd-plan`／`pdd-prove` 雙獨立審查者／對抗者流程與「禁止弱化 spec」規則，對照現行 `ai-inbox` 審查管線與 `verification-protocol`。
    2. 評估 `Proven`／`Tested`／`Trusted`／`Not applicable` 四級報告標籤如何直接借鏡至高風險驗證器／狀態機／權限判斷程式碼之驗收報告。
    3. 盤點支援語言（含 TypeScript／Rust／C#／TLA+，**不含 Python**）的導入門檻與 Windows 11 原生環境工具鏈限制，界定僅對關鍵核心模組（如金流／權限／排程狀態機）試點之建議範圍。
  - **驗收標準（DoD）**：完成 `docs/pdd-kit-formal-verification-eval.md`，涵蓋雙對抗閘門對照、四級證據標籤借鏡建議與語言／環境適用邊界，未安裝外部套件或執行 `irm|iex`，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-22
  - **實作紀錄 / 證據**：docs/pdd-kit-formal-verification-eval.md：雙對抗閘門對照、四級證據標籤借用格式、語言與 Windows 限制、試點條件；唯讀核對 githubnext/pdd-kit@6692088，未安裝或執行第三方程式
