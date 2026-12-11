---
id: "2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval"
title: "數位時代／Anthropic《兩週讓 claude.ai 快 3 倍》一手查證：確定性代理指標、只降不升 CI 門檻與 V8／Chrome 實戰坑點"
source_url: "https://www.bnext.com.tw/article/92386/anthropic-claude-ai-3x-faster-performance-sprint"
source_platform: "數位時代 BusinessNext（一手核對 claude.dev 官方工程部落格）"
author: "李先泰整理；一手原文 Raymond Wang, Sam Attard, Issac G. (Anthropic)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-09"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 1
source_replies: 0
source_review_note: "2026-12-06 已完整讀取數位時代文章全文（published 2026-09-28T09:00:00+08:00，文末註明「本文初稿為AI編撰」）、視覺判讀唯一文章圖表 jbds-1790239395.png（Performance Loop 流程圖，頁面未設留言區為 0 則）；並進一步抓取查證 Anthropic 一手工程原文 https://claude.dev/blog/how-we-made-claude-ai-faster/ 全文及 Claude Tag 公告。"
status: done
cluster: 1
cluster_role: "效能代理門檻循環"
short_title: "Anthropic 3倍效能衝刺"
tags:
  - claude-code
  - performance
  - ci-ratchet
  - benchmarks
  - telemetry
  - frontend
  - v8
---

# 數位時代／Anthropic《兩週讓 claude.ai 快 3 倍》一手查證：確定性代理指標、只降不升 CI 門檻與 V8／Chrome 實戰坑點

- **來源連結**：[數位時代《Anthropic 兩周讓 App 快 3 倍》](https://www.bnext.com.tw/article/92386/anthropic-claude-ai-3x-faster-performance-sprint)（`2026-09-28`，整理編輯：`李先泰`，註明 AI 初稿編撰）
- **一手官方原文核對（`2026-12-06`）**：
  - Anthropic 工程部落格：[`How we made claude.ai 3x faster in two weeks`](https://claude.dev/blog/how-we-made-claude-ai-faster/)（`2026-09-23` 發布，作者：`Raymond Wang, Sam Attard, Issac G.`）
  - 相關官方文章：[`Claude Tag`](https://www.anthropic.com/news/introducing-claude-tag)（Slack AI 隊友 beta）、[`How the Claude Code team thinks about verification`](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md`](./2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md)（規則靜態 Linter 與 Ratchet 門檻概念）
  - [`notes/2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md`](./2026-12-06-anthropic-claude-code-review-infoq-woshipm-eval.md)（同系列 Anthropic 工程審查與驗證機制）

---

## 0. 原始資料盤點與一手原文補遺

- **文章與圖片盤點（`1/1` 張資訊圖、無留言區）**：
  - `jbds-1790239395.png`（數位時代重製《Claude 如何把效能改善變成可驗收的循環》圖表）：將循環繪為 7 步——人類開討論串設目標 → AI 建基準 → 拆成帶 Feature Flag 的小修改 → 工程師審批 → 分階段放量 → AI 讀真實用戶資料 → 變快則下調並鎖門檻（Ratchet）、沒變快則關開關重試並找下一個慢點。
- **二手文章精簡而一手原文才看得到的 5 項關鍵工程細節（`claude.dev/blog/how-we-made-claude-ai-faster/`）**：
  1. **確定性實驗室代理指標（Deterministic Proxies）與驗證因果步驟**：數位時代僅簡述「執行次數、重繪次數」；一手原文揭露團隊在純 JS 熱路徑用 **`Valgrind` 量測精確 CPU 指令數**，瀏覽器路徑則依序量測 **React commits、V8 precise coverage 函式呼叫數、style recalculations、DOM mutations**，以及用 Chrome DevTools **`beginFrame` 控制把無頭 Chrome 鎖定在 `120 Hz`（`8.33 ms`／frame，剛好跑 240 個 begin-frames）**！且每次立新指標都要求 Claude 先證明它真的能轉成 wall-clock 加速（實測兩條熱路徑指令數砍 `48%` 與 `31%`，實機耗時下降 `78%` 與 `44%`），無法證明就立即撤除基準。
  2. **三個具體底層效能坑點**：
     - **V8 兩位元組慢速正則陷阱**：Markdown 內含非 Latin-1 字元（如全形破折號 em dash `—` 或彎引號）會讓 V8 把整段字串轉為 UTF-16 儲存，使語法高亮度正則退化成慢速 two-byte 路徑而凍結頁面近 1 秒；修法是 20 行程式碼先將程式碼區塊複製回單一位元組字串。
     - **CLS `0.008` 漏掉的 `31%` 載入跳動**：改用 `PerformanceObserver` 直接記錄原始 `layout-shift` 條目並標記區域名稱與階段（如 typeable 之後），抓出 `31%` 的網頁載入在可操作後仍有內容位移（由側邊欄跳動調查發現）。
     - **Chrome 組織管理新分頁 `56 px` prerender 位移**：地址列輸入網址觸發 Chrome 背景 prerender 時帶有 `56 px` 組織管理頁尾，切頁 `~100 ms` 後頁尾收起造成 `0.18 × 56 ≈ 10 px` 下移（headless Chrome 看不到瀏覽器 UI，須靠錄影＋特殊測試重現）。
  3. **靜態 HTML Composer 的極端護欄**：為讓使用者在 React 啟動前就能打字，以 `jsdom` 渲染真實 React 元件產出靜態 HTML，並跑 **14 種視窗尺寸 `<= 1 px` 對齊測試**與**交接期連續擊鍵不遺失／不亂序測試**。
  4. **其餘熱點實戰掃描**：React Hook 普查揪出輸入路徑 `6,900` 個 hooks 與 `900` 個 store 訂閱；單一 `:has(...)` 選擇器每次 DOM 變動多花 `24 ms`；殘留元件在首繪後造成每日 `50 萬次` 隱藏重載；閒置分頁每分鐘 2 次複製相同快取快照進 IndexedDB。
  5. **收斂取捨實例**：同時並行超過 `150` 條 Slack 執行緒、引入近 `200` 個 Feature Flags（衝刺結束清掉逾半）；團隊明確拒絕過度最佳化（如一份 `900` 行 PR 只為每次送出省 `2 ms` 而引入額外建置外掛，直接被否決）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Anthropic 前端與桌面端工程團隊（`Raymond Wang, Sam Attard, Issac G.` 等），經 Slack 內建 AI 隊友 `Claude Tag`（beta）搭配內部研究模型（約當原文所述 Opus 5.5 能力）協作；數位時代由李先泰以 AI 初稿整理報導。
- **What**：為期兩週的系統性效能衝刺方法論：「職責定義（Job Description）→ 確定性代理指標驗證 → 測試＋Feature Flag＋RUM 驗證與只降不升 CI Ratchet → 人類督促突破、體驗拍板與止損」。
- **Why**：單純要求 AI「把這段改快」沒有客觀量測標準；真實耗時（wall-clock ms）雜訊太大不適合直接當 CI 阻斷條件。
- **How**：

```text
[1. 給AI權責與目標] ──▶ [2. 建確定性代理尺] ──確認與wall-clock正相關──▶ [3. Lab測試/小步PR/Flag]
   (13項核心指標)         (指令數/React commits/120Hz beginFrame)          │
                                                                            ▼
[4. 人拍板與止損] ◀── 改善即下調CI上限(Ratchet) / 惡化則關Flag ◀── [RUM實測與Telemetry]
```

- **When & Where**：適合前端互動、桌面／Electron 應用啟動、串流渲染或高頻熱路徑最佳化，且團隊已具備自動化測試、Feature Flag 與真實用戶監控（RUM）機制的情境。
- **Key Metrics / Numbers（Anthropic 官方自述前後對比，非獨立第三方稽核）**：
  - `2026-08-13` vs `2026-08-27` 真實用戶監測第 75 百分位（`p75`）：`13` 項核心指標幾何平均快 **`3.1` 倍**；網頁版開啟至可輸入 `3.1s → 0.55s`；Claude Code 新 session 啟動 `0.8s → 0.3s`；Cowork 雲端 session 載入 `2.6s → 0.73s`；桌面 App 冷啟動 `1.9` 倍；Cowork 送出快 `19` 倍；串流長回覆主執行緒總阻塞 `~750 ms → ~200 ms`。
  - 兩週合併 **`3,000+`** 次修改、**`0`** 起用戶事故或線上回滾。

---

## 2. CQR 論證檢驗（一手資料與統計邊界）

- **Claim（核心主張）**：一旦為 AI 建立穩定、可重複量測且經證實對應體感速度的確定性基準，就能透過「AI 爬指標＋CI 單向降門檻＋Feature Flag 保護＋人類把關」在極高交付速度下實現 3 倍效能提升且零事故。
- **Evidence（內部前後對照）**：提供 8 月中下旬 p75 RUM 幾何平均（`3.1x`）、lab 指令數與實機耗時對照（`48%/31%` vs `78%/44%`）以及 `20/20` 次重現測試轉全綠紀錄。
- **Reasoning（推論邏輯與局限）**：
  1. **內部高配資源不可直接外推**：團隊使用的是內部研究模型（非外部公開 API 預設配額）加上完整 Datadog MCP Telemetry、Slack 自動化與「工程師可隨時核准並立刻部署上線」的授權機制。
  2. **統計呈現限制**：如《RuntimeWire》評論與 Anthropic 自承，`3.1x` 為公司自行揭露之 `p75` 幾何平均（個別項目落差從 `1.9x` 到 `19x`），未公開流量樣本與第 95 百分位（`p95`）長尾結果（Anthropic 原文明言第 95 百分位與超長對話仍待改進）。
  3. **方法論本體高度可遷移**：即便沒有 Anthropic 內部基礎設施，「先建確定性代理指標、先驗證其與真實延遲相關、用 CI Ratchet 只降不升鎖住成果、禁止為省 `2 ms` 增加重型維護複雜度」四原則完全可直接遷移至獨立開發與桌面／Web 工具維護。

---

## 3. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本機跨 Agent 工具與規格：`C:\GitHub\agent-assets`（私有 SSOT）與 `quality-loop` 技能目前主打正確性／功能測試閘門，尚未納入場景化的「確定性效能代理指標＋只降不升 CI Ratchet 門檻」模式；維護者本地同時開發 Electron / Desktop App（如 Antigravity / Hermes / React Web UI 等）與 CLI／Node 工具。
- **採納判斷**：
  - **值得吸收為低成本規格**：不必導入 Slack Bot 或 150 條並行執行緒；真正高 ROI 的精華是「確定性計數取代 noisy 毫秒」、「CI Ratchet 門檻」與「Frontend/V8 反模式避坑表（UTF-16 雙位元組正則、`PerformanceObserver` 原始位移、CSS `:has` 重算與 `jsdom` 靜態殼對齊檢查）」。

---

## 4. 拆解待辦事項（Action Items）

- [x] **`T-20261206-02`**｜**[優先級：低]** 撰寫確定性代理指標與只降不升 CI 效能門檻規格 `docs/ai-performance-ratchet-spec.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\ai-performance-ratchet-spec.md`（收錄於集群 1；僅產出通用效能方法論與本機可重現檢核規格，無須更動業務專案程式碼）
  - **具體做法**：
    1. 整理「確定性代理指標階梯」：區分 CLI／純 JS／Python 熱路徑（指令／呼叫／記憶體配置／啟動次數）與瀏覽器／Electron UI 路徑（React render/commit 次數、style recalc、DOM mutations、DevTools `beginFrame` 固定幀率預算與 `PerformanceObserver` 原始 `layout-shift` 追蹤），並納入「先驗證代理指標與 wall-clock 正相關才納入 CI」之汰除原則。
    2. 設計輕量只降不升（Ratchet）門檻與人間止損檢查清單：定義 baseline JSON 格式、PR 不可上修門檻上限（回歸即失敗）、小步 Feature Flag＋14 視窗對齊／擊鍵不掉字等極端保護模式，以及「維護複雜度大於收益（如 900 行換 2 ms）即駁回」之人類審查標準。
    3. 彙整本案真實踩坑表（V8 非 Latin-1 字串退化兩位元組正則路徑、CLS `0.008` 遮蔽互動後跳動、`56 px` 瀏覽器外框 prerender 位移與未清理 Feature Flag 債務控管）進 `docs/ai-performance-ratchet-spec.md`。
  - **驗收標準（DoD）**：`docs/ai-performance-ratchet-spec.md` 建立完成，內含確定性代理指標對照表、Ratchet baseline 檢核契約與前端／V8 常見坑點防線，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/ai-performance-ratchet-spec.md；依任務信改為唯讀檢閱；只交規格；未改 CI／業務程式、未量產品效能或重現文章案例；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md
