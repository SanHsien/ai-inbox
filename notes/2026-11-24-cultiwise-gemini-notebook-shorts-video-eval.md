---
id: "2026-11-24-cultiwise-gemini-notebook-shorts-video-eval"
title: "享知 Cultiwise YouTube 實測評析：《Gemini Notebook 短影音製作教學》——中文知識型 Shorts 生成能力、自訂風格提示詞與低動態簡報上限"
source_url: "https://youtu.be/pw18hhi-nqE"
source_platform: "youtube"
author: "享知Cultiwise (@cultiwise)"
analyzed_at: "2026-11-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen-tiered-high@6c844332-e67e-4543-84ed-e9a3e5431e5f"
revised_at: "2026-12-01"
source_review: full
source_images: 1
source_replies: 4
source_reviewed_at: "2026-12-01"
source_review_note: "2026-12-01 讀完度轉為 full：本次重讀並親自核對影片資訊欄、全片 08:46 繁中官方字幕（622 行 VTT）及全部 4 則 YouTube 留言；影片畫面（1 部影片，抽看 19 個時間點、非逐格看完，且未聽聲音）依 2026-12-01 獨立審查報告補齊，非自己看過。"
status: archived
cluster: 3
cluster_role: "筆記短影音評析"
short_title: "GeminiNotebook短影音實測"
tags:
  - gemini-notebook
  - notebooklm
  - shorts
  - ai-video
  - google
---

# 享知 Cultiwise YouTube 實測評析：《Gemini Notebook 短影音製作教學》——中文知識型 Shorts 生成能力、自訂風格提示詞與低動態簡報上限

- **來源影片**：[`youtu.be/pw18hhi-nqE`](https://youtu.be/pw18hhi-nqE)（頻道：`享知Cultiwise`，發布於 `2026-09-24`，片長 `08:46`，`19,177` 次觀看、`175` 讚、`4` 則留言）
- **分析日期**：`2026-11-24`
- **當前狀態**：`⚪ 歸檔參考 (Archived — 不另開工單)`
- **相關交叉參照**：
  - [`notes/2026-11-07-gemini-notebook-official-api-mcp-preview.md`](./2026-11-07-gemini-notebook-official-api-mcp-preview.md)（Gemini Notebook 個人版官方 MCP / API 預覽版評估：提供筆記本與來源管理及中繼資料讀取，未列出短影音生成工具）
  - [`docs/code-as-video-creative-patterns.md`](../docs/code-as-video-creative-patterns.md)（本庫程式化影片／動態簡報生成模式）

---

## 0. 原始資料盤點（資訊欄、08:46 繁中字幕、4 則留言與審查報告畫面紀錄）

- **原始資料讀完度與修訂說明（2026-12-01）**：本篇於 2026-11-24 原為 `partial`（當時未看影片畫面），2026-12-01 讀完度轉為 `full`——資訊欄、08:46 繁中官方字幕（622 行 VTT）及全部 4 則留言（3 則主留言、1 則作者回覆）為本次重讀親自核對；影片畫面操作與成品標題（1 部影片，抽看 19 個時間點，不是逐格看完，也沒有聽聲音）依 2026-12-01 獨立審查報告補齊，畫面與聲音部分非自己看過，皆依審查報告修正。
- **產品更名與功能定位**：原 NotebookLM 已更名為 **Gemini Notebook**（`notebook.google.com`），在「影片摘要」工作室內除了既有的「說明影片」外，新增支援中文直式短影音的 **「精簡」** 模式，可將既有筆記本來源轉為約 1 分多鐘的解說型 Shorts 並下載 MP4。
- **操作細節（字幕 `01:08–05:45`）**：
  - 來源支援網站連結、公開 YouTube 連結（非公開／私人影片無法讀取）與文件／書籍，生成前可勾選或取消特定來源以控制引用範圍。
  - 支援從建議主題點選或於下方「自訂主題」輸入框指定切入主題（依審查報告，未自行核對畫面）：第一支點選建議主題「咖啡烘焙指南」（輸入框為空），成品標題為「單向透氣閥如何保持咖啡豆新鮮」（內容講保存而非烘焙步驟）；第二支才在「自訂主題」輸入框指定常見的咖啡沖煮方式。
  - 「精簡」模式目前尚未提供「說明影片」的預設視覺風格選擇器（依審查報告，未自行核對畫面），但可在「自訂主題」提示詞中直接指定風格：影片約 `04:23` 處以中文輸入「請用拼貼風格製作」（依審查報告，未自行核對畫面）；作者另於留言回覆建議，想做拼貼風格可寫 `"collage style"` 或描述想要的拼貼美感（留言原文為本次親自核對）。
- **片尾兩支實測成品（`05:51–08:23`）**：分別展示「單向透氣閥如何保持咖啡豆新鮮」（成品標題依審查報告，未自行核對畫面）與「手沖／義式／法壓／冰滴四種沖煮方式比較」兩段中文知識短片。
- **全部 4 則留言（本次親自核對，計數與實讀皆為 4 則）**：`@CarlosGuadamuz-c8w` 詢問寫實風與拼貼風如何下提示詞，作者回覆可參考影片約 `04:20` 處在下方提示詞區指定想要的視覺風格，並另外建議拼貼風可寫 `"collage style"` 或描述想要的拼貼美感（影片約 `04:23` 實際輸入為中文「請用拼貼風格製作」，此點依審查報告、未自行核對畫面）；其餘為觀眾感謝留言與 1 則頻道導流留言。

---

## 1. 優缺點與對現有系統的評估

- **實測觀察（限於片尾兩支示例之主觀感受，未經獨立品質測試）**：
  - 作者對這兩支示例短片的評價為：完整性與內容不錯，中文文字的辨識與撰寫蠻準確，可直接以中文創作而無需先產英文再翻譯（不推廣為所有主題之一般能力；因未實際聆聽音訊，旁白發音品質未評估）。
  - 可直接限定單本筆記本內的部分來源產出解說短片，適合無程式碼門檻的快速知識拆條。
- **明確限制**：
  1. **低動態感**：作者認為動態較少，像直式簡報；至於與程式化動態圖表或專業剪輯的畫面表現力比較，屬於本筆記判斷，未實測。
  2. **功能與 API 落差（2026-11-28 依官方文件區分個人版與企業版）**：短影音生成目前屬 Web UI 功能（`notebook.google.com`）；[個人版官方 MCP 文件](https://developers.google.com/notebook/docs/mcp)提供筆記本與來源管理及中繼資料讀取／列舉，但未列出影片摘要生成工具（另 [NotebookLM Enterprise](https://docs.cloud.google.com/gemini/enterprise/notebooklm-enterprise/docs/api-audio-overview?hl=en) 雖已有音訊摘要 API，惟短影音自動化端點仍尚未確認），暫無法直接納入自動化管線。
  3. **穩定度差異**：作者指出英文生成穩定性仍略高於剛上線的中文版，且新功能介面尚缺獨立風格選單。
- **不開工單理由**：屬於消費級 Web UI 功能更新展示，本文所列文件（`2026-11-28` 查證）尚未確認可用的短影音生成端點，因此暫不規劃自動化（待官方來源補查後再更新），且其低動態簡報形態已有本庫 [`docs/code-as-video-creative-patterns.md`](../docs/code-as-video-creative-patterns.md) 覆蓋，故採純歸檔參考。
