# `anthropics/claude-code-playground` 與 `anthropics/launch-your-agent` 唯讀檢閱報告

> **對應任務**：`T-20261128-03`
> **來源筆記**：`notes/2026-11-28-ai-chill-anthropic-five-official-repos-eval.md`
> **檢閱日期**：`2026-12-07`（全程透過 GitHub API 唯讀檢閱，未安裝任何 Hook、未複製 `settings.json` `allow` 清單、未執行外部腳本）

---

## 1. 檢閱版本與檔案清單

| 倉庫 | 授權 | 固定 Commit SHA（2026-12-07） | 星數 | 檢閱檔案與目錄路徑 | 官方維護定位 |
| :--- | :--- | :--- | ---: | :--- | :--- |
| [`anthropics/claude-code-playground`](https://github.com/anthropics/claude-code-playground) | Apache-2.0 | `569c5283d9a0a7ee7938df85bb32e4f48cbb8c86` | 1,569 | `README.md`、`CLAUDE.md`、`claude-code/`（`README.md`、`claude-md`、`hooks`、`mods`、`settings`、`workflows`）、`skills/README.md`、`_template/` | DevRel 團隊實驗場；README 明言「非最佳實踐標準（Nothing here is best-practice canon）、無官方支援、不收外部 PR」 |
| [`anthropics/launch-your-agent`](https://github.com/anthropics/launch-your-agent) | Apache-2.0 | `d5d0ffbca3abe857478165a7c48f4cfc39a50920` | 1,629 | `README.md`、`CLAUDE.md`、`.claude/skills/`（`launch-your-agent`、`wrap-up`）、`cma-primitives.md` | Claude Managed Agents (CMA) 教學型參考 Skill；README 明言「不維護、不收貢獻、因逐步教學而較耗 Token」 |

---

### 1.1 固定版本的實際檔案（2026-12-27 補查）

- Playground 的 [`claude-code/hooks/README.md`](https://github.com/anthropics/claude-code-playground/blob/569c5283d9a0a7ee7938df85bb32e4f48cbb8c86/claude-code/hooks/README.md) 說明預計收錄的 Hook 和註冊方式，[`claude-code/settings/README.md`](https://github.com/anthropics/claude-code-playground/blob/569c5283d9a0a7ee7938df85bb32e4f48cbb8c86/claude-code/settings/README.md) 描述設定片段的組織方式。固定版本在這兩個目錄各只有 README，沒有可執行的 Hook 或 `settings.json` 範例。第 2.2 節的權限範例與收斂步驟是本庫建議。
- Launch Your Agent 的 [`.claude/skills/launch-your-agent/SKILL.md`](https://github.com/anthropics/launch-your-agent/blob/d5d0ffbca3abe857478165a7c48f4cfc39a50920/.claude/skills/launch-your-agent/SKILL.md) 說明需求訪談、評分標準與迭代流程。[`.claude/skills/wrap-up/SKILL.md`](https://github.com/anthropics/launch-your-agent/blob/d5d0ffbca3abe857478165a7c48f4cfc39a50920/.claude/skills/wrap-up/SKILL.md) 說明成果回顧及後續選項。這次只讀取原文，沒有啟用技能或建立雲端資源。

## 2. `anthropics/claude-code-playground`：可借鏡模式與權限風險邊界

### 2.1 可借鏡設計模式
1. **公開前防洩漏預檢（`CLAUDE.md` + `_template/PREFLIGHT.md`）**：
   - `CLAUDE.md` 明文要求「把每個檔案都當成已經公開」：禁止出現內部代號、go-links、內部主機名、Slack 連結、客戶資料或內部指標，且提交前必須跑 pre-flight 掃描。可直接對應本庫「禁止真實家目錄帳號路徑與憑證」之驗收紀律。
2. **範例自包含隔離（Self-contained entries）**：
   - 每個範例目錄各自管理相依套件、lockfile 與腳本，禁止污染倉庫根目錄設定，避免單一實驗的依賴拖垮全倉。
3. **分層存放工作流資產（`claude-code/` 分為 `claude-md`、`hooks`、`mods`、`settings`、`workflows`）**：
   - 便於開發者按需對照單一模組，而不是整包套用。

### 2.2 必須排除之高風險設定與 `ask-first` 權限收斂原則
- **嚴禁直接複製他人 `settings.json` 的 `allow` 清單**：
  - 他人的 `allow` 規則反映的是其個人或團隊的信任邊界（例如寬鬆放行 `Bash(git *)`、`Bash(npm *)` 或特定目錄寫入）。直接搬運等同將未經審計的自動執行權限引入本機。
- **本庫採納之權限收斂原則（`ask-first`）**：
  1. 新環境或導入新工作流時，具副作用工具預設一律置於 `ask`（或僅放行明確唯讀指令）。
  2. 觀察至少一週真實操作紀錄，僅將「高頻、無破壞性、具明確參數邊界」的指令逐步移入 `allow`。
  3. 憑證路徑（`.env*`、`.ssh/**`、`*.key`、`.aws/credentials`）永久留置於 `deny`。
- **不自動啟用上游的擴充功能**。該倉庫屬非官方支援實驗場，任何外部 Hook 採納前須另行通過本機 `verify_agent_skill_pack_safety.py --pack` 與人工審計。

---

## 3. `anthropics/launch-your-agent`：DoD 評分工作流與成本限制

### 3.1 六階段狀態機與 DoD 迭代設計（`.claude/skills/launch-your-agent` + `wrap-up`）
該 Skill 以結構化狀態機引導從零建構並上線 Agent，核心流程如下：

```text
1. Interview（需求訪談定界）
      │
      ▼
2. Build Kit & Scope v0（切分最小可用 v0，其餘明確延後至 v1/v2 NEXT-DIRECTIONS）
      │
      ▼
3. Launch（部署至目標帳號環境）
      │
      ▼
4. Eval（依使用者自訂 Definition of Done 逐項評分）
      │
      ▼
5. Iterate（針對未達標 DoD 項目迭代修正；大功能不膨脹 v0，記錄至 NEXT-DIRECTIONS）
      │
      ▼
6. Scheduled Deployment（若需定時運行才掛上排程）＋ wrap-up 收尾
```

### 3.2 對本庫 `writing-plans` / `quality-loop` 之啟發與限制
- **可借鏡項目**：
  1. **強制切分 `v0` 與 `v1/v2`（`NEXT-DIRECTIONS`）**：動手前先鎖定最小可驗收範圍，將非核心需求明文移至 `NEXT-DIRECTIONS`，有效防堵範圍蔓延（scope creep）。
  2. **先定使用者自訂 DoD 再部署評分**：把驗收標準前置為結構化檢查點，迭代僅針對未通過項修正，不憑感覺無限微調。
- **明確限制與不採納項**：
  1. **高 Token 消耗**：官方 README 明言此為教學型逐步解說 Skill，Token 消耗顯著高於專用精簡 Agent，**不適合直接拿來跑日常高頻任務**。
  2. **強綁定 Claude Managed Agents (CMA) 雲端原語（`cma-primitives.md`）**：本機開發以 Windows 11 原生本機優先為主，不引入 CMA 專屬部署依賴，僅萃取其「訪談定界 → v0 切分 → DoD 評分迭代」骨架。
