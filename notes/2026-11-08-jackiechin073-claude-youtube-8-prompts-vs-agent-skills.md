---
id: 2026-11-08-jackiechin073-claude-youtube-8-prompts-vs-agent-skills
title: "評析 Threads 爆款「Claude 8 條提示詞 90 天 YouTube 變現」：泛用角色提示詞的淺層缺陷、搬運破綻與工業級 Agent Skill 實證對照"
source_url: "https://www.threads.com/share/BAULONe9ZF"
source_platform: "Threads (@jackiechin073) / GitHub"
author: "jackie (@jackiechin073)（疑為轉譯海外貼文，原串未標出處，未查證）"
analyzed_at: 2026-11-08
written_by: "codex/gpt-6.2-sol@01a281ea-2d5b-7e90-84a6-2fefb1fd89f5"
revised_at: "2026-12-18"
analyzed_by: "Antigravity"
status: archived
cluster: "2"
cluster_role: "提示詞工程與自媒體"
short_title: "YouTube八大提示詞vsAgentSkill對照"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 0
source_replies: 131
tags:
  - youtube-strategy
  - prompt-engineering
  - mega-prompts
  - agent-skills
  - youtube-agent-skill
  - anti-slop
  - threads
  - monetization-policy
revised_by: "codex/gpt-6.1-sol@01a2893f-4655-79f0-8056-b9faca64164f"
---

# 評析 Threads 爆款「Claude 8 條提示詞 90 天 YouTube 變現」：泛用角色提示詞的淺層缺陷、搬運破綻與工業級 Agent Skill 實證對照

- **來源貼文**：[Threads 貼文 `@jackiechin073`（初次分析時 177K 觀看、1.4K 讚；2026-11-16 重看為 24 萬次瀏覽、1,850 讚、142 則回覆）](https://www.threads.com/share/BAULONe9ZF)（短網址 `BAULONe9ZF`，真實 URL `https://www.threads.com/@jackiechin073/post/DfdhtfLlElV`）
- **關聯官方與開源專案（主動深挖對照）**：
  - [`Jakeschincariol/youtube-agent-skill`](https://github.com/Jakeschincariol/youtube-agent-skill)（4,992 Stars，MIT，11 個專用 Skills 與 6 支確定性 Python 評估工具）
  - [`AgriciDaniel/youtuber`](https://github.com/AgriciDaniel/youtuber)（YouTube Brain：67 篇附來源筆記、156 筆來源與 Agent Skill 層；2026-12-17 核對 README）
- **分析日期**：`2026-11-08`
- **分析者**：`Antigravity`
- **當前狀態**：`📁 歸檔備查 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md`](./2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md)（YouTube/IG 確定性腳本與 Hook 評分實證）
  - [`notes/2026-10-17-tasteskill-v2-anti-slop-frontend.md`](./2026-10-17-tasteskill-v2-anti-slop-frontend.md)（消除模型平均化模板陷阱）

---

## 0. 原始資料盤點

> 2026-11-16 以未登入的內建瀏覽器重看 Threads 貼文：貼文文字、作者接在下面的 8 則串文。另讀到網友留言 16 則（貼文標示 142 則回覆，其餘要登入才看得到；留言是捲到才載入，逐段捲動收集）。

- **作者圖片**：無（主貼文與 8 則串文都沒有圖片、影片或連結預覽卡）。
- **作者留言補充**：8 則串文就是 8 條提示詞本體，內容與本筆記第 1 節的整理一致；第 8 則確實是與 YouTube 無關的「接到第一個客戶後繼續發私信」。整串沒有出處連結，也沒有任何成效截圖或數據。
- **網友留言重點**（16 則）：
  - 質疑為主：`shadox_fox` 說一時分不出是不是反串（36 讚，可見留言中最高）；`lokmp_o` 說這沒什麼用、應該不會有人真的信；`yoyo6sage` 提醒 YouTube 也有 AI 內容審查；`whypuss_fun` 也說沒用（但理由是把貼文誤解成要自己做出一個 YouTube）。
  - 其餘是「留」「keep」、請人幫忙總結，以及 5 則不加評論的引用轉發。
  - 讀到的留言裡沒有人指出第 8 則貼錯，也沒有人回報照做的結果或補出處。
- **2026-11-17 登入補讀**：登入後以「熱門」「最新」兩種排序各捲到底、子回覆全部點開，共讀到 131 則（作者串文 8 則、網友 123 則）；貼文標示 142 則，其餘 11 則平台不顯示。網友 123 則裡約一百則是「留」「存」「保留」這類標記。新讀到有內容的：
  - `kazegogogo`：提示詞整理得實用，但「90 天到變現門檻」要打折——YouTube 的門檻是 1,000 訂閱加 4,000 小時觀看，AI 能幫忙規劃選題、腳本與更新節奏，流量與留存還是靠內容本身與持續更新，賽道選錯提示詞再好也沒用。
  - 質疑與嘲諷又多了幾則：`felix_1018`（一看就知道這個人不會用 AI）、`72ouyy`、`yueluokongcheng`（這套話術只唬得了模型）、`hijack_7788`（不要再往 YouTube 製造垃圾內容）。`hu_yunhui` 指出對 Claude 說「你是專業的某某師」時它會直接回說自己不是。
  - 登入後讀到的全部留言裡，仍然沒有人指出第 8 則貼錯、沒有人回報照做的結果、也沒有人補出處；作者除了 8 則串文外沒有任何回覆。
- **對分析的影響**：
  1. 原筆記的貼文還原與「第 8 則錯置」的判斷，逐則對過原文，無誤。
  2. 「90 天做到變現門檻」在原串沒有任何佐證（無截圖、無數據、無出處），維持原結論。
  3. 可見留言的風向是不信，與本筆記的評價一致；提到 YouTube 的 AI 內容審查那則，對應 2.3 節的營利政策風險。
  4. 原筆記作者欄寫「海外 Growth Hacker 轉譯」是推測：原串以簡體中文書寫、沒有標示來源，看不到的留言也無從佐證，保留但屬未查證。
  5. 僅更新來源貼文的觀看與按讚數；結論與處置不變，無新增任務。
  6. **2026-11-17 補讀**：留言量從 16 則補到 123 則，風向不變（多數只是收藏，有內容的留言以不信為主），唯一有實質內容的 `kazegogogo` 留言補了變現門檻的具體數字，與 2.3 節的保留一致。結論與處置不變，無新增任務。

---

## 1. 核心內容摘要與貼文還原

Threads 作者 `@jackiechin073` 發布引流貼文：
> 「突發：Claude 現在能幫人從零做一個 YouTube 頻道，還能在 90 天內做到變現門檻。全程免費。下面是 8 條提示詞，照着用就行：」

其提供的 8 條提示詞串文結構如下：
1. **YouTube 變現路線圖**：以「你是世界級 YouTube 策略師和變現顧問」起手，要求一次產出賽道、觀眾、對手、資源、目標、定位、支柱、節奏、形式、漲粉、留存、變現與每週執行表。
2. **找準賽道**：以「你是頂級 YouTube 市場研究員」起手，要求分析需求與競品，並直接排好增長潛力前 100 個選題。
3. **爆款影片生產線**：以「你是排在前 1% 的 YouTube 內容策略師」起手，要求選題、開頭鉤子、標題、封面思路、開場畫面、敘事結構、留人技巧、CTA 與完整腳本。
4. **漲粉與算法**：以「你是 YouTube 算法專家」起手，要求解讀曝光、點擊率（CTR）、觀看時長（AVD）、留存、推薦機制與轉換策略。
5. **用 AI 做影片**：以「你是專業的 YouTube 製作經理」起手，涵蓋選題、腳本、配音、拍攝、剪輯、封面、發布、復盤與跨平台分發。
6. **變現系統**：以「你是創作者的商業策略師」起手，羅列 YPP 準備、AdSense、聯盟行銷、贊助、數位產品、課程、會員與電子報。
7. **數據復盤**：以「你是 YouTube 數據分析師」起手，針對各項指標建立每週與每月復盤框架。
8. **搬運車禍破綻**：第 8 點原文赫然出現：*「8. 重複這一步。接到第一個客戶後，繼續發私信。後面會越來越順。老客戶會開始轉介紹，也可以拉個小團隊來負責交付。」*——直接將外包 Cold DM（冷啟動私訊接案）推文串的收尾錯置拼裝至 YouTube 頻道變現串，暴露出社群搬運者的無校驗粗製痕跡。

---

## 2. 大模型工程視角：泛用大角色提示詞（Mega-prompts）的三大技術缺陷

以下是筆記作者提出的風險假說；未進行固定模型、相同輸入與評分標準的提示詞對照實驗，不能證明泛用提示詞必然失敗或 Skill 整體較優。工具對照僅限程式碼可確認的功能差異：

```
+-----------------------------------------------------------------------------------+
|               社群泛用提示詞 (Mega-prompt) vs 工業級 Agent Skill                  |
+-----------------------------------------------------------------------------------+
| 泛用提示詞 (Mega-prompt):                                                         |
|   「你是世界級專家... 給我 100 個選題、完整腳本、封面思路、算法策略」            |
|   -> 風險假說: 一次要求過多選題可能降低深度；本筆記未做對照實驗                   |
|   -> 可見限制: 貼文未提供頻道數據、成效實驗或營利政策驗證                         |
+-----------------------------------------------------------------------------------+
| 工業級 Agent Skill (如 Jakeschincariol/youtube-agent-skill):                      |
|   1. 開場評分: hookscore.py + hooks.json（21 種開場公式與啟發式評分）              |
|   2. 包裝檢查: title.py（手機 40 字元估計截斷、標題封面重複檢查）                 |
|   3. 資料分析: retention.py 讀留存 CSV；deadair.py 讀有時間戳的逐字稿              |
|   4. 語氣設定: voice.md 協助維持個人口吻、避免無根據宣稱，沒有 YPP 合規驗證       |
+-----------------------------------------------------------------------------------+
```

### 2.1 缺陷一：單一 Context 負載過載導致「表面平庸覆蓋（AI Slop）」
- 提示詞要求單次輸出「前 100 個選題」或「涵蓋賽道到執行的完整方案」。
- 筆記作者推測：一次要求大量選題，可能出現重疊、缺乏定位或深度不足；未指定模型版本、展示對照輸出或進行評估，因此這是待測風險，不能宣稱必然產生低品質內容。短影音開頭評分的測試也不能證明整套提示詞或 Skill 的優劣。

### 2.2 缺陷二：缺乏真實數據反饋迴路（Data Blindness）
- 貼文中的第 4 條（算法）與第 7 條（復盤）僅要求模型「教我看懂數據」或「給出復盤框架」，本質仍是空中樓閣。
- 真正的頻道優化必須仰賴**精確數據管道（Data Pipeline）**：將 YouTube Studio 導出的真實秒級觀眾留存率（Audience Retention Export）、各流量來源（Browse vs Suggested vs Search）CTR 與回訪率注入，而非向 AI 詢問通用定義。

### 2.3 缺陷三：忽視 YouTube 官方的內容政策與 YPP 審核紅線
- 宣稱「90 天變現」與「全流程 AI 做視頻」不足以證明符合營利政策；審核仍須檢視實際成片與頻道內容，不能僅依使用 AI 的製作流程判定。
- 官方政策：[YouTube 頻道營利政策（YPP）](https://support.google.com/youtube/answer/1311392)的「Generic or Repetitive Content」規範要求影片之間有實質內容差異，並提供創意、教育或其他價值；[YouTube 官方政策說明](https://support.google.com/youtube/blog/356734251/response-to-creator-questions-about-ypp-policies-july-2025?hl=en-AU)也明示，使用 AI 的頻道仍可符合營利資格。
- 若實際成片大量套用通用模板、影片之間差異很小，且缺乏原創觀點或實質價值，可能不符合上述營利政策。本筆記未評估實際成片與頻道，也沒有該 AI 製作流程的拒絕率資料，因此無法判定其遭拒機率，更不能保證 90 天內通過 YPP。

---

## 3. 與開源工業級工具鏈的實證對照

將社群推文中的 8 大方向，與可由原始碼確認的開源功能進行對照；未實測整體效果或營利合規。2026-12-17 核對：[title.py](https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-package/title.py)、[hookscore.py](https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-script/hookscore.py)、[deadair.py](https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-edit/deadair.py)、[retention.py](https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/skills/yt-retention/retention.py)、[voice.md](https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill/main/templates/voice.md)。語氣設定無法保證營利審核通過，仍須按成片與頻道內容檢查 [YPP 政策](https://support.google.com/youtube/answer/1311392)。

| 營運環節 | Threads 泛用提示詞做法 | 工業級開源方案（`youtube-agent-skill` / `youtuber`） | 關鍵架構差異 |
| :--- | :--- | :--- | :--- |
| **開場鉤子 (Hook)** | 「給我讓人忍不住點開的開頭」 | `yt-script` + `hookscore.py` | IG 庫 README 的實證（AUC 0.83／0.56，語料為 74 筆 YouTube Shorts 開頭，作者自述，未重現）顯示五大評分維度中只有 **`SPECIFICITY`（具體數字與名詞）** 能區分表現；YouTube 庫本身僅宣告 `hookscore.py` 為啟發式、未提供自己的 AUC；未達標直接要求改寫，杜絕「嗨大家好」無效廢話。 |
| **點擊包裝 (Packaging)** | 「給我標題和封面思路」 | `yt-package` + `title.py` | 檢查標題與封面文字重複；以 40 字元模擬手機截斷（工具估計值），另有桌面 60、硬上限 100 字元設定；不負責分類 21 種公式。 |
| **爆款挖掘 (Outlier)** | 「給我 100 個選題」 | `yt-viral` + `swipe.py` | 不看對手頻道的絕對觀看數，而是計算**超越該頻道自身中位數的倍數（Outlier Multiple）**，精準抓出破圈選題。 |
| **留存分析** | 「給我留人技巧」 | `yt-retention` + `retention.py` | 讀取留存 CSV，與逐字稿剪輯工具分工。 |
| **逐字稿剪輯** | 「給我敘事結構」 | `yt-edit` + `deadair.py` | 讀取 SRT、VTT 或 Whisper JSON；預設標記超過 0.45 秒的字幕間隔，可用 `--floor` 調整，另依規則標記填充詞與重講。只輸出剪輯建議清單，不直接剪片；停頓是否該刪仍須人工判讀。 |
| **知識與政策 (Compliance)** | 空泛要求遵守算法 | [`AgriciDaniel/youtuber`](https://github.com/AgriciDaniel/youtuber) (YouTube Brain) | README 列 67 篇附來源筆記、156 筆來源（2026-12-17 核對），涵蓋 YPP、YouTube API 與 Google Ads；收錄政策不代表自動驗證合規。 |

---

## 4. 評估結論與處置

1. **本質判定**：
   - 本篇 Threads 貼文為典型的社群流量導向「提示詞合集」，甚至在第 8 點出現拼裝外包私訊的複製車禍。
   - 其提示詞缺乏確定性約束、數據輸入管線與政策安全邊界，難以支撐貼文宣稱「90 天可達變現門檻」的說法。
2. **處置決策**：
   - 本庫已收錄分析 [`Jakeschincariol/youtube-agent-skill`](./2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md)，並建立採納審計器 [`tools/verify_agent_skill_pack_safety.py`](https://github.com/SanHsien/agent-safety-checks/blob/main/tools/verify_agent_skill_pack_safety.py)；未安裝該技能包。
   - 本筆記建檔為反面教材與架構對照基準，標記為 **`status: archived` 歸檔備查**，不衍生額外代碼或建置任務。
