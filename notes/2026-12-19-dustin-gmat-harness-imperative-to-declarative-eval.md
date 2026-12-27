---
id: "2026-12-19-dustin-gmat-harness-imperative-to-declarative-eval"
title: "Dustin GMAT（@dustin_gmat）《Harness 規則瘦身：不可逆保留硬步驟／可自動化寫腳本／其餘改最終狀態宣告式》評估：降 Hook 阻擋與子代理成本"
source_url: "https://www.threads.com/@dustin_gmat/post/DhAsQXwmMQE"
source_urls:
  - "https://www.threads.com/share/HrwX7ZI2F"
  - "https://www.threads.com/@dustin_gmat/post/DhAsQXwmMQE"
  - "https://www.threads.com/@dustin_gmat/post/DhCiHdVmD6Y"
  - "https://www.threads.com/@dustin_gmat/post/DhAlSn9GF6i"
source_platform: "Threads (@dustin_gmat)"
author: "Dustin GMAT (@dustin_gmat)"
analyzed_at: "2026-12-19"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
revised_by: "codex/gpt-6.2-sol@01a2b5d1-49cd-7121-ac8b-2dd3ee9b08aa"
revised_at: "2026-12-27"
source_reviewed_at: "2026-12-23"
source_images: 2
source_replies: 5
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 5 則／平台顯示 2。先前紀錄：2026-12-19 透過未登入瀏覽器完整讀取主貼文（DhAsQXwmMQE，2026-12-16 21:17 +08:00，1.1 萬瀏覽、146 讚、352 分享）、附圖對比流程圖全文及作者補充引用串文（DhAlSn9GF6i，自述改版一個月後子代理花費降 60%）；未點擊外部 AMA 報名網站。"
status: done
cluster: 3
cluster_role: "規則瘦身宣告式"
short_title: "Harness規則瘦身宣告式"
tags:
  - agent-harness
  - claude-md
  - declarative-prompting
  - guardrails
  - context-optimization
  - threads
---

# Dustin GMAT（@dustin_gmat）《Harness 規則瘦身：不可逆保留硬步驟／可自動化寫腳本／其餘改最終狀態宣告式》評估：降 Hook 阻擋與子代理成本

- **來源串文**：[Dustin GMAT Threads 主文（`DhAsQXwmMQE`）](https://www.threads.com/@dustin_gmat/post/DhAsQXwmMQE)（短網址 `https://www.threads.com/share/HrwX7ZI2F`，`2026-12-16 21:17 +08:00` 發表；`1.1 萬` 瀏覽、`146` 讚、`18` 轉發、`352` 分享）＋[引用實測串文（`DhAlSn9GF6i`）](https://www.threads.com/@dustin_gmat/post/DhAlSn9GF6i)
- **分析日期**：`2026-12-19`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：跨 4 套 Agent 與多座 repo 的規則指令與全量定時巡檢持續膨脹，合併 `2026-12-25` 本機水位線 CDC 前置過濾法，開立唯讀盤點提案任務 `T-20261227-04`）
- **相關交叉參照**：
  - [`notes/2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md`](2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md)（精簡 `AGENTS.md` 與避免過度規定步驟之對照）
  - [`notes/2026-12-18-hsiaohsincheng-goal-driven-ai-optimization-risk-eval.md`](2026-12-18-hsiaohsincheng-goal-driven-ai-optimization-risk-eval.md)（放手結果目標 vs 不可逆安全紅線邊界）
  - [`notes/2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md`](2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md)（開工前先對齊終態與驗收標準）

---

## 0. 核心方法論：「錯了收得回來嗎？」分桶瘦身術

針對 AI 規則檔「只增不減、踩坑就打補丁、換情境就規則互打」導致訂閱額度消耗加劇的問題，作者提出以**可逆性（Reversibility）**與**確定性**為基準的三分桶重構法，並附帶一組可直接讓 Agent 自我掃描 `harness`／`skill`／退件對話紀錄的清理指令：

| 規則分桶 | 判斷依據 | 重構做法 |
| --- | --- | --- |
| **1. 不可逆／工具怪癖** | 金流、對外寄信、權限擴張、無法復原之刪改、環境怪癖 | **原封保留硬步驟**；凡能轉成機械檢查者，優先抽成自動化腳本／Hook。 |
| **2. 可逆且具確定性** | 固定格式檢查、索引重建、重複性驗證步驟 | **直接寫成腳本**，從自然語言提示詞移出，不再每次消耗推論 Token 照本宣科。 |
| **3. 可逆且需彈性判斷** | 開發路徑、重構策略、一般產出過程 | **改為「宣告式」**：主規則只留**最終狀態、不可碰紅線、驗收標準、實作範例**；舊步驟細則搬入附錄並保留 Git 還原點。 |

### 開工前「三行對齊」守則
- 在 `CLAUDE.md`／`AGENTS.md` 加入前置契約：「遇到目標還沒對齊的任務，先問清楚最終狀態希望看到什麼，設定好驗收標準跟測試再開工。」
- 大任務先讓 Agent 回報「**要成立什麼／不能碰什麼／怎麼驗收**」，人類點頭後中間不微操過程。

---

## 1. 自述實測成效與邊界註記

- **作者自述改版約一個月後，子代理花費減少約 `60%`**。依筆記轉錄的附表，基準期至聲明式階段的子代理日均花費由 `$40` 降至 `$15`（降 `62.5%`），日均總花費由 `$166` 降至 `$152`（約降 `8.4%`）。分類器拒絕率為 `1.41%`→`0.99%`，每千次工具錯誤為 `48.9`→`43.8`，Hook 擋下指標為 `28.1`→`25.9`。表中註明部分 Hook 停用後歸零。聲明式階段僅觀察 3 天，筆記所載的作者說明未交代專案規模。 [作者實測串文](https://www.threads.com/@dustin_gmat/post/DhAlSn9GF6i)
- **與本機安全工程的合拍點**：附圖特別警告「**先別一口氣全刪光，也別把金流、寄信、權限一起放手；先留還原點、搬附錄再瘦身**」，準確補上了單純追求「讓開不管過程」易誤傷硬閘門的缺口。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 5 則／平台顯示 2。
- 影響：與原文說法牴觸，正文已依此修正。
- @dustin_gmat 在 DhAlSn9GF6i 的附圖有完整前後對照表：P0 基準 11/18–12/01、P1 改制前 12/02–12/10、P2 成果制 12/11–12/13、P3 聲明式 12/14–12/16
- @dustin_gmat 表列日均總消耗／子代理消耗：$166/$40 → $244/$66 → $190/$59 → $152/$15
- @dustin_gmat 表列分類器拒絕率 1.41%→0.99%、每千次工具錯誤 48.9→43.8、Hook 擋下 28.1→25.9（表中註明部分 Hook 已停用而歸零）
- @dustin_gmat 的表格涵蓋 11/18–12/16（含首尾共 29 天），其中聲明式 P3 的觀察期為 12/14–12/16（3 天）。 [作者實測串文](https://www.threads.com/@dustin_gmat/post/DhAlSn9GF6i)
- 以上留言內容為個人說法，未另行查證。

---

## 2. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：四套 Agent 共用規則、高頻 Skill 與定時巡檢流程長期累積後，本次將分別估算命令式條文載入與無變更時喚醒模型的 Token 成本。Hook 誤攔須依各次擋下結果與規則預期逐案判定（[Anthropic 官方 Hook 範例](https://github.com/anthropics/claude-agent-sdk-python/blob/375ab1539ecfe016810188345fca387d7f4344c5/examples/hooks.py#L57-L66)）。將本篇三分桶瘦身法與 [`notes/2026-12-25-imchars-seed-radar-cdc-polling-eval.md`](2026-12-25-imchars-seed-radar-cdc-polling-eval.md) 的「本機水位線零 LLM 差分前置濾網」合併，開立**純唯讀盤點＋提案**任務，先量化再由維護者拍板，絕不越權放寬既有硬閘門或修改外部安全設定。

- [x] **`T-20261227-04`**｜**[優先級：中]** 執行多 Agent 規則與定時巡檢唯讀瘦身盤點（三分桶宣告式分類＋本機水位線前置過濾提案）
  - **目標範圍**：本庫 `docs/` 新增去敏化盤點與瘦身提案報告（例如 `docs/harness-rule-slimming-and-cdc-prefilter-audit.md`）；對外部共用規則、Hook 與排程僅作**唯讀審計**，未經維護者批准不改任何安全邊界
  - **具體做法**：
    1. 唯讀盤點跨 Agent 共用規則檔與高頻技能指令，逐條歸入「① 不可逆硬閘門（保留或腳本化）」「② 可逆確定性步驟（改由腳本執行，移出自然語言提示詞）」「③ 可逆彈性指引（改寫為終態＋紅線＋驗收宣告式）」，估計每類所佔字數／Token 比例；並一併收斂本庫 6 篇同主題封存筆記之核心準則作為對照依據（[`2026-11-29-ponytail-yagni-decision-order-eval.md`](2026-11-29-ponytail-yagni-decision-order-eval.md)、[`2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md`](2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md)、[`2026-12-02-charliehills-claude-code-18-part-harness-eval.md`](2026-12-02-charliehills-claude-code-18-part-harness-eval.md)、[`2026-12-05-libknowsai-anthropic-8-agent-patterns-eval.md`](2026-12-05-libknowsai-anthropic-8-agent-patterns-eval.md)、[`2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md`](2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md)、[`2026-12-08-woshipm-yian-graph-engineering-org-work-eval.md`](2026-12-08-woshipm-yian-graph-engineering-org-work-eval.md)）。
    2. 盤點本庫與週期巡檢類任務中「每次喚醒模型重掃全量清單」的觸發點，參考 `seed-radar` 的游標水位輪詢設計前置腳本草圖。逐項查驗巡檢所需的本機與遠端狀態，確認查驗成功、無差異且無到期項目時才跳過模型。讀取失敗或限流時保留最近成功水位，記錄錯誤並依來源規則安排重試。[GitHub REST API 輪詢及限流指引](https://github.com/github/docs/blob/29d8e509cb8d1d94269e27f3a23d8fc364c14e82/content/rest/using-the-rest-api/best-practices-for-using-the-rest-api.md#L47-L78)
    3. 輸出可回滾之分階段改造清單與風險評估（明列不可動搖的安全紅線與驗證方式），報告內容完整去敏化，不揭露任何私有路徑、憑證或非公開設定細節。
  - **驗收標準（DoD）**：完成去敏化唯讀盤點與提案報告，涵蓋三分桶量化統計、至少 3 處可轉腳本／前置濾網之具體候選與回滾方案，且 `python tools/verify_inbox.py`、`python tools/build_index.py --check` 皆 `[PASS]`；不改動任何外部 Hook 或規則正本。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：docs/harness-rule-slimming-and-cdc-prefilter-audit.md（3a7864b 新增，87046c4 補齊 GitHub API ETag／304／局部失敗保留水位與重試規範）；純唯讀去敏盤點，未改動任何外部規則或 Hook。
