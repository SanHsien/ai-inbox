---
id: "2027-01-01-neoli999-ktv-chrome-extension-eval"
title: "KTV 點歌台：兩天用 AI 做出並上架 Chrome 擴充套件的案例、權限與登入資料使用查證"
source_url: "https://www.threads.com/@neoli999/post/DhhrnzGj7_6"
source_platform: "Threads (@neoli999) / Chrome Web Store / GitHub"
author: "@neoli999（ChengJen）"
analyzed_at: "2027-01-01"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
source_review_note: "貼文標示 52 則回覆，展開並逐一打開回覆頁後讀到 44 則，其餘平台沒有顯示；貼文全文與唯一一張圖已看完。"
source_reviewed_at: "2027-01-01"
source_images: 1
source_replies: 44
status: archived
cluster: 4
cluster_role: "擴充套件上架案例"
short_title: "KTV點歌台擴充"
tags:
  - chrome-extension
  - chrome-web-store
  - youtube
  - karaoke
  - muse
  - vibe-coding
  - threads
---

# KTV 點歌台：兩天用 AI 做出並上架 Chrome 擴充套件的案例、權限與登入資料使用查證

- **來源貼文**：[Threads `@neoli999`](https://www.threads.com/@neoli999/post/DhhrnzGj7_6)
- **原始碼**：[`ChengJen/KTV`](https://github.com/ChengJen/KTV)（主要為 MIT，另含 MPL-2.0 的 SoundTouch 元件）
- **商店頁**：[Chrome Web Store](https://chromewebstore.google.com/detail/ebcnagodibkcinpecmjjhmhoendmbcdh)
- **分析日期**：2027-01-01
- **當前狀態**：`⚪ 已封存 (Archived)`

## 結論

這是一個可參考的「小工具從想法到上架」案例。功能、原始碼與商店頁都確實存在，但**兩天完成是作者自述，沒有開發紀錄可查**。

想拿來唱歌可以試，但要先知道一件事：它會使用目前登入的 YouTube 帳號修改播放清單，程式也會讀取登入用的 Cookie。讀到的程式碼只把請求送到 YouTube，沒有發現傳給作者的網址；本篇沒有安裝或實際測試。

---

## 0. 原始資料盤點

- **作者圖片**：1 張操作畫面。左邊是 YouTube，右邊是點歌清單、升降 Key 與去人聲開關。
- **作者留言補充**：去人聲反覆調整很多次；不支援掃 QR Code 點歌；手機版 Chrome 通常無法使用。
- **網友留言重點**：
  - 有人裝了仍聽得到原唱，去人聲並不完全有效。
  - 有人看到 Chrome 商店警告而沒有安裝；作者說是新開發者的標示。
  - 有人提醒，升降 Key 可能牽涉 YouTube 使用條款；本篇未查證。
  - 有人推薦功能更完整的 [`KeyUp`](https://github.com/owenliu0924/KeyUp)：在自己的電腦處理歌曲，提供逐字歌詞、評分與手機操作。
  - 希望增加伴奏開關、手機掃碼點歌、投影與多人插歌。
- **對分析的影響**：留言中的安裝警告促使本篇檢查權限與連線對象。

---

## 1. 查證結果

| 項目 | 結果 |
| --- | --- |
| 商店狀態 | 2027-01-01 查到 161 位使用者、4.5 分，但只有 2 個評分 |
| 版本 | 商店與程式設定是 2.2.3，README 卻寫 v7.5，版本標示不一致 |
| 權限 | 可存取 YouTube、分頁與分頁聲音；處理聲音需要最後一項 |
| 登入資料 | `content.js` 讀取 `SAPISID` 等 Cookie，在本機計算驗證值後呼叫 YouTube |
| 連線對象 | 主要程式檔中只看到 YouTube；另有 Ko-fi 捐款連結。未檢查 `vendor` 元件 |
| 播放清單 | 唱完或跳過就從使用者的 KTV 清單刪除該首歌 |
| 去人聲 | 商店標示為實驗功能，以抑制聲音中央部分處理，效果依歌曲而定 |

**主要風險**：

1. 它使用 YouTube 網站內部的介面，而不是公開的 YouTube Data API。YouTube 改版後可能失效，是否符合條款也未查證。
2. 商店版會自動更新，日後內容可能與本篇看到的不同。
3. 要試用時，建議使用沒有重要資料的 YouTube 帳號，並讓它建立新的 KTV 清單，不要連結原有清單。

### 想唱歌時怎麼選

| 工具 | 適合 | 限制 |
| --- | --- | --- |
| KTV 點歌台 | 想直接用 YouTube 伴奏、快速開始 | 會修改 YouTube 播放清單，去人聲效果有限 |
| KeyUp | 想要逐字歌詞、評分、多人輪唱 | 要在自己電腦安裝並處理歌曲。2027-01-01 查為 106 星；授權為 MIT 或 Apache-2.0，專案才建立約一週 |

兩者都沒有安裝測試。

---

## 2. 可借鏡的做法

```text
一個小需求 --> 做出能用的版本 --> 整理權限理由與測試步驟 --> 送審 --> 依留言改進
```

- 作者把上架步驟、商店文字、權限理由與審核測試說明都放在 [`store/`](https://github.com/ChengJen/KTV/tree/HEAD/store)。日後要上架 Chrome 擴充套件時，可以拿它當檢查清單的參考。
- 權限只要求 YouTube，不要求所有網站，範圍較容易說明。
- 發布前應統一 README、程式與商店的版本號，避免本案的情況。

---

## 3. 處置

**維持歸檔，不新增任務。** 目前沒有要上架的擴充套件，也不需要另做 KTV 工具。日後有上架需求時再回來參考。
