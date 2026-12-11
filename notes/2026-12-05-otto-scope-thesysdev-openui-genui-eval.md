---
id: "2026-12-05-otto-scope-thesysdev-openui-genui-eval"
title: "otto.scope《OpenUI 開放式 Generative UI 標準》評估：OpenUI Lang 省 Token 機制、Zod 受控元件與對照 json-render／單檔 HTML 選型"
source_url: "https://www.threads.com/@otto.scope/post/DgjepCojEJV"
source_platform: "Threads / GitHub"
author: "otto.scope / Thesys (thesysdev)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-openui"
revised_at: "2026-12-09"
status: done
cluster: 2
cluster_role: "生成式UI語言"
short_title: "OpenUI生成式UI評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 1
source_replies: 1
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@otto.scope/post/DgjepCojEJV，計 29 讚、4 轉發、2,321 瀏覽）、作者 1 則置頂連結回覆，並視覺判讀唯一附圖（17,180★ 資訊卡，標示串流渲染、省 67% Token、Zod 受控組件）；同時直連官方 GitHub 倉庫 thesysdev/openui（17,723 stars，MIT，README.md 與 packages/ 清單）完成一手技術查證。"
tags:
  - generative-ui
  - openui
  - dsl
  - zod
  - streaming
  - react
  - token-efficiency
---

# otto.scope《OpenUI 開放式 Generative UI 標準》評估：OpenUI Lang 省 Token 機制、Zod 受控元件與對照 json-render／單檔 HTML 選型

- **來源連結**：[otto.scope Threads 貼文（@otto.scope/post/DgjepCojEJV）](https://www.threads.com/@otto.scope/post/DgjepCojEJV)（短網址 `https://www.threads.com/share/_qyj-2hOM`）
- **官方一手倉庫實查（`2026-12-05`）**：
  - GitHub 倉庫：[`thesysdev/openui`](https://github.com/thesysdev/openui)（`17,723` stars、`1,262` forks、`MIT` 授權、最近推送 `2026-12-05`）
  - 官網與遊樂場：[`openui.com`](https://www.openui.com/) / [`Playground`](https://www.openui.com/playground)
  - 核心套件：`@openuidev/lang-core`（無框架依賴解析器）、`@openuidev/react-lang` / `vue-lang` / `svelte-lang` / `angular-lang`、`@openuidev/browser-bundle`（CDN / iframe 零構建嵌入）、`@openuidev/a2ui`（A2UI v1.0 協定支援）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)（收錄同賽道 [`vercel-labs/json-render`](https://github.com/vercel-labs/json-render)）
  - [`notes/2026-10-26-answer-me-with-html-visual-agent-artifacts.md`](./2026-10-26-answer-me-with-html-visual-agent-artifacts.md)（單檔 HTML Visual Artifacts 路線）
  - [`docs/web-to-app-evaluation.md`](../docs/web-to-app-evaluation.md)（接案交付與受控前端元件規範）

---

## 0. 原始資料盤點（Threads 貼文、資訊卡與 GitHub 一手倉庫）

- **貼文與作者補充**：介紹 `thesysdev/openui` 主打三項特性——(1) Token 串流即時渲染；(2) 比傳 JSON 省下 `67%` Token；(3) 用 Zod 定義結構進行受控組件渲染，跨 React/Vue 框架。作者於回覆置頂倉庫連結 `github.com/thesysdev/openui`（無其他網友回覆）。
- **作者圖片（`1/1` 張，已視覺判讀）**：深色資訊圖卡，標示 `thesysdev/openui` 累計 `17,180` stars（今日 `+231`）、TypeScript、MIT 授權，三大賣點為串流即時渲染、省下 `67%` Token、Zod 受控組件渲染。
- **GitHub 一手實查補充**：
  - README 實際措辭為「OpenUI Lang uses **up to 67% fewer tokens** than JSON」（**最高**可省 67%，非所有介面固定省 67%）。
  - 底層 `@openuidev/lang-core` 不綁任何前端框架；官方同時提供 React、Vue 3、Svelte 5、Angular 綁定、LangChain/LangGraph 轉換器、React Email、以及可直接透過 CDN／iframe 嵌入的 **`@openuidev/browser-bundle`** 與 **`@openuidev/a2ui`**。
  - 注意：`@openuidev/observability-cloud` 為選配的 Thesys 雲端可觀測性服務，本機／自架使用時不需掛接。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Thesys（`thesysdev`）開源維護，社群帳號 `otto.scope` 介紹。
- **What**：以精簡串流語言 **OpenUI Lang** 為核心的跨框架 Generative UI 框架（MIT 開源）。
- **Why**：解決傳統 Generative UI 的兩難——讓模型直接吐 HTML/JS 容易 XSS、跑版且難與產品設計系統一致；讓模型吐完整 JSON AST 則因大量重複 key 名稱與括號而浪費輸出 token 並拉長首屏等待時間。
- **How**：

```text
自訂元件庫 + Zod Schema ──▶ 自動生成 System Prompt ──▶ LLM 串流輸出 OpenUI Lang
                                                              │
                                                              ▼ (邊串流邊解析)
                         @openuidev/lang-core ──▶ React / Vue / Svelte / browser-bundle 即時渲染
```

- **When & Where**：適合開發對話式 AI 產品、Copilot 面板、或要求「AI 只能用指定設計系統元件、且需極低首屏延遲與省輸出 token」的 Web 應用。
- **Key Metrics / Numbers**：`17,723` stars、`1,262` forks（`2026-12-05` 快照）、`MIT` 授權；官方 README 公布 7 個情境對 `vercel-labs/json-render` 之 tiktoken 實測基準：總計減少 **`52.8%`**，範圍介於 **`−45.4%` 至 `−67.1%`**（contact-form 達 `−67.1%`），跨不同 UI 複雜度之實際節省幅度仍需在自訂情境下對照實測。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本庫目前已涵蓋兩條 Generative UI 路線，正好與 `OpenUI` 形成互補矩陣：

| 路線 | 代表方案 | 強項 | 限制 |
| :--- | :--- | :--- | :--- |
| **自由單檔 HTML/JS** | `answer-me-with-html` / Hermes `::preview` | 零建置、任意視覺自由度、可寫複雜互動 | 輸出 token 多、無元件白名單約束 |
| **JSON Spec 受控渲染** | `vercel-labs/json-render` | Zod catalog（React renderer 需 Zod 4）＋ `catalog.prompt()` 自動產生 Prompt ＋ SpecStream 串流漸進渲染，輸出標準 JSON spec | JSON 欄位鍵名重複佔用較多 output token |
| **緊湊 DSL 串流渲染** | **`thesysdev/openui`（本案）** | **輸出 OpenUI Lang 緊湊語法（官方對 json-render 實測總計省 52.8%、最高省 67.1%）＋ Zod 受控 ＋ 串流渲染 ＋ `browser-bundle` 零構建包** | 需讓模型遵循自訂 OpenUI Lang 語法（非標準 JSON） |

- **採納判斷**：
  - 維護者日常 Hermes Desktop 已內建流暢的單檔 HTML `::preview` 機制，無須替換；但若後續在 **Web-to-App 接案** 或 **高頻對話式 Copilot UI** 中同時面臨「嚴格元件安全白名單 + 輸出 token 成本」問題，`OpenUI`（特別是 `@openuidev/browser-bundle` 與對比 `vercel-labs/json-render`）具有實際選型價值。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-05`**｜**[優先級：低]** 比較 `thesysdev/openui`（OpenUI Lang）與 `vercel-labs/json-render` 的輸出 Token 實測差距與 `@openuidev/browser-bundle` 零構建嵌入可行性，產出選型備忘 `docs/openui-vs-json-render-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\openui-vs-json-render-eval.md`（收錄於集群 2；僅做隔離環境實測與選型文件，**不接入 `@openuidev/observability-cloud` 雲端上報，亦不替換既有 `assets/` 單檔 HTML 展示規範**）
  - **具體做法**：
    1. 以同一組 3 個典型 Generative UI 場景（統計卡片＋圖表、多欄比較表、輸入表單）實際對照 `json-render`（JSON spec）與 OpenUI Lang 的字元／token 數，對照官方基準（總計 `−52.8%`，範圍 `−45.4%` 至 `−67.1%`），並聚焦輸出格式差異而非誤將 Zod／Prompt 生成／串流歸為單方獨有。
    2. 檢查 `@openuidev/browser-bundle` 離線單檔／iframe 嵌入與 `CSP`／XSS 邊界（確保受控元件與外部輸入隔離）。
    3. 整理「單檔 HTML Artifact vs `json-render` vs `OpenUI`」三路線選型決策樹至 `docs/openui-vs-json-render-eval.md`。
  - **驗收標準（DoD）**：`docs/openui-vs-json-render-eval.md` 建立完成，內含真實對照範例的 token 實測數據、安全邊界與三路線選型矩陣，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/openui-vs-json-render-eval.md；依任務信改為唯讀檢閱；token 表為官方自測；自訂三場景、離線 bundle 與 CSP／XSS 未測；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md
