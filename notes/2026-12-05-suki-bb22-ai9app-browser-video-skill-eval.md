---
id: "2026-12-05-suki-bb22-ai9app-browser-video-skill-eval"
title: "suki_bb22《Antigravity 操控瀏覽器做 AI 短劇（AI9app Skill）》評估：成本未查證、閉源付費 SaaS 導流與歸檔決議"
source_url: "https://www.threads.com/@suki_bb22/post/Dgh5C8Xn27l"
source_platform: "Threads / GitHub (ai9app)"
author: "suki_bb22 / AI9app"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-ai9app"
status: archived
cluster: 2
cluster_role: "SaaS瀏覽器操作"
short_title: "AI9app瀏覽器Skill評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 6
source_replies: 13
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@suki_bb22/post/Dgh5C8Xn27l，計 526 讚、28 留言、3.8 萬瀏覽）、作者置頂 Skill 與平台連結、全部 13 則可見留言（含 jimmy6881626 自述 2 天燒光一週 token，屬未獨立驗證的轉述個案、jack70738 建議改用 CLI、azhe.daily 三段檢查點建議）及相關推廣串文 @ai9_studio，並直連 GitHub API 一手核對 ai9app/ai9app-media-agent-skill（10 stars，無授權條款，2026-12-03 建立）。因屬閉源付費平台操作包裝且整體成本不確定，評估後歸檔不開待辦；瀏覽器與 CLI／API 的效率比較未查證。"
tags:
  - ai-video
  - browser-automation
  - antigravity
  - skill
  - token-cost
  - saas
---

# suki_bb22《Antigravity 操控瀏覽器做 AI 短劇（AI9app Skill）》評估：成本未查證、閉源付費 SaaS 導流與歸檔決議

- **來源連結**：
  - Threads 貼文：[suki_bb22 Threads 貼文（@suki_bb22/post/Dgh5C8Xn27l）](https://www.threads.com/@suki_bb22/post/Dgh5C8Xn27l)（短網址 `https://www.threads.com/share/_pteKBEhJ`）
  - 操控 Skill 倉庫：[`ai9app/ai9app-media-agent-skill`](https://github.com/ai9app/ai9app-media-agent-skill)（`10` stars、`0` forks、**無開源授權條款**、`2026-12-03` 建立）
  - 商業平台：[`ai9app.io/zh-TW/ai-media-agent`](https://ai9app.io/zh-TW/ai-media-agent)
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（依賴閉源付費平台，模型用量與平台點數的整體成本未查證，不引入本地工作流）

---

## 0. 原始資料盤點（貼文、留言與 GitHub Skill 一手核對）

- **貼文與推廣脈絡**：
  - 貼文（`3.8 萬`瀏覽）與相關串文 `@ai9_studio` 展示使用 Antigravity 搭配 `ai9app-media-agent-skill` 直接操控瀏覽器，在商業平台 `ai9app.io` 生成場景、角色圖並接續生成 AI 短劇影片。
- **GitHub `ai9app/ai9app-media-agent-skill` 一手查證**：
  - 本質是商業 SaaS `ai9app.io` 的「瀏覽器點擊操作手冊（`SKILL.md` + `references/page-map.md` + `workflows.md` + `ai-drama-and-characters.md`）」。
  - 設計上有三項可參考的護欄：(1) 關閉網站內建 *AI Agent Mode* 改由外部 Agent 操作手動控件；(2) 先以純文字規劃故事與分鏡（零點數消耗），再產角色／場景圖與片段；(3) **每次扣點數生成前必須回報費用並等使用者確認**，不代登入、不代購點數。
- **留言區轉述個案（`13` 則可見回覆，未獨立驗證用量，不能據此比較效率）**：
  - `jimmy6881626`：「2 天把一個禮拜的 token 燒光⋯。」
  - `jack70738`：「要用 cli 你這個太消耗了。」
  - `azhe.daily`：「把流程拆成『生成、瀏覽器操作、人工確認』三段，尤其發布前留個檢查點。」

---

## 1. 落差核對與歸檔結論

- **為何不導入本機工作流**：
  1. **整體成本不確定**：外部模型操作瀏覽器可能產生模型用量，`ai9app.io` 生成另需平台點數（credits）；兩者合計成本及與 CLI／API 的差異未查證。留言僅為轉述個案，沒有相同任務、模型與輸出品質下的用量比較。
  2. **無開源授權且綁定單一閉源 SaaS**：倉庫未宣告任何 OSS License，只服務 `ai9app.io` 網頁介面，一旦對方改版或調整定價即失效。
  3. **沿用既有工作流**：現有影音工作流採程式化剪片（`code-as-video-studio` / Remotion）、語音（Edge-TTS）與 CLI／API 管線。沿用現有管線可避免新增平台依賴；其 token 效率是否高於瀏覽器操作僅為推算／未查證，不作為已實測的歸檔理由。
- **可借鏡設計（僅記錄於本歸檔筆記）**：扣費／不可逆操作前的「點數上限清單＋人工確認閘門」，以及先純文字分鏡再產素材的成本隔離順序。
- **歸檔結論**：維持 `archived`，不建立待辦任務。
