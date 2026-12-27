# 獨立審查報告：2026-12-09-poonce-meta-threads-algorithm-replies-eval

- reviewer: codex/gpt-6.2-sol@01a2b5d1-40a4-7e50-a947-5a7cb6c5aa28
- content_sha256: b245eb1d0b07ed0f6a98cfae3a7b1c2ee42ccbaa410b509ff1a9b7b37b0c75d0
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5d1-40a4-7e50-a947-5a7cb6c5aa28

---
## 本次修改範圍

```diff
--- notes/2026-12-09-poonce-meta-threads-algorithm-replies-eval.md
+++ notes/2026-12-09-poonce-meta-threads-algorithm-replies-eval.md
@@ -12,7 +12,7 @@
 written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
 revised_at: "2026-12-27"
 source_review: partial
-revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b; antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
+revised_by: "codex/gpt-6.2-sol@01a2b5d1-40a4-7e50-a947-5a7cb6c5aa28"
 source_reviewed_at: "2026-12-23"
 source_images: 6
 source_replies: 219
@@ -43,9 +43,9 @@
 ## 0. 原始資料盤點（串文、6 張圖卡與 Meta 官方查證）
 
 - **Meta 官方指引核對（`search_web` 查證 `about.fb.com` 一致）**：
-  1. **回覆視同獨立貼文（Replies as Standalone Posts）**（圖 2）：回覆不會只鎖在原貼文底下，系統可將高價值回覆**單獨推薦**至既未追蹤你、也未追蹤原 PO 的陌生人「為你推薦（For You）」首頁。
-  2. **For You 預測模型訊號**（圖 3）：「追蹤中（Following）」為純時間軸；「為你推薦」則預測用戶是否會**點開串文看完、回覆、點進主頁**（正面訊號），或**快速滑走、隱藏、點沒興趣**（負面扣分，亦解釋為何按讚多仍可能停推）。Meta 官方亦配合 `Dear Algo` 與「有興趣／沒興趣」即時回饋調整個人化推薦。
-  3. **推進討論才加分（Value-Driven Distribution）**（圖 4）：Meta 官方明確鼓勵能**補充實戰細節、分享第一手經驗、提供不同視角或具體案例**的回覆；圖卡將罐頭附和（「寫得真好」「+1 同意」「推推」）寫為「幾乎無權重」屬作者 PoOnce 之推論（**Meta 官方並未公布罐頭回覆具體權重**，未查證）。
+  1. **回覆可獨立獲得推薦**（圖 2）：回覆可作為獨立貼文在動態消息中獲得推薦，觸及既未追蹤回覆者、也未追蹤原作者的讀者。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
+  2. **推薦訊號與個人偏好**（圖 3）：Meta 會預測讀者是否按讚、回覆、收藏、分享、追蹤、停留或滑過，並結合其他訊號決定是否推薦。若預測讀者會跳過或隱藏貼文，或將作者設為靜音，貼文出現在該讀者動態中的機會可能降低。貼文的早期表現也會影響後續推薦範圍。讀者可透過「有興趣／沒興趣」調整個人推薦。`Dear Algo` 於 2026-02-11 公告開始推出，讀者可用公開貼文要求多看或少看某個主題，單次調整為期三天。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)、[Meta 功能公告](https://about.fb.com/news/2026/02/threads-dear-algo/)
+  3. **Meta 鼓勵能推進討論的回覆**（圖 4）：Meta 建議補充有用的細節、分享第一手經驗或提出不同觀點。圖卡稱罐頭附和（「寫得真好」「+1 同意」「推推」）「幾乎無權重」，屬 PoOnce 的推論，具體權重未經證實。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
   4. **內容具體與興趣標籤匹配（圖 5，區分官方建議與作者策略）**：Meta 官方建議維持內容具體、貼合讀者興趣配對並使用相關社群或主題標籤；至於圖卡主張「帳號必須維持單一垂直領域、雜食混發會破壞整體分發」屬**作者 PoOnce 的個人經營建議／待驗證假設**，非 Meta 官方硬性規定。
 - **作者實戰建議（圖 6，非 Meta 官方硬規定）**：每日經營時間採 `50/50` 分配——一半去同領域討論串留 `60–120` 字實戰補充，一半回主頁發單一領域且具收藏價值的主文。
 - **可見留言反應（`5/507` 則，其餘受登入牆阻擋）**：`@small_chiang` 印證隨手留言比主文更容易爆讚；`@artisan_lion` 與 `@thenir.tw` 反映過度迎合演算法會帶來經營疲勞，且小編容易在互動過程中分心滑文。
@@ -73,12 +73,12 @@
 
 ## 2. 重評決議與拆解待辦事項（Action Items）
 
-- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對個人社群工具倉庫 [`SanHsien/claude-skill-social-post`](https://github.com/SanHsien/claude-skill-social-post) 與 [`SanHsien/social-ai-scraper-analysis`](https://github.com/SanHsien/social-ai-scraper-analysis)，兩者雖已有 Threads 主題與演算法文檔，但尚未納入 Meta 2026-12 官方「回覆即獨立貼文／Dear Algo」更新與 [`2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md) 之防封號半自動草稿紅線。重啟並開立合併任務。
+- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對個人社群工具倉庫 [`SanHsien/claude-skill-social-post`](https://github.com/SanHsien/claude-skill-social-post) 與 [`SanHsien/social-ai-scraper-analysis`](https://github.com/SanHsien/social-ai-scraper-analysis)，兩者雖已有 Threads 主題與演算法文檔，但尚未納入 Meta 2026-12-07 說明的回覆推薦機制（[推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)）、2026-02-11 公告開始推出的 `Dear Algo`（[功能公告](https://about.fb.com/news/2026/02/threads-dear-algo/)），以及 [`2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md) 之防封號半自動草稿紅線。重啟並開立合併任務。
 
 - [ ] **`T-20261227-10`**｜**[優先級：低]** 將 Meta 2026-12 Threads 官方推薦規則與防封號半自動草稿紅線合併至 `SanHsien/claude-skill-social-post` 與 `SanHsien/social-ai-scraper-analysis`
   - **目標範圍**：`SanHsien/claude-skill-social-post`（Threads 規範與回覆草稿護欄）＋`SanHsien/social-ai-scraper-analysis`（互動指標權重／分析維度說明）
   - **具體做法**：
-    1. 在 `SanHsien/claude-skill-social-post` 補入 Meta 2026-12 官方指引（回覆即獨立貼文、推進討論實質內容優先、明確標記「單一垂直領域／50-50 時間分配」屬待驗證假設而非官方硬規則，並排除商業海巡工具偏見）。
+    1. 在 `SanHsien/claude-skill-social-post` 補入 Meta 2026-12 官方指引（回覆可獨立獲得推薦，Meta 建議以實質內容推進討論），並把「單一垂直領域／50-50 時間分配」標為待驗證假設，排除商業海巡工具偏見。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
     2. 併入 [`2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md`](2026-12-01-claude-taiwan-threads-patrol-auto-reply-eval-restored.md) 的防封號紅線：禁止自動關鍵字海巡發送回覆，僅允許整理「具實戰細節的半自動討論草稿」交由人工審閱與發送。
     3. 檢視 `SanHsien/social-ai-scraper-analysis` 是否可在報表註解補充「回覆推進度／非罐頭互動」觀察維度（不更動既有資料格式契約）。
   - **驗收標準（DoD）**：兩座 repo 對應文件與規則更新完成，區分官方事實與社群假設，並通過各 repo 既有測試／驗證腳本。
```

**補審通過，附 3 項更正。** 查證以隨附的 Meta 新聞室原文為準。

1. **原始來源**　不在本次範圍。
2. **事實**　Meta 於 2026-12-07 說明 Threads 推薦機制。`Dear Algo` 早在 2026-02-11 公告開始推出，單次調整為期三天。更正將兩者合稱為 12 月更新的說法。[推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)、[功能公告](https://about.fb.com/news/2026/02/threads-dear-algo/)
3. **證據**　Meta 證實回覆可獨立推薦給未追蹤雙方的讀者，也鼓勵能推進討論的回覆。指定「為你推薦」首頁、把實質回覆寫成加分條件，以及把看完整串、點進主頁或按讚多仍停推歸為官方排序機制，均超出引文支持。[Meta 推薦說明](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)
4. **任務影響**　不在本次範圍。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "高價值回覆可單獨推薦至「為你推薦」首頁，以及「推進討論才加分」。",
      "problem": "Meta 說明回覆可在動態消息中獨立獲得推薦，並鼓勵能增進討論的回覆。指定推薦頁面及加分條件超出引文支持。",
      "evidence": "https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/",
      "fix": "依官方原文寫成回覆可獨立獲得推薦、Meta 鼓勵提供實質內容，並同步修正筆記內待辦對官方指引的描述。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "「追蹤中」為純時間軸。模型以看完整串、點進主頁加分，以快速滑走、隱藏或點沒興趣扣分，因此按讚多仍可能停推。",
      "problem": "引文列舉停留、追蹤、滑過等預測，並說明跳過、隱藏或靜音可能降低個人看到貼文的機會。筆記加入了引文未支持的動態排序、特定行為、扣分與停推因果，也把讀者的偏好控制併入扣分描述。",
      "evidence": "https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/",
      "fix": "改列官方明示的行為預測、早期表現及個人偏好控制。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "Meta 2026-12 官方「回覆即獨立貼文／Dear Algo」更新。",
      "problem": "這個寫法把 12 月的推薦機制說明和 2 月已公告推出的 Dear Algo 合稱為同一次更新。",
      "evidence": "https://about.fb.com/news/2026/02/threads-dear-algo/",
      "fix": "分別標明 2026-12-07 的推薦說明與 2026-02-11 的功能公告，補上 Dear Algo 單次調整為期三天。",
      "fixed": true
    }
  ],
  "task_impact": []
}
```
