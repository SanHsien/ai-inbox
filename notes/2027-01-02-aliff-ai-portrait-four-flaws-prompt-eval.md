---
id: "2027-01-02-aliff-ai-portrait-four-flaws-prompt-eval"
title: "AI 人像去塑膠感四破綻提示詞（Aliff Inderaloka）：實圖檢視、物理破綻與提示詞漏執行核對"
source_url: "https://www.facebook.com/groups/2152027081656284/permalink/3378285589030421/"
source_platform: "Facebook (ChatGPT 生活運用)"
author: "Aliff Inderaloka"
analyzed_at: "2027-01-02"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 2
cluster_role: "人像去塑膠感提示"
short_title: "AI人像四破綻提示詞"
source_review: full
source_reviewed_at: "2027-01-02"
source_images: 5
source_replies: 2
source_review_note: "以 ego-browser 完整讀取公開社團 ChatGPT 生活運用主貼文全文、全部 5/5 張示範圖（1080×1350）與全部留言（切換所有留言後僅 1 則頂層＋1 則自回，共 2 則）；無外部 GitHub 倉庫。"
tags:
  - image-generation
  - portrait
  - prompt-engineering
  - anti-slop
  - chatgpt-image
  - facebook
---

# AI 人像去塑膠感四破綻提示詞（Aliff Inderaloka）：實圖檢視、物理破綻與提示詞漏執行核對

- **來源貼文**：[Facebook ChatGPT 生活運用 — Aliff Inderaloka](https://www.facebook.com/groups/2152027081656284/permalink/3378285589030421/)（分享短鏈：`https://www.facebook.com/share/p/1KXAhV9i8T/`，`2027-01-01 03:12`，`87` 讚／`1` 留言串／`32` 分享／`5` 張附圖）
- **分析日期**：`2027-01-02`
- **當前狀態**：`🗄️ 已歸檔（純提示詞詞彙與生成式人像瑕疵檢驗紀錄，未跨工具復現，不開新 repo、不新增待辦）`
- **相關筆記**：[GPT Image 2.5 四家實測整併](2026-11-26-lingtalkai-gpt-image-2-5-eight-scenarios-eval.md)

## 結論

**這組「四破綻反向描述詞」（皮膚／頭髮／眼睛／平光與抓拍）確實能顯著壓低 AI 塑膠臉質感**，適合當作人像去美肌的常用詞庫；但實圖逐張放大檢視後確認**兩個明顯短板**：背景複雜物體（機車車陣與垃圾桶）仍出現典型融合／變形，且第 5 張有多項具體提示詞（球鞋鞋帶、包包、全身構圖）**未被模型執行**，珍奶杯甚至出現不合常理的「穩坐膝蓋邊緣」物理違和感。

---

## 0. 原始資料盤點與 5 張實圖檢視

- **作者主文**：提出兩步法（先出主圖 → 同對話用 `Next photo, same woman, same street` 接續出特寫維持人物一致），並列出四類反過度完美提示詞及通用詞 `taken on an iPhone 16 Pro, sharp focus, crisp detail, no film grain`（提醒不要寫 `film grain` 以免變糊）。標籤標示 `#ChatGPTImage2`。
- **留言區**：切換為「所有留言」後僅見 `陳巧軒` 兩則連發：「`雖然照片里的她正常了`」「`但摩托車……`」。
- **逐張實圖檢視（5/5 張）**：

| 圖序 | 主題 | 實圖觀察 |
| --- | --- | --- |
| `1/5` | 主圖 | 膚質、牙齒與髮絲確實自然，無磨皮塑膠感；但右側機車車陣的銀色車頭、後照鏡與黑車輪胎明顯重疊歪斜（吻合留言區指出的機車破綻）。 |
| `2/5` | 皮膚特寫 | 毛孔、細毛、鼻頭微光與輕微斑點自然；臉型與耳環比例與圖 1 略有漂移（作者亦自承五官略不同）。 |
| `3/5` | 頭髮特寫 | 側臉風吹毛躁髮絲黏臉與唇邊，自然度高，背景失焦遮蔽了街景瑕疵。 |
| `4/5` | 眼睛特寫 | 雙眉微不對稱、眼下細紋與灰天反光自然，無過度濃密睫毛。 |
| `5/5` | 光線與姿勢 | **提示詞漏執行與物理破綻**：prompt 要求 `Full-body`、`one sneaker untied`、`her bag slumped on the pavement`，但實圖在腳踝以上就裁切（**沒有拍到球鞋，也沒有包包**）；**珍奶杯僵直立於交疊膝蓋的窄邊上**；右側一整排機車車頭與後照鏡再度融合變形，灰桶也呈現無細節圓柱體。 |

---

## 1. 四破綻可復用詞庫（保留原英文詞）

| 破綻 | 有效反向描述詞 |
| --- | --- |
| **皮膚太光滑** | `visible pores, fine peach fuzz, slightly uneven skin tone, faint blemish, no smoothing, no glow` |
| **頭髮太整齊** | `frizzy, flyaway strands blown across her face and stuck to cheek/lips` |
| **眼睛太完美** | `uneven brows, no heavy mascara, faint under-eye shadows and fine lines, slightly asymmetrical eyes, small reflection of grey sky` |
| **打光與姿勢太假** | `flat grey daylight, candid, not posed, not looking at the camera, ordinary uneven light, slightly cluttered background` |
| **通用保底** | `raw unedited photo taken by a friend on an iPhone 16 Pro, sharp focus, crisp detail, no film grain` |

---

## 2. 啟發與適用性評估

- **可借鑑**：把「不要看起來像 AI」改寫成**具體的生理微瑕疵 + 日常平光**，以及同對話連續生成時鎖定同一組場景／光線前綴詞；在「特寫」這類背景虛化的景別上效果最佳。
- **使用警訊**：
  - 街景、機車、道具平衡（如杯子放膝蓋）等複雜幾何仍易穿幫；**出圖後務必核對背景機械結構與重力支撐點**。
  - 若需要嚴格遵守多物件／全身構圖，不可把長串約束全塞進一句，應縮減非必要道具或改用分步編修。
  - 貼文僅示範單一組圖且無對照組（未展示去掉 `film grain` 或反向詞前後的差異），作者亦已標明分享 AI 人物時應主動揭露。

---

## 3. 待辦事項

無（純提示詞詞庫與實圖檢驗紀錄，設為 `status: archived`）。
