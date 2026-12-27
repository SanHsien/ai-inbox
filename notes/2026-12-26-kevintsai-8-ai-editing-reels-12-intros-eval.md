---
id: "2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval"
title: "凱文大叔 8 則 AI 剪輯 Reels 彙整：轉場紀律、12 種程式化片頭原理與 25 種 VFX 預覽（含待辦 T-20261226-02）"
source_url: "https://www.facebook.com/reel/2320346922151225"
source_urls:
  - "https://www.facebook.com/reel/2320346922151225"
  - "https://www.facebook.com/reel/3176220119238352"
  - "https://www.facebook.com/reel/2659732854523324"
  - "https://www.facebook.com/reel/1638920984151188"
  - "https://www.facebook.com/reel/1205695878571232"
  - "https://www.facebook.com/reel/1737484931337517"
  - "https://www.facebook.com/reel/1643947130302931"
  - "https://www.facebook.com/reel/1222869353746707"
  - "https://youtu.be/dySF-Yj1Gpo"
source_platform: "Facebook Reels / YouTube (凱文大叔教你寫程式)"
author: "凱文大叔教你寫程式 (@kevintsai1202)"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_by: "codex/gpt-6.2-sol@01a2b5d1-396a-7cc2-a833-2c2b7e50770c"
revised_at: "2026-12-27"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 2
source_replies: 3
source_review_note: "2026-12-26 透過已登入瀏覽器逐則讀取全部 8 則 Reels 展開文案、畫面標題與留言區（共讀 3 則作者留言：Reel 1、6、7；Reel 8 徽章顯示 1 但抽屜顯示尚無留言；其餘為 0）；以 yt-dlp 擷取 8 則中繼資料（發布日、片長、觀看數）與伴隨 YouTube 片 dySF-Yj1Gpo 完整說明欄（12m20s，未觀看該片正片與置頂留言）。以 tools/video_transcript.py（CUDA small）轉寫 Reel 3–8 音訊核對無額外隱藏技巧（Reel 1–2 為純配樂無人聲，另以 ffmpeg 抽格產出 2 張接觸表逐項檢視畫面）。"
status: done
cluster: 2
cluster_role: "AI剪輯12片頭庫"
short_title: "凱文大叔8則剪輯Reels技巧"
tags:
  - video-editing
  - remotion
  - code-as-video
  - transitions
  - intro-animation
  - motion-graphics
  - facebook-reels
---

# 凱文大叔 8 則 AI 剪輯 Reels 彙整：轉場紀律、12 種程式化片頭與 25 種 VFX 預覽

- **來源作者**：`凱文大叔教你寫程式`（Profile ID `61564137718583`；全數屬 `AI Cut Movie` / `aicut.mov` 課程預熱系列）
- **伴隨完整教學**：[YouTube `dySF-Yj1Gpo`《Claude Code 做片頭動畫：12 種電影感特效，原理和提示詞一次看｜Remotion 教學》](https://youtu.be/dySF-Yj1Gpo)（`2026-12-05`、`12:20`、`540` 觀看；說明欄已含 12 種原理與精簡提示詞；片尾含 FlixSeek 推廣連結，不採納）
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（整合為單一筆記並立任務 `T-20261226-02`，將通用技法沉澱進 [`docs/code-as-video-creative-patterns.md`](../docs/code-as-video-creative-patterns.md)）
- **相關交叉參照**：
  - [`docs/code-as-video-creative-patterns.md`](../docs/code-as-video-creative-patterns.md)（本 repo 既有 Code-as-Video 分鏡與 `HyperFrames` vs `Remotion` 實測手冊）
  - [`notes/2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md`](2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md)（同作者 `aicut.mov/advisor/` 原始碼分析與 `T-20261226-01`）
  - [`notes/2026-12-26-kevintsai-immersive-web-skills-eval.md`](2026-12-26-kevintsai-immersive-web-skills-eval.md)（同作者 `MIT` 捲動敘事技能包）

---

## 0. 八則 Reels 盤點總表（`yt-dlp` 中繼資料＋留言＋音訊核對）

| # | Reel ID / 發布日 | 片長 / 觀看 | 畫面系列標籤 | 核心主題 | 音訊／留言狀態 |
| --- | --- | --- | --- | --- | --- |
| 1 | [`2320346922151225`](https://www.facebook.com/reel/2320346922151225)（`2026-12-05`） | `48.4s` / `203` | `01`–`12` 片頭總覽 | 12 種 Remotion 電影感片頭預覽 | 純配樂；接觸表已確認 `01`–`12` 全部標題；留言 `1/1`（附 `dySF-Yj1Gpo`） |
| 2 | [`3176220119238352`](https://www.facebook.com/reel/3176220119238352)（`2026-12-07`） | `28.0s` / `104` | `25` 種 VFX 預覽 | AI 上網整理並實作 25 種常用特效 | 純配樂；接觸表可見 `C03`、`SAM`、`Depth Anything V2` 等；留言 `0/0` |
| 3 | [`2659732854523324`](https://www.facebook.com/reel/2659732854523324)（`2026-12-16`） | `30.0s` / `101` | `Day 06` | 清單式教學「同方向推移」轉場 | 口述與文案一致（`0.3–0.8s`）；留言 `0/0` |
| 4 | [`1638920984151188`](https://www.facebook.com/reel/1638920984151188)（`2026-12-17`） | `30.0s` / `98` | `Day 07` | `TR09` 甩鏡轉場（加方向模糊） | 口述與文案一致（`0.3–0.8s`）；留言 `0/0` |
| 5 | [`1205695878571232`](https://www.facebook.com/reel/1205695878571232)（`2026-12-18`） | `30.0s` / `118` | `Day 08` | `E01` 漫威式高速翻頁品牌片頭 | 口述與文案一致（`20–30` 張同主題圖）；留言 `0/0` |
| 6 | [`1737484931337517`](https://www.facebook.com/reel/1737484931337517)（`2026-12-19`） | `30.0s` / `67` | `Day 09` | 轉場收斂紀律：`1` 主＋最多 `1` 強調 | 口述與文案一致；留言 `1/1`（問卷導流） |
| 7 | [`1643947130302931`](https://www.facebook.com/reel/1643947130302931)（`2026-12-21`） | `30.0s` / `101` | `Day 11` | `E04` 3D 動力學排版矩陣（知識型） | 口述與文案一致；留言 `1/1`（問卷導流） |
| 8 | [`1222869353746707`](https://www.facebook.com/reel/1222869353746707)（`2026-12-23`） | `30.0s` / `68` | `Day 13` | `E06` 光稜色散條紋展開（科技頻道） | 口述與文案一致；徽章 `1` 但抽屜顯示 `尚無留言` |

---

## 1. 轉場與剪輯紀律（Reels 3、4、6）

1. **轉場數量上限（Day 09）**：整支影片固定 **`1` 種主轉場＋最多 `1` 種強調轉場**。一般接點全用主轉場，段落切換或重點揭露才動用強調轉場，避免觀眾反覆重新適應視覺語言。
2. **清單式教學推移轉場（Day 06）**：下一點從同一方向推入、上一點順勢推出；**方向全程一致**（忌忽左忽右）、**僅用於段落切換**，長度控制在 **`0.3–0.8` 秒**。
3. **快節奏換場甩鏡（Day 07 · `TR09`）**：鏡頭沿同方向高速甩出與甩入，**必加方向模糊**（否則僅像跳剪）；長度同樣壓在 **`0.3–0.8` 秒**。

---

## 2. 12 種程式化電影感片頭速查表（Reel 1／5／7／8＋`dySF-Yj1Gpo` 說明欄）

**共通前置條件與骨架提示（來自 `dySF-Yj1Gpo`）**：`Node.js 18+`＋`Remotion`（`#02`、`#11` 另需 Python `opencv-python`、`numpy`、`Pillow`；中文可用 `Noto Sans TC`）。骨架規格：`1920×1080`、`30fps`、`180` 幀（`6` 秒）、素材置 `public/` 用 `staticFile()`、動畫一律用 `interpolate`/`spring` 緩動（禁等速）、**交付前先用 `npx remotion still` 抽第 `30`、`90`、`170` 幀目視驗收再渲染 MP4**。

| 編號 | 片頭名稱 | 素材需求 | 關鍵實作原理／防翻車要點 |
| --- | --- | --- | --- |
| **`E01`**（Reel 5） | 漫威式高速翻頁 | `20–30` 張同主題 `16:9` 圖＋一行標題 | 每頁從 `2` 幀漸慢至 `8` 幀、以上緣為軸翻下留殘影、鏡頭後拉，最後以標題遮罩收斂進金屬字並掃高光；忌混雜無關雜圖 |
| **`02`** | 2.5D 多圖層視差推進 | `1` 張主體清楚劇照 | 先以 Python 去背並補背景（inpaint），拆前中後三層以不同推進倍率做視差，焦點由背景拉向前景 |
| **`03`** | 衝刺縮放穿字 | 含封閉空洞字母（如 `O`）標題＋首幕影片 | 縮放錨點精準對齊 `O` 圓心，倍率 `1× → 60×`，極速幀疊放射模糊與紅藍色散 |
| **`E04`**（Reel 7） | 3D 動力學排版矩陣 | `3–6` 個核心關鍵詞 | 排在立體大畫布上（部分旋轉 `90°`），鏡頭以彈簧曲線逐詞跳焦，失焦詞變暗模糊；**只留會講的關鍵字、轉速必須看得清** |
| **`05`** | 雙重曝光水墨暈染 | 人物去背 PNG＋`2` 段流動感影片 | 人物輪廓為遮罩嵌入影片，雜訊＋放射漸層隨門檻下降從中心暈開 |
| **`E06`**（Reel 8） | 光稜色散條紋展開 | 僅需短標題 | 文字逐欄取樣拉長成彩色光帶、加法混色發光，最後收束回字高轉白；**標題越短越清楚、背景壓暗、展開方向與進場一致** |
| **`07`** | 膠片灼燒漏光 | `3–5` 段短片 | 剪接點蓋橘紅漏光、高光紅暈、每幀微抖與顆粒，外框加齒孔與日期 |
| **`08`** | 像素拉伸與 RGB 故障 | 背景影片＋標題 | 拆開 RGB 錯位、帶狀撕裂、像素拉長三項，**僅限 `3` 個爆發點**出現 |
| **`09`** | 粒子流體聚散成形 | 標題或單色 Logo | **不做即時物理運算**，先於字形取約 `1 萬` 個目標點，再倒推各粒子軌跡 |
| **`10`** | 3D 地圖霓虹飛線 | 地圖＋`2–4` 地點 | 俯視透視＋貝茲曲線分段繪製，雙層線（粗模糊＋細高亮）營造霓虹，鏡頭跟隨線頭並到站彈標籤 |
| **`11`** | 液態玻璃折射標題 | 粗體標題＋高彩背景影片 | 以 Python 預先算出文字位移貼圖（displacement map）折射背景，紅藍分離位移形成邊緣色散 |
| **`12`** | 懸疑調查紅線連集 | `3–6` 張照片＋短句＋標題 | 拍立得／剪報沿之字形排在軟木板，紅線帶自然下垂弧度，線頭抵達時證據才落下 |

---

## 3. Reel 2 接觸表可見之 VFX 特效樣本（部分預覽）

Reel 2（`28.0s`）宣稱整理了 `25` 種常用特效（「以前半天做 `1` 個，現在半天弄 `25` 個，不過電腦也撐不住了」——顯示多特效並行渲染對本機 CPU/GPU 負擔沉重，屬【單一來源自述】）。由接觸表 `r2_sheet.jpg` 實際可辨識出約 10 類畫面樣本（其餘未列出名目）：
- `SAM` 主體去背／物件追蹤、`C03` 平面追蹤螢幕置換（`PLANAR TRACK`）、`Depth Anything V2` 深度圖 2.5D 視差、3D 手機殼展示、音訊頻譜律動條、OCR 自動對齊論文／文件螢光標記、動態排行長條圖（bar chart race）、`TPE → TYO` 3D 飛線地圖、`85% ↑` KPI 跳數與圓環倒數計時。

---

## 4. 授權與技術查證備忘

- **Remotion 授權（`remotion.dev/license` 查核）**：個人、非營利組織及員工數最多 **`3` 人**的營利組織，可免費用 Remotion 製作影片與圖片，含商業用途。仍在評估且尚未商用者也符合免費資格。其餘須取得付費 Company License。見 [Remotion 授權原文](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)。若搭配開源無商業人數限制需求，可對應改寫至 [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)（`Apache-2.0`）或原生 HTML5 Canvas＋FFmpeg（參考 [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)）。
- **行銷與授權界線**：8 則 Reels 屬課程導流素材，不複製其課程版型或付費講義；此處提煉之轉場節奏、方向模糊、粒子倒推軌跡與 `30/90/170` 幀靜幀抽檢皆屬通用動態設計原理，可在手冊內自行整理並明確標註靈感出處。

---

## 5. 拆解待辦事項（Action Items）

- [x] **`T-20261226-02`**｜**[優先級：低]** 將轉場紀律（`1` 主＋`1` 強調、`0.3–0.8s` 推移／甩鏡）、`12` 種程式化片頭原理表與 `30/90/170` 幀抽檢規則整合入 `docs/code-as-video-creative-patterns.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\code-as-video-creative-patterns.md`（可於 `T-20261226-01` 之後或獨立執行）
  - **具體做法**：
    1. 新增「轉場收斂紀律與常用參數」小節（`1` 主轉場＋最多 `1` 強調轉場、方向一致、`0.3–0.8s`、甩鏡必配方向模糊），並致謝凱文大叔，按技法引用 [Day 09 轉場紀律](https://www.facebook.com/reel/1737484931337517)、[Day 06 同方向推移](https://www.facebook.com/reel/2659732854523324) 與 [Day 07 甩鏡](https://www.facebook.com/reel/1638920984151188)。
    2. 收錄 `12` 種程式化片頭原理速查表（`E01`–`E12`：素材需求、非物理倒推／位移貼圖／遮罩等通用技法）與 `30/90/170` 關鍵幀抽檢前置規定；引用第 4 節的 Remotion 免費商用資格，註明適用於營利組織的門檻為最多 `3` 名員工，並列 `HyperFrames`（`Apache-2.0`）為替代方案。見 [Remotion 授權原文](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)。
    3. 視需要補記 1–2 項可直接對照 `r2_sheet.jpg` 查證之 VFX 類別（平面追蹤螢幕置換、`Depth Anything V2` 視差、OCR 文件高亮），避免把未核對的 25 項寫滿。
    4. 順手將本庫既有相關創作／動效／分鏡／配樂封存筆記收斂成一節「延伸詞彙與工作流速查索引」（含 [`2026-11-08-darkthread-kittenjam-motion-library-frontend-animation-prompts.md`](2026-11-08-darkthread-kittenjam-motion-library-frontend-animation-prompts.md)、[`2026-11-15-keyframe-grid-sheet-dance-video-prompt.md`](2026-11-15-keyframe-grid-sheet-dance-video-prompt.md)、[`2026-11-15-runway-mcp-collage-motion-graphics-prompt.md`](2026-11-15-runway-mcp-collage-motion-graphics-prompt.md)、[`2026-11-19-eason13419-codex-ace-step-1-5-local-music.md`](2026-11-19-eason13419-codex-ace-step-1-5-local-music.md)、[`2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md`](2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md)、[`2026-12-05-cz88422-368-motion-prompt-wall-eval.md`](2026-12-05-cz88422-368-motion-prompt-wall-eval.md)、[`2026-12-19-kopp-7-ai-hero-section-patterns-eval.md`](2026-12-19-kopp-7-ai-hero-section-patterns-eval.md)、[`2026-12-21-whybuythis01-muse-human-presence-skill-eval.md`](2026-12-21-whybuythis01-muse-human-presence-skill-eval.md) 之 Minimal Delta 因果表演鏈與 [`2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md`](2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md) 九宮格分鏡母模板），並標註可對應至 `SanHsien/code-as-video-studio`、`SanHsien/video-spec-builder` 與 `SanHsien/AI-drama-pound` 之延伸落點。
  - **驗收標準（DoD）**：`docs/code-as-video-creative-patterns.md` 完成增補、引用路徑與授權說明正確，且 `python tools/verify_inbox.py` 與 `python tools/build_index.py --check` 皆 `[PASS]`。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：docs/code-as-video-creative-patterns.md §6（3a7864b 新增，87046c4 補齊凱文大叔 Reels／YouTube 一手出處與 Remotion 員工數授權條款），涵蓋轉場紀律、12 種片頭原理、30/90/170 幀抽檢、已查證 VFX 樣本與 9 篇延伸封存筆記索引。
