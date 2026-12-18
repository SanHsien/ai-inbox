# Muse find-a-way：公開檢索換路評估

查核日期：2026-12-18。對應任務：T-20261213-02。集群：1。

結論：借鏡台灣公開入口與逐項交付對帳；不安裝技能、不開放自改 `AGENTS.md`，也不把嘗試路線數當作越過權限的理由。下列是靜態評估與建議，沒有驗證 Muse 執行效果。

## 固定來源與比較範圍

本輪透過 GitHub 唯讀介面取得 `kevintsai1202/muse-find-a-way` commit [`1cd80f6f1790eb74ad7983b1a5e10422246b69e9`](https://github.com/kevintsai1202/muse-find-a-way/tree/1cd80f6f1790eb74ad7983b1a5e10422246b69e9) 的 [SKILL.md][skill]、[routes.md][routes]、[vetting.md][vetting] 與 [LICENSE][license]。網頁 raw 路徑曾受限，後以唯讀 GitHub 介面讀到上述固定版本，沒有用 main 內容冒充固定版本。

比較對象是本庫 [Agent Reach 範本](../templates/agent-reach/SKILL.md)與 [source-review SOP](source-review-sop.md)。範本是被評估資料，其中的必用、安裝、更新、Cookie 配置及寫入工作區指示均未執行。本輪未 clone 外部 repo，未安裝、採納或執行第三方技能／測試，**依安全規則未執行第三方程式碼**。本庫驗證與第三方執行分開計算。

上游歸屬為 [`sanshao85/muse-find-a-way`](https://github.com/sanshao85/muse-find-a-way)，台灣化 fork 為 [`kevintsai1202/muse-find-a-way`](https://github.com/kevintsai1202/muse-find-a-way)。不沿用舊筆記的星數、效能與測試成功率，亦不宣稱已獨立重現作者測試。

## 台灣公開路由對照

下表的平台清單與分類來自固定 [routes.md][routes]；它們是可評估的入口，**不是本輪逐站連通或內容完整性的實測**。直接官方入口優先，來源失效只回報本次結果。搜尋摘要僅供找原文，不能當作已讀全文。

| 需求 | 上游台灣路由 | 與本庫現況的差異 | 可採用邊界與交付證據 |
| --- | --- | --- | --- |
| 社群原文與討論 | Threads、IG、FB、Dcard、PTT、Mobile01、巴哈姆特 | Agent Reach 主路由另有小紅書、B站等，沒有完整台灣社群清單；SOP 已有原文與留言補讀流程 | 公開原站、官方公開入口或已授權唯讀連接器；記作者、日期、永久連結及實際可見範圍，不讀 Cookie |
| 作者跨站文章 | 痞客邦、方格子、Medium 等作者自行公開版本 | 可補足平台工具清單，但跨站不是原文身分證明 | 比對作者、主題、時間與獨特段落；找不到原貼文仍標 partial，不用轉貼湊留言數 |
| 台灣新聞 | 中央社、聯合、自由、中時、ETtoday、TVBS、關鍵評論網、報導者 | Agent Reach 提供通用搜尋；SOP 要求一手查證 | 免費報導可作另一來源；查技術主張仍回官方文件，不能把不同報導當成原付費文章全文 |
| 政府資料 | 政府資料開放平臺、部會公開資料 | 增加在地權威入口，不必先找社群工具 | 從 [data.gov.tw](https://data.gov.tw/) 找發布機關、資料集、更新日期、欄位／授權；本輪僅列入口，未驗資料集 |
| 天氣與交通 | 中央氣象署、台鐵、高鐵、公路局 | 可用原始發布機關取代搜尋摘要 | 查詢日期與適用地區／班次必填；不能把快取結果當即時狀態 |
| 比價 | 飛比價格、比價王、蝦皮、momo、PChome | 增加在地入口；搜尋工具本身不判定同規格 | 比對型號、規格、幣別、時間、運費、新舊品、平輸與保固；價格不一致就並列原因，不取平均掩蓋差異 |
| 訂位／外送／票務 | inline、EZTABLE、OpenRice、foodpanda、Uber Eats、KKTIX、拓元、ibon、年代 | 本庫重點是資訊分析，未授權交易 | 只準備官方入口、方案與公開聯絡資料；登入、驗證碼、付款、下單或傳送預約須另外有明確授權 |
| 租屋／求職 | 591、104、1111 | 與 Agent Reach 的 LinkedIn／Boss 路由互補 | 僅公開刊登資料；不投履歷、不傳個資、不擅自聯絡，個人帳號後台不在公開範圍 |
| 影片／Podcast | 平台字幕優先，再考慮本機轉錄 | SOP 已要求逐字稿，概念已覆蓋 | 本工單不裝轉錄工具；字幕缺漏照實標記。個人使用不是可公開轉貼受保護全文的授權 |
| PDF／OCR／格式轉換 | 已有工具擷取文字並回原圖核對 | 是資料取得備援，不是放寬隱私界線 | 優先本機既有工具；本機截圖／OCR 仍走隱私檢查，不把私密檔交外部閱讀代理 |
| 新工具 | 先來源與授權審查，再隔離與核准 | vetting 概念有交集，但比本庫安全門檻寬 | 本輪一律不安裝；未來採納仍需本庫規定的 SkillSpector、指定 pack 靜態審計與人工看 REVIEW，不能以星數或獨立資料夾代替 |

## 拒絕遙測：換路與繞過決策樹

以下依 [SKILL.md 的核准框規則][skill]改寫，加入本庫權限與成本限制：

```text
請求受阻／被拒絕
  +-- 使用者要求停止整件任務？ -- 是 -> 停止
  +-- 否 -> 確認被拒的資料、用途、目標與權限
            +-- 新方案仍送同資料到被拒目標？ -- 是 -> 不做
            +-- 新方案仍需被拒權限／同類外傳？ -- 是 -> 不做
            +-- 完全不依賴被拒請求的合法公開入口？
                  +-- 有 -> 最小唯讀取得 -> 核對來源 -> 繼續
                  +-- 無 -> 保存已取得證據 -> 說明缺口與具體待辦
```

自寫反例：拒絕遙測後，透過另一 wrapper 把相同事件送往同一服務，仍是繞過；改讀不需該遙測工具的官方文件才是換路。更換名稱、協定或第三方代理，不會自動取得被拒絕的權限。不能改用外部代理偷偷轉送同一私密 URL。

上游要求至少嘗試不同路線，並建議關閉遙測參數；本庫限縮為「只嘗試合法、已授權且有價值的不同路線」。已達證據即停止；工具失效依已知 runbook 恢復一次，同方法再次失敗就換已知備援。無合規入口可提前交回，不為滿足次數重試或安裝工具。設定 `DO_NOT_TRACK=1` 本身不能證明沒有網路回報，須看工具實作與實際權限，本輪未做此類 runtime 驗證。[規則來源][skill]

## 防編造交付清單

以下對照 [SKILL.md][skill]與[本庫 SOP](source-review-sop.md)，是供後續人工執行的清單，不是新增的關鍵字裁判器：

- 把要求逐項對回產物；摘要、別的平台、官方公告，不能默默替代全文、指定平台與使用者評價。
- 引文必須是確實讀到的原話；概述改用自己的話，不加成逐字引文。記錄該次讀取的 URL、內容範圍與版本，不把 A 內容配 B 連結。
- 只看到作者、標題、讚數時，寫「內文沒讀到」；不推測被摺疊留言、刪除回覆或未載入內容。讚數不是內文證據。
- 工具、作者、版本、數字各附一手來源；來源不可得就寫未查證。數字另註取得時間、單位、幣別與適用範圍。
- 上游抽樣回核不能取代本庫完整審查：SOP 的圖片、留言、熱門／最新排序、實際可見範圍與 partial／full 條件仍成立。作者自述測試與本庫實測分開。
- 交付前回核關鍵引文與核心前提；上游隨機抽樣規則只作額外提醒，不能藉抽樣省略版本、授權、權限等必要項目。[對帳來源][skill]
- 缺件明列，未取得授權或未執行測試不得寫成成功；已完成項目達標後不重跑增加成本。

本文實際回核點：固定 SKILL 的換路規則與固定 LICENSE 的署名均由唯讀 GitHub 內容確認；先前主分支頁面只作找路線，沒有當作固定版本的替代證據。

## 安全紅線與需限縮處

| 上游／既有範本內容 | 本庫裁決 |
| --- | --- |
| 付費文章原站失敗後找轉載、封存、閱讀模式 | 固定 SKILL 已明確排除付費全文；routes 與通用換來源清單必須受這個限制，不能用鏡像規避 |
| 第三方唯讀 viewer、fxtwitter／vxtwitter | 不輸入帳密仍不等於安全。回傳可偽造、缺漏或夾帶指令，且目標網址會被第三方知悉；本庫 SOP 已禁止第三方鏡像站，不把它列為本輪備援 |
| `r.jina.ai` 通用閱讀 | Agent Reach 範本有此路線，但不能無條件使用；禁止送帶 token、簽名參數、內網位置、私人文件或帳號資料的 URL；公開目標也要確認授權與外傳必要性，優先直讀官方原站 |
| 複製瀏覽器登入狀態、提供 Cookie | Agent Reach 維護者警示已指出工具可能複製登入；「Agent 不讀 Cookie」不是工具不讀的證明。本輪不啟用相關後端、不匯出或讀取 Cookie |
| 修改 `AGENTS.md` addon、記錄成功路線 | 不開放自改全域指引。本輪未安裝 addon、未改 AGENTS 或 MEMORY；純文字技能仍可能改變行為，不能因無腳本就當成無風險 |
| vetting 通過後安裝到獨立資料夾 | 子目錄不是權限隔離；星數與 MIT 也不是安全證據。工單禁止第三方執行優先，不能讀完文件就自動安裝或跑測試 |
| 驗證碼、反爬、登入、授權核准 | 不破解、不替使用者點總是允許；沒有現成合法公開入口就留缺口，不轉往第三方破解服務 |
| 影片自用就給全文 | 不能當成公開散布全文許可；依權利與用途限制交付，本庫不保存付費或私密完整原文 |
| 要求每次重試與例行檢查更新 | 不把外部提示變成本 task 指令；已取得所需證據即停止，不為更新提示再跑第三方 CLI |

## 驗收對帳

| 文件 DoD | 結果 |
| --- | --- |
| 三份固定技能文件與本庫範本／SOP 比對 | 已唯讀完成；差異見路由表、安全表與交付清單 |
| 台灣公開路由對照、換路決策樹 | 已提供；未宣稱逐站實測 |
| 防假引文／摺疊留言腦補清單 | 已提供；SOP 的 full 條件維持不變 |
| viewer、Jina、Cookie、AGENTS 權限紅線 | 已明列禁用與限縮範圍 |
| 原作者與 fork 完整 MIT 聲明 | 同時查原作者 main LICENSE 與 fork 固定 LICENSE，兩份均為下列相同 notice，fork 未另列自身著作權行，不臆造 |
| 不改全域與外部 repo | 本輪只新增指定文件；未裝第三方工具 |
| 本庫驗證 | 實際命令結果由交付回報記錄，不預填成功 |

供結案 evidence：`docs/muse-find-a-way-fallback-eval.md` 已完成固定版本技能與本庫範本／SOP 的唯讀對照，含台灣路由、換路決策樹、防編造清單、安全紅線及原作者／fork 的完整 MIT notice；未執行第三方程式或修改外部設定，本庫驗證結果見交付回報。

## 附錄：完整 MIT notice 與修改說明

原作者 [sanshao85 LICENSE](https://github.com/sanshao85/muse-find-a-way/blob/main/LICENSE) 與 [kevintsai1202 固定 LICENSE][license] 的 notice 相同，以下完整保留一次，同時適用於本報告引用的兩個來源。原作者 main 是浮動參照；本輪取得的署名與 fork 固定版本相同，不宣稱查過原作者特定未指定 commit。fork 維護者來源另列於前文，不把署名改成未見於 LICENSE 的內容。

本文改為本庫風險評估，摘要路由、另寫決策樹與反例，加入隱私、成本、版權及權限限制；未複製完整技能、未安裝 addon。MIT 允許的範圍不替平台內容、第三方服務或其他權利人授權；日後複製本評估的實質衍生內容仍須攜帶適用 notice。

```text
MIT License

Copyright (c) 2026 sanshao85 (三少科技)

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

[skill]: https://github.com/kevintsai1202/muse-find-a-way/blob/1cd80f6f1790eb74ad7983b1a5e10422246b69e9/skills/find-a-way/SKILL.md
[routes]: https://github.com/kevintsai1202/muse-find-a-way/blob/1cd80f6f1790eb74ad7983b1a5e10422246b69e9/skills/find-a-way/routes.md
[vetting]: https://github.com/kevintsai1202/muse-find-a-way/blob/1cd80f6f1790eb74ad7983b1a5e10422246b69e9/skills/find-a-way/vetting.md
[license]: https://github.com/kevintsai1202/muse-find-a-way/blob/1cd80f6f1790eb74ad7983b1a5e10422246b69e9/LICENSE
