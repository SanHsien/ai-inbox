---
id: "2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval"
title: "維護者整理《Muse 實用功能、@muse.ai 信箱全攻略與台灣繁中去 AI 味整合提示詞》：專屬信箱隔離、定價額度與 31 模式／台灣口播規範"
source_url: "https://github.com/SanHsien/ai-inbox"
source_platform: "local-maintainer-guide"
author: "維護者提供（本機整理稿）"
analyzed_at: "2026-12-13"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-13"
source_images: 0
source_replies: 0
source_review_note: "2026-12-13 完整讀取維護者提供之兩份本機 Markdown 檔（`Muse_實用功能_應用場景與__muse.ai_信箱全攻略.md` 93 行；`humanizer-zh-tw-整合提示詞.md` 260 行，整合自 2026-12-12 唯讀稽核後安裝之 MIT 授權 `humanizer-zh-tw` 技能並排除浮水印清理功能），提示詞全文收錄於 `templates/muse-humanizer-zh-tw-prompt.md`。"
status: pending
cluster: 1
cluster_role: "Muse攻略與提示詞"
short_title: "Muse信箱攻略與去AI味提示"
tags:
  - muse-bot
  - meta-muse
  - muse-mail
  - humanizer-zh-tw
  - prompt-engineering
  - zhtw-vocab
---

# 維護者整理《Muse 實用功能、@muse.ai 信箱全攻略與台灣繁中去 AI 味整合提示詞》：專屬信箱隔離、定價額度與 31 模式／台灣口播規範

- **來源素材**：維護者提供之兩份本機整理稿
  1. `Muse_實用功能_應用場景與__muse.ai_信箱全攻略.md`（`93` 行）：補充 `@muse.ai` 專屬信箱、Apple Watch／WhatsApp 入口、多視窗記憶互通、8 大應用場景與收費額度。
  2. `humanizer-zh-tw-整合提示詞.md`（`260` 行）：整合自 `2026-12-12` 唯讀稽核後安裝之 `humanizer-zh-tw`（MIT 授權），排除浮水印清理功能，新增台灣華語旁白規範，已收錄為範本 [`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md)。
- **分析日期**：`2026-12-13`
- **當前狀態**：`🟡 待評估／待執行`
- **相關交叉參照**：
  - [`notes/2026-12-11-bnext-fc-muse-hands-on-soul-eval.md`](2026-12-11-bnext-fc-muse-hands-on-soul-eval.md)（`Soul` 對話約定 vs `Connectors` 硬邊界、排程與 `Library` Artifacts）
  - [`notes/2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md`](2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)（台灣 `11` 家合作夥伴、自訂連接器與記憶殘留提醒）
  - [`notes/2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md`](2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md)（台灣上線實測之免費影片生成與中文口播缺陷）
  - [`docs/speak-human-tw-assessment.md`](../docs/speak-human-tw-assessment.md)（前期 `Raymondhou0917/speak-human-tw` 詞彙與 38 類痕跡唯讀評估）

---

## 0. 原始資料盤點（補齊既有 Muse 筆記未涵蓋的增量細節）

### 0.1 Muse 實用功能、應用場景與 `@muse.ai` 信箱全攻略

- **跨平台入口與多工記憶**：支援 iOS、Android、Web、WhatsApp 及 **Apple Watch 語音指令／預訂進度查看**；可開多視窗分頭交辦，各視窗間記憶互通，話題丟錯視窗會自動轉移。
- **權限與地區限制補充**：
  - 高風險操作（寄信、下單、刪信、取消訂閱）執行前均先列明細確認；**直接付款功能目前僅限美國，台灣尚未開放**。
  - 可自訂權限（僅讀信、不寄信）並於「設定 → 資料控制」關閉對話訓練。
  - 台灣在地服務 `11` 家夥伴（momo、PChome、蝦皮購物、91APP、ASUS；長榮航空；Agoda、KKday、Klook；FunNow、inline）與先前 `bnext-93450` 一致。
- **`@muse.ai` 專屬信箱（Muse Mail，關鍵隔離模式）**：
  - **設計價值**：配置獨立 `<自訂名稱>@muse.ai` 信箱，**無須交出個人 Gmail／Outlook 收件匣 OAuth 權限**即可讓 AI 處理信件。
  - **開通三步驟**：對話輸入「幫我設定 Muse Mail」或頭像右上角信封建立 → 搶註 `@muse.ai` 名稱（**建立後不可更改**；傳送者姓名可隨時改）→ 驗證個人 Email，讓 Muse 辨識本人轉寄的指示。
  - **四大實戰用法**：轉寄交辦待辦／行事曆、以助理身分對外寄信（寄出前預覽核准）、電子報與帳單集中站、多人信件往來 CC 協作。
- **8 大應用場景增量細節**：
  1. 平日定時晨間簡報（行程＋天氣＋新聞一句話摘要）。
  2. 專屬旅遊／專案空間＋`Library` 結構化 `Artifacts`（表格／PDF）。
  3. 免費影片生成：適合作為短劇／MV **墊檔畫面**，節省 Kling、Seedance、Wan 等付費額度。
  4. IG 收藏 Reels 轉購物清單／旅遊餐廳貼文轉多日行程 PDF、串接 IG/FB 廣告與 Google 商家檔案。
  5. 個人信箱清理（刪前確認並留紀錄）與特定來信監控。
  6. 行事曆排程自動計算通勤並預留 **15 分鐘緩衝車程**、出門天氣帶傘提醒。
  7. 全網比價／降價通知／送禮建議／定期扣款訂閱健檢與取消。
  8. 運動訓練計畫＋遊戲化角色打卡。
- **收費方案與每週 Token 額度**：
  - **免費版**：`\$0`（日常額度充足，註冊後 `48` 小時內輸入有效邀請碼雙方可得額外代幣）。
  - **Power**：`\$20 USD / 月`，每週 `5 億` Token。
  - **Maximum**：`\$100 USD / 月`，每週 `30 億` Token（台灣實際價格以 App 內顯示為準）。

### 0.2 `humanizer-zh-tw` 整合提示詞（台灣繁中去 AI 味＋台灣華語旁白）

- **適用對象與授權**：整合自 `humanizer-zh-tw` 技能（`2026-12-12` 唯讀稽核後安裝，MIT 授權），全文收錄於 [`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md)，可直接整份貼給 Muse 使用。
- **硬邊界（第 0 節）**：僅做文字潤飾；**明確禁止安裝或執行 `text-watermark-cleaner-zh-tw`、禁止檢查不可見 Unicode／zero-width 字元或 AI 浮水印，完成後亦不主動詢問浮水印**，且不將「去 AI 味」混同為「通過 AI 偵測」。
- **核心規則（第 1–8 節）**：5 項優先序編輯約束（保留事實與確定程度、不擅自擴寫、貼合作者聲音等）、台灣繁體中文全形標點與「」／『』規範、5 步工作流、A–F 共 `31` 條模式線索、檔案／程式碼區塊保護、交付前 7 項核對與選配 `50` 分制品質評分。
- **台灣華語旁白新增規範（第 9 節）**：針對影片旁白、Podcast 與 AI 語音生成補齊腔調（輕化捲舌、少兒化音、台灣讀音）、台灣用語對照（`影片／軟體／行動電話／機車／公車／捷運／超商／訂閱／貼文` vs 大陸慣用詞）、語調氣口、格式符號不唸出與數字口語唸法，正好補上 `2026-12-10-magic-ai-art` 實測所見的 Muse 中文口播／用詞缺陷。

---

## 1. 對現有系統的啟發與落地方向

1. **郵件權限隔離首選 `@muse.ai` 轉寄模式**：在既有的「不把個人主力 Gmail/Outlook 讀寫權限交給閉源雲端 SaaS」原則下，`@muse.ai` 專屬信箱提供了一個實用的中繼隔離層——僅手動轉寄或以特定電子報／帳單分流，不交出主收件匣 OAuth。
2. **免費影片生成僅作墊檔，中文口播交給提示詞約束與本機流程**：Muse 影片僅當墊檔畫面節省付費額度；講稿與口播規則可直接套用 [`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md) 第 9 節。
3. **台灣用語對照表可反哺 `SanHsien/zhtw-vocab-guard`**：`templates/muse-humanizer-zh-tw-prompt.md` 第 9.2 節列出多組高頻台灣／大陸用詞對照（如 `機車／摩托車`、`公車／公交`、`捷運／地鐵`、`超商／便利店`、`貼文／帖子`），值得對照既有 [`docs/speak-human-tw-assessment.md`](../docs/speak-human-tw-assessment.md) 評估是否納入保守候選清單。

---

## 2. 可執行待辦任務

- [ ] **`T-20261213-01`**｜**[優先級：低]** 比對 `templates/muse-humanizer-zh-tw-prompt.md` 第 9.2 節台灣用語與 31 條模式，和 `docs/speak-human-tw-assessment.md` 的 47 組詞表差距，產出 `docs/muse-humanizer-zhtw-vocab-diff.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\muse-humanizer-zhtw-vocab-diff.md`（收錄於集群 1；只做唯讀比對與誤殺風險評估，不自動修改 `SanHsien/zhtw-vocab-guard` 或全域技能）
  - **具體做法**：
    1. 抽出 `templates/muse-humanizer-zh-tw-prompt.md` 第 9.2 節詞彙對照與第 5 節（31 條模式）中具台灣用語／標點特徵的規則。
    2. 對照 `docs/speak-human-tw-assessment.md` 第 4 節 47 組詞表，標註「已覆蓋」「新增候選」「需語境人工審查（防誤殺專名／技術詞）」。
    3. 依結果寫入 `docs/muse-humanizer-zhtw-vocab-diff.md`，供後續決定是否轉入 `SanHsien/zhtw-vocab-guard`。
  - **驗收標準（DoD）**：完成 `docs/muse-humanizer-zhtw-vocab-diff.md`，含完整對照表與反例邊界說明，未更動外部倉庫設定，且 `python tools/verify_inbox.py` 驗證通過。
