---
id: "2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval"
title: "林悦己Cheer（@cheer_cheung_）《GPT 6.3 Astra 動態工作室提示詞》評估：先靜幀後動畫、Worktree 平行渲染與像素驗收契約"
source_url: "https://www.threads.com/@cheer_cheung_/post/Dg_ssYjAHiu"
source_urls:
  - "https://www.threads.com/share/GhGxGTzN5"
  - "https://www.threads.com/@cheer_cheung_/post/Dg_ssYjAHiu"
source_platform: "Threads (@cheer_cheung_)"
author: "林悦己Cheer (@cheer_cheung_)"
analyzed_at: "2026-12-18"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 4
source_replies: 20
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 20 則／平台顯示 20。先前紀錄：2026-12-18 透過未登入瀏覽器完整讀取主貼文（Dg_ssYjAHiu，9.3 萬瀏覽、1,294 讚、20 留言、2,284 分享）、全部 4/4 張提示詞圖卡全文與可見 17/20 則留言；貼文未附原始設計主管身分或外部 URL 出處。"
status: archived
cluster: 2
cluster_role: "Astra動態工作室"
short_title: "Astra動態工作室工作流"
tags:
  - gpt-6-3-astra
  - codex
  - motion-graphics
  - code-as-video
  - visual-verification
  - worktree
  - threads
---

# 林悦己Cheer（@cheer_cheung_）《GPT 6.3 Astra 動態工作室提示詞》評估：先靜幀後動畫、Worktree 平行渲染與像素驗收契約

- **來源串文**：[林悦己Cheer Threads 主文（`Dg_ssYjAHiu`）](https://www.threads.com/@cheer_cheung_/post/Dg_ssYjAHiu)（短網址 `https://www.threads.com/share/GhGxGTzN5`；`9.3 萬` 瀏覽、`1,294` 讚、`20` 則留言、`206` 轉發、`2,284` 分享）
- **分析日期**：`2026-12-18`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純工作流提示詞圖卡整理，無外部開源專案；已提煉關鍵驗證工程原則並與既有動態／Astra 筆記交叉參照，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-13-tmgm-roy-gpt63-astra-suno-mcp-mv-eval.md`](2026-12-13-tmgm-roy-gpt63-astra-suno-mcp-mv-eval.md)（`GPT 6.3 Astra` 整合動態與音訊工作流評估）
  - [`notes/2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md`](2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval.md)（先對齊原型再分段實作之降熵工作流對照）
  - [`notes/2026-11-15-cross-agent-pr-demo-video-delivery-workflow.md`](2026-11-15-cross-agent-pr-demo-video-delivery-workflow.md)（PR 交付結合視覺畫面抽幀證據鏈）

---

## 0. 四張圖卡核心工作流拆解（Code-as-Video × Codex）

貼文宣稱整理自某位「OpenAI 設計主管」公開的 `GPT 6.3 Astra` 動態影片提示詞（註：原貼文與圖卡皆未附該主管姓名或原始出處連結）。其本質是一套結合 `Codex` 多執行緒 `worktree` 與程式化影片渲染（`composition` + `ffmpeg`）的嚴謹製作管線：

| 階段 | 關鍵機制與圖卡規範 |
| --- | --- |
| **1. 前置與資產隔離** | 設定 `~/.codex/config.toml` 預設模型為 `GPT-6.3 Astra`（`reasoning effort: high`）、確認 `ffmpeg` 在 `PATH`；素材置於唯讀 `assets` 並將授權記於 `ASSETS.md`；先定義 `tokens.ts`（色盤、字體、緩動、時長），禁止臨時發明顏色。 |
| **2. 先選風格靜幀，再寫動畫** | `/plan` 以 `HIGH` 寫 `STORYBOARD.md`（最多問 3 題等使用者回 `OK`）→ **先出 3 個方向 × 3 張關鍵靜幀 PNG 讓人挑選**，選定前絕不渲染整支動畫。 |
| **3. 一鏡一執行緒＋固定 Brief** | 每個鏡頭開獨立執行緒與 `worktree`（只共用 `tokens.ts`），Brief 固定四段：`GOAL`、`DONE WHEN`、`DO NOT`、`RETURN`；透過 `/goal` 推進渲染並於每個鏡頭 `0%`、`50%`、`100%` 檢查對齊分鏡。 |
| **4. 合併抽幀與有限輪次修復** | 依序併入同一 branch 渲染 `master` 後，以 `XHIGH` 每 `0.5 秒` 抽一張靜幀對照 `STORYBOARD.md`；缺陷記錄 timecode／預期／實際／嚴重度 `1–3`，**只修嚴重度 `1–2` 且最多 `3` 輪**。 |
| **5. 成本與交接停損點** | 圖卡載明 Astra 計價階梯（每百萬 tokens `$8`/`$40`，輸入逾 `272K` 跳 `$16`/`$60`；上下文 `1.05M`、輸出上限 `128K`），故以靜幀驗收取代傳整支影片省 tokens；兩條緩動來回改不動或碰額度上限時停下寫 `HANDOFF.md`（附進度與下 3 步指令）。 |

---

## 1. 工程借鏡與事實邊界

1. **「驗收看像素，不看紀錄」極具泛用價值**：圖卡強調「渲染紀錄乾淨不代表畫面正確，沒看過的幀不得出片」，以及每輪必設「通過」與「碰上限（標記失敗）」雙停止規則——與本庫 `verification-protocol` 嚴禁僅憑 `exit code 0` 宣告 UI/視覺任務完成的原則完全一致。
2. **「先出 3 套靜幀挑方向」降低長片返工成本**：留言區（`@designtian`、`@xiaotan.mouse`）共鳴指出，先定分鏡與關鍵靜幀能避免 AI 一口氣跑完整片卻方向全歪。
3. **出處保留註記**：原貼文未附該位設計主管姓名或原文 URL，且 `GPT-6.3 Astra` 計價細節與功能屬於該貼文圖卡自述，僅作為工作流設計參考，不當作外部官方定價基準文件引用。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 20 則／平台顯示 20。
- 影響：補強原結論，未推翻。
- @ncueaul.ai.artist 分享用 Codex 一次生成 MV 的做法：分鏡、生圖、運鏡、字幕交給 Codex，中途只回覆一次（同意下載 WAV），實際生成約 27 分 30 秒（自述）
- @ncueaul.ai.artist 稱已把流程做成公開 Skill：GitHub 搜尋 oneprompt-mv（作者 mikelily）；本次未開啟查核
- 以上留言內容為個人說法，未另行查證。
