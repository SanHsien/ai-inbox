---
id: "2026-11-26-guijilab-gpt-6-astra-computer-use-eval"
title: "YouTube「GPT-6 Astra 自己動鼠標替你幹活」逐字稿拆解：Computer Use、授權鑰匙邊界與 9.9 億 Token 帳單警示"
source_url: "https://www.youtube.com/watch?v=bq5cxNqzzeY"
source_platform: "YouTube"
author: "硅基实验室 (@GuijiLab)"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a23d37-3dab-7340-aea9-e121e66d80de; codex/gpt-6.2-sol@01a21765-3f7c-7ed1-93a3-ae4311b8a38b"
revised_at: "2026-12-05"
source_review: full
source_images: 0
source_replies: 0
source_reviewed_at: "2026-11-26"
status: archived
cluster: 1
cluster_role: "Astra成本與授權"
short_title: "GPT-6 Astra工作流拆解"
tags:
  - gpt-6-astra
  - chatgpt-work
  - computer-use
  - token-economics
  - human-in-the-loop
  - youtube
---

# YouTube「GPT-6 Astra 自己動鼠標替你幹活」逐字稿拆解：Computer Use、授權鑰匙邊界與 9.9 億 Token 帳單警示

- **來源影片**：[GPT-6 Astra 自己动鼠标替你干活：一场会开完，纪要待办幻灯片一起交](https://www.youtube.com/watch?v=bq5cxNqzzeY)（`2026-09-04` 發布，片長 `07:30`，242 次觀看、5 讚、0 則留言）
- **相關筆記**：
  - [ChatGPT-6.1 生態系全景評測：GPT Work、Codex 與 Skills](2026-10-26-chatgpt-6-1-gpt-work-codex-skills-practitioner-guide.md)
  - [GPT-6.2 Astra 與 Sol 雙模型路由架構](2026-11-20-gpt-6-2-astra-sol-routing-eval.md)

---

## 核心結論

OpenAI 於 2026-07-09 推出 `ChatGPT Work`，於 2026-09-03 推出 `GPT-6 Astra`。[官方更新紀錄](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)

這支影片二手拆解兩者，聚焦三個實務議題：**以 Computer Use 嘗試操作受支援且已授權的無 API 舊系統、以細粒度授權勾選與 Human-in-the-loop 控管風險、以及長鏈多路並跑時的累積 Token 費用風險**。因屬發布初期的功能與定價評析（且後續已有 GPT-6.1 / 6.2 實戰筆記落地），歸檔作為成本試算與授權設計參考，不另開實作任務。

---

## 一、核心能力演進（影片拆解重點）

1. **跨產物管線銜接**：不再只交單一張圖或文字草稿，而是能讓前一階段輸出直接進入下一工序（例如會後逐字稿一次產出可編輯的執行摘要文件、含負責人與截止日的行動項表、以及排版完成的簡報原件）。
2. **Computer Use 操作網頁與舊系統**。影片示範模型直接看螢幕、移動滑鼠與敲鍵盤，例如填寫 Workday 請假單至最後一步。即使系統沒有開放 API，AI 仍可嘗試操作受支援且已授權的介面。可完成程度取決於網站支援、存取權限及操作步驟，須逐一驗證各流程的成功率和需要人工確認的步驟。[官方瀏覽器說明](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)
3. **「流程存成技能」與確認停靠點（影片描述，細節待官方文件核實）**：
   - 影片口播稱在最終提交前會停在「待確認清單（Human-in-the-loop）」且企業管理員開關預設關閉（**尚未對照官方文件確認具體適用產品版本、管理員開關名稱與強制攔截的操作範圍，不視為通用安全保證**）。
   - 支援把跑通的步驟存成可重複呼叫的 Skill（首次人教、二次自動跑），但同時警示「一條存錯的流程也會被照樣執行一百遍」。

---

## 二、權限與 Token 費用試算（影片轉述數字，待官方歷史存檔查證）

- **授權與操作核准**：影片以安裝整合時的勾選項說明權限風險。依現行官方文件，讀檔、新建或對外發送還須核對服務商授權、原系統帳號權限、工作區政策、整合支援的功能與 ChatGPT 操作核准設定。這些文件說明現行控制方式，影片發布當日的介面未另查證。[帳號連接](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt) · [應用程式權限](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)
- **影片轉述之歷史價目表（片中畫面標示取自 `2026-09-03` `platform.openai.com/docs/pricing`，本次未取得該日官方歷史存檔，列為二手轉述待查）**：
  - 影片所列 `gpt-6-astra`：輸入 `\$10` / 輸出 `\$50` 每百萬 token（長上下文 `\$20 / \$75`、優先 `\$20 / \$100`、批量 `\$5 / \$25`、快取輸入 `\$1`）。
  - 按影片同表數字換算，其輸出單價為 `gpt-5.6-terra`（`\$12`）的 **4.2 倍**、`gpt-5.6-luna`（`\$1.2`）的 **41.7 倍**。
  - **9.9 億 Token 影片轉述案例與條件式費用試算**：影片展示一段稱取自開發者初體驗之 10 路並跑研究面板畫面，顯示總耗用 `9.9 億` token（未附官方案例原始網址，亦未揭露快取命中、輸入與輸出 token 各自佔比）；若套用上列轉述費率做極端邊界試算：假設 9.9 億全按快取輸入（`\$1/M`）計約 `\$990`，全按標準輸出（`\$50/M`）計約 `\$49,500`（僅為假設費率與單一分類下之算術推演，非真實帳單），提醒並行路數與連續執行輪次皆會顯著拉高總用量。

---

## 三、評估與適用分級

- **適用分級建議**：單純問答、寫文案與翻譯繼續使用低價檔位即可；適合導入高階自主執行者，為「每週都有固定重複、跨多網站搬運與對帳流程」的場景，且須先小規模試跑一周觀察實際帳單。
- **任務評估**：已有更近期的 GPT-6.1 / 6.2 路由與 Codex Skills 筆記追蹤落地，本篇設為 `archived`。
