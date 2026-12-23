---
id: "2026-12-08-woshipm-yian-graph-engineering-org-work-eval"
title: "人人都是產品經理《易安說AI：Graph Engineering 多 Agent 生產化組織架構》評估：Org/Work 雙圖分離與 HITL 邊界"
source_url: "https://www.woshipm.com/share/6438280.html"
source_urls:
  - "https://www.woshipm.com/share/6438280.html"
source_platform: "woshipm.com (易安说AI)"
author: "易安说AI"
analyzed_at: "2026-12-08"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 3
source_replies: 1
source_review_note: "2026-12-23 補讀後共看過 3 張畫面或圖片、1 則留言／平台顯示 1。先前紀錄：2026-12-08 透過瀏覽器完整讀取全文（3,960 字、無登入牆，內文含 0 個超連結）與全部 3 張插圖；頁面統計顯示 1 則評論未展開讀取。因核心「五層洋蔥架構」與「單 Agent 四道硬牆」與既有 2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md 高度重疊，僅補充留存 Org Graph vs Work Graph 分離與 6 類 HITL 觸發清單後歸檔，不重複開立待辦。"
status: archived
cluster: 1
cluster_role: "Org與Work圖分離"
short_title: "易安說AI Graph雙圖原則"
tags:
  - graph-engineering
  - loop-engineering
  - langgraph
  - org-graph
  - work-graph
  - human-in-the-loop
  - woshipm
---

# 人人都是產品經理《易安說AI：Graph Engineering 多 Agent 生產化組織架構》評估：Org/Work 雙圖分離與 HITL 邊界

- **來源文章**：[人人都是產品經理《Graph Engineering 多Agent 生产化组织架构，真的学不完…》](https://www.woshipm.com/share/6438280.html)（`2026-07-31T15:07:18` 發布，作者：`易安说AI`）
- **分析日期**：`2026-12-08`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（與 `2026-07` 同平台同主題系列高度重疊，補充留存增量架構設計原則，不另開待辦）
- **相關交叉參照**：
  - [`2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md`](2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md)（同平台 2026-07 三文合併歸檔；核心規格已併入 `T-20261206-04`）
  - [`2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md`](2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval.md)（`T-20261206-04` 動態編排規格）

---

## 0. 原始資料盤點（核心重疊處與本書增量補充）

- **與既有歸檔高度重疊部分**：
  - AI 工程五層洋蔥疊加模型（`Prompt → Context → Harness → Loop → Graph`；圖 2 引用 LangChain `2026.07`「Loop 是 Graph 的簡易版本」）。
  - 單 Agent Loop 的四道硬牆（圖 3：上下文溢出、無法真正並行、40 分鐘於第 35 分鐘失敗代價過高、金融／醫療／合規場景無審計職責邊界）。
  - 4 個上圖訊號（滿足 2 個以上才上圖：天然可並行、須生產與審核分離、關鍵步驟須人工審批、失敗不能整段重跑）。
- **本篇新增重點與數據**：
  1. **框架選型與企業案例**：引用 LangGraph（月下載 > `6,500 萬`）、Klarna（問題解決時間 `-80%`）、Uber（節省約 `21,000` 開發者工時）與 LinkedIn；對比 `LangGraph`、`AutoGen GraphFlow`、`Google ADK`、`CrewAI`，並提出選型三問（持久執行與斷點恢復／強制人工審批節點／逐節點記錄輸入輸出、耗時、token 與模型版本）。
  2. **降本分層原則**：Multi-Agent 工作流 token 消耗可達普通 Chat 的十幾倍，須以 Graph 把分類／路由／格式轉換下放到小模型或確定性程式碼，複雜推理用強模型，高風險交給人。
  3. **`Org Graph` 與 `Work Graph` 雙圖分離**：
     - **`Org Graph`（長期穩定）**：角色與權限邊界（資料／安全／發布負責人、工具權限、預算控制）。
     - **`Work Graph`（動態任務）**：具體執行路徑（順序、並行、審核、失敗回退、人工確認）。兩者不可混在一張圖中。
  4. **小圖起步與狀態瘦身**：從 `3–5` 個節點起步（如：需求理解 → 實現 → 測試 → 審查 → 人工合併），避免把所有欄位塞進單一大 JSON 傳遞，須區分向下游傳遞欄位與節點內部消費欄位。
  5. **6 類預設人工確認點（HITL）**：涉及**金錢、權限、客戶資料、合規結論、生產發布、不可逆操作**時，預設必須設置人工確認點。

---

## 1. 對現有系統的啟發與歸檔決議

- 本篇的 `Org Graph`（靜態角色與權限邊界）vs. `Work Graph`（動態任務拓撲）分離，以及 6 類預設 HITL 邊界清單，與本庫 [`2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md`](2026-12-06-woshipm-graph-engineering-vs-agent-loop-eval.md) 互補但無須另立重複待辦，維持 `archived` 存檔。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 3 張畫面或圖片、1 則留言／平台顯示 1。
- 影響：補強原結論，未推翻。
- woshipm.com 唯一評論（王蒙）：很多人把共享狀態當垃圾桶，圖一複雜狀態本身成瓶頸；建議像設計 API 一樣設計節點間資料契約，每個節點只消費該消費的——呼應筆記「小圖起步與狀態瘦身」
