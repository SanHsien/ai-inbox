# 獨立審查報告：2026-12-26-google-gemini-demolab-4-skills-eval

- reviewer: codex/gpt-6.2-sol@01a2b5ca-570c-71e0-b2c2-03b2daa20797
- content_sha256: 85bf0a26a6641aae51efdb2f0a04f30e367ddc6a01e36f523bbac40269a8ad15
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5ca-570c-71e0-b2c2-03b2daa20797

---
## 本次修改範圍

```diff
--- notes/2026-12-26-google-gemini-demolab-4-skills-eval.md
+++ notes/2026-12-26-google-gemini-demolab-4-skills-eval.md
@@ -13,7 +13,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
+revised_by: "codex/gpt-6.2-sol@01a2b5ca-570c-71e0-b2c2-03b2daa20797"
 revised_at: "2026-12-27"
 source_review: partial
 source_reviewed_at: "2026-12-26"
@@ -60,14 +60,14 @@
 
 ## 1. 四大核心 Skills 一手原始碼拆解（HEAD `19edd06`）
 
-倉庫內含 `.agents/`、`.claude-plugin/`、`.codex-plugin/`、`.cursor-plugin/` 多平台外掛設定（亦支援 `agy plugin install` 與 `npx skills add`／`npx ctx7 skills install` 單裝），**無任何執行期後門或遠端安裝腳本**：
+倉庫內含 `.agents/`、`.claude-plugin/`、`.codex-plugin/`、`.cursor-plugin/` 多平台外掛設定（亦支援 `agy plugin install` 與 `npx skills add`／`npx ctx7 skills install` 單裝）。靜態安全掃描的結論限於該版受掃檔案。Parallax 安裝會下載 npm 相依套件與 Chromium。Research Visuals 的渲染範例使用 `--no-sandbox`，採用時須保留瀏覽器沙盒。[Parallax 安裝說明](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/SKILL.md#L172-L179)、[Research Visuals 渲染規則](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/SKILL.md#L19-L20)
 
 | Skill | 行數／附帶腳本 | 核心機制與工程亮點 | 外部依賴與費用 |
 | --- | --- | --- | --- |
 | **`deep-research`** | `SKILL.md` 21 行（純規則） | 拆 3–5 子題平行派 `research`（或 `browser`）子代理，限 8–12 步、卡住即取消防拖延、要求核對一手來源、強制輸出 `Unresolved` 段；`9bef797`（12/21）已改為配合使用者語言輸出（英文維持 STE） | 無額外依賴，僅消耗原本模型 Token |
 | **`gemini-frontend-design`** | `SKILL.md` 245 行（純規則） | 針對 Gemini 4 調校的反「紫藍漸層＋米色陶土」規範：最多 2 種字型（數字用 `tabular-nums` 禁第 3 種等寬字）、內文最多 3 級字級、禁 eyebrow／無互動標籤徽章／巢狀卡片／`transition: all`／em-dash；工具／文件／儀表板直開內容免 Hero 橫幅；強制桌機＋`390×844` 手機實截圖複核 | 無額外依賴，僅消耗原本模型 Token |
-| **`nano-banana-parallax`** | `SKILL.md` 459 行 + `layer_pipeline.mjs`（743 行）+ `qa_capture.mjs`（358 行） | 5–6 幕 4K（`3840×2160`）三層（`z-scene`／`z-mid`／`z-near`）2.5D 視差敘事靜態站：利用原生透明 RGBA、Z 序夾層封面大標、`clip-path` 單向轉場；內建 **Playwright 自動截 `1440×900`／`1366×768`／`390×844`／`reducedMotion=1`／轉場邊界** 並跑 **WCAG 2.1 像素級對比度 QA**（中位數 ≥4.5:1／大字 ≥3.0:1、底 30% 最後一行檢查、`bg_std` 雜亂背景警示） | **Node ≥ 22**、`@google/genai ^3.8.0`、`playwright ^1.52.0`、`sharp ^0.35.6`＋**付費版 `GEMINI_API_KEY`**（成品靜態站零執行期 API 呼叫） |
-| **`research-visuals`** | `SKILL.md` 30 行 + `nb3.py`（161 行 stdlib）+ `nano-banana-3.md` | 搭配 `deep-research` 的減法視覺化路由：表格留原生 Markdown/HTML；數據圖／流程圖強制獨立 HTML/SVG 2x 渲染（禁 matplotlib 與 AI 亂寫數字）；僅剖面圖／科學插畫走無字透明 Nano Banana 3＋HTML 標註線。**無金鑰時自動全部退回純 HTML/SVG `code` 模式** | `nb3.py` 僅需 Python 3 stdlib；呼叫 `gemini-nano-banana-3` 時需**付費版 `GEMINI_API_KEY`** |
+| **`nano-banana-parallax`** | `SKILL.md` 459 行 + `layer_pipeline.mjs`（743 行）+ `qa_capture.mjs`（358 行） | 5–6 幕 4K（`3840×2160`）三層（`z-scene`／`z-mid`／`z-near`）2.5D 視差敘事靜態站：利用原生透明 RGBA、Z 序夾層封面大標、`clip-path` 單向轉場；Playwright 截 `1440×900`、`1366×768`、`390×844`，並於 `1440×900` 追加轉場及減少動態影格。自動對比檢核限兩種桌機視窗的章節影格，使用 WCAG 2.1 門檻作像素抽樣（一般文字 `≥4.5:1`／大字 `≥3.0:1`），另依低分位、底部 `30%` 及背景亮度變異判定。[截圖與檢核範圍](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334)、[像素抽樣](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/layer_pipeline.mjs#L527-L579) | **Node ≥ 22**、`@google/genai ^3.8.0`、`playwright ^1.52.0`、`sharp ^0.35.6`。素材生成使用付費層 `GEMINI_API_KEY` 或 `GOOGLE_API_KEY`。QA 可用本機素材，交付的靜態站在執行期零 API 呼叫。[生成入口](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/layer_pipeline.mjs#L97-L119) |
+| **`research-visuals`** | `SKILL.md` 30 行 + `nb3.py`（161 行 stdlib）+ `nano-banana-3.md` | 搭配 `deep-research` 的減法視覺化路由：表格留原生 Markdown/HTML；數據圖／流程圖強制獨立 HTML/SVG 2x 渲染（禁 matplotlib 與 AI 亂寫數字）；剖面與解剖圖可用無字透明圖層加 HTML 標註，平面示意可用 Nano Banana 3 起草，地圖與科學插畫可直接生圖。內建生圖工具與 `GEMINI_API_KEY` 皆未設定時才改用 HTML/SVG。[圖像路由](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/SKILL.md#L15-L24)、[呼叫參考](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/references/nano-banana-3.md#L5-L14) | `nb3.py` 僅需 Python 3 stdlib；呼叫 `gemini-nano-banana-3` 時需**付費版 `GEMINI_API_KEY`** |
 
 ---
 
@@ -86,8 +86,8 @@
 ## 3. 啟發與適用性評估
 
 - **值得採納的做法（按需取用，切忌全域混裝）**：
-  1. **`qa_capture.mjs` ＋ `layer_pipeline.mjs check-contrast` 的像素級 QA 設計**：可直接當作本機前端驗收標準參考——把「主觀好看」拆成 `1440×900`／`1366×768`／`390×844`／轉場邊界截圖與 WCAG 像素對比度／最後一行 clearance 數值閘門。
-  2. **`research-visuals` 的「減法＋純 HTML/SVG 降級」原則**：數字與表格不交給生圖模型，無付費金鑰時全走零成本 HTML/SVG；且 `nb3.py` 展現了純 stdlib 呼叫 `v1beta/interactions`（`Api-Revision: 2026-05-20`）的乾淨範本。
+  1. **`qa_capture.mjs` ＋ `layer_pipeline.mjs check-contrast` 的像素級 QA 設計**：可借鏡兩種桌機視窗的章節文字對比抽樣與底部 `30%` 檢查，另複核手機、轉場及減少動態截圖。門檻取自 WCAG 2.1 SC 1.4.3，抽樣結果用於視覺回歸。[DemoLab QA](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334)、[W3C SC 1.4.3](https://www.w3.org/TR/WCAG21/#contrast-minimum)
+  2. **`research-visuals` 的「減法＋純 HTML/SVG 降級」原則**：數字與表格不交給生圖模型，內建生圖工具與 `GEMINI_API_KEY` 皆未設定時改用 HTML/SVG。`nb3.py` 是純 stdlib 的 `v1beta/interactions` 呼叫範例（`Api-Revision: 2026-05-20`）。[呼叫順序](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/references/nano-banana-3.md#L5-L19)
   3. **`deep-research` 的 21 行極簡結構**：限制子代理步數（8–12）、卡住即砍、強制 `Unresolved` 段，極省 Level 2 context。
 - **不適用 / 風險提醒**：
   - **切勿同時全域啟用多套前端設計 Skill**（如同時載入 `gemini-frontend-design`、`frontend-design`、`huashu-design` 或 `ui-ux-pro-max`），否則互相衝突的版面／留白／字級指令會使模型輸出劣化並浪費 Level 1 預算。
@@ -103,7 +103,7 @@
 - [ ] **`T-20261227-03`**｜**[優先級：中]** 抽取零 API 金鑰「實渲染前端視覺 QA 閘門」（整合 `demolab` 像素對比度與 `immersive-web-skills` 版面穩態斷言）
   - **目標範圍**：`ai-inbox/tools/`（新增可選 Playwright 視覺 QA 腳本與單元測試）或 `SanHsien/code-as-video-studio` 通用檢核模組
   - **具體做法**：
-    1. 借鏡 `google-gemini/demolab`（`Apache-2.0`）`qa_capture.mjs`＋`layer_pipeline.mjs check-contrast` 與 `kevintsai1202/immersive-web-skills`（`MIT`）版面不變式，實作免付費 API 金鑰的輕量視覺 QA 腳本：覆蓋 `1440×900`、`1366×768`、`390×844` 與 `prefers-reduced-motion: reduce` 截圖、WCAG 2.1 像素對比度（正文 `≥4.5:1`／大字 `≥3.0:1`）、水平溢位（`scrollWidth <= innerWidth`）與 `0px` 版面位移檢查。
+    1. 借鏡 `google-gemini/demolab`（`Apache-2.0`）`qa_capture.mjs`＋`layer_pipeline.mjs check-contrast` 與 `kevintsai1202/immersive-web-skills`（`MIT`）版面不變式，實作免付費 API 金鑰的輕量視覺 QA 腳本，擷取 `1440×900`、`1366×768`、`390×844` 與 `prefers-reduced-motion: reduce` 畫面。像素抽樣用於文字對比回歸，採 WCAG 2.1 SC 1.4.3 的一般文字 `≥4.5:1`／大字 `≥3.0:1` 門檻。檢查水平溢位（`scrollWidth <= innerWidth`），並量測指定元件在互動切換前後的尺寸與位置差異是否為 `0px`。[DemoLab QA](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334)、[W3C SC 1.4.3](https://www.w3.org/TR/WCAG21/#contrast-minimum)、[Immersive Web 互動驗收](https://github.com/kevintsai1202/immersive-web-skills/blob/d519fc274eeeea184e237dad7f85b6978e82f84e/skills/immersive-web-storytelling/references/qa-and-layout-guards.md#L17-L22)
     2. 設計為 CI 安全的可選旗標（例如透過 `AI_INBOX_BROWSER_TESTS=1` 或獨立 CLI 觸發），不破壞既有無瀏覽器預設測試流程；於程式碼與說明檔完整標註 `google-gemini/demolab`（`Apache-2.0`）與 `kevintsai1202/immersive-web-skills`（`MIT`）出處、授權與改寫範圍。
     3. 以本庫既有前端示範（如 `assets/shader-hero-demo/` 等靜態頁面）實跑一次端到端截圖與對比度檢核，並補上至少一組「刻意低對比／橫向溢位必攔」的負向測試。
   - **驗收標準（DoD）**：腳本於 Windows 11 本機實跑通過（含正向通過與負向必攔案例），授權致謝齊全，且既有 `python -m unittest discover -s tests` 與 `python tools/verify_inbox.py` 維持全綠。
```

審前內容雜湊與指定值一致。3 項阻擋問題均附可套用更正。

1. **原始來源**不在本次範圍，沿用作者的 `partial`。
2. **事實**確認四項技能、`v1.3.0`、Apache-2.0 與 Nano Banana 3 API 僅限付費層。已釐清生圖降級條件和桌機對比檢核範圍。定價頁查詢受限，12 月 26 日各級費率待複核。[DemoLab 原始碼](https://github.com/google-gemini/demolab/tree/19edd061dae1c4d792928177b7b8a16f0de8e7b6)、[Google 模型說明](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-api-dev/SKILL.md#L20-L23)
3. **證據**將安全結論限於靜態掃描。README 勝率屬團隊自評，混裝劣化屬風險推論。小瑕疵是 `Unresolved` 只在資料缺漏或來源衝突時要求。[官方評測摘要](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/README.md#performance)、[Deep Research 規則](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/deep-research/SKILL.md#L17-L21)
4. **任務影響**釐清 `T-20261227-03` 的像素抽樣用途與互動前後 `0px` 驗收。後續腳本量測載入後的位移，預設容許 `1px`，此差異列為產出檔影響。[W3C 對比門檻](https://www.w3.org/TR/WCAG21/#contrast-minimum)、[QA 腳本](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/tools/verify_visual_qa.py#L361-L394)

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "無任何執行期後門或遠端安裝腳本",
      "problem": "靜態掃描只涵蓋受掃檔案。安裝另有相依下載，渲染範例還採用停用瀏覽器沙盒的旗標。",
      "evidence": "https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/SKILL.md#L19-L20",
      "fix": "將安全結論限於受掃檔案，補上相依下載與保留瀏覽器沙盒的注意事項。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "多視窗、減少動態與轉場截圖並跑 WCAG 2.1 像素級對比度 QA",
      "problem": "自動對比檢核只跑兩種桌機視窗的章節影格。手機、轉場與減少動態影格另行截圖，對比抽樣屬回歸檢查。",
      "evidence": "https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334",
      "fix": "釐清截圖與對比檢核範圍，補明金鑰用於素材生成，並在待辦明列像素抽樣用途與互動位移驗收。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "僅剖面圖與科學插畫使用 Nano Banana 3，無金鑰時自動全部退回 HTML/SVG",
      "problem": "規範也允許平面示意起草及地圖生圖。內建生圖工具與 API 金鑰都未設定時，才全面採用程式繪圖。",
      "evidence": "https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/references/nano-banana-3.md#L5-L14",
      "fix": "補正生圖用途及兩種途徑皆未設定時的降級條件。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-03",
      "file": "tools/verify_visual_qa.py",
      "issue": "後續腳本取載入後兩次座標快照，位移與水平溢位預設均容許 1px。互動切換前後的尺寸與位置共用 0px 門檻，仍待驗證。"
    }
  ]
}
```
