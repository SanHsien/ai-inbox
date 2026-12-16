# 獨立審查報告：2026-11-02-opencut-open-source-capcut-alternative-video-editor

- reviewer: codex/gpt-6.1-sol@01a28073-0c90-7d01-8c8f-7612bc3da0a0
- content_sha256: f5903df88aa94b960597f606823cb9fc04316b05e157630e03da1f65fec1719e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28073-0c90-7d01-8c8f-7612bc3da0a0

---
結論：`changes_requested`，共 2 項 Blocking。筆記仍混淆舊版與重寫版架構，並把社群提案當成官方里程碑。

已用 repo 的內容雜湊算法確認符合指定值 `f5903df88aa94b960597f606823cb9fc04316b05e157630e03da1f65fec1719e`。未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   保留作者聲明 `full`；不重新判定圖片與留言完整度。

2. **事實查核：發現版本架構混淆**

   MIT 授權、目前使用 Classic、重寫版規劃 MCP／無頭渲染／腳本分頁，均符合[官方 README](https://github.com/OpenCut-app/OpenCut#status)。

   **Blocking 1：第 2 節架構圖與 2.1 節混用兩套程式碼。** Classic 的確使用 Next.js，媒體核心放在 `rust/`；目前重寫版的 Web 使用 Vite／TanStack Start。重寫版桌面文件明示目前只會開啟視窗，API 原始碼也僅有健康檢查與 echo，不能描述成已有完整剪輯與遠端協同架構。[Classic 說明](https://github.com/OpenCut-app/opencut-classic#project-structure)、[重寫版 Web 設定](https://github.com/OpenCut-app/OpenCut/blob/main/apps/web/package.json)、[桌面狀態](https://github.com/OpenCut-app/OpenCut/blob/main/apps/desktop/README.md)、[API 原始碼](https://github.com/OpenCut-app/OpenCut/blob/main/apps/api/src/index.ts)。

   建議拆開描述：

   ```text
   Classic：Next.js + rust/，現有剪輯版本
   重寫版：Vite／TanStack Start + GPUI 起步架構
   未發布：完整 Rust 引擎、MCP、無頭渲染等規劃
   ```

   星數會變動；本次讀到約 100.6K，不能據此否定歷史的 97K。2026-11-16 的精確星數與最後推送日期，缺少當日快照，無法追溯確認，不列更正。

3. **證據分級：發現官方與社群來源混淆**

   - **一手確認**：README 的功能規劃、授權，以及原始碼顯示的技術棧。
   - **二手來源**：#778 留言中 Rust 約占匯出流程三成，是提案人的盤點結果，並非官方量測；筆記已交代出處，不列 Blocking。[討論來源](https://github.com/OpenCut-app/OpenCut/issues/778)。
   - **推算／未查證**：自訂 MCP 工具名稱、示意 CLI、fal.ai 回填時間軸等已有推測註記；架構圖也應同步標示，避免當成正式規格。

   **Blocking 2：第 0 段把 #867 稱為官方里程碑。** 該項由 `halfinamoon` 提交，正文把自身方案定位成可與官方重寫整合的替代方案；不能只因開在官方 repo 就認定官方背書。建議改為社群提出的 M1 設計，官方承諾仍以 README 為準。[#867 提案及其整合定位](https://github.com/OpenCut-app/OpenCut/issues/867#issue-4499630729)。

4. **任務影響：已完成，沒有已完成產出受影響**

   `T-20261102-07`、`T-20261102-08`、`T-20261102-09` 均標為「不做」。以下指定產出檔全部不存在，因此沒有已完成檔案需要回報：

   - `docs/opencut-video-editor-architecture-spec.md`
   - `tools/verify_opencut_timeline.py`
   - `tests/test_verify_opencut_timeline.py`
   - `templates/opencut-agent-editing-prompt.md`

   若重新啟用任務，須先修正上述版本與證據問題，再確認實際介面。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第2節架構圖與2.1節將重寫版描述成Next.js前端、crates/media媒體核心，以及已有剪輯功能的桌面端和遠端協同API。",
      "problem": "混用Classic與重寫版架構。Classic的Next.js與Rust媒體核心不能直接套到重寫版；目前重寫版Web使用Vite與TanStack Start，桌面文件明示僅開啟視窗，API僅有健康檢查與echo。",
      "evidence": "https://github.com/OpenCut-app/opencut-classic#project-structure ; https://github.com/OpenCut-app/OpenCut/blob/main/apps/web/package.json ; https://github.com/OpenCut-app/OpenCut/blob/main/apps/desktop/README.md ; https://github.com/OpenCut-app/OpenCut/blob/main/apps/api/src/index.ts",
      "fix": "分開列出Classic現有架構、重寫版目前程式碼與尚未發布的規劃；架構圖同步標示推測部分，不把目錄存在當成功能完成的證據。"
    },
    {
      "kind": "evidence",
      "claim": "第0段將#867認定為官方里程碑項目。",
      "problem": "該issue正文將自身方案定位成可與官方重寫整合的替代方案，不能僅因位於官方repo便視為官方規格或承諾。",
      "evidence": "https://github.com/OpenCut-app/OpenCut/issues/867 ; https://github.com/OpenCut-app/OpenCut#status",
      "fix": "改稱社群提出的M1設計；官方功能規劃以README或可確認的維護者公告為準。"
    }
  ],
  "task_impact": []
}
```
