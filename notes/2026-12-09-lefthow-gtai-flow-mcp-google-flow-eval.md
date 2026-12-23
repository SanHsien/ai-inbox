---
id: "2026-12-09-lefthow-gtai-flow-mcp-google-flow-eval"
title: "lefthow《GTAI-1/flow-mcp 自動操作 Google Flow》評估：0 API 成本背後之 ToS 封號風險、Windows 未測狀態與不導入決議"
source_url: "https://www.threads.com/@lefthow/post/DgrtGVGmHTx"
source_urls:
  - "https://www.threads.com/share/_wrcGTqwW"
  - "https://www.threads.com/@lefthow/post/DgrtGVGmHTx"
  - "https://github.com/GTAI-1/flow-mcp"
source_platform: "Threads (@lefthow) / GitHub"
author: "lefthow (@lefthow) / GTAI-1"
analyzed_at: "2026-12-09"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 0
source_replies: 35
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 35 則／平台顯示 33。先前紀錄：2026-12-09 透過瀏覽器完整讀取主貼文（DgrtGVGmHTx，3.0 萬瀏覽、318 讚、31 留言）與全部 2 則作者續串（DgrtGUZGG1q、DgrtGULmJq6，正文 0 附圖／0 影片），並讀取登入牆前 10 條主留言串共 18 則可視留言與回覆（剩餘留言受 Threads 強制登入牆阻擋）。另唯讀檢閱 GTAI-1/flow-mcp（25be19999742534bd3a066202f86e22acac8ddc7，1,153 stars）並執行 verify_agent_skill_pack_safety.py --pack（EXIT=0，49 檔、FAIL 0、REVIEW 8）。"
status: archived
cluster: 3
cluster_role: "Flow自動化MCP"
short_title: "flow-mcp與GoogleFlow評估"
tags:
  - google-flow
  - mcp
  - playwright
  - ai-video
  - tos-risk
  - threads
---

# lefthow《GTAI-1/flow-mcp 自動操作 Google Flow》評估：0 API 成本背後之 ToS 封號風險、Windows 未測狀態與不導入決議

- **來源貼文**：[lefthow Threads 串文（`DgrtGVGmHTx`）](https://www.threads.com/@lefthow/post/DgrtGVGmHTx)（短網址 `https://www.threads.com/share/_wrcGTqwW`，`2026-12-08 17:40` 發布；含 2 則作者續串；`3.0 萬`瀏覽、`318` 讚、`31` 留言）
- **開源倉庫**：[`GTAI-1/flow-mcp`](https://github.com/GTAI-1/flow-mcp)（`1,153` stars、`367` forks、`package.json` 標示 `ISC` 授權但無獨立 `LICENSE` 檔、HEAD `25be19999742534bd3a066202f86e22acac8ddc7`、`2026-12-09`）
- **分析日期**：`2026-12-09`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（存在潛在 Google 服務條款與帳號限制風險、Windows 實機未測試，且本機已有更順暢可控方案，風險取捨後決議不導入）
- **相關交叉參照**：
  - [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md)（本機 `faster-whisper` GPU 字幕轉寫 SOP）

---

## 0. 原始資料盤點（貼文、18 則留言與 GitHub 一手查證）

- **主貼文與 2 則續串核心**：
  - 主打以 `flow-mcp` 讓 Claude / Codex 透過瀏覽器自動化驅動 Google Flow 網頁版（`flow.google.com`），免接付費 Veo API，直接消耗 Google 帳號每日贈送的 `50` 點（或付費 Google AI 訂閱點數）：生圖 `0` 點（20 張約 3 分多鐘）、`50` 點可生 `7–12` 顆 `360p` 影片、支持預算上限自動跳過與尾幀接續，旁白／剪接／字幕在本機執行。
  - 作者自行提示三項風險：自動操作網頁可能違反 Google 條款建議用副帳號、Flow 改版即可能失效、執行期間電腦不可睡眠。
- **留言區實測回饋（`18/31` 則可視留言與回覆）**：
  - **關鍵實測對照（`resadhuang`＋作者 `lefthow` 回覆）**：`resadhuang` 表示最後仍改用 **Antigravity 直接控制瀏覽器**（除素材手動上傳外皆可下 prompt 完成），作者 `lefthow` 亦回覆「**操作下來 Anti 比較順**」。
  - **風險與替代討論**：`shawnkevin67` 質疑直接由 Claude 寫提示詞貼到 Flow 即可；下方另有 `@meta.ai` 自動生成回覆談及網頁自動化條款（註：生成回覆**不具官方政策證據效力**，僅記為留言現象；條款與帳號限制風險須以專案自身風險聲明及 Google 官方服務條款為準，見第 1 節）。
- **GitHub 一手實碼與靜態安檢（`2026-12-09`，`25be1999`）**：
  - **實作架構**：`playwright-core` 透過 Chrome DevTools Protocol 驅動獨立 Chrome Profile（`~/.flow-mcp/chrome-profile`），需使用者手動登入一次後維持視窗開啟；本機影音整合依賴選配 `FFmpeg`、`kokoro-js`（或 Google AI Studio Key）與 `whisper.cpp`。
  - **Windows 11 未實測警訊（貼文未提）**：官方 `README.md` 表格明載 **`Developed and tested on macOS. Windows is supported (...), but it hasn't been run on a real PC yet, so please report anything that breaks`**。
  - **靜態安檢結果**：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <隔離暫存目錄>` → **退出碼 `0`（`[PASS]`）**，已掃描 `49` 檔、`FAIL 0`、`REVIEW 8`（`.git/hooks/pre-receive.sample` 與 `src/flow.ts` 7 處 Playwright `eval(js)` 查詢 DOM tile ID）。

---

## 1. 對現有系統的啟發與不導入決議

1. **架構穩定性與條款風險取捨**：
   - 依專案 [`README.md`](https://github.com/GTAI-1/flow-mcp/blob/25be19999742534bd3a066202f86e22acac8ddc7/README.md)，該工具採**有視窗的 Chrome／CDP 自動化**（要求顯示器保持喚醒，非無頭執行）驅動網頁介面以消耗 Flow 每日免費點數（本質上為「0 API 成本」的點數消耗，非無條件免費），高度依賴易碎 DOM 選擇器（Flow 改版即壞）。
   - 專案 `README.md` 風險聲明亦自行提醒自動操作網頁**可能**違反 Google 條款並建議使用副帳號；查核 [Google 服務條款](https://policies.google.com/terms) 確實禁止違反網頁機器可讀指示的自動存取並規範特定違規情況下可採取停權處分。雖目前未見此工具遭具體違約判定或封號之已證實案例，綜合潛在條款與帳號限制風險以及 Windows 實機未測試狀態，本庫採不導入之保守取捨。
2. **本機已有更佳替代方案**：
   - 依賴電腦開著螢幕操控 Google Flow 網頁時，作者與社群皆實測 **Antigravity 直接操作更順暢**；本機亦已有 `ffmpeg` 與 RTX 3060 `faster-whisper` 字幕／轉寫管線（[`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md)），無須為此在 Windows 未實測環境額外安裝 `flow-mcp` 與常駐 MCP Server。
- **歸檔結論**：維持 `archived` 存檔備查，不建立實作待辦。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 35 則／平台顯示 33。
- 影響：不影響原結論。
- 沒有新的實質資訊。
