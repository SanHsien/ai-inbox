---
id: "2026-12-06-woshipm-jev-fast-compaction-engineering-eval"
title: "人人都是產品經理（轉載騰訊技術工程 daryl）《Jev 工程實踐與 fast-jev-compaction》拆解評析（歸檔備查，銜接 T-20261122-05）"
source_url: "https://www.woshipm.com/ai/6467980.html"
primary_source_url: "https://github.com/tamaratran/fast-jev-compaction"
source_platform: "woshipm.com / AI星球（轉載騰訊技術工程 daryl）"
author: "daryl（騰訊技術工程）"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 10
source_replies: 1
source_review_note: "2026-12-06 已完整讀取文章全文（2026-09-21，1,632 瀏覽、1 則留言「小莉子」，原文來源 https://mp.weixin.qq.com/s/D1La4jMoVZ5Ip_RrVY1kPw）、以縮圖網格視覺檢視全部 10/10 張配圖（Jev-Agent-02 至 Jev-Agent-11），並透過 GitHub API 核對 tamaratran/fast-jev-compaction（8,047 stars）。"
status: archived
cluster: 3
cluster_role: "Jev上下文剪枝實作"
short_title: "Jev快速剪枝工程實踐"
tags:
  - jev
  - system-one
  - fast-jev-compaction
  - context-compaction
  - agent-architecture
  - archived-eval
---

# 人人都是產品經理（轉載騰訊技術工程 daryl）《Jev 工程實踐與 fast-jev-compaction》拆解評析（歸檔備查，銜接 T-20261122-05）

- **來源連結**：[人人都是產品經理《一万字Jev 工程实践长文：把 Agent 的“判断题”从大模型里拆出来》](https://www.woshipm.com/ai/6467980.html)（`2026-09-21`，`1,632` 瀏覽、`1` 則留言；轉載自騰訊技術工程公眾號，作者：`daryl`，原文：`https://mp.weixin.qq.com/s/D1La4jMoVZ5Ip_RrVY1kPw`）
- **上游專案核對（`2026-12-06`）**：[`tamaratran/fast-jev-compaction`](https://github.com/tamaratran/fast-jev-compaction)（GitHub API 實查 **`8,047` stars**）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（核心原語、三方對照及 `tamaratran/fast-jev-compaction` 實作條款已由既有待辦筆記 [`2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md) 與手冊 [`docs/system-one-decision-model-landscape.md`](../docs/system-one-decision-model-landscape.md) 覆蓋，不重複開立任務）
- **相關交叉參照**：
  - [`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)（`pending`、`T-20261122-05`：已含 `tamaratran/fast-jev-compaction` 原始碼 `src/compact.ts` 核實紀錄）
  - [`docs/system-one-decision-model-landscape.md`](../docs/system-one-decision-model-landscape.md)（System One 決策模型三方全景與守門／路由手冊）
  - [`docs/claude-idle-compaction-setup.md`](../docs/claude-idle-compaction-setup.md)（本機 Claude Code `idleCompaction` 配置與防有損壓縮策略）

---

## 0. 原始資料盤點（10 張架構圖、1 則留言與版本快照校正）

- **圖片盤點（`10/10` 張，網格視覺檢視）**：
  - `Jev-Agent-02`（圖 1）：任務現場（目標／頁面／工具返回／日誌／候選動作）→ Jev 判斷層（選擇／評分／是否機率）→ 代碼執行區（調工具／保守截斷／轉人工）。
  - `Jev-Agent-03`（圖 2）：Jev 三大判斷原語對照（`Choice` 選擇、`Score` 評分、`Noul` 判斷 → 結構化輸出進代碼分支）。
  - `Jev-Agent-04`（圖 3）：Agent 四層架構分工（1. 慢思考層 GPT/Claude/Gemini → 2. 快判斷層 Jev/Jev-like → 3. 確定性層普通代碼 → 4. 兜底层人工/更強模型）。
  - `Jev-Agent-05`（圖 4）：上下文膨脹來源（文件內容、搜尋結果、測試日誌、目錄樹）與三類代價（變慢／變貴／摘要丟細節）。
  - `Jev-Agent-06`（圖 5）：摘要壓縮（丟路徑／錯誤碼／約束）vs 決策剪枝（原文保留／結果截斷／刪可重跑工具）。
  - `Jev-Agent-07`（圖 6）：保護區（用戶文本＋助手文本不改寫）與工具歷史配對三分動作圖。
  - `Jev-Agent-08`（圖 7）：上下文剪枝六步主流程（完整會話 → 配對工具 → 構造狀態 → 控制預算 → 批量判斷 → 重建消息）。
  - `Jev-Agent-09`（圖 8）：`fitState` 八級降級鏈路（從 `full` 逐步收斂到 `old calls merged`）。
  - `Jev-Agent-10`（圖 9）：雙門檻決策分支示意（`keepResult` / `keepCall` 對比閾值 `0.5` 分流至三動作）。
  - `Jev-Agent-11`（圖 10）：Agent 判斷層工程總覽與六類可落地場景（剪枝／路由／重排／安全門禁／審查初篩／日誌分診）。
- **留言實查（`1/1` 則）**：`小莉子` 認同工具路由、日誌保留與風險評分屬封閉選項題，由 Jev 直接回傳機率可省去解析自然語言文本並避免模型多話失控。
- **兩處時點與實作細節校正（必註邊界）**：
  1. **文章為 `2026-09-21` 初版快照**：文中稱 Jev「不生成文本、只做 `Choice`/`Score`/`Noul`」，此為 9 月剛上線時定位；本庫已於 `2026-11-23` 查證 TypeSafe AI 自 `2026-10-14` 起已新增實驗性圖片輸入與 `Box` 原語（見 `docs/system-one-decision-model-landscape.md`）。
  2. **文中展示的是作者自製輕量 Demo，不等於上游完整邏輯**：作者依 `fast-jev-compaction` 理念在無 `TYPESAFE_API_KEY` 時以本地啟發式 mock 跑出 `11/11` 測試、`10,029 -> 852` 字元範例；針對上游 `tamaratran/fast-jev-compaction` 的精確截斷規則（`headChars` 預設 `300`，長度 `<= headChars + 120` 原樣保留、超過才截短，非整體無損），應以本庫 `2026-11-22` 筆記對 `src/compact.ts#L127-L132` 的一手核對為準。

---

## 1. 本文值得留存的兩項工程設計補足（供 `T-20261122-05` 參考）

1. **`fitState` 預算受限時的 8 級可觀測降級階梯**：
   - 當待送入 System One 模型的判斷用 `state`（已省略原始 `tool_result` 本文，僅留 `ok/error, N chars (omitted)`）仍超過 token 上限時，不是粗暴刪最近訊息，而是依序：`full (input≤1000)` → `inputs<=200` → `inputs<=60` → `texts abridged（長文留頭尾）` → `old messages collapsed` → `old calls compacted` → `old messages left out` → `old calls merged`，並輸出 `stateStage` 供線上監控調預算。
2. **「類型安全 ≠ 語意正確」與 L1–L3 不可逆風險分級**：
   - 作者強調 Jev 只保證「不編造 schema 以外的選項」，仍可能選錯，且真實業務需先經 **Shadow Mode 統計各機率段真實正確率**再定閾值；其中 **L1 只讀**可自動執行、**L2 可逆**低置信度保守保留、**L3 不可逆**（刪資料／扣款／改權限）禁止單獨由概率決策放行。

---

## 2. 評估結論與不另建任務理由

- 本庫對 `Jev` 原語、計費、`tamaratran/fast-jev-compaction` 與 `PreToolUse` / `Stop` 守門體系已有完整的 [`2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)（待辦 **`T-20261122-05`**）及 [`docs/system-one-decision-model-landscape.md`](../docs/system-one-decision-model-landscape.md) 承接；本篇作為中文教學圖解與 `fitState` 降級模式補充歸檔備查，不重複開立任務。
