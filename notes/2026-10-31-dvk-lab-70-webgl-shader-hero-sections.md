---
id: 2026-10-31-dvk-lab-70-webgl-shader-hero-sections
title: "DVK Lab 70 款零構建 WebGL Shader Hero Section 解構：原生複製即用、Raymarching 著色器與 AI Agent Generative UI 落地"
source_url: "https://www.threads.com/share/BAUr1kFwxe/"
source_platform: "Threads (@ethansavemoneydairy) / GitHub (diiviikk5/Hacktemplates)"
author: "Ethan (pizza的存錢日記＆＆自我成長, @ethansavemoneydairy) / diiviikk5 (專案作者)"
analyzed_at: 2026-10-31
analyzed_by: "Antigravity"
written_by: "codex/gpt-6.2-sol@01a2819b-b529-7e82-83ba-9f53498acf9c"
revised_at: 2026-12-17
status: done
cluster: "2"
cluster_role: "WebGL與3D重建"
short_title: "DVK Lab 70款WebGL Shader組件"
source_review: full
source_reviewed_at: 2026-11-16
source_images: 3
source_replies: 3
tags:
  - dvk-lab
  - webgl-shader
  - zero-build
  - hero-section
  - raymarching
  - liquid-metal
  - ascii-art
  - generative-ui
  - creative-coding
---

# DVK Lab 70 款零構建 WebGL Shader Hero Section 解構：原生複製即用、Raymarching 著色器與 AI Agent Generative UI 落地

- **來源連結**：[Threads 原文分享 (@ethansavemoneydairy)](https://www.threads.com/share/BAUr1kFwxe/) ｜ [貼文永久網址](https://www.threads.com/@ethansavemoneydairy/post/DfEsaOXgBNx) ｜ [DVK Lab 官方預覽 (dvklab.vercel.app)](https://dvklab.vercel.app)
- **核心作者**：Ethan（pizza的存錢日記＆＆自我成長，@ethansavemoneydairy 推薦）／ 專案作者 `diiviikk5`（[`diiviikk5/Hacktemplates`](https://github.com/diiviikk5/Hacktemplates)；原筆記寫的「Manas（@Menace_thakur）」查無依據，2026-11-16 更正）
- **分析主題**：解構收錄 70 款高質感動態 Hero Section 的開源專案 **DVK Lab**。深入剖析其「Zero Build（零構建免配置、複製即用）」架構哲學、WebGL Shader（Vermilion、Relic、Currents、Seascape 流體光影）、3D Raymarching、液態金屬波動（Liquid Metal）與 ASCII Art 字符流特效，並探討 AI Coding Agent（Antigravity、Claude Code）如何在無需外部 npm 依賴的情況下直接將高奢視覺組件注入落地網頁與 Generative UI 中。
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`2026-10-31-line-sticker-16-grid-ai-avatar-prompt-spec.md`](https://github.com/SanHsien/sticker-forge/blob/main/docs/research/2026-10-31-line-sticker-16-grid-ai-avatar-prompt-spec.md)（Ann Cheng 視覺資產生成與 Prompt 規範）
  - [`2026-10-28-motion-design-agent-harness-opus-55.md`](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-28-motion-design-agent-harness-opus-55.md)（0xalpha 代碼驅動動效與視覺 Anti-Slop 規範）
  - [`notes/2026-10-18-target-story-generative-ui-editor.md`](./2026-10-18-target-story-generative-ui-editor.md)（Target Story Generative UI 動態組件規範）

---

## 0. 原始資料盤點

> 2026-11-16 重審：Threads 主文、影片與留言區都看過。

- **作者圖片**：主文沒有靜態圖，附 1 段約 10 秒的直式螢幕錄影，抽看了 3 個影格（第 1、5、9 秒）：在手機瀏覽器開 `dvklab.vercel.app` 的「Ashborne」模板往下捲——龍眼特寫、火焰與煙霧的全螢幕畫面配大字標題，最後停在戰士剪影與「Wishlist on Steam」「Watch the trailer」兩顆按鈕。這是一個以圖片為底、隨捲動切換場景的遊戲宣傳頁式模板，不是純著色器背景。
- **作者留言補充**：作者接了 3 則回覆：
  1. 主文的後半段：第二點（標題被截斷，只剩「Shader × Motion × Typography」，舉例液態金屬、黑洞、漸層流體、ASCII 粒子）、第三點「Full Hero／Background Only」（可複製整個 Hero，也可只取動態背景），以及「程式碼採 MIT License」。
  2. 預覽站連結 `dvklab.vercel.app`。
  3. GitHub 連結：[`diiviikk5/Hacktemplates`](https://github.com/diiviikk5/Hacktemplates)。
- **網友留言重點**：無。留言區只有作者自己的 3 則。
- **對分析的影響**：
  1. **原作者更正**：貼文給的 repo 是 `diiviikk5/Hacktemplates`，全文沒有提到「Manas」或 `@Menace_thakur`。原筆記把原作者寫成「印度開發者 Manas（@Menace_thakur）」沒有依據；[`docs/zero-build-shader-hero-sections-spec.md`](../docs/zero-build-shader-hero-sections-spec.md) 查過 repo 只有 `diiviikk5` 一位貢獻者。frontmatter 的作者、平台欄與第 1 節已改成 `diiviikk5`。
  2. **「零構建」只適用部分模板**：貼文原話是「部分模板直接複製 HTML 就能測試」，不是 70 款全部；影片示範的 Ashborne 就是用圖片素材的捲動體驗（規範文件記載這類屬 Experiences 家族，用到 Lenis 與 GSAP）。第 1 節已加註。
  3. **MIT 只涵蓋程式碼**：貼文說「程式碼採 MIT License」；規範文件另查到 README 聲明模板裡的參考圖片不在授權範圍。影片裡的龍眼、戰士圖就是這類素材，商用要換圖。
  4. **第 2.2 節的五大分類與作品名不可靠**：規範文件第 3.3 節已查明 Geometric Void、Chrome Ripple、Mercury Waves、Cyber Swarm、Starfield Drift、Matrix Terminal、ASCII Fluid 在原作 repo 查無此名，五大分類也不是原作的分類。筆記這一節先前沒有同步，已在節首加註。
  - 三項已完成任務的產出檔都以原作 repo 為準重寫過，本次重審沒有發現需要更正之處。

---

## 1. 核心內容摘要：問題背景與架構拓撲（Executive Summary）

在現代商業網站或個人專案的 Landing Page 開發中，首頁最醒目的首屏區塊（Hero Section）通常決定了使用者停留的第一印象。然而，在實作高質感動態視覺時，開發者與 AI Coding Agent 面臨兩大痛點：
1. **依賴地獄與環境構建負擔（Bundler & NPM Hell）**：現代前端動畫庫（如 Three.js、React Three Fiber、Spline 等）通常需要完整的 Node.js、Vite/Webpack、Tailwind 與各類編譯器支援。初學者或 AI Agent 在快速產出概念驗證（PoC）或獨立 HTML 靜態展示時，極易因依賴缺失、版本衝突或跨框架適配問題而受挫。
2. **AI 生成介面的「塑膠感」與同質化（Visual Slop）**：由大型語言模型直接產出的介面往往充斥著千篇一律的紫色/藍色 Tailwind CSS 漸層與固定卡片，缺乏呼吸感、光影流動與高階物理渲染質感。

GitHub 使用者 `diiviikk5` 開源的 **DVK Lab**（repo 名 `Hacktemplates`）打破了這個僵局。（貼文原話是「部分模板」可直接複製 HTML，不是全部 70 款都零構建。）該專案收錄了 **70 款頂級動態 Hero Section**，其核心亮點在於**「Zero Build（零構建免配置）」**——將 WebGL 頂點/片段著色器（Vertex/Fragment Shaders）、Canvas 動畫循環與 HTML/CSS 封裝為自包含片段，只需直接複製貼上純 HTML/JS 即可在任何瀏覽器直接運行：

```text
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                       DVK Lab 零構建 WebGL Shader Hero Section 核心架構                         │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  [ DVK Lab 70 款視覺資產庫 (Zero-Build Component Library) ]                                     │
│  ├─ Experiences: Vermilion, Ashborne                                                            │
│  ├─ Shaders & 3D: Event Horizon, Mercury, Currents                                               │
│  ├─ Living artwork: Desert Dragon, Starmind, Respite                                             │
│  ├─ ASCII & print: Orbit ASCII, Vapor, Halftone                                                  │
│  └─ Gradients & glass: Fold, Furnace, Fluted                                                    │
│      │                                                                                          │
│      ▼                                                                                          │
│  [ 零構建交付架構 (Zero-Build & Self-Contained Architecture) ]                                  │
│  ├─ 免 npm / yarn / pnpm，無需 Webpack / Vite 打包編譯                                           │
│  ├─ 原生 HTML5 Canvas + WebGL 1.0/2.0 Context + 原生 RequestAnimationFrame                       │
│  ├─ 自包含 GLSL 片段著色器 (Raw GLSL Strings directly in JS)                                    │
│  └─ 原作保護須逐款確認；Context Loss 恢復與 Dispose 是本 repo 額外要求                           │
│      │                                                                                          │
│      ▼                                                                                          │
│  [ AI Coding Agent (Claude Code / Antigravity) 落地整合 ]                                       │
│  ├─ 1. Landing Page 原型秒出：Agent 無需配置複雜環境，一鍵寫入 index.html 即可向客戶展示         │
│  ├─ 2. 視覺 Anti-Slop：擺脫平庸 CSS 漸層，帶來 60fps GPU 加速的高奢視覺衝擊                    │
│  └─ 3. Generative UI 嵌入：以 iframe 或 webview 形式無縫嵌入聊天介面或設計協同工具              │
│      │                                                                                          │
│      ▼                                                                                          │
│  [ 最終交付：高奢商業 Landing Page / 獨立 Portfolio 展示頁面 ]                                  │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. 深入技術拆解：三大核心實戰規範（Deep Dive）

### 2.1 規範一：Zero Build 零構建自包含封裝與生命週期管理
- **無構建依賴（Zero-Dependency Standard）**：
  - 傳統 WebGL 專案常引入龐大函式庫；DVK Lab 提供高度優化的微型 WebGL Harness（或純 Canvas 2D 實現）。
  - 所有著色器代碼均以 JavaScript 模板字符串（Template Literals）嵌入，直接透過 `gl.createShader()`、`gl.shaderSource()`、`gl.compileShader()` 完成載入，完全跳過 GLSL 載入器或 bundler 插件。
- **採用時應補強的生命週期管理（非原作通用保證）**：
  - 原作功能依模板而異；例如 [Vermilion 原始碼](https://github.com/diiviikk5/Hacktemplates/blob/main/templates/vermilion/bg.js) 持續排程渲染，沒有 context 遺失監聽、`deleteProgram` 或 `IntersectionObserver`。下列項目是採用建議；本 repo 自製 demo 已新增 context 恢復與 Dispose，不代表原作所有模板都具備。版本與既有統計見[規範第 2、4 節](../docs/zero-build-shader-hero-sections-spec.md)。
  - **自動視窗縮放（Responsive Resize）**：透過 `window.devicePixelRatio` 配合 `canvas.width = window.innerWidth * dpr`，確保 Retina 螢幕上渲染絕對清晰而不模糊。
  - **GPU 資源回收（Resource Disposal）**：在組件卸載或視窗關閉時，主動釋放 `gl.deleteProgram()`、`gl.deleteBuffer()`，避免記憶體洩漏與 GPU 崩潰。
  - **離屏與後台節流（Performance Throttling）**：透過 `IntersectionObserver` 或 `document.hidden` 偵測，當 Hero Section 滾動出可見範圍時暫停 `requestAnimationFrame`，節省使用者電池與 GPU 資源。

### 2.2 規範二：70 款頂級視覺維度分類與 Shader 算法矩陣
> ⚠️ 2026-11-16 加註：本節的五大分類不是原作的分類，部分「代表作」名稱在原作 repo 查無此名，正確名單見 [`docs/zero-build-shader-hero-sections-spec.md`](../docs/zero-build-shader-hero-sections-spec.md) 第 3 節。以下保留原分析文字供對照。

DVK Lab 收錄之組件可歸納為五大標誌性視覺分類：
1. **流體光影著色器（Fluids & Aurora Shaders）**：
   - 代表作：Vermilion、Currents、Seascape。
   - 算法特點：利用 Simplex Noise / Perlin Noise 疊加 Fractional Brownian Motion (fBM)，在片段著色器中實現有機流動的彩色煙霧、極光與深海波浪效果。
2. **3D Raymarching 空間著色器（Raymarching Distance Fields）**：
   - 代表作：Relic、Geometric Void。
   - 算法特點：利用符號距離場（Signed Distance Functions, SDF）進行光線步進計算，在單一平面 Canvas 上即時渲染出具備真實深度、軟陰影與菲涅爾反射的 3D 幾何多面體。
3. **液態金屬波動（Liquid Metal Surfaces）**：
   - 代表作：Chrome Ripple、Mercury Waves。
   - 算法特點：透過法線貼圖（Normal Mapping）擾動計算環境光反射（Matcap），模擬高反光的水銀與液態金屬流動，極具未來科技感。
4. **互動式粒子場（Interactive Particle Fields）**：
   - 代表作：Cyber Swarm、Starfield Drift。
   - 算法特點：利用浮點數紋理或頂點緩衝區更新數萬顆粒子坐標，並綁定滑鼠指標產生萬有引力排斥/吸引動效。
5. **ASCII Art 動態字符矩陣（Dynamic ASCII Shaders）**：
   - 代表作：Matrix Terminal、ASCII Fluid。
   - 算法特點：將背景畫面的灰階亮度（Luminance）映射至字元密度集（如 ` .:-=+*#%@`），以等寬字體動態繪製，呈現極客復古質感。

### 2.3 規範三：AI Coding Agent 與 Generative UI 整合實戰
- **解決 AI 前端開發的「最後一哩路」**：
  - 當使用者要求 Agent「幫我做一個高端質感的 AI 新創產品官網首頁」時，Agent 通常只會寫出基本的 HTML 排版與 Tailwind CSS 按鈕，視覺效果平淡。
  - 採用建議：可依產品調性評估官方確有列出的 Event Horizon、Mercury、Currents；Vermilion 是捲動體驗，另有圖片與 CDN 依賴。粒子流可列為自製效果構想，不再推薦查無依據的 Cyber Swarm。實際素材、效能與依賴須逐款驗證。[官方 README](https://github.com/diiviikk5/Hacktemplates#readme)、[本 repo 正確名單](../docs/zero-build-shader-hero-sections-spec.md)
- **Generative UI 預覽無縫銜接**：
  - 由於組件為 Zero-Build 單檔或自包含腳本，Agent 能將完整程式碼嵌入 Generative UI（如 Antigravity sidecar、HTML 即時預覽卡片），讓使用者無需執行 `npm install` 即可在對話窗內直觀體驗與調試參數。

---

## 3. 本地化評估與採用決策（Adoption Decision）

- **與現有體系（`ai-inbox` / `agent-assets`）的契合度**：
  1. **深化 Cluster 2（視覺動效與 Generative UI）資產庫**：
     - `ai-inbox` 目前已具備 `assets/creative-coding-demo/threejs-particle-galaxy.html` 與 0xalpha Motion Design 規範；引入 DVK Lab 的 70 款零構建 Shader 理念，可將動態視覺從單一展示升級為體系化的 Hero 組件資產手冊。
  2. **為 Agent 賦能高階前端交付能力**：
     - 透過建立標準規範文檔（`docs/zero-build-shader-hero-sections-spec.md`）與注入 Skill 範本（`templates/zero-build-hero-injector-skill.md`），使後續 Agent 在承接網頁開發任務時能標準化套用。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261031-04`**｜**[優先級：高]** 撰寫「Zero-Build WebGL/Shader Hero Section 架構規範與視覺資產手冊」收錄於 `docs/zero-build-shader-hero-sections-spec.md`
  - **目標範圍**：`docs/zero-build-shader-hero-sections-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 區分原作封裝與逐款既有保護、本 repo 自製範例，以及採用時新增的生命週期要求（Resize, Loop, Context Loss, Dispose）。
    2. 依官方 README 的五個家族整理作品（Experiences、Shaders & 3D、Living artwork、ASCII & print、Gradients & glass），不為未分類作品自訂官方歸屬。
    3. 制定 AI Coding Agent 呼叫與生成規格（Prompt 範本、自包含 HTML 片段規格、CSS 混合疊加層結構）。
    4. 提供可讀性、效能優化指標（FPS 監控、GPU 負載控制、Mobile Responsive 降級）。
  - **驗收標準（DoD）**：產出 `docs/zero-build-shader-hero-sections-spec.md`，內含完整架構規範、視覺分類表與 Agent 注入範本；以 `Test-Path docs/zero-build-shader-hero-sections-spec.md` 驗證存在。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：docs/zero-build-shader-hero-sections-spec.md：對照 diiviikk5/Hacktemplates @ 7b019b5（MIT），名單與 README 五家族照原作；前一版捏造的 11 個作品名列入勘誤。獨立審查重算 70 個目錄、10/60 分組、webgl2 60 個、IntersectionObserver 64 個等統計全部相符。原交付被退回後由 Claude 重寫。

- [x] **`T-20261031-05`**｜**[優先級：中]** 實作「零構建 WebGL 液態金屬與流體 Shader Hero Section 互動展示」於 `assets/shader-hero-demo/index.html` 與相關驗證器
  - **目標範圍**：`assets/shader-hero-demo/index.html` 與 `tests/test_shader_hero_demo.py`
  - **具體做法**：
    1. 實作單一 HTML 零構建展示檔案，包含自包含 WebGL Shader（流體/液態金屬光澤動態與滑鼠互動響應）。
    2. 加入 Hero Section 標題排版、呼籲行動按鈕（CTA）與現代深色模式高奢設計。
    3. 撰寫單元測試覆蓋自包含結構、WebGL 上下文初始化字串、事件監聽與資源釋放邏輯校驗。
  - **驗收標準（DoD）**：產出 `assets/shader-hero-demo/index.html` 與測試 `tests/test_shader_hero_demo.py`，執行 `python -m unittest discover -s tests` 全綠通過。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：assets/shader-hero-demo/index.html＋tests/test_shader_hero_demo.py：液態金屬與流體兩模式滑鼠都進著色器（審查實測像素差 7.13、1.22），GLSL 失敗與無 WebGL 時如實顯示降級，context 恢復重建 Program、dispose 釋放資源。瀏覽器測試設 AI_INBOX_BROWSER_TESTS=1 才跑（逾時標 INCOMPLETE）；FPS 寫死 60 的突變整合者實跑會紅。

- [x] **`T-20261031-06`**｜**[優先級：低]** 產出標準化「Zero-Build Hero Section 快速注入 Skill 範本」收錄於 `templates/zero-build-hero-injector-skill.md`
  - **目標範圍**：`templates/zero-build-hero-injector-skill.md`
  - **具體做法**：
    1. 產出可直接供 Claude Code、Antigravity 或其他 Agent 引入的 Skill 範本。
    2. 整合「專案風格識別 $\rightarrow$ 挑選對應 Shader 模板（流體/粒子/ASCII/液態金屬） $\rightarrow$ 零依賴注入原生 HTML/CSS/JS $\rightarrow$ 驗證渲染」之端到端流程。
  - **驗收標準（DoD）**：產出 `templates/zero-build-hero-injector-skill.md`，具備標準 YAML frontmatter 與完整步驟；以 `Test-Path templates/zero-build-hero-injector-skill.md` 驗證存在。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：templates/zero-build-hero-injector-skill.md：模板 A～D（C、D 如實標明是片段著色器模擬）、注入腳本與可獨立使用的 verify_hero.py；context 恢復重建 Program、dispose、編譯與連結錯誤回報皆由瀏覽器測試實跑，9 種注入腳本突變全部 exit 1。

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **視覺資產與 Prompt 規格**：
  - [Ann Cheng AI 似顏繪 16 宮格 LINE 貼圖 Prompt 工程](https://github.com/SanHsien/sticker-forge/blob/main/docs/research/2026-10-31-line-sticker-16-grid-ai-avatar-prompt-spec.md) ｜ 關聯任務已隨筆記移至 sticker-forge
- **動效與代碼驅動 Anti-Slop 規範**：
  - [0xalpha 代碼驅動 Motion Design Agent Harness 解構](https://github.com/SanHsien/code-as-video-studio/blob/main/notes/2026-10-28-motion-design-agent-harness-opus-55.md) ｜ 關聯任務已隨筆記移至 code-as-video-studio
- **Generative UI 與動態組件**：
  - [Target Story Generative UI 動態組件規範](./2026-10-18-target-story-generative-ui-editor.md) ｜ 關聯任務：`T-20261018-04`、`T-20261018-05`
