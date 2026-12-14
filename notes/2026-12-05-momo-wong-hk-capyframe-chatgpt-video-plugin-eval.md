---
id: "2026-12-05-momo-wong-hk-capyframe-chatgpt-video-plugin-eval"
title: "momo.wong.hk《CapyFrame 免費 ChatGPT 2D 動畫影片外掛》評估：場景分鏡模式與雲端 SaaS 匯出邊界"
source_url: "https://www.threads.com/@momo.wong.hk/post/DgiNyYVEVj3"
source_platform: "Threads / ChatGPT Apps"
author: "momo.wong.hk (CapyFrame)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-capyframe"
status: archived
cluster: 2
cluster_role: "GPT動畫外掛參考"
short_title: "CapyFrame影片外掛評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 1
source_replies: 10
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@momo.wong.hk/post/DgiNyYVEVj3，計 425 讚、31 留言、3.0 萬瀏覽）、作者置頂 ChatGPT Plugin 連結與作者/網友互動回覆，並視覺判讀示範圖片（ChatGPT 對話內嵌 CapyFrame 9:16 短片預覽與三軌時間軸），同時查證官方網站 capyframe.com/chatgpt 條款說明。"
tags:
  - chatgpt-plugin
  - 2d-animation
  - video-generation
  - svg
  - saas
---

# momo.wong.hk《CapyFrame 免費 ChatGPT 2D 動畫影片外掛》評估：場景分鏡模式與雲端 SaaS 匯出邊界

- **來源連結**：[momo.wong.hk Threads 貼文（@momo.wong.hk/post/DgiNyYVEVj3）](https://www.threads.com/@momo.wong.hk/post/DgiNyYVEVj3)（短網址 `https://www.threads.com/share/BAV5xj9wfC`）
- **官方產品與外掛頁面**：[`capyframe.com/chatgpt`](https://capyframe.com/chatgpt) ｜ [ChatGPT Plugin 頁](https://chatgpt.com/plugins/plugin_asdk_app_6ada3e2d0a688191901a4760371fd1b6?search=capyframe)
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - `code-as-video-studio`（已獨立移出本 repo 之本機程式化影音工作室專案）
  - [`notes/2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md`](./2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md)（Claude 搭配 Python／Motion Canvas／Three.js／Blender 動畫路線）

---

## 0. 原始資料盤點（貼文、截圖、留言與官方產品頁查證）

- **貼文與留言**：作者推廣自製的 ChatGPT App `CapyFrame`，主打可在 ChatGPT 內直接用現有對話 token 生成 2D 動畫與教學短片、不須額外花錢；在回覆中說明支援台灣繁體中文（簡體頁面準備中）、正在規劃 3D 支援，並抱怨 ChatGPT Plugin 每次送審都要等一個月。
- **作者示範畫面（`1/1` 張，已視覺判讀）**：
  - 左側為 ChatGPT 對話叫 `@CapyFrame` 產出 20 秒 9:16 繁體中文咖啡新品短片（處理耗時 `1m 38s`），呼叫 `Draft a Video Plan`；
  - 右側為內嵌 CapyFrame 檢視面板，含上方預覽窗（白底手繪插畫風格＋逐字亮起卡拉 OK 字幕）與下方三軌時間軸（分鏡場景軌、旁白字幕軌、背景音效軌）。
- **官方網頁一手查證（`capyframe.com/chatgpt`）**：
  - 運作機制是**由 ChatGPT 自己寫分鏡計畫並繪製每個場景的圖形**，CapyFrame 負責把這些場景組裝成時間軸動畫；因此在 ChatGPT 內起草、預覽與修改「不扣 CapyFrame AI credits」。
  - 但實際進入 CapyFrame 編輯器加配音／配樂與**匯出 MP4**，需登入 CapyFrame 帳號（屬商業會員制 SaaS，非開源或本機離線工具）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`momo.wong.hk`（CapyFrame 開發者）。
- **What**：上架於 ChatGPT Apps 的 2D 動畫與短影音合成外掛 `CapyFrame`。
- **Why**：解決純文字 ChatGPT 無法直接輸出帶時間軸與卡拉 OK 字幕的 2D 教學短片，且一般 AI 影片工具按秒收費昂貴的問題。
- **How**：ChatGPT 生成分鏡計畫與場景圖形 ──▶ CapyFrame 面板組裝多軌時間軸與動態字幕 ──▶ 登入 CapyFrame 網頁編輯器微調並匯出 MP4（支援 9:16、16:9、1:1）；內部是否採用 JSON／SVG 與確定性渲染未查證。
- **When & Where**：適合非工程背景的社群小編或行銷人員，在 ChatGPT 對話框內快速產出 2D 插畫解說短片初稿。
- **Key Metrics / Numbers**：示範 20 秒直式短片於 ChatGPT 內生成耗時 `1m 38s`；無開源碼或基準測試。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 維護者已擁有獨立專案 `code-as-video-studio`（程式化動畫、Remotion / Motion Canvas / FFmpeg / Edge-TTS 管線），可完全本機離線執行、Git 版控且零雲端匯出限制。
- **落差與處置結論**：
  - **生成分工與成本假設**：官方說明支持 ChatGPT 產生分鏡計畫與場景圖形、CapyFrame 組裝動畫，以及對話內起草、預覽與修改不扣 CapyFrame AI credits；「分鏡 JSON＋SVG＋確定性渲染」僅為可借鏡的設計推論，產品內部實作未查證。降低總生片成本亦為待驗證假設，尚無包含模型、配音、匯出與訂閱費用的同條件比較。
  - **整合邊界與處置（`status: archived`）**：依 2026-12-13 審查所引[官方 MCP 文件](https://capyframe.com/mcp)，目前可透過遠端 MCP 整合 Codex／Claude Code，建立影片、配音並取得 MP4；仍依賴帳號、網路與方案額度，無法完全離線渲染。2026-12-05 分析當日是否已提供 MCP 未查證，本次亦未實測整合。基於雲端依賴與成本不確定性，維持歸檔，不開新任務。
