# 獨立審查報告：2026-11-16-darkschen-open-weights-google-drive-backup

- reviewer: claude/opus-5.5@e383297f-a604-44d8-810c-064a4ff9dfc0
- content_sha256: 8f83aa39413453eb3554a47218969866f1968d0470fe292e294102311dfe9fb2
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-12-01
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）

---
# 獨立審查報告：陳盟升（Darkschen）兩顆 5TB Google Drive 備份開源模型（複審）

- 審查日期：2026-12-01（範圍：`source`）
- 原始來源：https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l
- 讀取方式：用已登入的 Chrome 重新打開原貼文，不採信筆記第 0 段自述，也不沿用前次報告的數字。

## 1. 原始資料讀完度（`source`）

- **貼文文字**：全文讀完（發布於 11 月 16 日下午 12:37）。邊載邊傳、每日 750GB、每秒 8MB，筆記轉述相符。
- **作者圖片**：1 張（691×557），整張看過。第一顆 5 項、第二顆 7 項，型號、容量與狀態逐列核對，和筆記第 1 節一致。
- **留言**：排序切到「所有留言」，用滾輪捲到底，再展開所有「查看回覆」。最後沒有剩下「查看…回覆」或「顯示更多」按鈕，也沒有載入中的項目。
  - 貼文計數 94 則，平台顯示 93 則（35 則主留言、58 則回覆）已全部讀完，差 1 則登入後也不顯示。和筆記第 0 段、`source_replies: 93` 一致。
  - 沒有用引用貼文補差額，也沒看到 Meta AI 自動回覆。
  - 網友附圖：Chang Shen Kai 的儲存空間截圖 1 張，只看留言串裡的縮圖，沒有放大逐項讀。作者回覆 Es Lock 的是貼圖。兩者都不算作者圖片。
- **前次 5 處更正的複查**：第 0、1 節的動機、「不急」的原意、Mac Studio 的關係、HammerSpace 與新增留言，都已照原文改正。第 3 節還留有 Mac Studio 的舊說法，見更正 3。
- **判定**：`full`，和作者聲明相同。

### 更正（3 處，出處都是上面的原貼文）

1. **把筆記的判斷寫成網友說的（第 2 節）**：「如網友實務提醒，Google Drive 適合防下架冷備份」。在可見的 93 則留言裡，沒有網友以實務經驗提醒 Google Drive 適合防下架冷備份。林恆宇說的是雲端存放麻煩、抓回來很久，建議用 HDD；Po Huang、樂燁電腦提醒的是風險。最接近的是 Sam Lin 稱放 Google Drive 是絕妙主意，但沒有提冷備份或下架，也沒有說明理由。這句應寫成筆記自己的判斷。
2. **ModelScope 被寫成鏡像（第 0、1、3 節）**：劉宇城的說法是中國也有自己的 Hugging Face，並附上 ModelScope 網址，沒有說它是鏡像。「中國鏡像來源」「ModelScope 鏡像」是轉述時加上的說法。ModelScope 實際上和 Hugging Face 的關係屬事實查核，本次沒有查。
3. **第 3 節仍把經驗歸給 Mac Studio 512GB**：「本貼文屬特定大記憶體工作站（Mac Studio 512GB）的……經驗分享」。貼文說的是怕迷你電腦放不下。作者回覆霍伊森時說 Mac Studio 512GB 一月中才到貨，回覆 Evelyn Chou 與 Chang Shen Kai 時也說即將到貨。這次備份不是在那台機器上的經驗，也和同篇第 0、1 節已更正的內容不一致。

## 2. 事實查核（`facts`）

不在本次範圍。750GB 條款、Hugging Face 倉庫、ModelScope 性質與第 4 節的本機下載紀錄都沒有查。

## 3. 證據分級（`evidence`）

不在本次範圍。上面引用的網友說法只證明「有人這樣說」，不證明內容屬實。

## 4. 已完成任務的產出檔（`task_impact`）

不在本次範圍。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 93, "corrections": 3, "scope": ["source"],
 "findings": [
  {"kind": "source", "claim": "如網友實務提醒，Google Drive 適合防下架冷備份（第 2 節）", "problem": "可見的 93 則留言裡沒有網友以實務經驗這樣提醒。林恆宇建議改用 HDD，Po Huang、樂燁電腦提醒的是風險；Sam Lin 只稱放 Google Drive 是絕妙主意，沒有提冷備份或下架", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（林恆宇、Po Huang、樂燁電腦、Sam Lin 留言）", "fix": "拿掉「如網友實務提醒」，改成「本筆記判斷：Google Drive 可當防下架的冷備份之一」；取回耗時與檔案掃描風險仍標為網友說法"},
  {"kind": "source", "claim": "中國鏡像來源 ModelScope（第 0、1 節）；ModelScope 鏡像（第 3 節）", "problem": "劉宇城只說中國也有自己的 Hugging Face 並附網址，沒有說是鏡像", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（劉宇城回覆陳盟升，位於陳重光留言串）", "fix": "三處都拿掉「鏡像」，改成「網友劉宇城提到的中國模型平台 ModelScope（網友說法，未查證）」"},
  {"kind": "source", "claim": "本貼文屬特定大記憶體工作站（Mac Studio 512GB）的開源大模型權重冷備份經驗分享（第 3 節）", "problem": "作者的 Mac Studio 512GB 還沒到貨；貼文說邊載邊傳是怕迷你電腦放不下。這句也和第 0、1 節已更正的內容不一致", "evidence": "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l（主文；作者回覆霍伊森、Evelyn Chou、Chang Shen Kai）", "fix": "改成「本貼文是作者因迷你電腦空間不足，把大型開源模型權重邊載邊傳到 Google Drive 的備份經驗，也順便為尚未到貨的 Mac Studio 512GB 做準備」"}
 ],
 "task_impact": []}
```
