---
id: 2026-11-01-will-claude-code-opus-haiku-dynamic-workflows-benchmark
title: "Will 保哥 Claude Code 動態工作流實測解構：Opus 5.5 主控 + Haiku 5.5 驅動 283 個子代理、7 小時續航週配額消耗 <10% 的大規模並行工程學"
source_url: "https://www.facebook.com/will.fans/posts/pfbid02fSKm2jtU7DgEzYsnjxNMB4AQfe2PXibuLZyVeFDumbJPzRAsss2aRoGh9GkaXj7Cl"
source_replies: 32
source_images: 1
source_platform: "Facebook / Developer Community (Will 保哥)"
author: "Will 保哥 (黃保翕) / 多奇數位創意"
analyzed_at: 2026-11-01
analyzed_by: "Antigravity"
status: archived
cluster: "1"
cluster_role: "跨 CLI 與階層派工"
short_title: "保哥Opus+Haiku動態工作流實測"
source_review: partial
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 32 則／平台顯示 34，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-23 以已登入瀏覽器找到原貼文（2026-10-08 11:50）：主文全文與 1 張 Dynamic workflows 截圖已讀；34 則留言只看到前 2 則。"
tags:
  - claude-code
  - dynamic-workflows
  - opus-5-5
  - haiku-5-5
  - subagent-orchestration
  - large-scale-parallelism
  - token-quota-efficiency
  - will-baoge
  - multi-agent
written_by: "legacy/unknown@pre-review; codex/gpt-6.2-sol@01a28185-6723-72b1-ba22-4163c5b04535"
revised_at: "2026-12-23"
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
---

# Will 保哥 Claude Code 動態工作流實測解構：Opus 5.5 主控 + Haiku 5.5 驅動 283 個子代理、7 小時續航週配額消耗 <10% 的大規模並行工程學

- **來源連結**：[Will 保哥原貼文](https://www.facebook.com/will.fans/posts/pfbid02fSKm2jtU7DgEzYsnjxNMB4AQfe2PXibuLZyVeFDumbJPzRAsss2aRoGh9GkaXj7Cl) ｜ 社群實測交流討論串
- **核心作者**：Will 保哥（黃保翕，多奇數位創意技術總監、微軟最有價值專家 MVP、資深軟體架構講師）
- **分析主題**：解構台灣技術社群領袖 Will 保哥在實際長程代碼維護與重構任務中的重磅實測分享——「我昨晚用 Opus 5.5 當主代理，然後指定 Haiku 5.5 當子代理，接著把 Dynamic workflows 開下去，已經開了 283 個子代理，跑了 7 個多小時 (還沒跑完)，週用量不到 10%，真的超能打，速度還比 GPT-6-Luna 快很多，表現十分亮眼，這應該是我最新的 "工作馬" (workhorse) 模型了！😍」。深入剖析 Claude Code **動態工作流（Dynamic Workflows）**如何透過動態生成 JavaScript 編排腳本與隔離 Runtime，達成破百子代理高並發調度，並解答社群關切的「UltraCode 模式、`--model` 與 `--subagent-model` 分離配置、Prompt 約束」之落地細節。
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md`](./2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)（Claude Code 四級模型分工架構解構）
  - [`notes/2026-10-31-claude-code-hierarchical-multi-model-orchestration.md`](./2026-10-31-claude-code-hierarchical-multi-model-orchestration.md)（Claude Code 四角色動態調用原則）
  - [`2026-10-31-microsoft-tokeneconomizer-experience-driven-cost-control.md`](https://github.com/SanHsien/claude-context-audit/blob/main/notes/2026-10-31-microsoft-tokeneconomizer-experience-driven-cost-control.md)（微軟 TokenEconomizer 黑盒成本控制）
  - [`notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md`](./2026-10-18-multi-agent-factory-magpie-herdr-routing.md)（Magpie 本地 AI 模型網關智慧路由）

---

## 0. 原始資料盤點

> 2026-12-23 補來源：已找到[原貼文](https://www.facebook.com/will.fans/posts/pfbid02fSKm2jtU7DgEzYsnjxNMB4AQfe2PXibuLZyVeFDumbJPzRAsss2aRoGh9GkaXj7Cl)（Will 保哥，2026-10-08 11:50）。主文與本篇引文相符：Opus 5.5 主代理、Haiku 5.5 子代理、283 個子代理、7 個多小時且還沒跑完、週用量不到 10%。附圖列出三個工作流：115 agents／19.1m tok（執行中）、107 agents／18.6m tok、61 agents／9.8m tok。留言有人問是否用 UltraCode 模式加提示詞指定 Haiku，作者回覆「理解正確」（UltraCode 模式、主模型 Opus 5.5、用提示詞指定 Haiku 5.5 當子代理），並確認開 max effort；方案是 Claude Max 5x（100 美元）。以下「讀不到」的敘述是 2026-11-16 當時的狀況。

> 2026-11-16 重審：原始貼文讀不到。筆記的 `source_url` 只記到粉絲專頁首頁（`facebook.com/will.fanpage`），沒有單篇貼文網址；未登入開啟該頁，Facebook 顯示「目前無法查看此內容」，沒有任何貼文可讀。

- **作者圖片**：看不到。原貼文若附有用量截圖或子代理數量畫面，本次無法確認。
- **作者留言補充**：看不到。筆記 2.3 節引用了一則網友提問（問設定方式），2026-12-23 已讀到作者回覆，見上方補來源。
- **網友留言重點**：看不到。
- **對分析的影響**：
  - 本篇留存的原文只有「分析主題」裡引用的那一段（Opus 當主代理、Haiku 當子代理、開 Dynamic workflows、283 個子代理、7 個多小時、週用量不到 10%）與 2.3 節的一句網友提問。其餘都是分析者自行延伸。
  - 2.3 節的 JSON 設定（`subagentModel`、`features.dynamicWorkflows`、`maxConcurrentSubagents`、`maxTotalSubagents`）與 `--subagent-model` 參數**不是作者給的答案**，也沒有對照 Claude Code 官方文件查證過，不能照抄；已在該節加註。要落地請以官方文件為準。
  - 2.1 節「Opus 調用不超過 5%」「Haiku 成本為 Opus 的 1/15～1/20」、架構圖裡的「上限 1000 Agents」同樣沒有出處，已加註。
  - 「7 小時、週用量不到 10%」是作者單次自述、任務還沒跑完時的數字，方案為 Max 5x（作者留言），沒有說明任務內容，無法重現；引用時請保留這個前提。
  - 之後若取得單篇貼文網址，應補上 `source_url` 並重審留言（尤其是作者對設定方式的回覆）。任務維持關閉。

---

## 1. 核心實測摘要：長程多代理人並行的「工業級工作馬」（Executive Summary）

當 AI Coding Agent 從單一檔案的互動式問答邁向「整庫重構、大規模套件升級、全庫安全掃描」等大型長程任務（Long-Horizon Tasks）時，開發者最恐懼的兩大障礙是：**Context 窗暴漲導致遺忘** 與 **API 額度在幾小時內被高價模型燒乾**。

以下是筆記留存的單次經驗轉述，原貼文不可讀，未獨立確認；283 是累計啟動數，不是同時並行數：
- **子代理調度規模**：累積啟動 **283 個 Subagents**
- **無人值守續航時間**：連續不間斷執行超過 **7 小時**
- **配額消耗效率**：整週訂閱額度（Weekly Quota）累計消耗 **不到 10%**
- **推論延遲與速度**：整體吞吐量顯著超越競品旗艦 **GPT-6-Luna**

```text
+---------------------------------------------------------------------------------------------------+
|               Will 保哥 Claude Code Dynamic Workflows 大規模並行架構拓撲                          |
+---------------------------------------------------------------------------------------------------+
                                   [ 大型整庫任務 / 全庫重構 ]
                                                │
                                                ▼
                        ┌───────────────────────────────────────────────┐
                        │        Master Agent: Claude Opus 5.5          │
                        │    • effort 與 ultracode 為獨立設定           │
                        │    • 負責長程架構拆解、依賴拓撲建立、收尾整合 │
                        │    • 保持主 Context 輕量乾淨 (零垃圾日誌)     │
                        └───────────────────────┬───────────────────────┘
                                                │
                                                ▼
                        ┌───────────────────────────────────────────────┐
                        │      Dynamic Workflows 動態生成編排腳本       │
                        │    (自動產出 JS/TS Orchestration Script)     │
                        │    在隔離 Runtime 調度；並行峰值未查證        │
                        └───────────────────────┬───────────────────────┘
                                                │
                     ┌──────────────────────────┼──────────────────────────┐
                     ▼                          ▼                          ▼
           ┌───────────────────┐      ┌───────────────────┐      ┌───────────────────┐
           │ Subagent #1       │      │ Subagent #2       │ ...  │ Subagent #283     │
           │ Claude Haiku 5.5  │      │ Claude Haiku 5.5  │      │ Claude Haiku 5.5  │
           │ (專屬獨立 Context)│      │ (專屬獨立 Context)│      │ (專屬獨立 Context)│
           ├───────────────────┤      ├───────────────────┤      ├───────────────────┤
           │• 檔案 1 編輯/測試 │      │• 檔案 2 編輯/測試 │      │• 檔案 283 檢查    │
           │• 極速吞吐、超低費 │      │• 極速吞吐、超低費 │      │• 極速吞吐、超低費 │
           └─────────┬─────────┘      └─────────┬─────────┘      └─────────┬─────────┘
                     │                          │                          │
                     └──────────────────────────┼──────────────────────────┘
                                                │
                                                ▼ 結構化簡要結果回傳
                        ┌───────────────────────────────────────────────┐
                        │            Master Agent (Opus 5.5)            │
                        │         最終拍板驗證、Commit 與產出報告       │
                        └───────────────────────────────────────────────┘
                         [ 實測成效：跑 7+ 小時，週額度消耗 < 10% ]
```

---

## 2. 深入技術原理：為什麼「Opus 5.5 + Haiku 5.5 + Dynamic Workflows」如此能打？

### 2.1 大腦與四肢的極致解耦（Brain-Muscle Decoupling）

> **2026-11-16 重審註記**：本節「調用次數不超過 5%」「成本僅為 Opus 的 1/15～1/20」與上方架構圖的「上限 1000 Agents」，在留存的原文裡沒有出處，原貼文已讀不到，無法查證。

1. **Opus 5.5 擔任主腦（The Brain）**：
   - 負責理解整體系統相依性（Dependency Graph）、制定執行計畫、分割工單。
   - Opus 僅在流程開頭拆單與結尾驗收時呼叫，調用次數不超過總體步驟的 5%，保留了最高等級的邏輯推理能力，但幾乎不浪費 Token。
2. **Haiku 5.5 擔任工作馬（The Workhorse Muscle）**：
   - Anthropic 於 2026 年底發布的 Haiku 5.5 在代碼語法精確度與執行速度上達到極高平衡，而成本僅為 Opus 的 **1/15 ~ 1/20**。
   - 筆記只留存累計 283 個子代理的自述；各自任務、並行峰值與測試結果未查證，不能據此確認它們實際做過哪些修改。

---

### 2.2 Claude Code Dynamic Workflows 的架構秘密

傳統 Multi-Agent 的致命傷是**「上下文回流污染（Context Flood）」**：子代理的所有詳細過程若直接印回主會話，主會話會在第 10 個子代理執行完畢後直接爆掉。
- **動態編排腳本（Orchestration Script）**：
  Claude Code 遇到大型任務時，會自主編寫一段暫態的 JavaScript/TypeScript 腳本。
- **獨立沙盒執行環境（Isolated Runtime）**：
  腳本在背景並行拉起 Subagents，每個 Subagent 擁有獨立且短暫的 Context Window。完成任務後，僅回傳極為精簡的結構化輸出（如 `{ status: "success", modified: ["auth.ts"], errors: [] }`）。
- **零 Context 殘留**：主 Session 的 Token 消耗幾乎呈線性平緩增長，而非指數級暴衝。

---

### 2.3 社群疑問解答：保哥的具體設定如何落地？

針對社群提問：*「請問保哥是怎麼設定的？是 effort 開 UltraCode 模式，model 選 Opus 5.5，然後再用 prompt 指定 Haiku 5.5 當子代理這樣嗎？」*

作者已確認這個理解正確（2026-12-23 讀到回覆），但沒有給出設定檔內容。以下依 2026-12-17 官方文件說明可用方式，撤除原先推測的 JSON 與 CLI 參數：

1. **子代理模型**：在子代理定義的 frontmatter 設 `model: haiku`，或用 `CLAUDE_CODE_SUBAGENT_MODEL` 設預設。一般優先序為單次呼叫的 `model`、子代理定義、環境變數、父對話模型；單設環境變數不會覆寫內建 Explore／Plan，不能保證所有子代理都用 Haiku。[官方優先序](https://code.claude.com/docs/en/sub-agents#choose-a-model)
2. **強制套用限制**：官方另列 `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` 搭配上述環境變數，需 v2.1.257 以上；fork 與 `model: inherit` 的子代理技能仍有例外。須在執行中的 `/tasks` 核對，不能只靠 prompt 宣稱已生效。[官方強制設定](https://code.claude.com/docs/en/sub-agents#run-every-subagent-on-one-model)
3. **推理深度與工作流分開**：`high` 是推理深度；可用 `/effort ultracode` 或 `"ultracode": true` 啟用自動工作流，仍需帳號已開放 dynamic workflows、模型支援 `xhigh`。只設 `effortLevel: "high"` 不會啟用 ultracode；不同版本的連動行為須依安裝版確認。[模型設定](https://code.claude.com/docs/en/model-config#adjust-effort-level)、[ultracode 設定](https://code.claude.com/docs/en/settings-reference#ultracode)

---

## 3. 與 Magpie / TokenEconomizer / 0xalpha 的技術拓撲對齊

| 技術維度 | 0xalpha 四級分工 | 微軟 TokenEconomizer | yetone/magpie 網關 | Will 保哥大規模實測 |
| :--- | :--- | :--- | :--- | :--- |
| **核心視角** | 角色職責邊界設計 | 黑盒 Token 浪費消除 | 本地多帳號路由中樞 | 長程大型任務工業化實踐 |
| **主模型角色** | Opus 5.5 (主線拍板) | LLM Planner | 虛擬組入口 | Opus 5.5 (UltraCode 拆單) |
| **執行模型角色** | Sonnet 5 (規格實作) | Pruned Agent | 實體 Model Pool | **Haiku 5.5 (283 個工作馬)** |
| **並行編排手段** | 手工/狀態機分工 | 離線經驗注入 + 熔斷 | 429 零感知重試 | **Dynamic Workflows 動態腳本** |
| **最終成效指標** | 防過度審查、快響應 | 節省 18%~31% 費用 | 杜絕配額重置浪費 | **7+ 小時續航、週額度 < 10%** |

---

## 4. 具體待辦任務與落地拆解（Action Items）

以下 3 項是依單次經驗轉述提出的歷史規劃，並非已證實的規模化並行成果；任務維持關閉：

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [ ] **`T-20261101-04`**｜**[優先級：高]** 撰寫「Claude Code 動態工作流與大規模子代理並行實戰手冊：Opus 5.5 主控、Haiku 5.5 工作馬配對與配額控制指南」收錄於 `docs/claude-code-dynamic-workflows-guide.md`
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`docs/claude-code-dynamic-workflows-guide.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 深入剖析 Claude Code Dynamic Workflows 的底層編排腳本生成原理與隔離 Runtime 機制。
    2. 規範 Master-Subagent 模型配對矩陣（Opus 主腦 + Haiku 5.5 工作馬）之配置語法與參數。
    3. 整理大規模子代理並行（100+ 至 300+ 個）時的併發池管理、檔案鎖防護與週用量配額安全閥。
  - **驗收標準（DoD）**：產出 `docs/claude-code-dynamic-workflows-guide.md`，具備標準 Markdown 結構與保哥實測參數對照表；以 `Test-Path docs/claude-code-dynamic-workflows-guide.md` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261101-05`**｜**[優先級：中]** 實作「大規模子代理動態扇出與 Token 配額消耗評估器」於 `tools/audit_dynamic_workflows_fanout.py` 與單元測試
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`tools/audit_dynamic_workflows_fanout.py` 與 `tests/test_audit_dynamic_workflows_fanout.py`
  - **具體做法**：
    1. 實作動態工作流模擬 CLI，輸入任務清單規模（如 50 ~ 300 個檔案），估算 Opus 主控與 Haiku 子代理之個別 Token 消耗與並行耗時。
    2. 對比單一模型跑到底 vs Master-Subagent 動態分流的週配額佔比與成本降幅。
    3. 撰寫單元測試驗證扇出計算、並行池限制與邊界異常處理。
  - **驗收標準（DoD）**：產出 `tools/audit_dynamic_workflows_fanout.py` 與對應測試；執行 `python -m unittest tests/test_audit_dynamic_workflows_fanout.py` 全綠通過。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261101-06`**｜**[優先級：低]** 產出標準化「Claude Code 大規模動態工作流配置與 UltraCode 模式啟動範本」收錄於 `templates/claude-dynamic-workflows-config.json`
  - **狀態**：⚪ 不做（多 Agent 分工主題已由 docs/multi-agent-parallel-dispatch-spec.md 與 agent-advisor 路由涵蓋，再寫一份只會重複；內容是另一篇文章的配置，沒有新的可驗證產出。）
  - **目標範圍**：`templates/claude-dynamic-workflows-config.json`
  - **具體做法**：
    1. 依第 2.3 節官方方式分別設定主模型、子代理模型與 ultracode；不使用已撤除的推測鍵名，並核對版本與執行中模型。
    2. 提供開局 Prompt 範本，引導 Agent 自主觸發 Dynamic Workflows 編排。
  - **驗收標準（DoD）**：產出 `templates/claude-dynamic-workflows-config.json`，具備合法 JSON 結構與詳細註解；以 `Test-Path templates/claude-dynamic-workflows-config.json` 驗證存在。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

---

## 5. 結論與演進路徑

筆記留存的是一次尚未完成任務的經驗轉述：累計啟動 283 個子代理、執行逾 7 小時、週額度消耗不到 10%。方案為 Max 5x；缺少任務內容、完整執行紀錄及驗收成果，並行峰值、完成品質與可重現性均未查證，不能證明已達可靠生產能力。官方也區分同時並行限制與單次工作流累計呼叫限制，見 [工作流限制](https://code.claude.com/docs/en/workflows#behavior-and-limits)。模型分工仍可作為待驗證方向，既有任務維持關閉。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 32 則／平台顯示 34，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：與原文說法牴觸，正文已依此修正。
- 作者回覆「理解正確」：確認設定為 effort 開 UltraCode、model 選 Opus 5.5、再用 prompt 指定 Haiku 5.5 當子代理；另回「Yes」確認開 max effort
- 作者：用的是 Claude Max 5x（$100）方案；Haiku 5.5 主要做「主力開發工作」，且「很穩」
- 留言者：Max 5x 用 Opus 5.5 開 10 個 agent，2–3 天用光週上限
- 留言者：Project 內兩條 Opus 5.5 max 線、超過 48 個 Opus 子代理，跑 12 與 16 小時，Max 20x 用掉 36%
- 以上留言內容為個人說法，未另行查證。
