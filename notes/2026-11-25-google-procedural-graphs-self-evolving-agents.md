---
id: "2026-11-25-google-procedural-graphs-self-evolving-agents"
title: "Google《Procedural Graphs (arXiv:2609.09153)》評析：不重訓權重的 `(procedure, relation, procedure)` 自演化執行圖譜、驗證守門與拒絕記憶"
source_url: "https://arxiv.org/abs/2609.09153"
source_platform: "arXiv (Google / Georgia Tech / Peking University)"
author: "Yuxing Lu, Yicheng Chen, Shanchan Wu, Sercan Ö. Arık"
analyzed_at: "2026-11-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a23d20-c4c8-7d13-b053-b31eb3a691ed; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-27"
source_review: partial
revised_by: "codex/gpt-6@01a24595-db69-7382-b4ee-ea8e4308054a"
source_images: 0
source_replies: 0
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 補讀後共看過 0 張畫面或圖片、0 則留言。先前紀錄：已核對使用者提供摘要並透過 search_web 查證原論文 arXiv:2609.09153（作者群、三元組圖譜架構、2-hop 局部導引與 EnterpriseArena 81.8% 環境資訊工具呼叫降幅）及社群重實作 vikm2o/proceduralgraph；未下載全文 PDF 或執行第三方程式碼。"
status: done
cluster: 1
cluster_role: "程序圖譜自我演化"
short_title: "Google程序圖譜PG評析"
tags:
  - procedural-graphs
  - self-evolving-agents
  - google-research
  - enterprise-arena
  - validation-gate
  - rejection-memory
---

# Google《Procedural Graphs (arXiv:2609.09153)》評析：不重訓權重的 `(procedure, relation, procedure)` 自演化執行圖譜、驗證守門與拒絕記憶

- **原論文**：[`arXiv:2609.09153`](https://arxiv.org/abs/2609.09153)（*Procedural Graphs: Self-Evolving Execution Structures for LLM Agents*，2026 年 9 月，作者 Yuxing Lu, Yicheng Chen, Shanchan Wu, Sercan Ö. Arık — Google、Georgia Tech、北京大學）
- **開源狀況**：截至 2026-11-28 查核 [`arXiv:2609.09153`](https://arxiv.org/abs/2609.09153) 頁面未見作者官方程式碼連結；社群另有獨立 Python 重實作 [`vikm2o/proceduralgraph`](https://github.com/vikm2o/proceduralgraph)（其 README 稱尚無官方程式碼釋出，屬第三方陳述；僅作參考記錄，未執行）。
- **分析日期**：`2026-11-25`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-08-google-research-harness2-recursive-agent-harnessing.md`](./2026-11-08-google-research-harness2-recursive-agent-harnessing.md)（Google Research `Harness²`：無標準答案雙層遞迴 Harness 優化）
  - [`docs/harness2-recursive-agent-harnessing-spec.md`](../docs/harness2-recursive-agent-harnessing-spec.md)（本庫自我演化 Harness 規格目標文件）

---

## 0. 原始資料盤點與查證

- **2026-12-04 修訂**：依 [前次審查報告](../reviews/reports/2026-11-25-google-procedural-graphs-self-evolving-agents/2026-12-03-04-review-codex.md) 補上驗證集執行前的結構檢查並更正附錄名稱；另依 [2026-12-04 審查報告](../reviews/reports/2026-11-25-google-procedural-graphs-self-evolving-agents/2026-12-04-05-review-codex.md) 限縮 `Tools/Mo` 指標統計範圍。
- **核心結構（Procedural Graphs, PG）**：
  - 類比知識圖譜用 `(entity, relation, entity)` 組織「是什麼」，PG 用 **`(procedure, relation, procedure)` 三元組**組織「該怎麼做」：節點代表工具、技能、推理步驟或任務狀態，**邊（edge）附帶三個文字屬性：`condition`、`guidance` 與 `pitfalls`（避錯規則）**（見 [論文 §3.1](https://arxiv.org/html/2609.09153v1#S3.SS1)），作為模型權重之外可讀、可編輯的顯式控制層。
- **線上執行期導引（Online Guidance）**：
  - 每一步動態定位 Agent 當前所在節點：成功配對節點時抽取局部子圖（典型為 **2-hop 鄰域**），**若節點配對失敗則回退使用全圖**（見 [論文 §3.2](https://arxiv.org/html/2609.09153v1#S3.SS2)），翻譯為當下情境提示與避錯提醒，在不完全剝奪模型自主推理彈性的前提下抑制長程目標漂移與重複空轉。
- **離線自我演化閉環（Offline Self-Evolution）**：
  1. **成功／失敗軌跡對比**：Refiner LLM 在任務批次間比較成功與失敗執行軌跡，提出拓撲或屬性修訂（增刪改節點、邊與轉移條件）。
  2. **驗證集守門（Validation Gating）**：先套用候選修改並做結構檢查，通過才在保留的驗證集上實測，**分數持平或提升才接受**。結構不合格的候選直接拒絕。[論文 §3.3](https://arxiv.org/html/2609.09153v1#S3.SS3)、[附錄 B.6](https://arxiv.org/html/2609.09153v1#A2.SS6)
  3. **拒絕記憶（Rejection Memory）**：記錄未通過結構檢查或被驗證集退回的候選修訂，避免未來演化迴圈重複提出相同的錯誤改法。附錄 E.2 的第五輪因結構檢查未通過而跳過驗證。[論文附錄 E.2](https://arxiv.org/html/2609.09153v1#A5.SS2)
- **EnterpriseArena 實測數據（132 個月新創企業 CFO 長程模擬，2026-11-28 依審查拆開測試集與驗證集指標）**：
  - **存活率須依實驗分開看**。Gemini 3.5 Flash 在 [§5.2 主比較](https://arxiv.org/html/2609.09153v1#S5.SS2) 的 50 回合測試中，基線和加入圖譜後的完整存活率均為 0%。[§5.4 自演化實驗](https://arxiv.org/html/2609.09153v1#S5.SS4) 的訓練、驗證、測試各 20 回合，經十輪搜尋後，回傳的第 9 輪圖譜在測試集的完整存活率為 **85%（17/20）**，同配置的基線為 0%。
  - **每月查詢量**。[附錄 C.1](https://arxiv.org/html/2609.09153v1#A3.SS1) 將 `Tools/Mo` 限於環境資訊查詢，排除記憶操作與改變狀態的動作。[表 11 與附錄 E.1](https://arxiv.org/html/2609.09153v1#A5) 顯示，小配置驗證集的基線為 17.23，第 2 輪為 3.08（該輪驗證存活率 80%），按表值換算約降 **82.1%**。作者另報 **81.8%**，相當於由 17.23 降至第 8 輪的 3.13。第 9 輪的驗證集為 3.08，測試集為 3.06。
- **已知代價**：執行期每次決策須額外查詢圖譜並呼叫導引模型，會增加單步 Token 與延遲開銷（須靠長程任務減少空轉來攤平）。

---

## 1. 與本專案現有架構的對照與啟發

1. **與 `Harness²` 的守門與負向經驗機制對照（2026-11-28 依審查限縮）**：
   - 本庫先前收錄的 [`Harness²` (`arXiv:2610.14224`)](./2026-11-08-google-research-harness2-recursive-agent-harnessing.md) 針對無標準答案的開放世界修改平鋪 Harness 模組：它本身已具備候選執行行為對照、較差時保留原設定與針對有害修改的反思經驗（見該論文 §2、[附錄 H](https://arxiv.org/html/2610.14224v1#A8)），但**缺少固定保留驗證集的量化分數守門**，第三方實測（issue #201）亦曾出現「七成任務改了設定卻量不到分數提升」的現象。
   - **Procedural Graphs** 則針對**有明確評估指標／驗證集**的場景，把守門具體化為 **Validation Gating（通過結構檢查才跑保留驗證集，分數提升或持平才接受）** 與結構化的 **Rejection Memory（記錄因結構檢查或驗證集評分而被拒絕的候選修訂）**，適合套用到具備可量化驗收閘門的規則／Skill 迭代流程。
2. **局部 2-hop 導引相較全圖生成式導引的 Token 權衡**：
   - 論文 §3.2 與 §5.5 表 3 顯示，由導引模型先讀取狀態圖節點的 **2-hop 局部子圖**再產生提示給求解模型，可比「全圖生成式導引」節省 Token（但表 3 中局部生成式導引的總 Token 在三個基準仍高於全圖直接注入）；若要套用於本地規則庫替代全量 `system prompt`，實際效益仍待實測。

---

## 2. 拆解出的待辦任務 (Action Items)

- [x] **`T-20261125-04`**｜**[優先級：低]** 將 Google `Procedural Graphs`（`arXiv:2609.09153`）之「`(procedure, relation, procedure)` 2-hop 局部導引、Validation Gating 與 Rejection Memory」模式補入 `docs/harness2-recursive-agent-harnessing-spec.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\harness2-recursive-agent-harnessing-spec.md`（收錄於集群 1）
  - **執行步驟**：
    1. 在 `docs/harness2-recursive-agent-harnessing-spec.md` 新增「與 Procedural Graphs (`arXiv:2609.09153`) 的有驗證集對照模式」小節。
    2. 整理三項核心機制（經導引模型將 2-hop 局部子圖轉為提示——限縮為相較全圖生成式導引之對照，本地規則庫效益待實測；離線 Validation Gating 防回歸，通過結構檢查才跑保留驗證集，分數提升或持平才接受；Rejection Memory 防重複失敗修訂）與單步導引額外 Token 成本權衡，並註明不採用無驗證的盲目自我改寫。
  - **驗收標準（DoD）**：`docs/harness2-recursive-agent-harnessing-spec.md` 完成上述對照節補充，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：更新 docs/harness2-recursive-agent-harnessing-spec.md 第 6 節補入 Procedural Graphs 2-hop 局部導引、Validation Gating 與 Rejection Memory 對照；verify_inbox.py 通過

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 0 張畫面或圖片、0 則留言。
- 影響：補列兩種實驗的基線、回合數與查詢量口徑。
- arXiv 全文：主比較（50 回合測試）中 Gemini 3.5 Flash 加 PG 的完整存活率仍是 0%；85%（17/20）只來自第 5.4 節 20/20/20 小配置的十輪自演化。
- [主比較表與指標定義](https://arxiv.org/html/2609.09153v1#A3.SS1) 中，Flash 每月環境資訊查詢從 18.94 降至 12.53（約降 34%）。小配置驗證集的減幅另見正文，兩者採用相同指標，測試條件不同。
- arXiv：局部導引總 token 比無圖基線多 33.4%（GDPval）與 55.4%（ALFWorld）；作者自承每分割僅 20 回合、跨模型與工具介面遷移未測
- arXiv：主比較 24 組模型×基準中 21 組第一或並列；Claude Sonnet 4.6／Gemini 3.1 Pro 的工具呼叫反而增加（0.13→0.36、0.89→3.18）
- arXiv v1 全文未見官方程式碼聲明，與筆記一致
