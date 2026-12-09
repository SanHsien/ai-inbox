# 本機 Coding Agent 程式碼檢索分流與工具邊界規格

- **對應任務**：`T-20261130-02`（來源筆記：`notes/2026-11-30-infoq-jiohotstar-coding-agent-kb-eval.md`）
- **參考來源**：[JioHotstar Engineering Blog](https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727)（2026-09）、[InfoQ 中文編譯](https://www.infoq.cn/article/Ql4GGMIEqA3bI2W2lh7h)
- **產出日期**：`2026-12-09`

---

## 1. JioHotstar 基準實證核對與數據缺口聲明

- **已核實結論（以 Claude Sonnet 為解題模型）**：
  1. **檢索品質與 Token 成本並非線性正相關（Retrieval Paradox）**：在目標較明確的輕量任務（SWE-bench Lite 子集），外掛知識庫／MCP 層常只增加工具呼叫輪數與 Token 開銷，本機檔案系統基線（精確搜尋＋讀檔）依然極具競爭力。
  2. **高難度跨檔精確任務（SWE-bench Verified 子集）**：提供開發者熟悉原語（精確字串搜尋、符號定義／引用、原始讀檔）的結構化搜尋（`Sourcebot`）能減少 Agent 盲目探索，表現優於純檔案基線且成本更低。
  3. **模糊需求跨模組探索（CodeScaleBench 共同題集，排除 Repowise）**：語意檢索（如本機 embedding chunk 搜尋）在無法用精確關鍵字定位時更有幫助。
  4. **內部問答基準**：由 LLM Judge 評分，主要比較 `Sourcebot MCP` 與 `GitHub MCP`。
- **公開數據缺口聲明**：InfoQ 報導與公開摘要均**未公布完整逐次重跑（run-to-run variance）之準確率百分比與精確 Token 數值表**（LinkedIn 討論者 Tarun Bhargava 亦提出相同質疑）；本文件不杜撰未公開數字，僅採信其已核實之架構分流規律，並將本機採用效益標記為**待本機對照實測驗證**。

---

## 2. 候選開源檢索工具授權與 Windows 11 相容性對照

| 專案 | 倉庫 | 授權邊界（須依版本核對） | 工具原語與定位 | Windows 11 執行條件與採用結論 |
| :--- | :--- | :--- | :--- | :--- |
| **Sourcebot** | [`sourcebot-dev/sourcebot`](https://github.com/sourcebot-dev/sourcebot) | 公開倉庫 `LICENSE.md` 為 `MIT`；**v4 符號導航屬企業功能，v6 起轉為閉源開發**（須按映像版本與功能核對授權） | 自架多倉庫文字搜尋、符號定義／引用與讀檔（Docker 容器為主） | 需 Docker Desktop／容器環境常駐，對單機輕量開發偏重；**僅在多大型 repo 常駐搜尋需求時評估開源 v4 子集** |
| **CocoIndex Code** | [`cocoindex-io/cocoindex-code`](https://github.com/cocoindex-io/cocoindex-code) | **`Apache-2.0`** | 輕量嵌入式 AST 切塊＋本地 embedding 語意搜尋 CLI | 純本地嵌入式架構、無須重型外部向量庫，授權友善；**列為語意檢索首選候選（需先驗證 Windows 11 安裝與索引耗時）** |
| **Graphify** | [`Graphify-Labs/graphify`](https://github.com/Graphify-Labs/graphify) | **`Apache-2.0`** | 本機確定性 AST 解析建立程式碼知識圖譜（支援最短路徑與關係遍歷，無向量庫） | 支援 Claude Code / Codex / Gemini CLI Skill，授權友善；**適合跨模組依賴分析，須留意大型專案圖譜更新成本** |
| **Repowise** | [`repowise-dev/repowise`](https://github.com/repowise-dev/repowise) | **`AGPL-3.0`**（依 LICENSE 第 2、13 節，單純本機執行無需公開，但修改散布或提供網路互動服務須提供對應原始碼） | 程式碼健康度、死碼偵測與架構決策 MCP | **依本機採用政策僅列對照參考，不納入核心預設堆疊** |

---

## 3. 本機 Coding Agent 檢索分流決策表

```text
[任務進件]
  ├── 1. 目標明確、單檔／已知符號／中小型 Repo ──▶ 預設維持 File System 基線（rg / find + 分段 read_file）
  ├── 2. 大型跨檔重構、精確引用追蹤 ──────────▶ 先用 LSP / AST 符號查詢；多倉常駐時再評估 Sourcebot / Graphify
  ├── 3. 需求模糊、不知關鍵字所在模組 ────────▶ 檔案搜尋 2 輪無果後，才啟用本地語意檢索（如 CocoIndex Code）
  └── 4. 需了解「為何這樣設計」與歷史踩坑 ────▶ 必讀 DECISIONS.md / REVIEW.md / HANDOFF.md（程式碼索引無法取代）
```

| 情境 | 預設路徑 | 升級觸發條件 | 禁止反模式 |
| :--- | :--- | :--- | :--- |
| 日常修 Bug / 單模組實作 | `rg` + `read_file` | 無需升級 | 為簡單任務預載重型 KB MCP 造成額外輪數與 schema token 膨脹 |
| 跨模組架構修改 | `rg` + AST／符號查詢 | 手動追引用超過 5 個檔案仍易遺漏 | 只看語意摘要不回讀原始程式碼與測試 |
| 歷史決策與修復脈絡 | 讀 `REVIEW.md` / `DECISIONS.md` | 每次修 Bug 與架構變更必先查閱並回註 | 期待向量索引自動推論當年棄用某方案的原因 |
