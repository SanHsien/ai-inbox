# 獨立審查報告：2026-11-16-darkschen-open-weights-google-drive-backup

- reviewer: claude/opus-5.5@eaee6b98-5ce8-4f9d-b17f-a9d8844cc105
- content_sha256: 26f88e3b58a5668189d84cf1875f6fdd3ec6344262b47629d2b8a4ea07d56dda
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-11-30
- verdict: changes_requested；corrections: 5；source_review: full（作者聲明 full）

---
# 獨立審查報告：陳盟升（Darkschen）兩顆 5TB Google Drive 備份開源模型

- 審查日期：2026-11-30（範圍：`source`）
- 原始來源：https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l
- 讀取方式：已登入的 Chrome 直接開原貼文，不採信筆記第 0 段自述。

## 1. 原始資料讀完度（`source`）

- **貼文文字**：全文讀完。邊載邊傳、每天上傳限制 750GB、每秒 8MB、幾天內傳完，筆記轉述相符。
- **作者圖片**：1 張（691×557），已看完整張。第一顆 5 項、第二顆 7 項，型號、容量與狀態逐列核對，和筆記第 1 節一致（例如 226GB、129GB 的傳輸進度，以及 756GB、854GB、595GB、459GB）。圖中兩顆硬碟的名稱被作者打碼，無法辨識。
- **留言**：排序切到「所有留言」，用滾輪捲到底，所有「查看回覆」都展開，最後畫面上已沒有「查看回覆」或「顯示更多」按鈕。
  - 貼文計數 94 則，平台顯示 93 則（35 則主留言、58 則回覆）已全部讀完，差 1 則登入後也不顯示。
  - 沒有使用引用貼文補差額。未見 Meta AI 自動回覆。
  - 網友附圖：Chang Shen Kai 的儲存空間截圖 1 張，只看了留言串裡的縮圖，沒有放大逐項讀；作者回覆裡有 1 張貼圖。兩者都不算作者圖片。
- **和筆記 38 則的差別**：筆記的盤點日是貼文當天（2026-11-16），本次是兩週後。留言時間顯示「1週」的很多，表示大部分差額可能是後來新增的；我看不到當天的計數，**不主張筆記當時數錯**，也不因此下修作者的 `full`。
- **判定**：`full`。依 SOP，所有留言排序到底、回覆都展開後，仍少的 1 則屬平台不顯示。

### 更正（5 處，出處都是上面的原貼文）

1. **動機說錯人**：「審查管制收緊」不是作者說的。作者回覆陳重光時只講輝達內部異動、網路上有人擔心開源環境可能有變、自己有閒置空間；談監管與管制的是網友 Yen Yun-Chen、簡楷易。作者回簡楷易只說先入袋為安。
2. **「不急著取回」是誤讀**：林恆宇提到雲端存放麻煩、抓回來很久，作者回覆的是手邊沒有空的 HDD，以及「反正我掛著跑而已，不急啦」。字面是掛著跑不急，沒有談日後取回的時間成本。
3. **「專為 Mac Studio 512GB 準備」說過頭**：作者的說法是有閒置空間就先做，「剛好」為之後到貨的機器做準備。他回覆林洧州、Andyjon Wei 時也說是落袋為安、自己的備份清單、不推薦。截圖裡的 GLM-5.3 官方 756GB、MiniMax M3 官方 854GB、Kimi K2.6 官方 595GB，檔案大小都超過 512GB，也不支持「專為」這種說法。
4. **HammerSpace 轉述加了內容**：KT Thomas Wong 只說先前用過 HammerSpace；後續留言另稱 WhatsApp 備份由該公司處理，並說向量資料庫備份和一般資料庫不同。留言沒有說自己用 HammerSpace 備份「大型資料與向量資料庫」。
5. **後來的反駁留言沒有納入**：目前可見留言有新的風險提醒與反駁，會影響第 2 節「Google Drive 適合防下架冷備份」：
   - Po Huang、Died Liu、樂燁電腦提醒 Google 可能掃描或處理使用者檔案（網友說法，本次未查證）。作者回 Po Huang 說該買大硬碟了；Aiao Fj Sa 提議先壓縮加密碼，作者表示知道。
   - 霍伊森說，無審查清單裡除了千問 3.8 Flash Next BF16 之外都是舊版，可以重新下載（網友說法，本次未查證）。
   - 作者說 Mac Studio 預計一月中到貨，並考慮另買 20TB 硬碟、之後發正式的備份清單。

## 2. 事實查核（`facts`）

不在本次範圍。750GB 條款、Hugging Face 倉庫與本機下載紀錄都沒有查。

## 3. 證據分級（`evidence`）

不在本次範圍。上面引用的網友說法只證明「有人這樣說」，不證明內容屬實。

## 4. 已完成任務的產出檔（`task_impact`）

不在本次範圍。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 93, "corrections": 5, "scope": ["source"],
 "findings": [
  {"kind": "source", "claim": "作者於回覆中補充動機為「輝達近期異動＋社群擔心開源與審查管制收緊」（第 0、1 節）", "problem": "作者只提輝達內部異動、有人擔心開源環境可能有變，以及自己有閒置空間；監管與管制是網友 Yen Yun-Chen、簡楷易的說法", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（作者回覆陳重光；Yen Yun-Chen、簡楷易留言）", "fix": "作者動機改成「輝達內部異動、有人擔心開源環境可能有變、有閒置空間」；監管與管制另列為網友看法"},
  {"kind": "source", "claim": "被問到取回成本時，作者回應不急著取回（第 0、1 節）", "problem": "作者說的是掛著跑、不急，沒有談日後取回", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（作者回覆林恆宇的兩則）", "fix": "改成「作者回應手邊沒有空的 HDD，而且只是掛著跑、不急；沒有直接回應日後取回的耗時」"},
  {"kind": "source", "claim": "是專為 Mac Studio 512GB 統一記憶體預備的冷備份（第 0、1 節）", "problem": "作者說有閒置空間就先做，「剛好」為之後到貨的機器做準備；清單另有 756GB、854GB、595GB 三項檔案大小超過 512GB", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（作者圖片；作者回覆陳重光、林洧州、Andyjon Wei）", "fix": "改成「主要是先備份，也剛好為之後到貨的 Mac Studio 512GB 做準備」，並註明部分項目檔案大小超過 512GB"},
  {"kind": "source", "claim": "KT Thomas Wong 提及使用 HammerSpace 處理大型資料與向量資料庫備份（第 1 節；第 0 節也寫成處理大型資料備份）", "problem": "留言只說先前用過 HammerSpace；WhatsApp 備份與向量資料庫備份不同是另一則留言的說法，沒有說自己用它備份這些資料", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（KT Thomas Wong 的三則留言）", "fix": "改成「提到先前用過 HammerSpace，另稱 WhatsApp 備份由該公司處理、向量資料庫備份與一般資料庫不同（網友說法，未查證）」，第 0 節同步修正"},
  {"kind": "source", "claim": "15 串共 38 則留言；Google Drive 適合防下架冷備份（第 0～2 節）", "problem": "2026-11-30 貼文計數 94 則、可見 93 則已讀完。盤點沒有納入 Google 可能掃描檔案的提醒，以及無審查清單多為舊版的說法。這是盤點後需要補讀，不主張當天 38 則數錯", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（Po Huang、Died Liu、樂燁電腦、Aiao Fj Sa、霍伊森留言）", "fix": "更新 source_replies 為 93 與 source_reviewed_at，第 0 段寫「貼文計數 94 則，平台顯示 93 則已全部讀完，差 1 則登入後也不顯示」；補上這些網友說法並標未查證，第 2 節的冷備份建議加上檔案可能被掃描或處理的但書"}
 ],
 "task_impact": []}
```
