# 獨立審查報告：2026-10-18-cli-anything-agent-native-computer-use

- reviewer: codex/gpt-6.1-sol@01a28af5-1915-71d1-8b6f-93ef0f2032c1
- content_sha256: 19af1720891d117251203afa5affb16b1b515918132dab2bb0fc305895f6cf10
- role: review；lane: codex；scope: task_impact
- reviewed_at: 2026-12-19
- verdict: pass；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28af5-1915-71d1-8b6f-93ef0f2032c1

---
## 本次修改範圍

```diff
--- notes/2026-10-18-cli-anything-agent-native-computer-use.md
+++ notes/2026-10-18-cli-anything-agent-native-computer-use.md
@@ -20,6 +20,8 @@
   - computer-use
   - cli-generation
   - tool-use
+revised_at: "2026-12-19"
+revised_by: "codex/gpt-6.1-sol@01a28af5-1915-71d1-8b6f-93ef0f2032c1"
 ---
 
 # CLI-Anything：終結脆弱 GUI 點擊，將任意軟體自動升級為 Agent-Native CLI 與 Skill 的通用框架解構
@@ -57,7 +59,7 @@
   - 沒有人回報實際安裝或使用結果，也沒有反駁。
 - **對分析的影響**：
   - **1.2 的「七階段管線」原本寫錯，已整段改寫**。原稿列的「常駐 Daemon」「Pydantic JSON Schema」「安全沙盒與身分驗證」三個階段在官方資料裡不存在；貼文與附圖也完全沒提七階段。正確的七階段依官方架構圖與 `cli-anything-plugin/HARNESS.md`：程式碼分析、CLI 架構設計、實作、測試規劃、測試實作、測試文件、PyPI 發布，另有 6.5 階段產生 `SKILL.md`。
-  - 原稿 `T-20261018-11` 做法裡的 `cli-anything inspect`／`cli-anything build` 指令不存在；官方入口是在 agent 裡執行 `/cli-anything <軟體路徑或 repo>`，補強用 `/refine`。該任務已完成且實測的是既有的 Mermaid harness，證據不受影響，任務文字不改。
+  - 原稿 `T-20261018-11` 做法裡的 `cli-anything inspect`／`cli-anything build` 指令不存在；官方入口是在 agent 裡執行 `/cli-anything <軟體路徑或 repo>`，補強用 `/refine`。該任務記載的實測對象是既有 Mermaid harness；這只能支持該 harness 的執行測試，不能證明七階段生成流程已驗收。任務中的舊指令例子屬歷史記錄，不可作為實作入口；原始測試輸出與安全審查紀錄仍待補齊，本次不變更任務狀態。
   - 補上官方自己寫的三項限制（原稿沒有）：要用最強等級的模型才生得好、**要有原始碼**（只有編譯檔的軟體品質會大幅下降）、通常要多跑幾輪 `/refine`。標題的「任意軟體」因此要打折，已在 1.1 加註。
   - 2026-11-17 補看示範素材後：示範涵蓋的都是**有原始碼或有官方腳本介面的軟體**，與官方自己寫的「要有原始碼」限制一致；3D 類示範靠 CLI 算出預覽圖讓 agent 自我檢查，這點原稿沒寫，補在這裡。ArcGIS 那支顯示還有「橋接執行中軟體」的用法，過程需要人核准工具呼叫。沒有與正文衝突的地方，結論與任務不變。
   - 星數：貼文圖寫 54,205；2026-11-16 查 GitHub API 是 58,788。授權 Apache-2.0 與圖一致。
@@ -88,10 +90,14 @@
   CLI-Anything (Agent-Native):
   [Agent] ──> 結構化指令 (JSON Args) ──> [CLI Harness] ──> [軟體 API / 引擎內部]
                 ▲                              │
-                └── 結構化輸出 (--json) / ExitCode ◄─ 確定性結果 (亞秒級 / 零猜測)
-```
-
----
+                └── 結構化輸出 (--json) / ExitCode ◄─ 可程式化回饋
+
+  [回傳成功] --> [驗證產物內容與任務條件] --> [判定是否完成]
+```
+
+---
+
+> 驗收限制：依前次審查引用的[官方論文第 6 節](https://arxiv.org/html/2606.03854v1#S6)，後端成功結束仍可能沒有有效產物；結構化回傳不能取代產物驗證，也沒有通用「亞秒級」效能保證。本次網頁查核受限，沿用前次查核依據，未重新確認線上內容。
 
 ### 1.2 核心技術架構：7 階段自動化 CLI 生成管線 (7-Phase Pipeline)
 
@@ -132,10 +138,12 @@
 除了自動化生成工具外，官方與社群設立了開源註冊中心 **CLI-Hub (`clianything.cc`)**，開箱即用收錄主流生產力工具的 Agent-Native CLI：
 - **3D 與電腦圖學**：`blender-cli`（支援場景構建、材質調整、相機運鏡與渲染）、`freecad-cli`（參數化建模、STEP 導出）。
 - **平面設計與向量**：`inkscape-cli`（SVG 幾何操作、路徑布林運算）、`gimp-cli`（圖片濾鏡、圖層合成）。
-- **多媒體與串流**：`audacity-cli`（音軌剪輯、降噪）、`obs-cli`（場景切換、即時串流控制）。
+- **多媒體與串流**：`audacity-cli`（音軌剪輯、降噪）、`cli-anything-obs-studio`（場景集合編輯與串流參數設定；不據此宣稱可啟停執行中的直播）。
 - **辦公與知識庫**：`libreoffice-cli`（文件無損轉換）、`calibre-cli`（電子書格式重構）。
 
 ---
+
+> OBS 能力更正依據：前次審查核對的[官方 harness 說明](https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/README.md)與 [`set_streaming()` 實作](https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/core/output.py)；該函式修改專案資料，不能據此推論能控制執行中的 OBS。本次未重新開啟來源。
 
 ## 2. 對現有系統的啟發與落差分析
 
@@ -143,7 +151,7 @@
 
 | 現有專案 / 規範 / 技能 | 關聯性與啟發重點 |
 | :--- | :--- |
-| **`RULE[user_global]`** (全域規範) | 「工具靜靜失效比大聲報錯危險得多」、「回報前要真正執行過檢查並貼出輸出」。CLI-Anything 的 `--json` 輸出與 Exit Code 天然提供確定性證據，比 GUI 截圖更能提供無可辯駁的驗收閉環。 |
+| **`RULE[user_global]`** (全域規範) | 「工具靜靜失效比大聲報錯危險得多」、「回報前要真正執行過檢查並貼出輸出」。CLI-Anything 的 `--json` 輸出與 Exit Code 提供可程式化回饋；仍須檢查實際產物內容與任務條件，才能判定驗收通過。 |
 | **`desktop-sense`** (Note 20) | `desktop-sense` 專注於**被動視覺感知**（從畫面自動擷取報錯上下文與視窗狀態）；`CLI-Anything` 專注於**主動動作執行**。兩者結合形成「螢幕看問題 $\rightarrow$ CLI 精準下指令修復」的完美多模態架構。 |
 | **`cross-cli-subagent`** (Note 14) | 當 Opus 擔任規劃顧問外包給便宜 Agent 時，最忌諱叫便宜 Agent 去操作複雜的 GUI 軟體。透過 CLI-Anything 將所有軟體抽象為統一 CLI，各子代理（OpenCode / Codex / AGY）皆可用低成本的標準命令列完成複雜操作。 |
 | **`SanHsien/agent-advisor`** | 可作為 Agent Advisor 推薦的工具延伸協議，將本地軟體快速包裝成 Antigravity / Claude Code 的標準 Plugin 或 Skill。 |
```

結論：`pass`，限本次完成的任務影響複核。前次兩項退修已修入指定筆記；網頁查核遭額度限制，未重新確認線上來源。

1. **source**：不在本次範圍。保留作者聲明 `full`，未讀圖片與留言。
2. **facts**：前次的「亞秒級／零猜測」與「OBS 即時串流控制」已改為保守、有限的能力描述。沿用前次報告引用的[論文第 6 節](https://arxiv.org/html/2606.03854v1#S6)及 [OBS 實作](https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/core/output.py)；本次未重新開啟，故不列入已審完範圍。
3. **evidence**：筆記已註明來源沿用前次查核；不宣稱取得新的一手證據。本次未完成線上複核。
4. **task_impact**：已讀兩項任務、協議、轉換器與測試。筆記已澄清既有 Mermaid 測試不能證明七階段生成驗收；協議與程式的落差仍列下方，未改其他檔案。

審前契約雜湊符合派工值。修後聚焦檢查通過；未改作者或任務狀態，未 commit／push。修後雜湊：`c83f48eca5db1551e4f5fdc915c3c356d2a517f092fdc87469294dc08e1ed639`。後續由管線驗證並綁定修稿。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "1.1 宣稱亞秒級、零猜測；2.1 將 JSON 與 Exit Code 視為確定成功的驗收證據。",
      "problem": "前次報告指出，成功結束仍可能沒有有效產物，且缺乏通用亞秒級量測。本次未重新開啟線上來源。",
      "evidence": "reviews/reports/2026-10-18-cli-anything-agent-native-computer-use/2026-12-17-01-review-codex.md；https://arxiv.org/html/2606.03854v1#S6",
      "fix": "移除亞秒級與零猜測保證，改為可程式化回饋，補上產物內容及任務條件驗證；澄清既有 Mermaid 測試不代表生成管線驗收。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "1.3 將 OBS harness 描述為場景切換、即時串流控制。",
      "problem": "前次查核僅支持場景集合編輯與串流參數設定，不能據此推論可控制執行中的直播。本次未重新開啟線上來源。",
      "evidence": "reviews/reports/2026-10-18-cli-anything-agent-native-computer-use/2026-12-17-01-review-codex.md；https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/core/output.py",
      "fix": "改為場景集合編輯與串流參數設定，移除即時控制主張，附上前次引用來源及本次查核限制。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261018-11",
      "file": "notes/2026-10-18-cli-anything-agent-native-computer-use.md",
      "issue": "筆記仍保留歷史任務文字；已補註既有 Mermaid 測試不能證明七階段生成驗收，舊 inspect/build 例子不可作為入口。原始測試及安全審查紀錄仍待補齊。"
    },
    {
      "task": "T-20261018-12",
      "file": "docs/cli-anything-to-skill-protocol.md",
      "issue": "第 2 節仍將自訂 JSON 中繼描述寫成上游固定產物，與開頭更正註記不一致；未修改。"
    },
    {
      "task": "T-20261018-12",
      "file": "tools/cli_to_skill.py",
      "issue": "協議要求的安全防護尚未完整實作：程式只依 destructive 標記插入警語，不會自動辨識未標記的 delete、改寫 --token 或注入路徑限制；未修改。"
    }
  ]
}
```
