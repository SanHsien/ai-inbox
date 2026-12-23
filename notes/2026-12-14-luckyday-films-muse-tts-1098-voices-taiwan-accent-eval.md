---
id: "2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval"
title: "幸運日影像（@luckyday_films）《Muse 1,098 個內建配音（僅 6 個中文）與台灣口音替代方案》評估：/opt/hatch/bin/tts 分類選角與外部 TTS 邊界"
source_url: "https://www.threads.com/@luckyday_films/post/Dg1B5H6HCBn"
source_urls:
  - "https://www.threads.com/share/_zXfqh4EM"
  - "https://www.threads.com/@luckyday_films/post/Dg1B5H6HCBn"
  - "https://www.threads.com/@luckyday_films/post/Dg1B5h5HIOU"
  - "https://www.threads.com/@luckyday_films/post/Dg2WNnQkqgJ"
source_platform: "Threads (@luckyday_films)"
author: "幸運日影像 (@luckyday_films)"
analyzed_at: "2026-12-14"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 3
source_replies: 28
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 28 則／平台顯示 43，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-14 透過未登入瀏覽器完整讀取主貼文（Dg1B5H6HCBn，2026-12-12 08:35 +08:00，2 萬瀏覽、159 讚、40 回覆、274 分享）、作者續串（Dg1B5h5HIOU，21 讚）、作者釘選補充（Dg2WNnQkqgJ，12-12 20:52）與全部 3/3 張 UI 截圖（圖 2 下緣與圖 3 上下緣為原圖裁切）；受 Threads 登入牆阻擋深層回覆，僅擷取頂部 11 筆公開留言與作者回覆（無外部 GitHub 倉庫）。"
status: archived
cluster: 1
cluster_role: "Muse配音與台灣口音"
short_title: "Muse配音目錄與台灣口音"
tags:
  - muse-bot
  - meta-muse
  - tts
  - taiwan-mandarin
  - gemini-tts
  - fish-audio
  - threads
---

# 幸運日影像（@luckyday_films）《Muse 1,098 個內建配音（僅 6 個中文）與台灣口音替代方案》評估：/opt/hatch/bin/tts 分類選角與外部 TTS 邊界

- **來源串文**：[幸運日影像 Threads 主文（`Dg1B5H6HCBn`）](https://www.threads.com/@luckyday_films/post/Dg1B5H6HCBn)（短網址 `https://www.threads.com/share/_zXfqh4EM`，`2026-12-12 08:35 +08:00` 發表；`2 萬`瀏覽、`159` 讚、`40` 回覆、`274` 分享）＋[續串與 3 張截圖（`Dg1B5h5HIOU`）](https://www.threads.com/@luckyday_films/post/Dg1B5h5HIOU)＋[釘選更新（`Dg2WNnQkqgJ`）](https://www.threads.com/@luckyday_films/post/Dg2WNnQkqgJ)
- **分析日期**：`2026-12-14`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（解釋 Muse 中文口播怪腔成因並記錄外部 TTS 實測對比；無新開源倉庫，本機已有可控 `edge-tts`／語音管線與 [`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md) 第 9 節旁白規範，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md`](2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md)（台灣上線實測回報「Muse 中文口播與字幕表現不佳」）
  - [`notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md`](2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md)（[`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md) 第 9 節台灣華語旁白提示詞）

---

## 0. 原始資料盤點（`/opt/hatch/bin/tts` 機制、3 張截圖與 11 則可見回覆）

- **Muse 中文怪腔根因與 CLI 實碼線索（主文＋續串 Prompt）**：
  - 作者指出 Muse 生成影片時若未指定聲音，AI 會直接拿英文語音模型唸中文導致怪腔怪調；實測其內建 CLI 工具為 `/opt/hatch/bin/tts voices`（每次最多顯示 `50` 筆，須以 `--accent`、`--gender`、`--tone` 交叉切片列齊，中文語音須加 `--language zh` 與 `--search Chinese` 篩選）。
  - 為控管用量，建議先僅生成 `18` 個約 `5` 秒試聽（中文 `6` 個全列＋常用英文 `12` 個），並讓 Muse 自建手機不跑版的「配音目錄」網頁於對話內預覽。
- **3 張截圖盤點（`Dg1B5h5HIOU` 附圖）**：
  1. **總覽頁**：顯示合計 **`1,098`** 個聲音（女聲 `392`、男聲 `705`，合計 `1,097` 應含 `1` 個未標性別）、`15` 種語言分類、`6` 個中文聲音、`18` 個可試聽。
  2. **中文試聽卡片（截圖露出 4 張）**：`Brisk Skate`（女聲，唯一中文女聲・清亮輕快）、`Deliberate Pillar`（男聲・低沉沉穩）、`Chatty Bus`（男聲・明亮誠懇）、`Jittery Canoe`（男聲・低沉沙啞）。
  3. **語言分布（截圖可見部分）**：英文 `838`、法文 `46`、葡萄牙文 `44`、西班牙文 `44`、芬蘭文 `20`、韓文 `19`、德文 `18`、義大利文 `18`、印尼文 `17`、俄文 `8`、中文 `6` 等。
- **台灣口音替代方案與實測回饋（作者釘選＋留言區 `11/40` 則）**：
  - **缺台灣腔標籤**：`@hansonhschen` 實查目錄僅見 `6` 個中文音色（1 女 5 男）且無專屬「台灣口音」標籤；`@hongyi.lai.afp` 實測認為部分中文男聲偏京片子，反而是日語口音男聲唸中文較近台灣腔。
  - **方案 A｜串接 `Gemini 3.8 Flash TTS` API（作者 `12-12 20:52` 釘選更新，轉述 `@tmparz` 做法）**：實測可產出自然台灣口音；免費用戶每日上限 `10` 次，建議將 `1` 分鐘內台詞一次錄完後交由 Muse 裁切片段。
  - **方案 B｜串接 `Fish Audio S3 Pro`（`@hongyi.lai.afp` 實測）**：使用 `s3-pro-free` API 生成 `4` 支試聽實計 `$0` 美元，內有標示台灣華語的男女聲且接地氣，惟所選音色**商業授權狀態尚未確認**；另指出日語音色唸中文在對話前奏／間奏反而呈現自然外國人口音特色。
  - **方案 C｜微軟台灣腔（`@desring` 建議）**：直接採用 Microsoft 台灣國語語音（對應本機既有的 `edge-tts` / Azure 路線）。

---

## 1. 工程啟發與歸檔決議

1. **補齊 Muse 中文口播異常的底層原因**：與 [`2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md`](2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md) 互相印證——問題出在內建 `1,098` 音色中英文佔 `838` 個、中文僅 `6` 個且無台灣腔標籤，未強制 `--language zh` 與指定音色時即易誤用英文聲線；同時再次確認**自建只讀試聽網頁時「分批限定 18 個試聽樣本」**是有效的費用／額度防護 Prompt 模式。
2. **商用授權與 API 金鑰安全邊界**：
   - `@na.nami3943` 詢問「可以商用嗎」，作者回覆「可以問看看 muse 他會幫你分析」**不能作為法律授權保證**；尤其 Fish Audio 社群音色授權各異（留言者亦自行註明授權未確認），使用前必須核對原始音色與服務條款。
   - 若將外部付費 TTS API Key 交給閉源雲端 Muse 代呼叫，仍須承擔金鑰駐留雲端環境的風險；本機專案持續優先採用本機可控的 `edge-tts`（微軟台灣腔）或官方環境下受控調用的 Gemini TTS／本機模型，維持 `archived` 存檔。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 28 則／平台顯示 43，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- 作者 @luckyday_films 回覆 @pingping：可指定中文女聲並把語言指定為台灣中文（zh-TW）
- 作者 @luckyday_films 回覆 @hansonhschen：中文女聲只有一個，且試起來好像也不是標準台灣口音
- @hongyi.lai.afp 列出較接近台灣腔的日語口音女聲（Affirming Bookmark、Earnest Inkwell、Contented Charm、Quizzical Parasol），搭配 --language zh 使用
- 以上留言內容為個人說法，未另行查證。
