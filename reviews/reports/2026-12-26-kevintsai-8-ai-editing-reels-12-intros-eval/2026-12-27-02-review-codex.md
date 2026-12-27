# 獨立審查報告：2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval

- reviewer: codex/gpt-6.2-sol@01a2b5d1-396a-7cc2-a833-2c2b7e50770c
- content_sha256: 24d50a93de26b3fab942d1de4253e5ebbda2e90efc4a3dcea6dccea7877dc83d
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5d1-396a-7cc2-a833-2c2b7e50770c

---
## 本次修改範圍

```diff
--- notes/2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval.md
+++ notes/2026-12-26-kevintsai-8-ai-editing-reels-12-intros-eval.md
@@ -17,7 +17,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "codex/gpt-6.2-sol@01a2b5ca-5732-7221-a678-65f0a1961d80"
+revised_by: "codex/gpt-6.2-sol@01a2b5d1-396a-7cc2-a833-2c2b7e50770c"
 revised_at: "2026-12-27"
 source_review: partial
 source_reviewed_at: "2026-12-26"
@@ -104,7 +104,7 @@
 
 ## 4. 授權與技術查證備忘
 
-- **Remotion 授權（`remotion.dev/license` 查核）**：個人、非營利組織及 **≤ `3` 名成員之營利團隊**免費（含商業用途）；**`4` 名以上成員**公司須購買付費 Company License。若搭配開源無商業人數限制需求，可對應改寫至 [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)（`Apache-2.0`）或原生 HTML5 Canvas＋FFmpeg（參考 [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)）。
+- **Remotion 授權（`remotion.dev/license` 查核）**：個人、非營利組織及員工數最多 **`3` 人**的營利組織，可免費用 Remotion 製作影片與圖片，含商業用途。仍在評估且尚未商用者也符合免費資格。其餘須取得付費 Company License。見 [Remotion 授權原文](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)。若搭配開源無商業人數限制需求，可對應改寫至 [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)（`Apache-2.0`）或原生 HTML5 Canvas＋FFmpeg（參考 [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)）。
 - **行銷與授權界線**：8 則 Reels 屬課程導流素材，不複製其課程版型或付費講義；此處提煉之轉場節奏、方向模糊、粒子倒推軌跡與 `30/90/170` 幀靜幀抽檢皆屬通用動態設計原理，可在手冊內自行整理並明確標註靈感出處。
 
 ---
@@ -115,7 +115,7 @@
   - **目標範圍**：`C:\GitHub\ai-inbox\docs\code-as-video-creative-patterns.md`（可於 `T-20261226-01` 之後或獨立執行）
   - **具體做法**：
     1. 新增「轉場收斂紀律與常用參數」小節（`1` 主轉場＋最多 `1` 強調轉場、方向一致、`0.3–0.8s`、甩鏡必配方向模糊），並致謝凱文大叔，按技法引用 [Day 09 轉場紀律](https://www.facebook.com/reel/1737484931337517)、[Day 06 同方向推移](https://www.facebook.com/reel/2659732854523324) 與 [Day 07 甩鏡](https://www.facebook.com/reel/1638920984151188)。
-    2. 收錄 `12` 種程式化片頭原理速查表（`E01`–`E12`：素材需求、非物理倒推／位移貼圖／遮罩等通用技法）與 `30/90/170` 關鍵幀抽檢前置規定；標註「Remotion 免費授權上限 ≤ 3 人公司／替代路線 `HyperFrames`（`Apache-2.0`）」。
+    2. 收錄 `12` 種程式化片頭原理速查表（`E01`–`E12`：素材需求、非物理倒推／位移貼圖／遮罩等通用技法）與 `30/90/170` 關鍵幀抽檢前置規定；引用第 4 節的 Remotion 免費商用資格，註明適用於營利組織的門檻為最多 `3` 名員工，並列 `HyperFrames`（`Apache-2.0`）為替代方案。見 [Remotion 授權原文](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)。
     3. 視需要補記 1–2 項可直接對照 `r2_sheet.jpg` 查證之 VFX 類別（平面追蹤螢幕置換、`Depth Anything V2` 視差、OCR 文件高亮），避免把未核對的 25 項寫滿。
     4. 順手將本庫既有相關創作／動效／分鏡／配樂封存筆記收斂成一節「延伸詞彙與工作流速查索引」（含 [`2026-11-08-darkthread-kittenjam-motion-library-frontend-animation-prompts.md`](2026-11-08-darkthread-kittenjam-motion-library-frontend-animation-prompts.md)、[`2026-11-15-keyframe-grid-sheet-dance-video-prompt.md`](2026-11-15-keyframe-grid-sheet-dance-video-prompt.md)、[`2026-11-15-runway-mcp-collage-motion-graphics-prompt.md`](2026-11-15-runway-mcp-collage-motion-graphics-prompt.md)、[`2026-11-19-eason13419-codex-ace-step-1-5-local-music.md`](2026-11-19-eason13419-codex-ace-step-1-5-local-music.md)、[`2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md`](2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md)、[`2026-12-05-cz88422-368-motion-prompt-wall-eval.md`](2026-12-05-cz88422-368-motion-prompt-wall-eval.md)、[`2026-12-19-kopp-7-ai-hero-section-patterns-eval.md`](2026-12-19-kopp-7-ai-hero-section-patterns-eval.md)、[`2026-12-21-whybuythis01-muse-human-presence-skill-eval.md`](2026-12-21-whybuythis01-muse-human-presence-skill-eval.md) 之 Minimal Delta 因果表演鏈與 [`2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md`](2026-12-26-maintainer-muse-9grid-prompt-splitter-eval.md) 九宮格分鏡母模板），並標註可對應至 `SanHsien/code-as-video-studio`、`SanHsien/video-spec-builder` 與 `SanHsien/AI-drama-pound` 之延伸落點。
   - **驗收標準（DoD）**：`docs/code-as-video-creative-patterns.md` 完成增補、引用路徑與授權說明正確，且 `python tools/verify_inbox.py` 與 `python tools/build_index.py --check` 皆 `[PASS]`。
```

1. **來源**　不在本次範圍。沿用作者的 `partial`。
2. **事實**　Remotion 免費授權的營利組織門檻是最多 3 名員工，尚未商用的評估也符合免費資格。已提供第 4 節及待辦第 2 步的可套用更正。HyperFrames 的官方授權檔標示 Apache-2.0。依附文及官方檔案摘錄核對，檔案雜湊未驗證。 [Remotion 授權](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)、[HyperFrames 授權](https://raw.githubusercontent.com/heygen-com/hyperframes/main/LICENSE)

   筆記將 Node.js 18+ 歸於作者的教學設定。官方主分支的最低版本在 V5 變更旗標啟用時為 22，停用時為 16。所附摘錄未鎖定至撰稿當日的發行版，無法據此判定當日的官方門檻。 [官方安裝文件](https://raw.githubusercontent.com/remotion-dev/remotion/main/packages/docs/docs/getting-started.mdx)、[版本常數](https://raw.githubusercontent.com/remotion-dev/remotion/main/packages/core/src/no-react.ts)
3. **證據**　不在本次範圍。
4. **任務影響**　不在本次範圍。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 4 節以營利團隊的成員數區分 Remotion 免費與付費授權。",
      "problem": "原文以員工數計算營利組織的資格，也把尚未商用的評估列為免費情形。付費授權適用於不符合免費資格者。",
      "evidence": "https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md",
      "fix": "改用員工數表述門檻，補上非商用評估資格，並連結官方授權原文。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "T-20261226-02 第 2 步要求手冊標註「Remotion 免費授權上限 ≤ 3 人公司」。",
      "problem": "這句會讓手冊把適用於營利組織的員工數門檻寫成公司總人數上限。",
      "evidence": "https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md",
      "fix": "明訂營利組織門檻為最多 3 名員工，並引用第 4 節及官方授權原文。",
      "fixed": true
    }
  ],
  "task_impact": []
}
```
