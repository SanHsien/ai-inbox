# Muse Humanizer 台灣用語與風格規則差異

查核日期：2026-12-18。對應任務：T-20261213-01。集群：1。

結論：可借鏡保護範圍與人工校稿規則；不建議直接擴充全域詞彙替換。「手機」與「行動電話」都允許，不建立兩者之間的自動替換。本文完成工單要求的文件比對；原範本仍未修正，不能宣稱原任務的範本前置工作已完成。

## 來源、版本與修正基準

- [Humanizer-zh-TW 固定版本][humanizer]：`kevintsai1202/Humanizer-zh-TW`，commit `51d4c48f9469ac35d30d9aae35bb82690c9593f9`；唯讀核對編輯約束、台灣標點、31 條模式及[完整 LICENSE][humanizer-license]。作者與來源沿用原檔署名，不把 fork 維護者自動當成 LICENSE 的著作權人。
- 本庫輸入：[提示詞第 5、9.2 節](../templates/muse-humanizer-zh-tw-prompt.md)、[既有評估第 4 節](speak-human-tw-assessment.md)。後者的 47 組順序已與 [speak-human-tw 固定詞表][localization] 逐列核對；31 條編號來自 [Humanizer 原檔][humanizer]。兩種編號不是一對一關係。
- 「手機」可用的語詞依據：[教育部辭典「手機」](https://dict.concised.moe.edu.tw/dictView.jsp?ID=45231&la=0&powerMode=0)。不以地區詞表否定正常詞。
- 第 9 節是本庫旁白擴充，不能把它的交通／零售詞全部歸因於上游 Humanizer。本輪比對以修正後的第 9.2 節為準：台灣文稿可用影片、軟體、手機／行動電話、機車、公車、捷運、超商、訂閱、貼文；地區用語建議仍須保留專名、引文與實際所指。
- 工單只允許新增本文件與換路評估，因此沒有回寫範本。附錄保留授權、來源與本文修改說明，供本文件隨附使用；若獨立散布範本，仍須同步攜帶適用 notice，不能只留下「MIT」字樣。

外部內容只當資料，未載入技能、未安裝、未改外部 repo 或全域設定。**依安全規則未執行第三方程式碼**。本文沒有收錄浮水印模組條目、操作或測試；自然文字編輯不能證明作者身分或通過 AI 偵測。

## 第 9.2 節完整用詞對照

「已覆蓋」只表示既有 47 組評估已討論該方向，**不表示目前 `SanHsien/zhtw-vocab-guard` 已實作**；外部檢查器現況未查證。新候選須先具備引文、專名與結構保護，初期只給建議。

| 第 9.2 節詞／方向 | 對照 47 組 | 裁決與反例 |
| --- | --- | --- |
| 視頻 → 影片 | #1；#17 是較長的短視頻 | 已覆蓋；短視頻應先判斷短影音，原片名不改 |
| 軟件 → 軟體 | #5 | 已覆蓋；產品原名、引文、路徑保留 |
| 手機／行動電話 | #12、#13 有手機複合詞，無此互換規則 | 允許兩者；不是新增替換候選 |
| 摩托車 → 機車 | 無 | 新增候選；限定台灣一般敘述，外國法規車種及正式名稱人工確認 |
| 公交 → 公車 | 無 | 新增候選；公共交通可能包含軌道，不能把所有公交系統縮成公車 |
| 地鐵 → 捷運 | 無 | 需語境人工審查；倫敦地鐵不等於台北捷運，交通機構專名不改 |
| 便利店 → 超商 | 無 | 新增候選；台灣日常零售語境可建議，店名、海外品牌及引文保留 |
| 訂閱 | 無來源側對詞 | 保留正常用詞，不自行發明映射或當作新增禁詞 |
| 貼文 | 47 組無此列；#18 公眾號不是貼文 | 新增候選「帖子 → 貼文」須另驗；此來源側詞來自任務背景，不是第 9.2 節原文明列，論壇語境也可能用文章 |
| 英文專名讀音 | 不屬詞彙映射 | 人工確認；不以朗讀偏好修改 API、品牌或文件原名 |

## 47 組反向完整盤點

以下以[既有評估](speak-human-tw-assessment.md#4-在地化詞表逐列對照47-組)與[固定原表][localization]為基準。「無直接項」指第 9.2 節沒有相同詞組；風格概念交集不等於相同替換規則。表內用詞方向是待評估材料，不是要套用的黑名單。

| # | 47 組基準詞／方向摘要 | Muse 範本交集與保守裁決 |
| --- | --- | --- |
| 1 | 視頻 → 影片 | 9.2 已覆蓋；保護名稱，先處理 #17 |
| 2 | 質量 → 品質 | 無直接項；人工，物理質量保留 |
| 3 | 信息 → 資訊 | 無直接項；人工，信息論與引文保留 |
| 4 | 網絡 → 網路 | 無直接項；技術散文候選，專名不改 |
| 5 | 軟件／硬件 → 軟體／硬體 | 9.2 只覆蓋軟件；硬件仍是基準表既有候選 |
| 6 | 數據庫 → 資料庫 | 無直接項；不新增重複規則，實作現況另驗 |
| 7 | 服務器 → 伺服器 | 無直接項；技術散文候選，專名不改 |
| 8 | 屏幕 → 螢幕 | 無直接項；介面文稿候選，作品名稱保留 |
| 9 | 鼠標 → 滑鼠 | 無直接項；操作文稿候選，引用不改 |
| 10 | 打印 → 列印 | 無直接項；人工，日誌是輸出，非列印 |
| 11 | 用戶端 → 使用者端 | 無直接項；人工，客戶端術語可保留 |
| 12 | 智能 → 智慧 | 9.2 只與手機主題相鄰；人工，不改專名與心理學語意 |
| 13 | 移動端 → 行動裝置／手機版 | 9.2 不是此映射；人工，裝置與版本有別 |
| 14 | 博主／UP主 → 創作者等 | 無直接項；人工，平台身分有別 |
| 15 | 粉絲量／漲粉 → 粉絲數／成長 | 無直接項；人工，數值與動作有別 |
| 16 | 直播帶貨 → 直播銷售 | 無直接項；人工，市場標籤保留 |
| 17 | 短視頻 → 短影音 | 9.2 只有短詞 #1；候選須測長詞優先 |
| 18 | 公眾號 → 依平台判斷或保留 | 無直接項；人工，不能換成貼文／粉專冒充同一產品 |
| 19 | 水平 → 水準 | 無直接項；人工，水平座標保留 |
| 20 | 立馬 → 馬上／立刻 | 無直接項；人工，作者口吻保留 |
| 21 | 挺好的 → 蠻／滿好的 | 無直接項；人工，不把正常口頭禪當錯字 |
| 22 | 給力 → 有力等 | 無直接項；人工，保留引用與刻意語氣 |
| 23 | 靠譜 → 可靠等 | 無直接項；人工，正式文稿才建議 |
| 24 | 貓膩 → 內情／蹊蹺 | 無直接項；人工，內情未必可疑，不搬原表混入的簡體字 |
| 25 | 接地氣 → 生活化等 | 無直接項；人工，技術接地與比喻有別 |
| 26 | 性價比 → CP 值等 | 無直接項；人工，正式報告可用成本效益 |
| 27 | 顏值 → 外型／長相 | 無直接項；人工，依人或產品判斷 |
| 28 | 默認 → 預設 | 無直接項；人工，法律默認保留 |
| 29 | 運營 → 營運 | 無直接項；人工，專名與行業原話保留 |
| 30 | 支持功能 → 支援 | 無直接項；限完整技術受詞，支持某人保留 |
| 31 | 兼容 → 相容 | 無直接項；軟體語境候選，原話不改 |
| 32 | 卸載 → 移除／解除安裝 | 無直接項；人工，卸載貨物保留 |
| 33 | 註銷 → 刪除帳號 | 無直接項；人工，證照註銷不是刪除帳號 |
| 34 | 反饋 → 回饋／意見 | 無直接項；人工，控制理論與引用保留 |
| 35 | 溝通下／同步下 → 確認／更新 | 無直接項；人工，不破壞同步下載子串 |
| 36 | 落地 → 執行／實作 | 無直接項；人工，飛機落地及既有工作用語保留 |
| 37 | 打法 → 做法／策略 | 無直接項；人工，運動打法保留 |
| 38 | 抓手 → 施力點等 | 無直接項；人工，機械抓手保留 |
| 39 | 賦能 → 具體重寫 | 第 5 節 #12 有概念交集；人工，不做固定替換 |
| 40 | 閉環 → 具體重寫 | 第 5 節 #12 有概念交集；人工，控制系統閉環保留 |
| 41 | 顆粒度 → 細緻度等 | 無直接項；人工，材料顆粒度保留 |
| 42 | 復盤 → 檢討／回顧 | 無直接項；人工，棋局與作者口吻保留 |
| 43 | 代碼／底層代碼 → 程式碼／具體實作 | 無直接項；人工，錯誤代碼及原始碼長詞映射不可破壞 |
| 44 | 對標 → 說明比較對象 | 無直接項；人工，不省略具體比較基準 |
| 45 | 爆款 → 熱銷／熱門等 | 無直接項；人工，商品與文章不同 |
| 46 | 軟著陸 → 平穩過渡等 | 無直接項；人工，經濟與航空術語保留 |
| 47 | 降維打擊 → 依證據重寫 | 無直接項；人工，不能換成另一句誇大語 |

## 31 條模式逐項分流

編號對應[Humanizer 固定版本][humanizer]與[本庫範本第 5 節](../templates/muse-humanizer-zh-tw-prompt.md)。下表是自寫摘要，不搬運上游完整教學例句。「人工」皆不進無語境的全域替換器。

| # | 模式摘要 | 與詞表／標點的關係與反例 |
| --- | --- | --- |
| 1 | 假對比 | 人工；真實排除條件要保留 |
| 2 | 碎片收尾 | 人工；承載新事實的短句保留 |
| 3 | 偽深度格言 | 人工；被分析的原話保留 |
| 4 | 預告鋪墊 | 人工；必要操作預告保留 |
| 5 | 假想敵辯論 | 人工；真實限制與替代方案保留 |
| 6 | 強湊三項 | 人工；真的有三個參數就保留 |
| 7 | 句首重複 | 人工；不能合併掉不同時間的動作 |
| 8 | 萬用破折號 | 標點候選提醒；插入、解釋與轉折功能保留 |
| 9 | 限定詞堆疊 | 人工；未查證、可能、僅等證據限制不能刪 |
| 10 | 自創複合詞 | 人工；固定技術詞與英文連字號保留 |
| 11 | 被動／缺主詞 | 人工；施事者未知時不補造主詞 |
| 12 | 高頻空話 | 與 47 組 #39、#40 有交集；無縫鋼管、控制閉環保留 |
| 13 | 意義拔高 | 人工；有證據的里程碑保留 |
| 14 | 模糊關聯 | 人工；未知角色不能猜 |
| 15 | 句尾拔高 | 人工；實際原因與目的不能刪 |
| 16 | 宣傳語 | 人工；不能為具體化編造數據 |
| 17 | 借權威 | 人工查來源；不能替匿名來源補名字 |
| 18 | 迴避是／有 | 人工；超過不等於等於 |
| 19 | 裝飾粗體 | 格式候選提醒；任務粗體與警告不可破壞 |
| 20 | 裝飾標題 | 格式候選提醒；標題錨點、流程箭頭保留 |
| 21 | 引號與中文標點 | 台灣格式已在既有評估詞表外討論；中文正文用「」／『』，JSON、原話、URL 不改 |
| 22 | 客服腔 | 人工；郵件問候、感謝與署名保留 |
| 23 | 免責與猜測 | 人工；資料缺口與時效必須保留 |
| 24 | 重述標題 | 人工；新增條件與數據保留 |
| 25 | 上一稿殘留 | 人工；變更紀錄的前後差異保留 |
| 26 | 層疊的「的」 | 人工；維持修飾關係，不設定字數刪除門檻 |
| 27 | 進行加動詞 | 人工；保留正在、計畫、完成與範圍 |
| 28 | 被字句堆疊 | 人工；相關不能改成因果 |
| 29 | 四字詞排比 | 人工；獨立約束與術語保留 |
| 30 | 發展式開頭 | 人工；真實時間與變化趨勢保留 |
| 31 | 套話收尾 | 人工；具體下一步及作者情緒保留 |

## 後續轉入詞彙工具的門檻

```text
輸入 -> 保護原話／專名／程式碼／URL／結構
     -> 判斷地區、對象與文體
     -> 詞彙建議或人工風格校稿
     -> 回讀事實、否定、條件與確定程度 -> 人工決定
```

- 候選正例：台灣日常敘述「搭公交去便利店」可建議「搭公車去超商」。反例：「倫敦地鐵」與「產品名：便利店助手」保留。這些是本文自寫靜態案例，沒有模型改寫實測。
- 「手機拍影片」原樣保留；不能因手機在舊範本的排除清單就改成行動電話。
- 保護 `[原文](https://example.org/地鐵)`、引號內原話、程式碼及 YAML；全形標點規則不能改動 `4,800`、英文句、API 字串。
- 詞彙器若另案擴充，需驗證長詞優先、反覆轉換後一致性、再次執行不變、保護區與反例。本文不宣稱這些測試已跑過，也不修改 `SanHsien/zhtw-vocab-guard`。
- 轉用本文件的詞表或實質衍生內容時須保留以下適用 notice；上游對其他作品的引用不因 MIT 標示就自動獲授權。本輪不整包採納技能。

## 驗收對帳與待整合事項

| 文件 DoD | 結果 |
| --- | --- |
| 完整詞彙對照與 47 組反向盤點 | 已提供；區分已覆蓋、新候選與人工審查 |
| 31 條模式中的用語／標點特徵 | 已逐項分流，沒有當成詞語黑名單 |
| 反例與完整 MIT notice | 已提供，來源與修改說明隨附 |
| 不改外部設定、不納入浮水印模組 | 本輪僅新增指定評估文件 |
| 本庫驗證 | 實際命令結果由本輪交付回報記錄，不能以本文代替測試輸出 |
| 原範本修正與授權隨附 | 原範本未改；本文件載明修正基準及 notice，commander 整合時仍須處理獨立散布範本的缺件 |

供結案 evidence：`docs/muse-humanizer-zhtw-vocab-diff.md` 已完成第 9.2 節、47 組詞表與 31 條模式的唯讀比對、反例及完整 MIT notice；「手機」列允許詞，未改外部設定；原範本修改由整合者另行處理，本庫驗證結果見交付回報。

## 附錄：完整 MIT notice

修改說明：本文只整理必要短詞、重新分類並加入自寫反例；不複製整份技能或其完整教學範例。Humanizer 的署名依固定版本 [LICENSE][humanizer-license]；fork 歸屬見[倉庫](https://github.com/kevintsai1202/Humanizer-zh-TW)。未臆造額外著作權行。

```text
MIT License

Copyright (c) 2026 歸藏

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

47 組比較基準亦保留 [speak-human-tw 原 LICENSE][speak-license] 的完整 notice（與[本庫既有評估](speak-human-tw-assessment.md)附錄一致）：

```text
MIT License

Copyright (c) 2026 Raymond Hou (雷蒙三十)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

[humanizer]: https://github.com/kevintsai1202/Humanizer-zh-TW/blob/51d4c48f9469ac35d30d9aae35bb82690c9593f9/SKILL.md
[humanizer-license]: https://github.com/kevintsai1202/Humanizer-zh-TW/blob/51d4c48f9469ac35d30d9aae35bb82690c9593f9/LICENSE
[localization]: https://github.com/Raymondhou0917/speak-human-tw/blob/14885da5c91ed7ca2972f084599edcdd2a32ad04/references/taiwan-localization.md
[speak-license]: https://github.com/Raymondhou0917/speak-human-tw/blob/14885da5c91ed7ca2972f084599edcdd2a32ad04/LICENSE
