---
id: "2026-12-06-playpcesor-chatgpt-ai-team-employees-workflow-eval"
title: "電腦玩物（Esor）《ChatGPT 專案管理多個 AI 員工實戰流程》（含 22 張截圖、留言與 9 分鐘 YouTube 影片）歸檔備查"
source_url: "https://www.playpcesor.com/2026/06/chatgpt-ai-ai.html"
video_url: "https://www.youtube.com/watch?v=E1sFTEtn05g"
source_platform: "電腦玩物 (playpcesor.com / Esor Huang) ＋ YouTube"
author: "Esor Huang (異塵行者)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 22
source_replies: 2
source_review_note: "2026-12-06 已完整讀取電腦玩物全文（2026-06-14 發布、含 2026-9-27/11-1/12-4 後續更新與 2 則留言：匿名＋Esor 回覆）、透過縮圖網格視覺檢視全部 22 組本文高解析操作截圖與工作流架構圖（已排除 Blogger 側欄縮圖與重複圖），並取得嵌入 YouTube 影片 E1sFTEtn05g（549 秒、973 觀看）之官方 zh-TW 字幕（171 行，影片說明明確註記由原文轉為 AI 旁白圖文解說）。"
status: archived
cluster: 4
cluster_role: "ChatGPT團隊分工"
short_title: "ChatGPT多員工團隊分工"
tags:
  - chatgpt-projects
  - multi-agent
  - context-isolation
  - knowledge-management
  - red-teaming
  - archived-eval
---

# 電腦玩物（Esor）《ChatGPT 專案管理多個 AI 員工實戰流程》（含 22 張截圖、留言與 9 分鐘 YouTube 影片）歸檔備查

> [!NOTE] 資料來源：已完整讀取 [`playpcesor.com/2026/06/chatgpt-ai-ai.html`](https://www.playpcesor.com/2026/06/chatgpt-ai-ai.html) 全文、22 組操作截圖與 2 則留言，並以 `yt-dlp --compat-options no-certifi` 取得嵌入 YouTube 影片 [`E1sFTEtn05g`](https://www.youtube.com/watch?v=E1sFTEtn05g)（`549` 秒）之官方 `zh-TW` 字幕（`171` 行，官方說明標示該影片為文章原圖文轉製之 AI 旁白圖解版）。

- **來源連結**：
  - 原創長文（`2026-06-14` 發布，含 `2026/09/27`、`2026/11/01`、`2026/12/04` 更新）：[電腦玩物《一般人也能用 ChatGPT 打造你的 AI 團隊：管理多個 AI 員工的實戰流程》](https://www.playpcesor.com/2026/06/chatgpt-ai-ai.html)
  - 嵌入解說影片：[`E1sFTEtn05g`](https://www.youtube.com/watch?v=E1sFTEtn05g)（`09:09`，`973` 次觀看）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（其角色分工做法「分支討論反向觀點」、「知識源 vs 必遵指令分層」、「復盤回寫規則」已與 [`docs/agent-memory-and-prompting-best-practices.md`](../docs/agent-memory-and-prompting-best-practices.md) 及 [`2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts`](./2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts.md) 對接，作為一般非 CLI 使用者介面操作範例歸檔，不重複開任務）

---

## 0. 原始資料盤點（22 組實戰截圖、2 則留言與影片比對）

- **圖片盤點（`22/22` 組高解析圖，網格視覺檢視）**：
  - `pp_1`：總架構圖（中央「專案經理 / AI 指揮中心」左接研究／資料／寫作助手，右接簡報／圖解／自動化助手，下貫「讀資料 → 拆任務 → 分工協作 → 整合修訂 → 交付成果」）。
  - `pp_5–pp_27`：於 ChatGPT「防彈筆記法企業內訓」專案內實操全流程截圖——含 PM 聊天先跑研究與「新增到資料來源」、從對話「`... → 在新聊天中分支`」衍伸內訓大綱助理（再依專屬視覺規範從 `Evernote` 公開頁面萃取簡報版面規則、再由圖解助手直接指名抓大綱做簡報圖解）。
  - `pp_29–pp_37`：PM 執行「防彈筆記法企業內訓專案共通規則 v2」復盤並寫入專案設定「指令」欄位，再由 PM 自我找出「缺少角色具體痛點／企業導入前後對比案例」兩大盲點後觸發 Deep Research 補齊報告（12m、20 引用、420 搜尋）。
  - `pp_39–pp_41`：獨立分支開啟「`[唱反調] 專案批評與...`」指出五大問題（目標對象混亂、成本太高、缺數位看板等）並展示點選單管理「移至專案／釘選／封存／刪除」。
- **留言區（`2` 則）**：`匿名`（`2026-06-19`）詢問 Gemini 版本；`Esor Huang`（`2026-10-29`）回覆說明 Gemini 工具與實際操作差異仍待另外確認整理。
- **影片 `E1sFTEtn05g` 字幕比對**：`171` 行 `zh-TW` 字幕結構與原文六步完全一致（`00:00–08:12`），未新增額外技術步驟；兩處補充更新僅見於文章（`2026/11/01` 與 `2026/12/04` 引入 ChatGPT Dot 作為跨 ChatGPT／Codex 助手總管）。

---

## 1. 六步「ChatGPT 專案 AI 團隊」方法提煉

```text
1. 建專案空殼，先養「PM 討論串」（Deep Research ＋ 講師個人觀點）
   └─ 僅將「所有員工都需共用的通用資料」加入【專案資料來源】（一次性的單家客戶大綱不存）
   │
2. 從 PM「在新聊天中分支」衍生單一職責專員（大綱 / 簡報 / 圖解 / 文案）
   └─ 避免單一討論串混入衝突指令與過期脈絡
   │
3. 透過專案「記憶」跨討論串點名接力（簡報員工讀大綱串 → 圖解員工讀簡報串）
   │
4. 跑完 1–2 輪後由 PM 總結成功做法與踩坑 → 寫入【專案指令】（Instructions v2）
   └─ 每 5–6 輪再請 PM 做「自我盲點分析」＋ Deep Research 補齊資料
   │
5. 開新聊天分支當「唱反調反思者」（分開角色討論，不保證記憶隔離）
   └─ 作者經驗：分開討論可減少干擾；建議好就納入流程，無用可刪除聊天串
```

---

## 2. 對本專案既有規範的呼應（不另建任務）

- Esor 以一般使用者 ChatGPT Projects UI 實踐的三個原則，與本庫 [`docs/agent-memory-and-prompting-best-practices.md`](../docs/agent-memory-and-prompting-best-practices.md) 部分原則相呼應，但分支不等於工程上的隔離機制：
  1. **不塞一次性資料進共享來源**：只把跨任務通用知識放進「資料來源」、把磨合後的必遵準則升格進「專案指令」，對應本庫「存策略不存易過時狀態」原則。
  2. **分開角色討論（「唱反調員工」另開聊天分支）**：減少干擾屬作者經驗，不是記憶隔離保證。[官方專案記憶文件](https://help.openai.com/en/articles/10169521-projects-in-chatgpt#memory-in-projects)指出同專案聊天可互相參考；分支仍在同一專案，因此不能視為本庫的獨立審查。
  3. **磨合 1–2 輪才固化成規則**：不空想開局規則，先實戰再復盤提煉成指令。
