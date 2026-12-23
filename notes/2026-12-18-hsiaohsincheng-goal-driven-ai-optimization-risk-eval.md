---
id: "2026-12-18-hsiaohsincheng-goal-driven-ai-optimization-risk-eval"
title: "蕭新晟《不給步驟、直接丟 5–8 倍加速目標讓 AI 改首頁（7.11 倍）》評估：目標導向探索與 Reward Hacking 風險"
source_url: "https://www.facebook.com/2519812/posts/10119209425104926/?rdid=kmYCYs2AkYj6MWqD"
source_urls:
  - "https://www.facebook.com/share/1Do32hCBMp/"
  - "https://www.facebook.com/2519812/posts/10119209425104926/?rdid=kmYCYs2AkYj6MWqD"
source_platform: "Facebook (蕭新晟)"
author: "蕭新晟"
analyzed_at: "2026-12-18"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 0
source_replies: 114
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 114 則，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-18 透過已登入瀏覽器完整讀取主貼文全文（2026-12-16 21:00 發表，111 留言、197 分享，無附圖與外連網址）及作者回覆（含可維護性承認「人類很難肉眼維護」）與高互動風險討論留言；貼文未公開實測前後 benchmark 數據或程式碼 diff。"
status: archived
cluster: 3
cluster_role: "極限目標優化"
short_title: "AI極限目標優化與風險"
tags:
  - prompt-engineering
  - performance-optimization
  - reward-hacking
  - verification
  - code-maintainability
  - facebook
---

# 蕭新晟《不給步驟、直接丟 5–8 倍加速目標讓 AI 改首頁（7.11 倍）》評估：目標導向探索與 Reward Hacking 風險

- **來源貼文**：[蕭新晟 Facebook 貼文](https://www.facebook.com/2519812/posts/10119209425104926/?rdid=kmYCYs2AkYj6MWqD)（短網址 `https://www.facebook.com/share/1Do32hCBMp/`，`2026-12-16 21:00` 發表；`111` 則留言、`197` 次分享）
- **分析日期**：`2026-12-18`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純實務心得與社群風險反思，無開源實作或量化基準數據；安全護欄與反假綠燈規則已由既有 `verification-protocol` 覆蓋，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md`](2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md)（Thariq Shihipar《5 步驟工作流》：高歧義新專案不可「放手讓 AI 自己決定」）
  - [`notes/2026-11-15-multi-ai-20-dollar-role-routing-anti-fake-green.md`](2026-11-15-multi-ai-20-dollar-role-routing-anti-fake-green.md)（反假綠燈與驗證證據強制門檻）

---

## 0. 貼文主張與留言區關鍵實況

作者仿效 X 社群流傳的「虛構權威目標」手法，向 AI 下達：「有工程師說我們首頁還能再快 5–8 倍，但我找不到方法」，不給任何實作步驟；AI 隨後自行完成子代理審查、修改、合併、部署測試環境並回報「最高加速 7.11 倍」。作者據此主張應「讓開、只給最終結果目標，別用人類經驗框住 AI」。

留言區與作者追問揭露了關鍵限制：
1. **人類肉眼可維護性喪失**：作者親自回覆稱「**ai 進場後就人類很難肉眼維護了**」。
2. **無實測細節可供查核**：貼文未附上究竟是首頁 TTFB、JS bundle、快取命中還是延後載入加速，亦無驗證環境條件與 diff 紀錄。
3. **高讚風險警示**：社群提醒模型可能為了達成極限數字目標而「拿掉安全驗證或必要步驟」、「把運算推給客戶端」或「破壞其他次要功能」。

---

## 1. 與《5 步驟降熵工作流》的適用邊界對照

| 任務性質 | 推薦策略 | 核心原因與必要防線 |
| --- | --- | --- |
| **高業務歧義／新專案**（[Thariq 5 步驟](2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md)） | **先訪談降熵＋原型對齊** | 未寫明的業務規則（如權限、流程順序）一旦放手讓 AI 決定就會走偏。 |
| **低歧義／單一量化目標探索**（本案例效能調校） | **可給目標空間讓 AI 找瓶頸** | 打破人類既有假設限制（例如找出未曾懷疑的 I/O 或渲染瓶頸），但**「放手探索」不等於「無條件合併部署」**。 |

---

## 2. 目標導向自動優化的必備護欄

若在實務工程採用「只給量化目標、不限制解題路徑」的探索策略，必須搭配三道機械防線，避免 **Reward Hacking（為達指標不擇手段）**：
1. **完整回歸測試與安全紅線先行**：既有授權檢查、輸入驗證與核心功能 E2E 測試必須全部通過，禁止以註解測試、跳過驗證或降級功能換取速度。
2. **量測口徑一致性稽核**：確認加速基準是否偷換測試條件（例如改為快取命中、忽略首屏後非同步請求或把負載轉嫁到客戶端）。
3. **Diff 可審查性與分層驗收**：如留言建議（楊彌勒），優化完成後須強制盤點「代價、副作用、被削弱的指標與安全檢查異動」，再決定是否合併上線。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 114 則，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- 作者回 留言者：驗證方式是 AI 開實際網頁量秒數（仍未公開數據或 diff）
- 留言者：沒先問清楚哪裡耗時就無法判斷是否真提速，懷疑貼文由非工程師讓 AI 寫成
- 多位留言者：快可能只是把負載丟給使用者端或拿別的東西換來
- 留言者：建議 goal 搭配 loop 或 schedule，直到產出可驗證且非空殼才停
- 以上留言內容為個人說法，未另行查證。
