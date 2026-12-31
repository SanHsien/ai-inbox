---
id: "2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval"
title: "張峰文（@cfw2214）《Gemini（Nano Banana 3）拆圖層＋Muse 製作 Live2D 虛擬聊天室（接 Azure TTS）》評估：分層拆圖與前置控制台微調法"
source_url: "https://www.threads.com/@cfw2214/post/DhBBvVtk4QA"
source_urls:
  - "https://www.threads.com/share/H0gAUw9qF"
  - "https://www.threads.com/@cfw2214/post/DhBBvVtk4QA"
source_platform: "Threads (@cfw2214)"
author: "張峰文 (@cfw2214)"
analyzed_at: "2026-12-18"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2027-01-01"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 14
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 14 則／平台顯示 22，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-18 透過未登入瀏覽器完整讀取主貼文（DhBBvVtk4QA，2026-12-17 00:27 +08:00，2.2 萬瀏覽、212 讚、21 留言、552 分享）、實機演示螢幕錄影關鍵畫面及作者全部 3 則補充回覆；受 Threads 登入牆限制未展開深層子串，無外部 GitHub 倉庫。"
status: archived
cluster: 1
cluster_role: "MuseLive2D室"
short_title: "Muse×Live2D虛擬聊天室"
tags:
  - muse-bot
  - meta-muse
  - live2d
  - nano-banana
  - azure-tts
  - character-chat
  - threads
---

# 張峰文（@cfw2214）《Gemini（Nano Banana 3）拆圖層＋Muse 製作 Live2D 虛擬聊天室（接 Azure TTS）》評估：分層拆圖與前置控制台微調法

- **來源串文**：[張峰文 Threads 主文（`DhBBvVtk4QA`）](https://www.threads.com/@cfw2214/post/DhBBvVtk4QA)（短網址 `https://www.threads.com/share/H0gAUw9qF`，`2026-12-17 00:27 +08:00` 發表；`2.2 萬` 瀏覽、`212` 讚、`21` 則留言、`30` 轉發、`552` 分享）
- **分析日期**：`2026-12-18`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（零程式碼創作者工作流案例，無開源倉庫或可執行工具待測，已收錄分層與語音整合做法，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md`](2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md)（Muse 內建中文語音僅 6 個，外接 Azure／外部 TTS 改善口音對照）

---

## 0. 三段式實作流程（作者貼文＋留言補充）

作者展示以手機／電腦完成具備記憶、紀錄與即時語音的「小愛」Live2D 空間網頁聊天室，關鍵步驟如下：

1. **去背分層拆圖（免費網頁版 Gemini AI / Nano Banana 3）**：
   - 使用原圖反覆拆出高細粒度去背 PNG 圖層並存入同一資料夾。
   - **作者拆圖明細**：必須拆細至「**前／後頭髮層**、臉部、眼睛／表情／嘴部、脖子、耳環飾品、可飄動衣物」，否則側轉或動作時極易破圖（留言區 `@winterroya`、`@yuilucis` 亦證實圖層不足會導致轉頭破圖）。
2. **先做「Live2D 控制台」微調，再進聊天室（Meta Muse 電腦版）**：
   - 由 Muse 電腦版讀取圖層資料夾轉製為 Live2D 檔。
   - **防返工技巧（作者回覆 `@eiloland`）**：在建置最終聊天室前，先要求 Muse 產出 **Live2D 可調整控制台**演示動畫並做細部參數微調，確認動作不破圖、調滿意後再導入聊天室（避免在完整聊天室版面裡返工調整）。
3. **空間部署＋對接 Azure TTS**：
   - 在 Muse Space 建置聊天室（實機介面含「背景」、「記憶」、「紀錄」、「語音設定」、「語音開」及手機端適配排版）。
   - 語音刻意不採用 Muse 內建預設 TTS，而直接串接 **Azure TTS**（亦符合 [`2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md`](2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md) 實測：Muse 內建中文語音過少且口音不自然，中文對話應接外部 Azure／Gemini／台灣語音服務）。

---

## 1. 結論與實務限制

- **優點**：把 Live2D 製作中原本最耗時的「Photoshop 手動拆層」與「前端互動／語音介面編寫」交給免費網頁版 Gemini＋Muse 串起來，且留言區已有其他創作者（`@lgsrton301`）實測復現成功。
- **邊界提醒**：未公開實際提示詞與圖層數、亦未附原始碼（需額外注意手機端瀏覽器對語音輸入相容性，演示畫面顯示「該瀏覽器不支援語音輸入，用打字的也可以」）；適合個人角色互動原型，作為歸檔案例留存。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 14 則／平台顯示 22，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：不影響原結論。
- 沒有新的實質資訊。

---

## 補充：Nano Banana 3 拆圖加 Antigravity 做動態角色（2027-01-01 併入）

- **來源**：[Threads `@bing_sunzhi`](https://www.threads.com/@bing_sunzhi/post/DheSDVBvOVm) 轉介一位日本開發者的作品（54 秒影片，抽看 12 格；標示 64 則回覆，讀到 48 則，其餘平台沒有顯示。X 原文未查證）
- **為何併入**：同樣先用 Nano Banana 3 拆圖層，再讓 AI 寫動態。差別是製作工具由 Muse 換成 Antigravity。

**影片中看得到**：表情切換、頭部轉動、呼吸、頭髮晃動，以及可即時調整的參數滑桿。

**標題容易讓人誤會的地方**：

- 畫面標題是「Live2D-**Style** Rig Viewer」，也就是仿 Live2D 效果的自製檢視器。沒有看到輸出官方 Live2D 檔，**不能確定可直接用在 VTuber 軟體**。
- 畫面更新率高不等於動作自然。影片中的頭部與身體轉動幅度不大，沒有展示大角度側臉。
- 沒有公開提示詞、圖層檔或程式碼，無法重現。

**留言補充**：

- AI 拆圖通常會**重新畫出被遮住的部分**，可能和原圖不同。替別人的作品拆圖前，要先取得繪師與委託人同意。
- 有人認為動作仍不如手工，但用在遊戲對話立繪已足夠。
- 有人質疑「不必再找畫師」的說法：這套做法仍然需要一張好的原圖。

**處置**：維持歸檔，不新增任務。原篇「先做控制台，再放進成品」的做法，在這個案例也看得到。
