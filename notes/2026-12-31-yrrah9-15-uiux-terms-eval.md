---
id: "2026-12-31-yrrah9-15-uiux-terms-eval"
title: "15 個常見 UI/UX 名詞：給 AI 下設計指令的詞彙表、使用時機與無障礙補充"
source_url: "https://www.threads.com/@yrrah9_/post/DhkcghYCbQH"
source_platform: "Threads (@yrrah9_)"
author: "@yrrah9_"
analyzed_at: "2026-12-31"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: full
source_reviewed_at: "2026-12-31"
source_images: 17
source_replies: 33
status: archived
cluster: 4
cluster_role: "介面設計詞彙"
short_title: "15個UIUX名詞"
tags:
  - ui-ux
  - design-vocabulary
  - accessibility
  - responsive-design
  - dark-pattern
  - threads
---

# 15 個常見 UI/UX 名詞：給 AI 下設計指令的詞彙表、使用時機與無障礙補充

- **來源貼文**：[Threads `@yrrah9_`](https://www.threads.com/@yrrah9_/post/DhkcghYCbQH)（17 張圖）
- **分析日期**：2026-12-31
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關筆記**：
  - [Motion Library：動效詞彙](2026-11-08-darkthread-kittenjam-motion-library-frontend-animation-prompts.md)
  - [反罐頭設計規範](../docs/anti-ai-slop-frontend.md)

## 結論

這組圖適合當**詞彙表**：知道名稱，才能清楚告訴 AI 要做什麼。但它用「沒有它／有它」對比，容易讓人以為每一項都該加。**實際上要看使用情境，有幾項用錯反而更難用。**

另外，圖中的「暗黑模式」是指誘導使用者的 dark pattern，不是深色主題 dark mode。給 AI 下指令時請寫「欺騙性設計」，避免做錯。

---

## 0. 原始資料盤點

- **作者圖片**：封面 1 張、名詞 15 張、總表 1 張，全部看完。
- **作者留言補充**：無。
- **網友留言重點**：
  - 一位網友以設計實務說明，不用無限捲動可能是因為使用者需要記住資料在第幾頁；移除麵包屑也可能是為了節省手機空間。
  - 工具提示與長按不適合手機，使用者通常會直接點。
  - 有人提醒要檢查手機版與文字對比；也有人認為先讓訪客知道下一步比美觀重要。
  - 一則由平台 AI 產生的提示詞只涵蓋 3 個名詞，不採用。
- **對分析的影響**：留言指出圖卡缺少使用時機，因此下表補上「什麼時候不要用」。

---

## 1. 詞彙與使用時機

「注意事項」有附連結的，來自標準或研究；其餘是本篇的設計判斷。

| 名詞 | 意思 | 適合 | 注意事項 |
| --- | --- | --- | --- |
| 麵包屑 breadcrumbs | 顯示目前在哪一層 | 商品或文件層級多 | 只有一兩層時不需要 |
| 漢堡選單 hamburger menu | 選單收進三條線 | 手機、次要項目多 | 重要入口要直接顯示。[NN/g 2016 年研究](https://www.nngroup.com/articles/hamburger-menus/)發現，隱藏主選單會讓使用者較難找到內容 |
| 工具提示 tooltip | 停在圖示上才出現說明 | 桌面版的補充說明 | 必要資訊直接寫出來；[內容要能關閉，移過去也不能消失](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html) |
| 無限捲動 infinite scroll | 到底後自動載入 | 隨意瀏覽的內容 | 要搜尋、比較或回頭找資料時，分頁或「載入更多」較合適（[NN/g](https://www.nngroup.com/articles/infinite-scrolling-tips/)） |
| 費茲定律 Fitts's law | 按鈕越近越大越好按 | 主要操作 | 危險按鈕不要緊貼常用按鈕 |
| 觸控目標 touch target | 手指可點的範圍 | 所有手機按鈕 | WCAG 2.2 AA 最低為 [24×24 CSS px，另有例外](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)；重要按鈕應更大 |
| 接近法則 law of proximity | 靠近的東西會被看成一組 | 表單、卡片 | 標籤要靠近自己的欄位 |
| 進度條 progress indicator | 顯示完成多少 | 上傳、處理時間較長 | 算不出進度時不要顯示假百分比 |
| 快顯訊息 toast | 短暫出現的提示 | 「已儲存」等次要訊息 | 錯誤或必須處理的事不能自動消失 |
| 下拉更新 pull-to-refresh | 往下拉就更新 | 手機的收件匣、動態 | 另外提供看得見的更新方式 |
| 緩動 easing | 動畫有快有慢 | 進場、移動 | 支援 `prefers-reduced-motion` |
| 復原 undo | 做錯可以退回 | 可還原的刪除、移動 | 付款、寄出或永久刪除仍要事前確認 |
| 自動儲存 autosave | 邊做邊存 | 長文件、長表單 | 顯示儲存狀態，失敗時要說 |
| 肯・伯恩斯效果 Ken Burns effect | 照片慢慢推近或平移 | 影片、少量主視覺 | 它是影像效果，不是必要的介面元件 |
| 欺騙性設計 dark pattern | 誘導使用者選不利的選項 | **不要使用** | 拒絕與取消要和同意一樣容易找到 |

圖卡提到 Amazon Prime 難以取消。美國聯邦貿易委員會在 2025-09-25 公布[和解結果](https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-secures-historic-25-billion-settlement-against-amazon)，標題寫明總額為 25 億美元。圖卡只寫「曾指控」，沒有提到後續結果。

---

## 2. 可直接使用的指令範例

```text
請檢查這個網頁的操作流程，先列問題，不要直接加元件。

1. 使用者三秒內能不能看出這頁做什麼、下一步按哪裡？
2. 主要選單、必要說明與拒絕選項是否直接看得到？
3. 手機寬度下，按鈕是否容易點、文字對比是否足夠？
4. 只用鍵盤能不能完成操作？關閉動畫後是否仍可使用？
5. 每項建議都要說明解決什麼問題、何時不該使用。
```

---

## 3. 處置

- **維持歸檔，不新增任務。** 這是查閱用詞彙，沒有必須改動的既有專案。
- 標題的「超過 90% 的人」沒有依據，不採用。
