---
id: "2026-11-24-lingdu-claude-opus-5-5-demos-and-caveats"
title: "Opus 5.5 雙頻道 YouTube 實測整併評析（零度解說 + NiceKate Medium 檔實測與誤區勘誤）"
source_url: "https://youtu.be/sxny85UZr1A"
source_platform: "youtube"
author: "零度解说 (@lingdujieshuo) / NiceKate AI"
analyzed_at: "2026-11-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_images: 24
source_replies: 162
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 補讀後共看過 24 張畫面或圖片、162 則留言／平台顯示 162。先前紀錄：已完整解析零度解說 10:36 Whisper 逐字稿（364 段）+ 122 則留言，以及 2026-12-06 整併之 NiceKate 20:24 Whisper 逐字稿（279 段）+ 40 則留言（均未擷取影片截圖）。"
status: archived
cluster: 3
cluster_role: "Opus5.5影音實測"
short_title: "Opus5.5雙頻道實測評析"
tags:
  - claude-opus-5-5
  - code-as-video
  - webgl
  - prompt-engineering
  - quota-management
---

# 零度解說 YouTube 實測評析：《Opus 5.5 正式發布！實測做動畫、遊戲、寫代碼》——長程自主執行展示與「網頁版不耗配額」誤區勘誤

- **來源影片（2 部，2026-12-06 整併）**：[`youtu.be/sxny85UZr1A`](https://youtu.be/sxny85UZr1A)（零度解說，10:36，122 則留言）｜ [`youtu.be/1_empfjtb4Y`](https://youtu.be/1_empfjtb4Y)（NiceKate AI《Opus 5.5 只用 Medium》，20:24，40 則留言，原 `2026-11-26-nicekate-opus-5-5-medium-effort-benchmark`）
- **分析日期**：`2026-11-24`
- **當前狀態**：`⚪ 歸檔參考 (Archived — 不另開工單)`
- **相關交叉參照**：
  - [`notes/2026-11-15-claude-opus-5-5-prompt-audit-and-api-migration.md`](./2026-11-15-claude-opus-5-5-prompt-audit-and-api-migration.md)（Claude Opus 5.5 官方遷移、預設 `medium` effort 與快取降價結構）
  - [`notes/2026-11-20-nicekate-opus-5-5-code-as-video-10-cases.md`](./2026-11-20-nicekate-opus-5-5-code-as-video-10-cases.md)（Opus 5.5 Code-as-Video 十種程式化動畫案例深度拆解）
  - [`docs/code-as-video-creative-patterns.md`](../docs/code-as-video-creative-patterns.md)（本庫程式化影片／動畫實作規範）

---

## 0. 原始資料盤點（資訊欄、10:36 逐字稿與 122 則留言）

- **作者自測展示（`00:00–06:50`）**：
  1. **3D 日本車站 FPS 網頁遊戲**：於 Claude 網頁版單次長提示詞連續跑近 1 小時產出完整本地專案（`localhost:8080`），含 GLTF、PBR 材質、環境光、Bloom 後期、櫻花與動態列車，以及槍口火焰／後座力／環境音效。
  2. **兩分鐘沙畫歷史動畫與 BBC 風格英語紀錄片**：單次合成劇本、畫面、旁白、雙語字幕與背景音樂／音效。
  3. **東京末班車互動式地圖**：調用真實資料一次生成線路、站點與末班車時刻查詢。
- **引述社群高難度案例與成本宣稱（`06:50–09:51`）**：
  - 展示「紐約開放世界模擬（自寫自跑自改近一天）」「1,113 零件真實可拼樂高鴨＋141 頁說明書」「無遊戲引擎純 Three.js + Blender《蜘蛛人》」「瀏覽器版《真·三國無雙》」「瑞士划船小遊戲」。
  - 影片宣稱相同長任務下 Opus 5.5 成本約為 GPT-6 / Astra 的十分之一（僅為影片轉述之視覺化對比宣稱，留言 #60 亦追問 `7:08` 圖表來源，未附可查證之基準測試連結；片中成本卡的實際比例約為 1/8，且出自第三方工具的單一示範，非通用基準）。
- **122 則留言關鍵勘誤與社群反饋**：
  - **勘誤「網頁版不消耗 Token」說法（留言 #18、#19、#83–86）**：作者於 `00:43` 稱網頁版「不用 API、不消耗 token」，留言 #18 明確指正網頁版同樣消耗訂閱配額；#83–86 多位用戶實測表示 Pro 訂閱跑大型遊戲／重度 coding 額度「絕對不夠」。
  - **高階提示詞門檻（留言 #50、#66、#73）**：觀眾指出 FPS 等示範背後的提示詞極度專業，「不是普通人寫得出來的」，高讚留言 #73 提醒勿誤以為一般訂閱用戶隨手一句話即可複現相同品質。
  - **Effort 分級實戰（留言 #80、#89）**：留言 #89 建議日常主力用 `low effort`、總領指揮才開 `medium`；留言 #80 則對比 `Opus 5.5 Medium`（70 分鐘完成修復）與 `Astra Ultra Fast`（跑 4 小時仍有遺留問題）。
  - **封號與史實／地理爭議（留言 #5、#21–23、#53、#76）**：大量留言討論中國區使用 Claude 易因網路環境／DNS 洩漏遭封號；另指出片中「改革開放小漁村」指深圳／珠海而非影片口誤的香港／澳門。
  - **外部連結狀況（留言 #41–42、#58、#95–96）**：資訊欄導流之 `freedidi.com` 曾有留言回報發生 `ERR_SSL_UNRECOGNIZED_NAME_ALERT` 連線錯誤，部分留言推測可能與 IPv6 AAAA 記錄設定有關，作者後續回覆已恢復；實際故障原因尚未獨立查證。

---

## 1. 評估結論與不另開工單理由

- **價值與邊界釐清**：
  - 影片展示了長時程自主編碼（單次運行 ~1 小時）與 3D WebGL / 程式化動畫（Code-as-Video）的個案成果；留言區另有使用者提出「`low` 日常執行／`medium` 總控」的個人使用建議（尚未在本環境實測驗證，依 [Anthropic 官方 Effort 指南](https://platform.claude.com/docs/en/build-with-claude/effort) 仍應依實際工作負載評測選擇，不將單一留言視為既有策略之驗證）。
  - 同時需留意三點限制：**網頁版同樣受限於訂閱配額上限**、**多位觀眾認為示範案例之提示詞門檻較高（提示詞複雜度對品質之量化影響尚未對照實測）**，以及**未附可復現基準來源的 1/10 成本宣稱（畫面數字約 1/8）不可直接採信**。
- **不另開工單理由**：Opus 5.5 的官方定價、`/claude-api prompt-audit`、effort 預設值與 Code-as-Video 實作模式已分別完整收錄於 [`2026-11-15-claude-opus-5-5-prompt-audit-and-api-migration.md`](./2026-11-15-claude-opus-5-5-prompt-audit-and-api-migration.md) 與 [`docs/code-as-video-creative-patterns.md`](../docs/code-as-video-creative-patterns.md)，本片無新增待辦工程項目，故採歸檔備查。

---

## 2. NiceKate AI Medium 檔實測整併（原 `2026-11-26-nicekate-opus-5-5-medium-effort-benchmark` 併入）

> 原獨立筆記（`2026-09-23` 發布，`20:24` Whisper 逐字稿 279 段 + `40` 則留言）已於 `2026-12-06` 整併至此並登記於 `reviews/removed.json`。

- **Effort 與官方定價／系統卡核對**：[Anthropic 官方公告](https://www.anthropic.com/claude-opus-5-5#coding) 估計 Opus 5.5 預設設定成本較 Opus 5 低 ~40%（輸入／輸出單價降 20%、快取讀降 60%），HAProxy C→Rust 內部測試 Opus 5.5 耗時 `9.5h`（Fable 5.1 為 `12h`）；[Anthropic 系統卡](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=176) 中 FrontierCode v1.1 Main 出現 `medium` 高於 `high` 的倒掛現象（Terminal-Bench 4.0 `xhigh` 與 `max` 差距在測量誤差內）。
- **Medium 檔六項實測表現**：(1) 《清明上河圖》可漫遊 3D 場景（Cursor `1h 4m`，人物穿模大幅減少）；(2) 魔尺工坊（Rubik's Snake 空間折疊動畫）；(3) IKEA 沙發 PDF 原件零件圖擷取互動指南（優於 Fable 5.1）；(4) **3D 建模弱項**：OpenSCAD 機械錶指針孔位錯位、Blender 抓娃娃機與沙發參考圖輪廓弧度顯著不如 GPT-6 Astra；(5) 純 JS 短片（留言稱配音由 Opus 5.5 產出，未附生成證明列【未查證】）；(6) 500 字三線交織中文短寫作。留言 #34 亦回報 Opus 5 跑 3 天未完之任務切至 Opus 5.5 約 3 小時完成；因缺同任務多檔位嚴格對照，Medium 為最佳甜區仍列待驗證假說。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 24 張畫面或圖片、162 則留言／平台顯示 162。
- 影響：與原文說法牴觸，正文已依此修正。
- 畫面（零度 約 6:55–7:04）：成本對比卡是第三方工具 Tesseract 的示範，金額為隨播放累加的計數動畫；抽看各時點（如 $15.66 對 $127.66）比例都約 1/8，旁白字幕則說約十分之一
- 畫面（零度 約7:08）：另有「Opus 5.5 + GPT 6 Astra <250$ 對 Nintendo $40M-80M」並排圖，屬混用兩模型的示範
- 畫面（零度開頭）：FPS 示範在 Claude 網頁版選 Opus 5.5 Medium、Manual，進度顯示已跑約 29 分鐘仍在寫與測 index.html
- 畫面（NiceKate）：價格表輸入 $4／輸出 $20／快取讀 $0.20／快取寫 $5（Opus 5 為 $5／$25／$0.50／$6.25），與筆記降幅相符
- 畫面（NiceKate）：並排比較標示的是 Opus 5.5 medium 對 Astra high，檔位不對等
