# 獨立審查報告：2026-10-18-awesome-opus5-5-videos-prompt-zoo

- reviewer: codex/gpt-6.1-sol@01a28af5-5521-7c30-adb7-6db024ba52b6
- content_sha256: f60eaabfff36153d6425f76d13c5773a107c8b446f6b65bf4b0d8bdc6a53cd1f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-19
- verdict: pass；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28af5-5521-7c30-adb7-6db024ba52b6

---
## 本次修改範圍

```diff
--- notes/2026-10-18-awesome-opus5-5-videos-prompt-zoo.md
+++ notes/2026-10-18-awesome-opus5-5-videos-prompt-zoo.md
@@ -23,6 +23,8 @@
   - gsap-svg
   - explainer-graphics
   - web-audio
+revised_at: "2026-12-19"
+revised_by: "codex/gpt-6.1-sol@01a28af5-5521-7c30-adb7-6db024ba52b6"
 ---
 
 # Awesome Opus 5.5 Videos 提示詞動物園解構：700+ 代碼驅動視覺動畫、3D 場景、技術解說與互動遊戲開源基準庫
@@ -44,11 +46,14 @@
 > 2026-11-17 補讀：用 `gh api` 把 issue 與 PR 全部讀完（19 則本文、4 則留言，4／4）。其餘 105 張預覽縮圖仍然沒有逐張看：GitHub 頁面上每張縮圖很小，內建瀏覽器這次截圖又不穩，維持未看。
 > 2026-11-17 第二次補讀：把 README 剩下的 105 張圖全部看完（132／132）。做法是把 130 張作品預覽圖抓到暫存區，動態圖各取前、中、後三格拼成總覽圖逐張看（「最新提示詞」區的 30 張是靜態封面，各一格）；看到畫面與技術標籤對不上的，再打開該筆 `prompts/*.md` 對照。
 
+> 複審釐清：下文技術標籤屬於 Skillry 重製版，不能反推原作的工具或素材來源。例如 [linearuncle-971663.md](https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/linearuncle-971663.md) 標示重製使用 SVG／Web Audio，原始提示詞卻要求 Manim／edge-tts。畫面與重製標籤不同不能當成原作技術矛盾的證據。
+> 單檔不等於零依賴：[技能範本](../templates/single-file-creative-coding-skill.md) 與 [星系示範](../assets/creative-coding-demo/threejs-particle-galaxy.html) 均從 CDN 載入 Three.js r128；離線自包含須另行內嵌依賴並驗證。兩檔的零依賴文案待整合者修正。
+
 - **作者圖片**：
   - 圖 1（主圖）：約 150 格作品縮圖拼成的牆，內容橫跨文字動畫、3D 場景、粒子、像素遊戲、圖表動畫。
   - 圖 2（主圖）：Skillry 的 Opus 5.5 影片頁截圖，每筆作品左右並排「原始影片」與「即時重製」，上方有分類與排序篩選。
-  - 縮圖 1–25（動態圖形區）：多數是大字級文字動畫、數字跳動計數、UI 操作示意、波形與粒子；也有直式短影音格式（卡通角色加字幕）。每格下方標技術棧，其中數格標的是 **`Canvas · AI image`**，代表畫面用了 AI 生成的圖片當素材，不是純程式碼畫出來的。
-  - 縮圖 26–58（動態圖形區後半）：仍以產品發表短片為主（SaaS 介面示意、定價卡、行事曆、數字計數、大字排版），另有 K 線圖、緩動曲線教學、阿拉伯文歷史年表、頭部 3D 模型、宇宙絲狀結構著色器、卡通角色短劇。其中 6 張畫面裡有照片或實拍影片，標籤卻只寫 SVG／Canvas／GSAP：#30（食物照）、#35（真人照片，提示詞要 agent「上網抓實際素材與圖片」）、#45（活動照片卡，提示詞指定用 Remotion）、#46（動漫角色插圖）、#48（真人直式口播影片加字幕，檔案標明作者只公開部分提示詞，全文只有一句）、#53（卡通人物貼圖）。
+  - 縮圖 1–25（動態圖形區）：多數是大字級文字動畫、數字跳動計數、UI 操作示意、波形與粒子；也有直式短影音格式（卡通角色加字幕）。每格下方標技術棧，其中數格標的是 **`Canvas · AI image`**，表示重製版標示使用 AI 圖片素材，不能據此認定原作使用相同素材或技術。
+  - 縮圖 26–58（動態圖形區後半）：仍以產品發表短片為主（SaaS 介面示意、定價卡、行事曆、數字計數、大字排版），另有 K 線圖、緩動曲線教學、阿拉伯文歷史年表、頭部 3D 模型、宇宙絲狀結構著色器、卡通角色短劇。其中 6 張畫面裡有照片或實拍影片，重製標籤只寫 SVG／Canvas／GSAP，不能據此判定原作技術與畫面矛盾：#30（食物照）、#35（真人照片，提示詞要 agent「上網抓實際素材與圖片」）、#45（活動照片卡，提示詞指定用 Remotion）、#46（動漫角色插圖）、#48（真人直式口播影片加字幕，檔案標明作者只公開部分提示詞，全文只有一句）、#53（卡通人物貼圖）。
   - 縮圖 59–74（解說區 16 張）：調酒步驟圖 2 張、token 串流速度、PDF 轉講解影片的產品示意 2 張、點陣地球、微積分瞬時速度（簡體中文）、ELIZA 終端機、白板推導、彈跳粒子。#67（遞迴解說）畫面是寫實蕨葉與黑色電影風影像、#70 是三張商品照，標籤分別只寫 Canvas 與 SVG。
   - 縮圖 75–88（3D 場景區 14 張）：#77 幾何體、#83 機櫃剖面、#84 日式木屋、#85 梯度下降曲面、#87 碼頭夜景、#88 落霞水面是程式算出來的 3D。但 #75（真人短影音牆，提示詞明寫要把實拍影片用 ffmpeg 拆成影格逐格換圖）、#76（平面 UI 小元件）、#78（手機徽章介面）並不是 3D 場景；#81 的提示詞一開頭就要使用者提供 9 到 12 張高解析照片、一首音樂與實拍牆面影片；#79 以 1906 年舊金山街景影片與火險地圖當資料來源重建街道。
   - 縮圖 89–100（遊戲與互動區 12 張）：梵谷星夜風探索、太空戰機、像素風守夜、卡牌對戰、第一人稱射擊、橫向卷軸、策略地圖等，多數帶分數與血量介面，看得出可操作；#94（63 個 app 範本）與 #97（旅遊 app 介紹）其實是產品宣傳動畫，不是遊戲。
@@ -64,9 +69,9 @@
   - 修正 1.1 的星數：分析當時寫 5,700 星、近 600 fork；2026-11-16 實看是 15.5k 星、1.6k fork，已在正文加註日期。
   - 修正 1.1「703 組完整提示詞」：不是每一筆都完整，README 明說有些只有部分提示詞或只有原貼文描述，已改寫。
   - 修正 1.2 第 4 點：這批提示詞「具 Few-shot 學習價值」的說法要加上前提，**不可原樣貼給有 shell／檔案／金鑰權限的 agent**，依據是 issue #11。已在正文加註。
-  - 「純程式碼、零幻覺」的說法要打折：部分作品用了 AI 生成圖片當素材（縮圖標籤可見），不是全部都由向量與著色器算出來。
+  - 「純程式碼、零幻覺」不能由重製技術標籤證明：標籤描述重製版，不能反推原作；程式繪製也不保證文字與圖解內容正確。
   - 2026-11-17 補讀 issue 沒有新事實，分析不變。
-  - 2026-11-17 看完全部 132 張圖後補三點（已寫進 1.2 第 1、4 點）：(1) **技術標籤不能當成「不需要素材」的保證**：100 張精選裡至少 11 張畫面含照片、插圖或實拍影片（#30、#35、#45、#46、#48、#53、#67、#70、#75、#79、#81），只有前段少數幾張標了 `AI image`；其中 #45 的提示詞指定 Remotion、#75 要 ffmpeg 拆影格、#81 要使用者自備照片與音樂，與維護者在 issue 說的「只收貼上就能重現的純文字提示詞」對不上。(2) **分類不嚴謹**：3D 場景區有 3 張其實是平面 UI 動畫，遊戲區有 2 張是產品宣傳片。(3) 「最新提示詞」285 筆沒有重製對照，封面也常看不出內容，品質無從判斷，挑範例時應優先用前 100 筆有並排重製的。
+  - 2026-11-17 看完全部 132 張圖後補三點（已寫進 1.2 第 1、4 點）：(1) **重製技術標籤不能反推原作或保證「不需要素材」**：100 張精選裡至少 11 張畫面含照片、插圖或實拍影片（#30、#35、#45、#46、#48、#53、#67、#70、#75、#79、#81），只有前段少數幾張標了 `AI image`；其中 #45 的提示詞指定 Remotion、#75 要 ffmpeg 拆影格、#81 要使用者自備照片與音樂，與維護者在 issue 說的「只收貼上就能重現的純文字提示詞」對不上。(2) **分類不嚴謹**：3D 場景區有 3 張其實是平面 UI 動畫，遊戲區有 2 張是產品宣傳片。(3) 「最新提示詞」285 筆沒有重製對照，封面也常看不出內容，品質無從判斷，挑範例時應優先用前 100 筆有並排重製的。
   - 已關閉的 `T-20261018-07`（不做解析腳本）結論不變；issue #11 反而多一個不做的理由（整批索引給 agent 檢索前得先過濾危險提示詞）。
 
 ---
@@ -100,7 +105,7 @@
  │ │   • Three.js + WebGL (3D 空間網格、攝像機軌道、PBR 材質)            │
  │ │   • GLSL Fragment Shaders (GPU 像素級光線步進 Raymarching)         │
  │ │   • Web Audio API (程式化震盪器 Oscillator、即時音效合成)          │
- │ └─ 零依賴單檔架構 (Single-File Self-Contained HTML)                   │
+ │ └─ 單檔 HTML、免建置；可含固定版本 CDN 依賴                           │
  └───────────────────┬───────────────────────────────────────────────────┘
                      │ 輸出 index.html
                      ▼
@@ -117,14 +122,14 @@
 ### 1.2 技術深度：為什麼「單檔代碼生成」優於傳統影片？
 相較於 Sora / Runway / Kling 等基於 Diffusion 的影片模型，Claude 生成前端代碼驅動的動態具有顛覆性的技術優勢：
 
-1. **無限解析度與確定性（Infinite Scalability & Zero Artifacts）**：
-   - 影片完全由向量與著色器計算生成，在 1080p、4K 乃至 8K 螢幕上皆為點對點原生銳利渲染，徹底消除神經網路生成視訊常見的邊緣模糊、偽影與畫面漂移。**但不是每筆都如此**（2026-11-17 逐張看 README 縮圖）：100 張精選裡至少 11 張畫面含照片、插圖或實拍影片，這些素材的解析度與真實性不由程式碼保證。
-2. **文字排版與邏輯零幻覺（Zero Text & Diagram Hallucination）**：
-   - 在技術解說動畫（Explainers）中，代碼中的架構名稱、API 呼叫時序與資料欄位完全由 DOM/Canvas 向量繪製，絕對不發生字母亂碼或拼寫崩壞。
+1. **依目標解析度重新算繪，品質仍須驗證**：
+   - SVG 向量內容可隨尺寸縮放；Canvas 是受解析度限制的點陣畫布，須依目標尺寸與裝置像素比設定並重新算繪，不能保證任意放大仍銳利或消除偽影（[HTML 官方規範](https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element)）。依原筆記的縮圖盤點，100 張精選裡至少 11 張畫面含照片、插圖或實拍影片，素材品質也不由程式碼保證。
+2. **文字可由程式控制，內容與邏輯仍須查核**：
+   - DOM／Canvas 可呈現程式指定的文字，方便修改與校對；Canvas 繪字只呈現傳入字串，不驗證拼字、架構名稱、API 呼叫時序或資料欄位。生成的文字、圖解與邏輯仍須查核（[HTML 官方繪字規範](https://html.spec.whatwg.org/multipage/canvas.html#drawing-text-to-the-bitmap)）。
 3. **即時互動性（True Interactivity）**：
    - 作品不僅僅是「被動觀看的影片」，更是支援滑鼠視角旋轉、點擊互動、音效合成的動態軟體程式，能直接轉換為產品 Landing Page 或 Demo Widget。
 4. **機器可讀的結構化 Prompt 資料集（Machine-Readable Dataset）**：
-   - 專案附帶 `data/videos.json` 與標準命名之 `prompts/<creator>-<id>.md`，每份檔案包含作者原始推文、提示詞全文、使用的技術標籤（如 `Three.js · GLSL · Canvas`），具備 Agent 檢索與 Few-shot 學習價值。**使用前提**：有人在 issue #11 指出其中數筆提示詞含短網址 clone、覆蓋預設規則、原作者金鑰與額度指示、要求改 agent 自身設定等內容，不可原樣貼給有工具權限的 agent，要先人工讀過並在沙盒執行。另外，技術標籤只描述算繪方式，**不代表不需要外部素材**：有的提示詞指定 Remotion、要 ffmpeg 拆實拍影格，或要使用者自備照片與音樂（見第 0 段縮圖 #45、#75、#81）；分類也有誤放（3D 場景區混入平面 UI 動畫）。挑 Few-shot 範例時先看縮圖與提示詞全文，優先用前 100 筆有並排重製的。
+   - 專案附帶 `data/videos.json` 與標準命名之 `prompts/<creator>-<id>.md`，檔案提供原貼文連結、公開的提示詞內容（可能不完整）與重製技術標籤（如 `Three.js · GLSL · Canvas`），具備 Agent 檢索與 Few-shot 學習價值。**使用前提**：有人在 issue #11 指出其中數筆提示詞含短網址 clone、覆蓋預設規則、原作者金鑰與額度指示、要求改 agent 自身設定等內容，不可原樣貼給有工具權限的 agent，要先人工讀過並在沙盒執行。另外，技術標籤描述的是 **Skillry 重製版本**，不能反推原作工具或素材來源（見第 0 段的一手提示詞對照）。**原作與重製須分開核對**：有的提示詞指定 Remotion、要 ffmpeg 拆實拍影格，或要使用者自備照片與音樂（見第 0 段縮圖 #45、#75、#81）；分類也有誤放（3D 場景區混入平面 UI 動畫）。挑 Few-shot 範例時先看縮圖與提示詞全文，優先用前 100 筆有並排重製的。
 
 ---
 
@@ -142,7 +147,7 @@
 - **落差與採納判斷**：
   - **高度價值採納點**：
     1. 將 `data/videos.json` 與精選 Prompt 轉化為本地 Agent 可快速檢索的視覺生成基準庫。
-    2. 提煉其「單檔自包含 HTML（Single-file HTML）」的 Prompt 模式，作為 Coding Agent 生成互動式視覺演示的標準能力。
+    2. 提煉其「單檔 HTML（可含外部依賴）」的 Prompt 模式；離線自包含須另行內嵌依賴並驗證。以此作為 Coding Agent 生成互動式視覺演示的標準能力。
 
 ---
 
```

結論：`pass`。前次 4 項退修已在指定筆記修正；未改任務狀態、其他檔案，未 commit／push。

1. **source：不在本次範圍。** 保留作者聲明 `full`；本次未檢視圖片或留言。
2. **facts：完成。** 修正單檔等於零依賴、程式繪字保證零幻覺、Canvas 具有無限解析度等說法。依據為實際產出檔及 [HTML Canvas 官方規範](https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element)。
3. **evidence：完成。** 區分原作提示詞與 Skillry 重製技術標籤。[原始提示詞檔](https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/linearuncle-971663.md)確認：重製標籤為 SVG／Web Audio，原作要求 Manim／edge-tts。搜尋服務受額度限制，已直接讀取公開一手網址完成核對。
4. **task_impact：完成。** `T-20261018-07` 已關閉；`T-20261018-08` 的兩個產出仍有零依賴文案，列於下方供整合者修正。`T-20261025-04` 的驗證器及測試未將上述錯誤寫成檢查規則。

審前雜湊吻合；修後重點檢查通過。修後內容雜湊：`9c18ffcf39d12e2dd13dbe603239983dce9fb3d6d9657e1b7ae70dfeda6e1c8a`。下一步由管線綁定修後版本並驗證。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1.1 節架構圖將單檔 HTML 定義為零依賴。",
      "problem": "範本與示範均從外部 CDN 載入 Three.js；單檔不代表離線自包含。",
      "evidence": "templates/single-file-creative-coding-skill.md:107；assets/creative-coding-demo/threejs-particle-galaxy.html:135",
      "fix": "改為單檔 HTML、免建置但可含固定版本 CDN 依賴，補充離線自包含須內嵌依賴並驗證。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "第 1.2 節宣稱文字排版與邏輯零幻覺。",
      "problem": "繪字只呈現傳入字串，不驗證拼字、架構或時序正確性。",
      "evidence": "https://html.spec.whatwg.org/multipage/canvas.html#drawing-text-to-the-bitmap",
      "fix": "改為文字可由程式控制，但生成的文字、圖解與邏輯仍須查核。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "第 1.2 節宣稱無限解析度並徹底消除偽影。",
      "problem": "Canvas 是受解析度限制的點陣畫布，程式生成不保證任意放大仍銳利。",
      "evidence": "https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element",
      "fix": "區分 SVG 向量縮放與 Canvas 點陣尺寸，說明依目標尺寸重新算繪及品質驗證要求。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "第 0、1.2 節以技術標籤推論原作技術與素材來源。",
      "problem": "標籤描述 Skillry 重製版本；原作提示詞可指定不同工具，不能混用。",
      "evidence": "https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/linearuncle-971663.md",
      "fix": "補上一手反例，修正由重製標籤反推原作技術、素材及畫面矛盾的敘述。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261018-08",
      "file": "templates/single-file-creative-coding-skill.md",
      "issue": "第 11 行宣稱零依賴，但第 107 行從外部 CDN 載入 Three.js；須同步修正依賴與離線使用說明。"
    },
    {
      "task": "T-20261018-08",
      "file": "assets/creative-coding-demo/threejs-particle-galaxy.html",
      "issue": "第 144 行宣稱單檔零依賴，但第 135 行依賴外部 Three.js CDN；須同步修正文案。"
    }
  ]
}
```
