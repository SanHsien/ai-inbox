---
id: "2026-12-02-charliehills-claude-code-18-part-harness-eval"
title: "Threads 評估：Charlie Hills 的 18 元件 Claude Code Harness——100+ Hooks 延遲風險與第 19 元件「依規格獨立驗證器」"
source_url: "https://www.threads.com/@charliehills/post/DgZ_wEJlbNQ"
source_platform: "threads"
author: "Charlie Hills (@charliehills)"
analyzed_at: "2026-12-02"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; codex/gpt-6.2-sol@01a21765-3f7c-7ed1-93a3-ae4311b8a38b"
revised_at: "2026-12-23"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 22
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 22 則／平台顯示 29，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-02 透過未登入瀏覽器讀取完整主貼文、3 則作者續串、1 張資訊圖卡（1080x1350）與 9 則外部主留言（共 12/18 則可見回覆）；其餘 6 則（含 3 則巢狀子回覆）未登入不顯示。文內導流連結 charliehills.ai/guides/claude-code-power-stack 與 charliehills.ai/aios 未點開註冊。"
status: archived
cluster: 1
cluster_role: "18元件Harness"
short_title: "18元件Harness評估"
tags:
  - claude-code
  - agent-harness
  - hooks
  - verification
  - multi-agent
  - threads
---

# Threads 評估：Charlie Hills 的 18 元件 Claude Code Harness——100+ Hooks 延遲風險與第 19 元件「依規格獨立驗證器」

- **來源貼文**：[Threads Charlie Hills (`DgZ_wEJlbNQ`)](https://www.threads.com/@charliehills/post/DgZ_wEJlbNQ)（原分享連結 `https://www.threads.com/share/BAb6_Ahui8`；發布時間 `2026-12-01 20:37 UTC+8`；瀏覽 `4.4 萬`、讚 `636`、回覆 `18`、轉發 `50`、分享 `180`）
- **發布平台 / 作者**：`threads` / `Charlie Hills (@charliehills)`
- **分析日期**：`2026-12-02`
- **當前狀態**：`📦 已歸檔 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-11-21-ben-thompson-write-things-down-harness-memory.md`](./2026-11-21-ben-thompson-write-things-down-harness-memory.md)（Harness 結構化外部狀態與記憶哲學）
  - [`notes/2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md`](./2026-12-01-aiposthub-ratchet-agents-md-hooks-eval.md)（Hook 版本、Windows 相容性、Linter 規則與繞過邊界）
  - [`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py)（依客觀驗收條件產生獨立 `verify_delivery.py` 驗收腳本）

---

## 0. 原始資料盤點（4 則作者串文、1 張資訊圖卡與 9 則外部留言）

- **作者 18 元件清單（4 內嵌＋14 外圍）**：
  - **Inside Claude Code（4 項）**：`1. Hooks`（100+ 不可跳過檢查）、`2. Skills`（279 個按需戰術手冊）、`3. Rules file`（`CLAUDE.md`）、`4. Memory`（2,600+ 條筆記）。
  - **Around it（14 項）**：工作工具（`5. Exa`、`6. Slack`、`7. Notion`、`8. Claude in Chrome`）、驗證與備份（`9. Codex` 出貨前複核、`10. GitHub`、`11. Claude HUD`）、長駐運行（`12. cmux` 並行視窗、`13. Mac mini`、`14. 外接硬碟`、`15. Scheduled jobs` 28 個排程）、團隊與發布（`16. Hermes` Slack 評分、`17. Grok Bot` 提醒、`18. AI OS for LinkedIn`）。
  - **導流性質**：首文附指南頁 `charliehills.ai/guides/claude-code-power-stack`，第 4 則附自家 `AI OS for LinkedIn` 等候名單（`charliehills.ai/aios`），無公開開源倉庫。
- **附圖（1 張，`1080×1350` 資訊圖卡）**：完整對應上述 4 項內環＋14 項外環架構圖，無額外數據。
- **留言區技術反駁（`12/18` 則可見；6 則未登入不顯示；已排除 1 則 WhatsApp 交易垃圾廣告 `@leighness7`）**：
  1. **`100+ Hooks` 的延遲與脆弱性警告（`@gorkemkaranet`／`@ai.lounge.ai`／`@therelayfox`）**：
     - `@gorkemkaranet` 指出 279 個 Skills 僅在需要時載入沒問題，但 **100+ 個 Hooks 會在每次匹配的工具呼叫上觸發**，造成延遲且多出上百個因單一不穩定檢查而卡死整趟執行的風險。
     - `@ai.lounge.ai` 以**依序執行假設**做條件式試算：「10 個各 0.5 秒的檢查等於每次編輯多 5 秒」，建議量測耗時並把慢速檢查移往 CI（註：依 [Claude Code Hooks 官方文件](https://code.claude.com/docs/en/hooks#configuration)，同一事件匹配的多個 Hooks 會**平行執行**，因此作者真實延遲不可直接假定為串行耗時總和，仍須依事件與匹配條件實測）。
     - `@therelayfox` 追問這 100+ 個 Hooks 究竟是硬攔截還是僅警告。
  2. **缺少的第 19 個元件——依規格獨立重算的驗證器（`@owntheblueprint`）**：
     - 指出決定能否放心離線放手（walk away）的是「**第 19 個元件：依原始規格（Spec）獨立重算並大聲失敗的驗證器**」。僅靠單次工具動作前後的檢查不會自動保證最終工作正確完成（雖依 [Claude Code `Stop` Hook 文件](https://code.claude.com/docs/en/hooks#stop) 可於結束時串接驗收檢查，但最終把關是否充分取決於驗收條件內容與證據，與工具驗證器並非互斥關係）；無人值守最危險的不是崩潰，而是「看起來像做完但其實錯誤的自信回答」——且驗證器**不可由實作同一個任務的 Agent 自己寫**。
  3. **其他參考（`@hemanth.with.ai`）**：提及 `tokentelemetry.com/docs/features/recall/`（跨 20+ harness 索引，第三方商業／產品連結，未查證）。

---

## 1. 對現有系統的啟發與處置結論

- **本機架構已「部分對應」核心理念（尚非完整自動化覆蓋）**：
  - **Hooks 延遲分層**：本機將重型檢查（全量契約檢查、`verify_inbox.py`、CI CodeQL）留在提交／CI 階段，工具呼叫前僅放輕量確定性閘門，避免 `100+` Hook 堆疊拖慢編輯迴圈。
  - **獨立規格驗證（第 19 元件部分對應）**：`@owntheblueprint` 的論點與本機 [`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py) 及 `blind-review`（**新脈絡獨立審查**；註：僅另搭配 `ai-review` 時才具跨不同模型能力）方向一致——但實讀 `tools/generate_dod_verifier.py`（L301–329）可知，該產生器僅將 DoD 拆分為有限機械檢查與人工項目清單：其中 **`--strict` 的用途僅限於在仍有人工或略過項目時回傳退出碼 `3`（防止未完成項目在預設退出碼 `0` 下被當成成功，失敗則回傳 `1`），本身並不驗證產生者與作者是否獨立，亦不會完成人工驗收**；因此即使搭配 `--strict`，仍須由獨立審查者核對原始規格、檢查覆蓋範圍並完成剩餘驗收，方能主張符合第 19 元件要求。
- **處置決策（歸檔不開任務）**：貼文屬個人工具棧盤點與候補名單導流（無公開原始碼）；上述部分對應與待搭配獨立審查的邊界已明註於筆記，評估不另開重複任務、維持歸檔備查（`status: archived`）。

---

## 2. 行動清單（Action Items）

無新增獨立任務。`T-20261201-01` 涵蓋 Hook 版本、Windows 相容性、Linter 規則與繞過矩陣，未涵蓋效能量測。本篇將 Hook 效能留作日後評估，暫不另立任務。獨立 DoD 驗證可參照 [`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py)。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 22 則／平台顯示 29，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- @muvonhq 回覆 @diegopartida22：重疊的檢查走單一分派器，明定優先序並記錄哪條規則勝出及原因
- @owntheblueprint 回覆 @ayanami_hobbes：自寫檢查器的重點是獨立性不是作者身分，要從輸入規格重新推導答案
- @engrsaimaa 認為常被低估的是「不准做什麼」的規則檔（如不刪檔、安裝前先問、每件任務收尾三點摘要）
- @theproductchannel1 認為最常被略過的是指示層：一份簡短資料告訴模型它猜不到的事
- @ko_ngo_yu 稱 Freehand 展示單一 bash 工具的 harness 勝過 Codex／Claude Code 且便宜 45%（轉述，未查證）
- 以上留言內容為個人說法，未另行查證。
