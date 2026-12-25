---
id: "2026-12-26-suki-bb22-ai9app-seedance25-pricing-followup"
title: "suki_bb22《AI9app × Antigravity 短劇續貼》補驗：官方定價拆解、Meta AI 報價勘誤與 Skill 安全掃描"
source_url: "https://www.threads.com/@suki_bb22/post/DhWwIUVn7Z6"
source_urls:
  - "https://www.threads.com/@suki_bb22/post/DhWwIUVn7Z6"
  - "https://www.threads.com/share/HUmwOKq5R"
  - "https://github.com/ai9app/ai9app-media-agent-skill"
  - "https://ai9app.io/zh-TW/ai-media-agent"
  - "https://ai9app.io/zh-TW/pricing"
source_platform: "Threads / GitHub (ai9app)"
author: "Suki (@suki_bb22) / AI9app"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: full
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 6
source_review_note: "2026-12-26 透過未登入瀏覽器完整讀取父貼文（skylar_tarotisis/DhVR0HpDD93）、本則回覆貼文（@suki_bb22/DhWwIUVn7Z6，195 讚／6 回覆／37 轉發／385 分享）、1/1 張附圖原圖與全部 6/6 則回覆（含 @meta.ai 自動回覆），並以 GitHub API 查驗 ai9app/ai9app-media-agent-skill@0fc8863、執行 verify_agent_skill_pack_safety.py --pack 靜態掃描與 zip 位元比對，以及直連查證 ai9app.io/zh-TW/pricing 官方定價表。DOM <time datetime> 為空（僅相對時間 13 小時前），且附圖本身有捲動按鈕遮擋與右側提示詞尾段裁切。"
status: archived
cluster: 2
cluster_role: "SaaS定價補驗"
short_title: "AI9app續貼定價與掃描補驗"
tags:
  - ai-video
  - ai9app
  - seedance
  - pricing-audit
  - skill-safety
  - antigravity
  - threads
---

# `suki_bb22`《AI9app × Antigravity 短劇續貼》補驗

- **來源貼文**：[Threads `@suki_bb22`（`DhWwIUVn7Z6`）](https://www.threads.com/@suki_bb22/post/DhWwIUVn7Z6)（原短網址 [`threads.com/share/HUmwOKq5R`](https://www.threads.com/share/HUmwOKq5R)；回覆 `skylar_tarotisis` 提問「想做 AI 電影，有上課的必要嗎？」）
- **既有已審主筆記（不改動以免使審查雜湊失效）**：[`notes/2026-12-05-suki-bb22-ai9app-browser-video-skill-eval.md`](2026-12-05-suki-bb22-ai9app-browser-video-skill-eval.md)（`2026-12-16` 強模型審查 `pass`）
- **相關平台與倉庫**：[`ai9app/ai9app-media-agent-skill`](https://github.com/ai9app/ai9app-media-agent-skill)（HEAD `0fc8863fc3397946e30ee058179f09baa88f9a63`、`20` stars、`0` forks、**無開源 `LICENSE`**）、[`ai9app.io/zh-TW/pricing`](https://ai9app.io/zh-TW/pricing)
- **分析日期**：`2026-12-26`
- **當前狀態**：`⚪ 已封存 (Archived)`（本篇補齊既有 12/05 筆記未涵蓋的官方定價拆解、`@meta.ai` 報價勘誤與 `agent-safety-checks` 靜態掃描結果；歸檔結論不變，維持不導入、不開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-05-suki-bb22-ai9app-browser-video-skill-eval.md`](2026-12-05-suki-bb22-ai9app-browser-video-skill-eval.md)（前篇架構與歸檔決議）
  - [`notes/2026-11-15-higgsfield-mcp-opus55-video-review-report.md`](2026-11-15-higgsfield-mcp-opus55-video-review-report.md)（`Seedance 2.5` 模型來源說明）

---

## 0. 續貼與附圖實查重點

- **貼文脈絡**：回覆 `skylar_tarotisis`（`DhVR0HpDD93`），推薦以 Antigravity 搭配 `ai9app-media-agent-skill` 操作 `ai9app.io` 生成短劇（`195` 讚／`6` 回覆／`37` 轉發／`385` 分享）。
- **附圖（`1/1` 張拼接截圖）**：
  - 左側 Antigravity 對話介面（`Gemini 4 Neon High`）已綁定 4 張參考圖（`@Image1`–`@Image4`：男女角色設定表、香港辦公室、港式茶餐廳），於生成前停在 `Ready to Generate — Credit Confirmation Needed`：`Seedance 2.5 · 480p · 16:9 · 30s · Audio ON`、`AI Agent Mode: OFF`、`Estimated Cost: ~26[按鈕遮擋] (-42%)`、`Current balance: 3,814 Credits`。
  - 右側 `AI9_Studio` 介面確認同一筆廣東話職場短劇提示詞與 4 張參考圖縮圖（`23–30 秒` 段落被截圖底緣裁切），頂部橫幅顯示點數 7 折與 `Seedance 2.5/2.0` 額外 6 折優惠。
- **全部回覆（`6/6` 則）**：`skylar_tarotisis` 驚嘆、3 則收藏／愛心，以及 `wu_ornino` 詢問 `@meta.ai` 如何收費與 `@meta.ai` 的自動回覆（見第 1 節核驗）。

---

## 1. 官方定價表核驗與 `@meta.ai` 自動回覆勘誤

直連查證 [`ai9app.io/zh-TW/pricing`](https://ai9app.io/zh-TW/pricing)（營運主體標示 `AI Hub Limited (Hong Kong)`；非訂閱制、一次性購點、失敗退回點數、**已購積分不退費且不可轉讓**）：

| 方案 | 積分 | 原價（HKD / USD） | 優惠碼 `AI930`（HKD / USD） | 每積分單價（HKD） |
| --- | --- | --- | --- | --- |
| 試用 | `175` | `HK$28` / `$3.5` | `HK$28` / `$3.5`（無折扣） | `HK$0.160` |
| 輕量 | `320` | `HK$50` / `$6` | `HK$35` / `$4.2` | `HK$0.156` → `HK$0.109` |
| 基礎 | `650` | `HK$100` / `$12` | `HK$70` / `$8.4` | `HK$0.154` → `HK$0.108` |
| 進階 | `1,320` | `HK$200` / `$24` | `HK$140` / `$16.8` | `HK$0.152` → `HK$0.106` |
| 旗艦 | `5,600` | `HK$800` / `$100` | `HK$560` / `$70` | `HK$0.143` → `HK$0.100` |

- **對 `@meta.ai` 自動回覆的三項查證結論**：
  1. **「`HappyWan 標準版 10 秒 720p 約 HK$7.2`」省略關鍵前提**：官方表列 `Happy Wan 720p` 為 **`7.2 積分/秒`**，10 秒合計 **`72 積分`**。依試用價（`HK$0.160`/積分）實為 **`HK$11.52`**；旗艦原價（`HK$0.143`/積分）為 **`HK$10.29`**；**唯有一次買滿 `HK$560` 旗艦包並套用 `AI930` 7 折碼（`HK$0.100`/積分）才會得出 `HK$7.20`**。
  2. **附圖 `Seedance 2.5 · 480p · 30s` 成本反推**：官方表列 `Seedance 2.5 480p` 為 **`8.7 積分/秒`**（已含目前優惠），`30 × 8.7 = 261 積分`（與附圖被遮擋的 `~26...` 吻合），約合試用價 **`HK$41.76`（`$5.22`）**／旗艦 `AI930` 價 **`HK$26.10`（`$3.26`）**／每 30 秒片段（未計入重抽試錯、圖片素材生成與瀏覽器操作消耗之模型額度）。
  3. **「`點數永不過期`」未於定價頁查證**：`ai9app.io/zh-TW/pricing` 內文未見「永不過期」條款敘述，須另核法律條款頁。

---

## 2. `ai9app/ai9app-media-agent-skill@0fc8863` 安全掃描與補查

- **倉庫狀態變化（對照 `2026-12-05`）**：stars 由 `10` 增至 `20`，`0` forks，`pushed_at` 仍停在 `2026-12-04T15:32:29Z`，**依然沒有 `LICENSE` 檔**。
- **`verify_agent_skill_pack_safety.py --pack` 結果**：**`EXIT=2`（`INCOMPLETE`：掃 27 檔，`FAIL 0`、`REVIEW 1`、`UNSCANNED 1`）**
  - `REVIEW [DYNAMIC-EXEC]`：`.git/hooks/pre-receive.sample`（Git 預設範本）。
  - `UNSCANNED`：`dist/ai9app-media-agent.zip`（`sha256=f63b9e09...`）。
  - **人工核對 zip**：逐檔計算 SHA-256，zip 內全部 `6` 個檔案（`SKILL.md` 與 `references/*.md`）與工作樹原檔 **`6/6 MATCH`（位元組完全一致）**。
- **既有 `SKILL.md` 硬規則**：明確禁止呼叫網站 API／修改 DOM／讀寫 `localStorage`、禁止代登入與代付費、強制關閉網站內建 `AI Agent Mode`、超過 500 積分停下再確認。

---

## 3. 歸檔決議

- **維持 `archived`**：即使靜態掃描無惡意呼叫、打包 zip 與原始文字一致，且 Skill 本身設計了不錯的扣點確認護欄，但仍受限於**無開源授權、綁定單一閉源 SaaS、已購積分不退費、影片模型涉及 `Seedance 2.5`（中國廠商）與未查證之整體瀏覽器 token 成本**；維持既有 `2026-12-05` 結論，不導入本地工作流。
