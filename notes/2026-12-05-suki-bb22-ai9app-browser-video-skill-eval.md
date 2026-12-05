---
id: "2026-12-05-suki-bb22-ai9app-browser-video-skill-eval"
title: "suki_bb22《Antigravity 操控瀏覽器做 AI 短劇（AI9app Skill）》評估：高 Token 消耗、閉源付費 SaaS 導流與歸檔決議"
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
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@suki_bb22/post/Dgh5C8Xn27l，計 526 讚、28 留言、3.8 萬瀏覽）、作者置頂 Skill 與平台連結、全部 13 則可見留言（含 jimmy6881626 實測 2 天燒光一週 token、jack70738 建議改用 CLI、azhe.daily 三段檢查點建議）及相關推廣串文 @ai9_studio，並直連 GitHub API 一手核對 ai9app/ai9app-media-agent-skill（10 stars，無授權條款，2026-12-03 建立）。因屬閉源付費平台操作包裝且瀏覽器操作極耗 token，評估後歸檔不開待辦。"
tags:
  - ai-video
  - browser-automation
  - antigravity
  - skill
  - token-cost
  - saas
---

# suki_bb22《Antigravity 操控瀏覽器做 AI 短劇（AI9app Skill）》評估：高 Token 消耗、閉源付費 SaaS 導流與歸檔決議

- **來源連結**：
  - Threads 貼文：[suki_bb22 Threads 貼文（@suki_bb22/post/Dgh5C8Xn27l）](https://www.threads.com/@suki_bb22/post/Dgh5C8Xn27l)（短網址 `https://www.threads.com/share/_pteKBEhJ`）
  - 操控 Skill 倉庫：[`ai9app/ai9app-media-agent-skill`](https://github.com/ai9app/ai9app-media-agent-skill)（`10` stars、`0` forks、**無開源授權條款**、`2026-12-03` 建立）
  - 商業平台：[`ai9app.io/zh-TW/ai-media-agent`](https://ai9app.io/zh-TW/ai-media-agent)
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（閉源付費平台導流包裝且雙重消耗 token＋點數，不引入本地工作流）

---

## 0. 原始資料盤點（貼文、留言與 GitHub Skill 一手核對）

- **貼文與推廣脈絡**：
  - 貼文（`3.8 萬`瀏覽）與相關串文 `@ai9_studio` 展示使用 Antigravity 搭配 `ai9app-media-agent-skill` 直接操控瀏覽器，在商業平台 `ai9app.io` 生成場景、角色圖並接續生成 AI 短劇影片。
- **GitHub `ai9app/ai9app-media-agent-skill` 一手查證**：
  - 本質是商業 SaaS `ai9app.io` 的「瀏覽器點擊操作手冊（`SKILL.md` + `references/page-map.md` + `workflows.md` + `ai-drama-and-characters.md`）」。
  - 設計上有三項可參考的護欄：(1) 關閉網站內建 *AI Agent Mode* 改由外部 Agent 操作手動控件；(2) 先以純文字規劃故事與分鏡（零點數消耗），再產角色／場景圖與片段；(3) **每次扣點數生成前必須回報費用並等使用者確認**，不代登入、不代購點數。
- **留言區實務反饋（`13` 則可見回覆）**：
  - `jimmy6881626`：「2 天把一個禮拜的 token 燒光⋯。」
  - `jack70738`：「要用 cli 你這個太消耗了。」
  - `azhe.daily`：「把流程拆成『生成、瀏覽器操作、人工確認』三段，尤其發布前留個檢查點。」

---

## 1. 落差核對與歸檔結論

- **為何不導入本機工作流**：
  1. **雙重高成本**：用高階模型（Antigravity / Claude）驅動瀏覽器一步步截圖、看 DOM 與點按鈕，極度消耗模型額度，外加 `ai9app.io` 本身的付費點數（credits）。
  2. **無開源授權且綁定單一閉源 SaaS**：倉庫未宣告任何 OSS License，只服務 `ai9app.io` 網頁介面，一旦對方改版或調整定價即失效。
  3. **本機已有更佳替代**：本機影音工作流已定案走程式化剪片（`code-as-video-studio` / Remotion）、本機語音（Edge-TTS）與 CLI／API 管線，可控度與 token 效率遠高於瀏覽器點網頁。
- **可借鏡設計（僅記錄於本歸檔筆記）**：扣費／不可逆操作前的「點數上限清單＋人工確認閘門」，以及先純文字分鏡再產素材的成本隔離順序。
- **歸檔結論**：維持 `archived`，不建立待辦任務。
