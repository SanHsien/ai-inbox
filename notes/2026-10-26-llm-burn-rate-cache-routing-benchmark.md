---
id: 2026-10-26-llm-burn-rate-cache-routing-benchmark
title: "多模型連續開發燒額觀察（單一來源、出處未留存）：Sol 6.1 vs Astra 6 vs Luna 6 燒額速率、Prompt Caching 效益與長程 /goal 派工最佳實踐"
source_url: "N/A"
source_platform: "出處未留存（筆記建立時自稱一線工程實測）"
author: "未留存（筆記建立時標為維護者，無佐證）"
written_by: "codex/gpt-6.2-sol@01a28185-7dcd-7691-bb84-caf97b4e6290"
revised_at: 2026-12-17
analyzed_at: 2026-10-26
analyzed_by: "Antigravity"
status: done
cluster: "1"
cluster_role: "模型路由與配額分流"
short_title: "Sol/Astra/Luna 燒額與快取觀察"
source_review: unavailable
source_reviewed_at: 2026-11-16
source_review_note: "source_url 為 N/A，正文沒有任何原始貼文或文章連結可回查圖片與留言"
tags:
  - cost-control
  - model-routing
  - prompt-caching
  - quota-management
  - long-running-agent
---

# 多模型連續開發燒額觀察（單一來源、出處未留存）：Sol 6.1 vs Astra 6 vs Luna 6 燒額速率、Prompt Caching 效益與長程 /goal 派工最佳實踐

> **2026-11-14 補充**：官方用量頁已新增 GPT-6.1 Terra（Plus 每 5 小時 35–285 則、credits 單價為 Sol 6.1 的一半）與 Fast 模式倍率（訂閱內含額度 2.5x）。本文的數據只涵蓋 Sol 6.1／Astra 6／Luna 6，不含 Terra；Terra 與 Fast 的官方數字與核對結果見 [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md) 第 9 節與 [`notes/2026-11-14-gpt-6-1-terra-codex-work-quota-fast-mode-routing.md`](./2026-11-14-gpt-6-1-terra-codex-work-quota-fast-mode-routing.md)。

- **資料來源**：出處未留存。筆記建立時（2026-10-26，Antigravity）寫的是「維護者一線連續開發實測數據」，但沒有來源連結、量測紀錄或截圖可佐證；本篇數據一律視為**單一來源、未能複核的觀察值**（見第 0 段）。
- **評測情境**：搭配 Tibo's Reset 後的多專案高強度連續開發、從零骨架建構與長程自主派工
- **分析日期**：`2026-10-26`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：[`notes/2026-10-17-model-routing-opusplan-advisor.md`](./2026-10-17-model-routing-opusplan-advisor.md)、[`notes/2026-10-17-cross-cli-subagent-orchestration-space-bunny.md`](./2026-10-17-cross-cli-subagent-orchestration-space-bunny.md)

---

## 0. 原始資料盤點

> 2026-11-16 重審：本篇 `source_url` 為 N/A，正文也沒有任何社群貼文、影片或文章連結，所以沒有原始貼文、圖片或留言可以回查。

- **作者圖片**：無法查看（沒有來源連結，筆記建立時也沒有留下截圖說明）。
- **作者留言補充**：無法查看。
- **網友留言重點**：無法查看。
- **對分析的影響**：
  - 本篇數據的出處原本有兩種說法：標頭寫「維護者一線連續開發實測」，但 `T-20261026-02`、`T-20261026-03` 的關閉理由寫的是「單篇文章作者的模型選擇建議」。2026-11-17 查本檔 git 歷史的結果：
    - 首次提交 `939f370`（2026-10-26）就寫「維護者一線連續開發實測數據」、`source_url: "N/A"`，同一提交沒有附任何量測紀錄、截圖或原始連結；之後的提交也沒有補過。
    - 「單篇文章作者的建議」最早出現在關閉任務的提交 `19ff51c`（另一個 agent 所寫），提交訊息與筆記同樣沒有附文章連結。
    - 所以兩種說法在 repo 裡都沒有證據，git 歷史無法判定哪個對。
  - 據此統一說法：標頭、frontmatter 與兩個任務的關閉理由都改成「**單一來源、出處未留存**」，不再寫成維護者實測，也不寫成某篇文章。關閉任務的實質理由（動態數據不寫成永久事實、不寫死成常數）不受出處影響，維持不做。在維護者補上原始來源之前，第 1 節的耗額倍數是**未能複核的觀察值**；正文裡的「實測」都是原筆記的自稱；標題與短標題已於 2026-11-17 拿掉「實測」，改為「燒額觀察（單一來源、出處未留存）」。
  - 正文未改；官方數字的核對仍以 [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md) 為準。

---

## 1. 不同情境的耗額觀察與限制

以下是原筆記保留的未驗證個案，缺少原始 token、快取、重試與工作紀錄，不是同條件模型對照：

- Sol 6.1 High：轉述 5～6 個專案維護，24 小時消耗約 50% 週額度；算術折算約 2.08%／小時。
- Astra 6 High：轉述 2 個專案骨架生成，4 小時消耗 100% 週額度；算術折算為 25%／小時。
- Luna 6 Max～High：轉述搭配 `/goal` 連續工作約兩天耗盡週額度；未取得運行紀錄，不能確認全天不中斷或避開五小時限制。

### 關鍵洞察 1：約 12 倍只是跨情境算術比值

`(100% / 4) / (50% / 24) ≈ 12`，但兩次任務、模型及上下文條件不同，不能解讀成模型固定倍率。思考 token、快取、輸出量與重試可能影響耗額，皆是待驗證假說，不是已知根因，見[速查表第 2、3、10.2 節](../docs/model-burn-rate-routing-matrix.md)。

骨架生成是否使用較低成本模型，應按任務風險、品質及實際用量決定；不能僅憑此比值要求全面降級。

### 關鍵洞察 2：`/goal` 不保證避限或不中斷

[官方長程工作說明](https://learn.chatgpt.com/docs/long-running-work)提供持續推進與完成條件的說明，並未保證自動控制耗額速率；[官方用量頁](https://learn.chatgpt.com/docs/pricing)仍列方案用量限制。原筆記的 Luna 個案未驗證，不能當成避限方法。

執行前及過程中查看權威用量與重置時間；接近上限時保存進度並暫停，確認額度恢復後再從檢查點續做。遇到限流不得持續重試，不能承諾固定的連續工作時數。

### 關鍵洞察 3：Prompt Caching（提示詞快取）在長程運行的實質體感
- 在連續跑 24 小時且多專案並行的情境下，Prompt Caching 的命中效益極其顯著：
  - **靜態前綴高命中**：包括全域協作規範（`AGENTS.md`、`user_preferences.md`）、專案相依結構、API 契約與核心型別，在多次請求間保持不變，原分析估計快取命中率可達 75%～90%，但沒有請求紀錄，尚未驗證。
  - **首字延遲（TTFT）大幅降低**：快取命中免除了重複前綴的冗長計算，使長程連續派工維持流暢響應，不致因對話過長而嚴重降速。

---

## 2. 深入技術拆解與調度矩陣（Deep Dive & Routing Matrix）

### 2.1 任務階段與模型配對建議矩陣

```text
               ┌────────────────────────────────────────────────────────┐
               │ 任務性質判斷                                            │
               └───────────┬────────────────────────────────┬───────────┘
                           │                                │
            ┌──────────────▼─────────────┐   ┌──────────────▼─────────────┐
            │ 階段 A：高複雜決策 / 重大疑慮│   │ 階段 B：連續迭代 / 骨架與功能實作│
            │ (極深邏輯、安全攻堅、架構分歧)│   │ (多專案維護、模組擴充、Bug修復)│
            └──────────────┬─────────────┘   └──────────────┬─────────────┘
                           │                                │
                           ▼                                ▼
                 【Astra 6 High】                  【Sol 6.1 High】
                 - 限時/限次諮詢                   - 依品質與實際用量選擇
                 - 完成後立即降級                  - 搭配 Prompt Cache 最大化
                           │                                │
                           └───────────────┬────────────────┘
                                           │
                                           ▼ (Plus/個人平價帳號情境)
                                  【Luna 6 Max ~ High】
                                  - /goal 不保證避開用量上限
                                  - 監控用量，接近上限先暫停
```

### 2.2 Prompt Caching 友善排版原則
為確保多專案並行時 Prompt Caching 達到最高命中率，派工與上下文組裝應遵守「靜態在前、動態在後」紀律：
1. **Layer 1（全靜態，極高命中）**：系統提示詞（System Prompt）、全域規則（`AGENTS.md`）、不可變環境事實。
2. **Layer 2（專案靜態，跨輪命中）**：專案架構索引、資料庫 Schema、核心介面契約。
3. **Layer 3（半動態，當前回合局部命中）**：近期相關代碼檔案快照。
4. **Layer 4（全動態，不快取）**：當前回合使用者請求、隨機生成的暫存變數、最新測試錯誤輸出。

---

## 3. 本地化評估與採用決策（Adoption Decision）

- **採納**：
  1. 將兩個不同情境的耗額觀察附限制保留；約 12 倍只是算術比值，不能作固定模型倍率或通用派工門檻。
  2. Plus 帳號可將 Luna 6 搭配長程工作列為候選，但須按品質與實際用量評估，不承諾避限。
  3. 產出結構化速查表 `docs/model-burn-rate-routing-matrix.md` 供所有 Agent 與使用者隨時查閱。
- **不採納**：
  - 不在缺乏預算監控防線的情況下，允許背景 Agent 自動啟動 Astra 6 進行大規模全專案從零生成。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261026-01`**｜**[優先級：高]** 撰寫「長程並行開發模型選型與配額消耗速查表」收錄於 `docs/model-burn-rate-routing-matrix.md`
  - **目標範圍**：`docs/model-burn-rate-routing-matrix.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 詳細對比 Sol 6.1 High（24H 50%）、Astra 6 High（4H 100%）、Luna 6 Max~High（2天 100%）之耗額速度與單位成本。
    2. 總結骨架搭建、模組迭代、重構攻堅與長程自動化的選型建議。
    3. 整理 Prompt Caching 四層前綴友好排版手冊與 Plus 帳號長程工作的用量監控、暫停及恢復條件（`/goal` 不保證避限）。
  - **驗收標準（DoD）**：產出 `docs/model-burn-rate-routing-matrix.md`，內含三大模型耗額數據對比、適用場景清單、快取排版原則與五小時用量監控與暫停策略；以 `Test-Path docs/model-burn-rate-routing-matrix.md` 驗證存在。
  - **完成日期**：2026-10-26
  - **實作紀錄 / 證據**：docs/model-burn-rate-routing-matrix.md（127 行）：三模型耗額與價格對照（附查證日與官方出處）、適用場景、快取排版原則、5H 規避策略。獨立驗收（fresh-context 審查員，2026-10-26）通過：API 價格、快取倍率、Plus 每 5 小時訊息數經官方頁逐字核對相符。
  - **更正（2026-12-17）**：以上為原完成紀錄；官方資料只支持方案用量範圍，未支持 `/goal` 避限。產出第 5 節標題仍待收斂，不能據此宣稱已驗證不中斷運行。

- [ ] **`T-20261026-02`**｜**[優先級：中]** 將「骨架搭建降級至 Sol 6.1、極限攻堅再開 Astra 6」與「Luna 6 避開 5H 限制」原則沉澱至 `SanHsien/agent-assets`（私有） 共用偏好庫
  - **更正（2026-12-17）**：標題保留歷史提案，並非已確認原則。沒有證據支持骨架一律降級或 Luna 能避開用量限制；以下建議以任務品質、風險及實際用量為準，本項仍不做。
  - **狀態**：⚪ 不做（不做：要寫入的是單一來源、出處未留存的模型選擇建議與耗額倍數（Astra 6 為 Sol 6.1 的 12 倍等），不是維護者的偏好；`SanHsien/agent-assets`（私有） RUNBOOK 也明訂模型名、價格、額度這類動態資料不寫成永久事實。這些數據改附出處與日期收錄在 T-20261026-01 的 docs/model-burn-rate-routing-matrix.md。）
  - **目標範圍**：`C:\GitHub\agent-assets\knowledge\user_preferences.md`（私有）
  - **具體做法**：
    1. 在 `user_preferences.md` 的模型調度段落中，說明不同情境的耗額觀察未經驗證，不能視為 Astra 6 對 Sol 6.1 的固定倍率。
    2. 按任務品質、風險與實際用量選擇骨架生成模型，並設停止條件，不訂全面降級規則。
    3. 補充 Plus 帳號長程排程的用量監控、暫停與恢復條件，不宣稱 Luna 6 + `/goal` 能避限。
  - **驗收標準（DoD）**：更新 `knowledge/user_preferences.md`，通過 `python -m unittest discover -s tests`，並主動 git push 至 `SanHsien/agent-assets`（私有）。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [ ] **`T-20261026-03`**｜**[優先級：低]** 在 `agent-relay` 派工模組中增加模型耗額等級警示與快取友善結構建議
  - **狀態**：⚪ 不做（不做：要把單一來源、出處未留存的模型耗額倍數寫進派工程式，屬於會變動的資料寫死成常數；agent-relay 的 advisor 已經讀本機即時額度（Claude statusline、codex-reset-checker）決定 runtime，比固定倍數準確。耗額數據改附出處與日期收錄於 docs/model-burn-rate-routing-matrix.md（T-20261026-01）。）
  - **目標範圍**：`C:\GitHub\agent-relay\docs\` 與 `agent_relay/advise.py`
  - **具體做法**：
    1. 在 `agent-relay` 派工指南與建議中，標注各模型階層之燃燒速率。
    2. 提示派工 Prompt 應固定靜態 System Prompt 前綴以充分利用 Prompt Caching。
  - **驗收標準（DoD）**：產出或更新相關文件，跑過單元測試並推送至 `SanHsien/agent-relay`。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **模型調度與雙軌架構**：
  - [Claude 混合模型分工實踐：/model opusplan 與 /advisor 雙軌架構](./2026-10-17-model-routing-opusplan-advisor.md) ｜ 關聯任務：`T-20261017-11`、`T-20261017-12`
  - [跨 CLI 子代理人編排：Opus 規劃顧問 + 多 Agent 降維外包](./2026-10-17-cross-cli-subagent-orchestration-space-bunny.md) ｜ 關聯任務：`T-20261017-31`、`T-20261017-32`
- **成本與上下文壓縮**：
  - [Claude Code Idle Compaction 與 cc-session-reader 機制解構](./2026-10-17-claude-code-idle-compaction-cc-session-reader.md) ｜ 關聯任務：`T-20261017-03`、`T-20261017-04`
