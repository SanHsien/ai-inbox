---
id: "2026-12-01-tzangms-gemini-neon-teamwork-prompt-caching-eval"
title: "Facebook 評估：海總理以 Gemini Neon + /teamwork 優化 Prompt Caching——前綴命中率指標與 /teamwork 高耗額分級提醒"
source_url: "https://www.facebook.com/tzangms/posts/pfbid02FnxfY28ZDwwiTM4PbJA76MNR6A5b4QXD8ivvHAx9G6rwPn8tsgMdEoQKAvENsyZ2l"
source_platform: "facebook"
author: "海總理 (@tzangms)"
analyzed_at: "2026-12-01"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-01"
source_review: partial
source_reviewed_at: "2026-12-01"
source_images: 1
source_replies: 26
source_review_note: "2026-12-01 透過未登入瀏覽器讀取完整貼文正文、1 張全解析度終端截圖（2048x1026，圖內上下兩段共約 11 行經作者模糊遮罩）及 26/28 則可見留言（11 則主留言＋15 則回覆）；剩餘 2 則位於未登入無法展開之『查看隱藏的留言 11/13』。貼文為私有／未公開專案內部實測，未附公開 GitHub 倉庫連結。"
status: pending
cluster: 1
cluster_role: "NeonPrompt快取"
short_title: "Neon+teamwork快取"
tags:
  - gemini-4-neon
  - teamwork
  - swarm
  - prompt-caching
  - burn-rate
  - antigravity
---

# Facebook 評估：海總理以 Gemini Neon + /teamwork 優化 Prompt Caching——前綴命中率指標與 /teamwork 高耗額分級提醒

- **來源貼文**：[Facebook 海總理貼文 (`10163400254147657`)](https://www.facebook.com/tzangms/posts/pfbid02FnxfY28ZDwwiTM4PbJA76MNR6A5b4QXD8ivvHAx9G6rwPn8tsgMdEoQKAvENsyZ2l)（原分享連結 `https://www.facebook.com/share/p/1CMEiKLpza/`；發布時間 `2026-11-29 08:55 UTC+8`；反應 `345`〔讚 `337`〕、留言 `28`、分享 `74`）
- **發布平台 / 作者**：`facebook` / `海總理 (@tzangms)`
- **分析日期**：`2026-12-01`
- **當前狀態**：`🔴 未做 (Pending)`
- **相關交叉參照**：
  - [`notes/2026-11-19-atonny-shen-antigravity-swarm-tw-pack.md`](./2026-11-19-atonny-shen-antigravity-swarm-tw-pack.md)（`/swarm` vs `/teamwork` 分工體感與社群討論）
  - [`notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md`](./2026-10-26-llm-burn-rate-cache-routing-benchmark.md)（Prompt Caching 效益與燒額速率基準）
  - [`notes/2026-11-21-infoq-gemini4-neon-antigravity-swe-sweep-harness-eval.md`](./2026-11-21-infoq-gemini4-neon-antigravity-swe-sweep-harness-eval.md)（Gemini 4 Neon 接入 Antigravity 評測）
  - [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md)（多模型選型與 Prompt Caching 四層前綴排版）

---

## 0. 原始資料盤點（貼文、1 張終端截圖與 26/28 則留言）

- **貼文正文核心**：作者先以 `Claude Opus 5.5` 搭配多輪 Loop Engineering 優化專案的 `prompt caching`，後續再以 `Gemini Neon` 執行 `/teamwork`，表示處理範圍比預期更大，並通過三階段 `Victory Audit (VICTORY CONFIRMED)`。貼文與留言均未公開專案倉庫網址。
- **作者附圖（1 張，`2048x1026`，終端對照表，上下兩處共約 11 行經作者遮罩）**：
  - 對照分支：`develop (102e9132c)` vs `perf/prompt-caching (b9150ac02)`（單一私有專案內部前後實測，未獨立複現，亦未公開測試樣本量與任務數）：
    | 指標 | Baseline (`develop`) | Optimized (`perf/prompt-caching`) | 變化幅度 |
    | :--- | :---: | :---: | :---: |
    | 平均固定 Prompt / Tool 開銷 (tokens) | `44,722.9` | `15,582.2` | `-65.2%` |
    | System Prefix 一致命中率 | `86.8%` | `97.9%` | `+11.1 pp` |
    | Tools Prefix 一致命中率 | `79.2%` | `100.0%` | `+20.8 pp` |
    | History Breakpoint 4 啟用率 | `83.3%` | `100.0%` | `+16.7 pp` |
    | Deterministic 模擬快取命中率 | `58.23%` | `75.49%` | `+17.26 pp` |
    | Uncached + Raw Write Tokens | `701,715` | `206,589` | `-70.6%` |
    | Uncached + Write Tokens (5m 等效) | `904,445` | `274,018` | `-69.7%` |
    | Flagship Claude 模擬費用 (USD) | `$3.789333` | `$1.320700` | `-65.1%` |
    | Flagship 每輪模擬 AI Credits | `581` | `211` | `-63.7%` |
    | Live Claude API 實測快取命中率 (`claude-haiku-5-5`) | `38.9%` | `75.8%` | `+36.9 pp` |
    | Live Claude Flagship 換算費用 | `$1.333326` | `$0.269233` | `-79.8%` |
    | Live 對話品質 Rubric 通過率 | `100.0%` | `100.0%` | `100%`（無退化） |
- **留言區重點（已讀 `26/28` 則；2 則遭平台隱藏未展開）**：
  1. **`/teamwork` 燒額警告與 `/swarm` 替代共識（`Will 保哥`／`戴維廷`／`Eden Hsu`／`Logan Wu`／`海總理`）**：
     - `Will 保哥` 指出「難怪 Ultra 不夠用」，並表示「大部分時候 `/swarm` 就夠了」；`海總理` 回應「`/teamwork` 開下去真的不夠用」，並對 `Eden Hsu` 回覆「我還真的一天燒完了」。
     - `戴維廷` 補充 `/teamwork` 是額度消耗最兇的模式；`Logan Wu` 分享常用 `/swarm grill-me` 並詢問何時該改用 `/teamwork`。
  2. **溢出範圍與 SDLC 邊界（`顏世倫`／`康梁`）**：`顏世倫` 回報要求 3D 建築室內模型卻連操作介面都做出來；`康梁` 詢問是否還需要 SDLC 觀念、`海總理` 回覆目前觀察 `/teamwork` 會一併處理，但屬單一經驗觀察，不代表一般開發可省略人工驗收閘門。

---

## 1. 對現有系統的啟發與落差評估

- **Prompt Caching 最佳化應拆分「前綴穩定度」與「品質回歸」觀測**：相較僅看總成本，圖表列出的 **System Prefix 一致命中率**、**Tools Prefix 一致命中率（達 `100.0%`）**、**History Breakpoint 啟用率**與 **Live 對話品質 Rubric 通過率（維持 `100.0%`）**，能直接定位快取失效是因為工具順序變動、系統前綴漂移還是斷點設定缺失，並確保省成本不以品質退化為代價。
- **`/teamwork` vs `/swarm` 實戰額度紀律**：社群一線實測（包含 Ultra 方案使用者）共同印證 `/teamwork` 具單日燒光週額度的風險，而多數場景以 `/swarm`（或先 `/grill-me` 對齊再 `/swarm`）即可覆蓋；應將「預設 `/swarm`、高耗額 `/teamwork` 限大型跨階段任務」補入本機路由矩陣。

---

## 2. 行動清單（Action Items）

- [ ] **`T-20261201-02`**｜**[優先級：低]** 將 Prompt Caching 四項前綴／斷點觀測指標與 `/teamwork` vs `/swarm` 額度分級提醒補入 `docs/model-burn-rate-routing-matrix.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\model-burn-rate-routing-matrix.md`
  - **執行步驟**：
    1. 在 `docs/model-burn-rate-routing-matrix.md` 第 6 節補充 Prompt Caching 觀測指標（System Prefix 一致命中率、Tools Prefix 一致命中率、History Breakpoint 啟用率、品質 Rubric 通過率對照），並明確註記來源為單一私有專案前後實測個案（未公開原始碼、未獨立複現）。
    2. 補充 `/swarm`（含 `/grill-me` 前置對齊）與 `/teamwork` 的額度消耗分級準則，限制高耗額 `/teamwork` 僅用於大型跨階段重構，防止單日耗盡週額度。
    3. 引用非 legacy 筆記時須使用反引號路徑，並通過 `python tools/verify_inbox.py` 驗證。
  - **驗收標準（DoD）**：更新 `docs/model-burn-rate-routing-matrix.md`，納入前綴命中指標與 `/teamwork` 額度分級提醒，標清個案證據邊界，且 `python tools/verify_inbox.py` 驗證通過。
