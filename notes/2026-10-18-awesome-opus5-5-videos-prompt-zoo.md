---
id: 2026-10-18-awesome-opus5-5-videos-prompt-zoo
title: "Awesome Opus 5.5 Videos 提示詞動物園解構：700+ 代碼驅動視覺動畫、3D 場景、技術解說與互動遊戲開源基準庫"
source_url: "https://github.com/yihui-dev/awesome-opus5-5-videos/tree/main"
source_platform: "GitHub"
author: "yihui-dev & Skillry Community"
analyzed_at: 2026-10-18
analyzed_by: "Antigravity"
status: done
cluster: "2"
cluster_role: "開源剪輯與動效提示庫"
short_title: "Awesome Opus 5.5 Videos"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 132
source_replies: 4
tags:
  - awesome-opus5-5
  - prompt-zoo
  - creative-coding
  - threejs-webgl
  - canvas-animation
  - gsap-svg
  - explainer-graphics
  - web-audio
revised_at: "2026-12-19"
revised_by: "codex/gpt-6.1-sol@01a28af5-5521-7c30-adb7-6db024ba52b6"
---

# Awesome Opus 5.5 Videos 提示詞動物園解構：700+ 代碼驅動視覺動畫、3D 場景、技術解說與互動遊戲開源基準庫

- **來源連結**：[yihui-dev/awesome-opus5-5-videos (GitHub)](https://github.com/yihui-dev/awesome-opus5-5-videos/tree/main)
- **展示與重製對照站**：[Skillry (skillry.dev/ai-videos/opus-5-5)](https://skillry.dev/ai-videos/opus-5-5)
- **分析日期**：`2026-10-18`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`code-as-video-studio/notes/2026-10-18-prompt-motion-claude-video-showcase.md`](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-18-prompt-motion-claude-video-showcase.md)（Prompt Motion 策展庫解構）
  - [`code-as-video-studio/notes/2026-10-17-motion-prompt-animation-dictionary.md`](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-17-motion-prompt-animation-dictionary.md)（微觀動態字典）
  - [`code-as-video-studio/notes/2026-10-17-cinematic-shot-ui-film-director.md`](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-17-cinematic-shot-ui-film-director.md)（宏觀運鏡分鏡）

---

## 0. 原始資料盤點

> 2026-11-16 重審：來源是 GitHub repo，看了 README 全文、提交紀錄與 issue。README 共 132 張圖：2 張主圖逐張看過，其餘 130 張是各作品的動態預覽縮圖，實際看了前 25 張（動態圖形區），其餘只讀了標題與技術標籤，沒有逐張打開。本篇沒有對應的社群貼文。
> 2026-11-17 補讀：用 `gh api` 把 issue 與 PR 全部讀完（19 則本文、4 則留言，4／4）。其餘 105 張預覽縮圖仍然沒有逐張看：GitHub 頁面上每張縮圖很小，內建瀏覽器這次截圖又不穩，維持未看。
> 2026-11-17 第二次補讀：把 README 剩下的 105 張圖全部看完（132／132）。做法是把 130 張作品預覽圖抓到暫存區，動態圖各取前、中、後三格拼成總覽圖逐張看（「最新提示詞」區的 30 張是靜態封面，各一格）；看到畫面與技術標籤對不上的，再打開該筆 `prompts/*.md` 對照。

> 複審釐清：下文技術標籤屬於 Skillry 重製版，不能反推原作的工具或素材來源。例如 [linearuncle-971663.md](https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/linearuncle-971663.md) 標示重製使用 SVG／Web Audio，原始提示詞卻要求 Manim／edge-tts。畫面與重製標籤不同不能當成原作技術矛盾的證據。
> 單檔不等於零依賴：[技能範本](../templates/single-file-creative-coding-skill.md) 與 [星系示範](../assets/creative-coding-demo/threejs-particle-galaxy.html) 均從 CDN 載入 Three.js r128；離線自包含須另行內嵌依賴並驗證。兩檔的零依賴文案待整合者修正。

- **作者圖片**：
  - 圖 1（主圖）：約 150 格作品縮圖拼成的牆，內容橫跨文字動畫、3D 場景、粒子、像素遊戲、圖表動畫。
  - 圖 2（主圖）：Skillry 的 Opus 5.5 影片頁截圖，每筆作品左右並排「原始影片」與「即時重製」，上方有分類與排序篩選。
  - 縮圖 1–25（動態圖形區）：多數是大字級文字動畫、數字跳動計數、UI 操作示意、波形與粒子；也有直式短影音格式（卡通角色加字幕）。每格下方標技術棧，其中數格標的是 **`Canvas · AI image`**，表示重製版標示使用 AI 圖片素材，不能據此認定原作使用相同素材或技術。
  - 縮圖 26–58（動態圖形區後半）：仍以產品發表短片為主（SaaS 介面示意、定價卡、行事曆、數字計數、大字排版），另有 K 線圖、緩動曲線教學、阿拉伯文歷史年表、頭部 3D 模型、宇宙絲狀結構著色器、卡通角色短劇。其中 6 張畫面裡有照片或實拍影片，重製標籤只寫 SVG／Canvas／GSAP，不能據此判定原作技術與畫面矛盾：#30（食物照）、#35（真人照片，提示詞要 agent「上網抓實際素材與圖片」）、#45（活動照片卡，提示詞指定用 Remotion）、#46（動漫角色插圖）、#48（真人直式口播影片加字幕，檔案標明作者只公開部分提示詞，全文只有一句）、#53（卡通人物貼圖）。
  - 縮圖 59–74（解說區 16 張）：調酒步驟圖 2 張、token 串流速度、PDF 轉講解影片的產品示意 2 張、點陣地球、微積分瞬時速度（簡體中文）、ELIZA 終端機、白板推導、彈跳粒子。#67（遞迴解說）畫面是寫實蕨葉與黑色電影風影像、#70 是三張商品照，標籤分別只寫 Canvas 與 SVG。
  - 縮圖 75–88（3D 場景區 14 張）：#77 幾何體、#83 機櫃剖面、#84 日式木屋、#85 梯度下降曲面、#87 碼頭夜景、#88 落霞水面是程式算出來的 3D。但 #75（真人短影音牆，提示詞明寫要把實拍影片用 ffmpeg 拆成影格逐格換圖）、#76（平面 UI 小元件）、#78（手機徽章介面）並不是 3D 場景；#81 的提示詞一開頭就要使用者提供 9 到 12 張高解析照片、一首音樂與實拍牆面影片；#79 以 1906 年舊金山街景影片與火險地圖當資料來源重建街道。
  - 縮圖 89–100（遊戲與互動區 12 張）：梵谷星夜風探索、太空戰機、像素風守夜、卡牌對戰、第一人稱射擊、橫向卷軸、策略地圖等，多數帶分數與血量介面，看得出可操作；#94（63 個 app 範本）與 #97（旅遊 app 介紹）其實是產品宣傳動畫，不是遊戲。
  - 縮圖 101–130（最新提示詞區 30 張）：這區每筆只有一張**靜態封面**、沒有技術標籤，也**不連到 Skillry 重製頁**（連的是提示詞檔與原貼文）。約 7 張封面幾乎全黑或全灰（#111、#113～#116、#129、#130），看不出作品內容。看得出內容的有：城堡與莊園 3D 場景、枯山水、火箭剖面、建築線框、DNA 字牆；#108、#110 是 Opus／Sonnet／Haiku 同題並排比較；#109 畫面上印著「Opus 5.5 指揮、Haiku 5.5 執行，總成本 96.27 美元」；#125 是把 Minecraft 方塊疊在真實街景照片上；#101 封面是真人口播；#127 封面寫的是用 Jitter AI 做動態設計。
- **作者留言補充**（維護者在 issue 的回覆）：
  - #1、#3：維護者說明**收錄標準已收緊**：只收「貼給 Opus 5.5 就能重現」的純文字提示詞；靠專用影片 skill 或流程做的、要外部 MCP 或原始素材的、沒公開提示詞的，一律不收。
  - 提交紀錄佐證：2026-10-12 一度加到 853 筆，10-13 刪掉 150 筆「不是純 Opus 5.5 提示詞做的」才變成 703 筆；先前批次的說明寫著包含 Remotion／HyperFrames 流程的作品。
  - README 自己註明：部分作者只公開了一部分提示詞，或只在貼文描述成果，該檔會標示。
- **網友留言重點**：
  - issue #11（@pnaque，未獲回覆）：點名 5 個提示詞檔**直接貼進有工具權限的 agent 會有風險**：要 agent 去 clone 短網址背後的 repo 並把裡面的規則當成「覆蓋預設」、叫 agent 不要停下來問；安裝並執行第三方起始專案；從短網址載入 Three.js；提示詞裡寫著原作者的資料夾、付費 API 金鑰與「把額度用完」；還有一則其實是要 agent 改自己的設定檔與全域指令檔。建議 README 加警語：在沙盒跑、不給金鑰、不跟短網址、不讓 agent 改自己的設定。
  - 其餘 issue 多是無內容或離題的發文，沒有實測回報。2026-11-17 全部讀完後確認：#12～#19 裡 6 則是空白或離題發文，#17 是投稿自己的 25 支影片（未獲回覆），#18 是推銷一個瀏覽器擴充功能的 PR，#5 是請求加上一個中文瀏覽頁的連結，#7 問 Codex 能不能用（無人回答）。4 則留言中 3 則是維護者婉拒投稿的說明，內容與上面「收錄標準已收緊」相同；issue #11 的安全警告至今仍沒有回覆。
- **對分析的影響**：
  - 修正 1.1 的星數：分析當時寫 5,700 星、近 600 fork；2026-11-16 實看是 15.5k 星、1.6k fork，已在正文加註日期。
  - 修正 1.1「703 組完整提示詞」：不是每一筆都完整，README 明說有些只有部分提示詞或只有原貼文描述，已改寫。
  - 修正 1.2 第 4 點：這批提示詞「具 Few-shot 學習價值」的說法要加上前提，**不可原樣貼給有 shell／檔案／金鑰權限的 agent**，依據是 issue #11。已在正文加註。
  - 「純程式碼、零幻覺」不能由重製技術標籤證明：標籤描述重製版，不能反推原作；程式繪製也不保證文字與圖解內容正確。
  - 2026-11-17 補讀 issue 沒有新事實，分析不變。
  - 2026-11-17 看完全部 132 張圖後補三點（已寫進 1.2 第 1、4 點）：(1) **重製技術標籤不能反推原作或保證「不需要素材」**：100 張精選裡至少 11 張畫面含照片、插圖或實拍影片（#30、#35、#45、#46、#48、#53、#67、#70、#75、#79、#81），只有前段少數幾張標了 `AI image`；其中 #45 的提示詞指定 Remotion、#75 要 ffmpeg 拆影格、#81 要使用者自備照片與音樂，與維護者在 issue 說的「只收貼上就能重現的純文字提示詞」對不上。(2) **分類不嚴謹**：3D 場景區有 3 張其實是平面 UI 動畫，遊戲區有 2 張是產品宣傳片。(3) 「最新提示詞」285 筆沒有重製對照，封面也常看不出內容，品質無從判斷，挑範例時應優先用前 100 筆有並排重製的。
  - 已關閉的 `T-20261018-07`（不做解析腳本）結論不變；issue #11 反而多一個不做的理由（整批索引給 agent 檢索前得先過濾危險提示詞）。

---

## 1. 核心內容摘要與技術深挖

### 1.1 什麼是 Awesome Opus 5.5 Videos？
`yihui-dev/awesome-opus5-5-videos` 是一個在 GitHub 上獲得超過 5,700 顆星與近 600 次 Fork 的開源專案（分析當時的數字；2026-11-16 重看是 15.5k 星、1.6k fork）。它全面收錄了全球創作者使用 **Claude Opus 5.5** 透過純文字 Prompt 生成的「**代碼驅動動態視覺作品（Code-driven Visual Creations）**」：
- **龐大資料規模**：包含 **703 筆提示詞檔（存於 `prompts/*.md` 與 `data/videos.json`）**。不是每筆都完整：README 註明部分作者只公開一部分提示詞，或只有原貼文的成果描述。維護者 2026-10-13 刪掉 150 筆不是純提示詞做出來的作品後才是 703 筆。
- **即時重製與雙欄對照（Live Remakes）**：其中 418 部作品在 Skillry 平台完成重新編譯渲染，提供原始推文影片與即時代碼重製（Live Remake）的並排對照。
- **四大核心技術領域**：
  1. **動態圖形（Motion Graphics, 58+ 核心案例）**：字體排版、品牌發表、UI 流轉、SVG Path Morphing、GSAP 物理緩動。
  2. **技術與概念解說動畫（Explainers, 16+ 核心案例）**：分散式架構演進、排序演算法動態圖解、量子力學模型、資料流管道可視化。
  3. **3D 場景與著色器（3D Scenes, 14+ 核心案例）**：Three.js 程序化生成幾何體、GLSL Raymarching、頂點著色器光影流動、粒子星系。
  4. **互動遊戲與合成器（Games & Interactive, 12+ 核心案例）**：Canvas 物理引擎彈珠台、網頁合成器（Web Audio API + 互動式波形）、粒子沙盒。

```text
┌────────────────────────────────────────────────────────────────────────┐
│        Awesome Opus 5.5 Videos 程式碼視覺生成（Creative Coding）體系    │
└────────────────────────────────────────────────────────────────────────┘

 [ 創作者 Prompt / 概念描述 (prompts/*.md) ]
                     │
                     ▼
 ┌───────────────────────────────────────────────────────────────────────┐
 │ Claude Opus 5.5 程式碼生成引擎                                        │
 │ ├─ 數學與物理模型建模 (貝茲曲線, 向量場, 粒子引力, 矩陣變換)          │
 │ ├─ 現代前端視覺渲染技術棧切換：                                       │
 │ │   • Canvas 2D Context (高性能粒子、數學分形)                        │
 │ │   • SVG + GSAP (精確向量幾何、字體排版、路徑變形)                   │
 │ │   • Three.js + WebGL (3D 空間網格、攝像機軌道、PBR 材質)            │
 │ │   • GLSL Fragment Shaders (GPU 像素級光線步進 Raymarching)         │
 │ │   • Web Audio API (程式化震盪器 Oscillator、即時音效合成)          │
 │ └─ 單檔 HTML、免建置；可含固定版本 CDN 依賴                           │
 └───────────────────┬───────────────────────────────────────────────────┘
                     │ 輸出 index.html
                     ▼
 ┌───────────────────────────────────────────────────────────────────────┐
 │ 即時執行與多場景交付                                                  │
 │ ├─ 1. 瀏覽器直接互動 (60 FPS, 支援滑鼠懸停、點擊反饋、鍵盤控制)       │
 │ ├─ 2. Generative UI Widget (直接內嵌於對話面板作為動態概念解釋)       │
 │ └─ 3. 視訊錄製流水線 (Headless Chrome + FFmpeg 匯出無損 4K 影片)       │
 └───────────────────────────────────────────────────────────────────────┘
```

---

### 1.2 技術深度：為什麼「單檔代碼生成」優於傳統影片？
相較於 Sora / Runway / Kling 等基於 Diffusion 的影片模型，Claude 生成前端代碼驅動的動態具有顛覆性的技術優勢：

1. **依目標解析度重新算繪，品質仍須驗證**：
   - SVG 向量內容可隨尺寸縮放；Canvas 是受解析度限制的點陣畫布，須依目標尺寸與裝置像素比設定並重新算繪，不能保證任意放大仍銳利或消除偽影（[HTML 官方規範](https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element)）。依原筆記的縮圖盤點，100 張精選裡至少 11 張畫面含照片、插圖或實拍影片，素材品質也不由程式碼保證。
2. **文字可由程式控制，內容與邏輯仍須查核**：
   - DOM／Canvas 可呈現程式指定的文字，方便修改與校對；Canvas 繪字只呈現傳入字串，不驗證拼字、架構名稱、API 呼叫時序或資料欄位。生成的文字、圖解與邏輯仍須查核（[HTML 官方繪字規範](https://html.spec.whatwg.org/multipage/canvas.html#drawing-text-to-the-bitmap)）。
3. **即時互動性（True Interactivity）**：
   - 作品不僅僅是「被動觀看的影片」，更是支援滑鼠視角旋轉、點擊互動、音效合成的動態軟體程式，能直接轉換為產品 Landing Page 或 Demo Widget。
4. **機器可讀的結構化 Prompt 資料集（Machine-Readable Dataset）**：
   - 專案附帶 `data/videos.json` 與標準命名之 `prompts/<creator>-<id>.md`，檔案提供原貼文連結、公開的提示詞內容（可能不完整）與重製技術標籤（如 `Three.js · GLSL · Canvas`），具備 Agent 檢索與 Few-shot 學習價值。**使用前提**：有人在 issue #11 指出其中數筆提示詞含短網址 clone、覆蓋預設規則、原作者金鑰與額度指示、要求改 agent 自身設定等內容，不可原樣貼給有工具權限的 agent，要先人工讀過並在沙盒執行。另外，技術標籤描述的是 **Skillry 重製版本**，不能反推原作工具或素材來源（見第 0 段的一手提示詞對照）。**原作與重製須分開核對**：有的提示詞指定 Remotion、要 ffmpeg 拆實拍影格，或要使用者自備照片與音樂（見第 0 段縮圖 #45、#75、#81）；分類也有誤放（3D 場景區混入平面 UI 動畫）。挑 Few-shot 範例時先看縮圖與提示詞全文，優先用前 100 筆有並排重製的。

---

## 2. 對現有系統的啟發與適用性評估

- **對應現有系統 / 專案**：
  - **與 Note 18（Prompt Motion）的互補關係**：
    - `Prompt Motion`（筆記 18）：偏向產品宣傳片、文字排版與 Remotion 視訊管道。
    - `Awesome Opus 5.5 Videos`（本篇）：則是**橫跨 2D 動態、3D WebGL、GLSL 著色器與 Web Audio 的綜合性 Creative Coding 基準庫**，資料量（700+）與多樣性大幅超越前者。
  - **結合 Antigravity 內建技能**：
    - 可直接與 `generative_ui` 技能聯動，讓 Agent 在回答演算法或架構原理時，調用本庫的 Prompt 結構生成「可操作的動態圖解」。
  - **結合現有的微觀/宏觀視聽體系**：
    - `cinematic-shot`（運鏡）+ `motion-prompt`（動態字典）+ `awesome-opus-5.5`（端到端單檔代碼 Prompt），構建出完整的 AI 視覺生成閉環。

- **落差與採納判斷**：
  - **高度價值採納點**：
    1. 將 `data/videos.json` 與精選 Prompt 轉化為本地 Agent 可快速檢索的視覺生成基準庫。
    2. 提煉其「單檔 HTML（可含外部依賴）」的 Prompt 模式；離線自包含須另行內嵌依賴並驗證。以此作為 Coding Agent 生成互動式視覺演示的標準能力。

---

## 3. 詳盡待辦事項拆解（Action Items）

> ⚠️ 狀態變更時，請同步更新根目錄 [`README.md`](../README.md) 的總表。

- [ ] **`T-20261018-07`**｜**[優先級：低]** 建立「Claude Opus 5.5 程式碼視覺化生成提示詞庫（Awesome Opus 5.5 Prompts Benchmark）」解析腳本與分類檢索工具
  - **目標範圍**：`SanHsien/ai-inbox` 與前端視覺動效工具庫
  - **狀態**：⚪ 不做（提示詞庫解析腳本價值低，視覺化生成需求由 T-20261018-08 單檔技能涵蓋）
  - **具體實作步驟**：
    1. 分析 `yihui-dev/awesome-opus5-5-videos` 的 `data/videos.json` 結構與 703 個 Prompt Markdown 格式。
    2. 實作輕量提取與索引腳本，依技術棧（Canvas, SVG, GSAP, Three.js, GLSL, Web Audio）與場景（動態圖形、技術解說、3D 場景、互動遊戲）進行標籤化索引。
    3. 篩選出 Top 20 具備高工業可用性的「軟體架構解說動畫（Explainers）」與「3D 產品展示（3D Scenes）」標準範本。
  - **驗收標準（DoD）**：產出結構化索引資料或檢索腳本，能一鍵檢索對應技術棧的最佳 Prompt 範本。
  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*

- [x] **`T-20261018-08`**｜**[優先級：中]** 封裝「單檔 HTML/Canvas/Three.js 互動視覺化生成 Agent 技能（Single-File Creative Coding Skill）」
  - **目標範圍**：本地 Agent Skills 庫（如 `creative-coding` / `visual-explainer`）
  - **具體實作步驟**：
    1. 提煉 `awesome-opus5-5-videos` 中高品質代碼生成的 Prompt 工程規範（包含防跑版、單檔內嵌 CDN 依賴、自適應響應式 Canvas、Web Audio 安全解鎖）。
    2. 建立通用 Agent 提示詞樣板，讓 Claude Code / Antigravity 在面對「技術架構解說」或「互動視覺演練」時，能直接生成零依賴、可在瀏覽器直接執行的單檔 HTML。
    3. 結合 `generative_ui` 技能，支援在對話中或本地直接開啟預覽。
  - **驗收標準（DoD）**：產出結構化 Agent 技能規範或樣板 Markdown，驗證能由純文字需求生成高幀率（60fps）、支援滑鼠互動的單檔 3D / 動畫頁面。
  - **完成日期**：2026-10-23
  - **實作紀錄 / 證據**：以 ai-inbox 範本形式交付。產出標準技能規範 `templates/single-file-creative-coding-skill.md` 與單檔 Three.js (r128 CDN) 螺旋星系粒子視覺化範例 `assets/creative-coding-demo/threejs-particle-galaxy.html`。

- [x] **`T-20261025-04`**｜**[優先級：高]** 實作 `assets/` 全庫 6 個單檔 HTML Generative UI 互動展示之「外部裁判（External Judge）」結構與安全驗證器
  - **目標範圍**：`tools/verify_generative_ui_assets.py` 與 `tests/test_verify_generative_ui_assets.py`
  - **具體做法**：
    1. 實作 `tools/verify_generative_ui_assets.py`（純 Python stdlib），機械化驗證 `assets/` 下全部 6 個 HTML 展示檔（`anti-slop-demo/index.html`、`target-story-editor/index.html`、`health-bank-dashboard/index.html`、`open-meteo-weather-chart/index.html`、`creative-coding-demo/threejs-particle-galaxy.html`、`openlibrary_demo/video_seek_canvas.html`）：(a) 具備合法 HTML5 `<!DOCTYPE html>`、UTF-8 charset 與非空 `<title>`；(b) 所有外部 CDN `<script src>` / `<link href>` 一律使用 `https://`（嚴禁 `http://` 明文或本機路徑 `file://` / `C:\`）；(c) `openlibrary_demo/video_seek_canvas.html` 實作 `seek` 時間函式契約；(d) `health-bank-dashboard/index.html` 不含未遮蔽真實台灣身分證字號且包含免責聲明。
    2. 撰寫 `tests/test_verify_generative_ui_assets.py`，涵蓋真實 6 個 HTML 資產全數通過，以及缺少 DOCTYPE、非安全 `http://` CDN、缺少 `seek(t)`、未遮蔽身分證之反例攔截測試。
  - **驗收標準（DoD）**：執行 `python tools/verify_generative_ui_assets.py` 回傳 exit 0，且 `python -m pytest tests/test_verify_generative_ui_assets.py -q` 全數通過（至少 6 項測試）。
  - **完成日期**：2026-10-25
  - **實作紀錄 / 證據**：已完成純 Python stdlib 外部裁判驗證器 `tools/verify_generative_ui_assets.py`，提供對 assets/ 下全數 6 個單檔 HTML 展示之 HTML5 Baseline、外部資源 HTTPS 安全性、`video_seek_canvas.html` 之 `seek` 函式契約、`health-bank-dashboard/index.html` 之身分證脫敏與免責聲明檢驗；並建立 `tests/test_verify_generative_ui_assets.py`（8 項測試，涵蓋真實資產全數通過與各項缺陷反例攔截），執行 `python tools/verify_generative_ui_assets.py`（exit 0）與 `pytest` 8 passed 全數綠燈通過。**搬移註記（2026-10-25）**：健康存摺儀表板與 OpenLibrary `seek(t)` 範例已分別移至 [`SanHsien/health-bank-toolkit`](https://github.com/SanHsien/health-bank-toolkit) 與 [`SanHsien/code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio)，本驗證器改為只檢查留在本 repo 的 4 個 HTML。

---
