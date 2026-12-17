---
id: 2026-11-01-vercel-labs-agent-desktop-accessibility-tree-computer-use
title: "Vercel Labs agent-desktop 開源架構解構：告別截圖猜座標、作業系統無障礙樹（Accessibility Tree）操作與生產級 Computer Use"
source_url: "https://www.threads.com/@yrzheee/post/DfKiW50Efc1"
source_platform: "Threads (@yrzheee & @largitdata)"
author: "Renzhe Yu (@yrzheee) / LargitData 大數軟體 (@largitdata) / Lahfir（專案作者）、Chris Tate（發布者，Vercel Labs）"
analyzed_at: 2026-11-01
analyzed_by: "Antigravity"
status: done
cluster: "1"
cluster_role: "桌面操控與代理身分"
short_title: "Vercel Labs agent-desktop無障礙樹操作"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 8
source_replies: 20
tags:
  - agent-desktop
  - vercel-labs
  - computer-use
  - accessibility-tree
  - a11y
  - rust
  - token-optimization
  - ui-automation
  - multi-agent
written_by: "legacy/unknown@pre-review; codex/gpt-6.2-sol@01a28185-6723-72b1-ba22-4163c5b04535"
revised_at: "2026-12-17"
---

# Vercel Labs agent-desktop 開源架構解構：告別截圖猜座標、作業系統無障礙樹（Accessibility Tree）操作與生產級 Computer Use

- **來源連結**：
  - [Threads 貼文 1：Renzhe Yu (@yrzheee)](https://www.threads.com/@yrzheee/post/DfKiW50Efc1) ｜ [短網址](https://www.threads.com/share/E6TGj94c_/)
  - [Threads 貼文 2：LargitData 大數軟體 (@largitdata)](https://www.threads.com/@largitdata/post/DfM7e2VEvwr) ｜ [短網址](https://www.threads.com/share/EC0q49Tz8/)
- **核心作者**：Lahfir（`agent-desktop` 作者，剛加入 Vercel Labs）；發布者是 Chris Tate（Vercel Labs，前作 `agent-browser` 的作者）。2026-11-16 依貼文圖卡與 GitHub 貢獻者紀錄更正，原本誤寫成 Chris Tate 是作者。
- **核心分析者**：Renzhe Yu（@yrzheee）、LargitData 大數軟體（@largitdata）
- **官方開源專案**：[vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)（Rust 打造，跨 macOS / Windows / Linux 桌面操作工具）
- **個人 Fork 倉庫**：[SanHsien/agent-desktop](https://github.com/SanHsien/agent-desktop)（本地路徑 `C:\GitHub\agent-desktop`，已配置 upstream 與個人預設遠端）
- **辦理情形**：已正式建立獨立頂層 Session 實施 fork 成果移植、Windows UIA 驗證與全系統 Agent Skill 發布（`agent-assets` 與 CLI 整合）；完成架構規格書 `docs/agent-desktop-computer-use-spec.md`、驗證工具與單元測試，全域 Skill 已部署至 Antigravity、Claude Code、Codex、Hermes 共用環境並通過 `SanHsien/agent-assets` 登記與推送（SHA: `1c433eb`）。頂層派工會話（`2b43ab20-6ed7-468f-8a01-09e6b959ce23`）已全面結案回報：完成雙語 README（中英對齊）與 Repo About、分支與 Release/Tag 收斂（v1.0.2 正式版附帶 Windows 二進制產物）、Supply Chain / CodeQL / Fork Maintenance / CI 4 項 GitHub Actions 100% 綠燈通過、以及全面 Bug 修復（Windows 11 桌面隔離 attach_input_desktop、剪貼簿競態、特殊 SID DACL 白名單、FFI 指標安全、CachePolicy 斷言與 400 行源碼規範，3,400+ 測試全數通過，最新 commit `a67bf683`）。
- **當前狀態**：`🟢 已結案 (Resolved)`
- **相關交叉參照**：
  - [`2026-10-31-microsoft-tokeneconomizer-experience-driven-cost-control.md`](https://github.com/SanHsien/claude-context-audit/blob/main/notes/2026-10-31-microsoft-tokeneconomizer-experience-driven-cost-control.md)（經驗驅動 Token 成本控制與上下文壓縮）
  - [`notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md`](./2026-10-18-multi-agent-factory-magpie-herdr-routing.md)（Herdr 終端復用與統一網關調度）
  - [`notes/2026-10-19-android-official-skills-google-coding-agent.md`](./2026-10-19-android-official-skills-google-coding-agent.md)（Android 官方節點樹與 UI 結構層檢驗）
  - [`notes/2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md`](./2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md)（四 Agent 平行派工與五路工具流整合）

---

## 0. 原始資料盤點

> 2026-11-16 重審：未登入瀏覽器讀兩則貼文。貼文 1（@yrzheee）的 6 張輪播圖逐張放大看過，留言 15 則全讀；貼文 2（@largitdata）看了影片首幀與連結預覽卡，留言 5 則全讀。另查了 `vercel-labs/agent-desktop` 的 README 與 GitHub API。

- **作者圖片**（貼文 1，6 張資訊圖卡）：
  - 圖 1（封面）：發布影片第 4 秒的畫面，三個帶名字的游標（Claude Code、fx、Cursor）同時在備忘錄、提醒事項、計算機上操作；發布當天 GitHub 3,569 星。
  - 圖 2（它是什麼）：**專案作者是 Lahfir**（剛加入 Vercel Labs，Chris Tate 在第二則發布貼文點名）；Chris Tate 是發布者，也是前作 `agent-browser` 的作者。**repo 2 月 19 日就建立**，發布時已有 316 次提交、49 個標籤、版本 1.0.2；Linux 支援是 10-28 的 1.0.0 才加入。
  - 圖 3（原理）：截圖路線每張約 1,000～1,800 輸入 token，另外工具宣告本身約 4,500 token；無障礙樹路線是 snapshot → 回 JSON → `click @ref` → 再 snapshot。圖卡沒有給無障礙樹路線的 token 數字。錯誤碼列了 `STALE_REF`、`AMBIGUOUS_TARGET` 與每個錯誤都有的重試安全欄位。
  - 圖 4（背景執行與多游標）：游標可以同時動，但鍵鼠輸入權只有一把鎖（Interaction Lease），動作輪流執行。預設走無障礙介面、不搶焦點；要真實鍵鼠得加 `--headed`。引用一位網友的實測（背景完成「規劃並下單買菜」）。
  - 圖 5（作者實測，無顯示器的 Linux、1.0.2）：snapshot 一次約 **630 毫秒、回傳 83 個 ref**；三次點擊各 **133～170 毫秒**；背景點擊回 `delivered_unverified`（動作送出但不假裝成功，要再 snapshot 確認）；**往文字框寫字在背景模式失敗**，回 `ACTION_NOT_SUPPORTED` 並附下一步建議，改用真實鍵盤輸入 323 毫秒寫入成功（`delivered_verified`）。一開始無障礙權限是 denied，補裝系統元件後才通過。
  - 圖 6（範圍與注意）：60 個指令、56 個可操作；附 C 介面函式庫，Python、Swift、Go、Ruby、Node 可直接呼叫。先前圖卡轉述把 Shell surfaces 的平台讀反；[v1.0.2 官方支援表](https://github.com/vercel-labs/agent-desktop/blob/v1.0.2/README.md#platform-support) 列 Windows 為 Yes、macOS 為 Planned；Linux 的滑鼠輸入與視窗控制限 X11。Windows 各 surface 的適用範圍及限制以 [Windows 平台文件](https://github.com/vercel-labs/agent-desktop/blob/v1.0.2/skills/agent-desktop-windows/SKILL.md) 為準，不代表所有系統介面都可操作。三個提醒：多個 agent 共用同一批已登入的應用程式，README 沒有按應用程式分權限，snapshot 可能帶到隱私內容；Anthropic 建議 computer use 放在專用虛擬機或容器裡跑；驗收文件寫明「8/10」是暫定值，不是實測通過率。
- **作者圖片**（貼文 2）：1 支影片（約 20 秒、無字幕，是官方發布示範片）；1 張 repo 連結預覽卡（專案標語與三個平台名稱）。2026-11-17 登入後播放並抽看第 1、7、12、19 秒四個畫面：
  - 第 1 秒與第 19 秒：macOS 桌面上備忘錄、提醒事項、計算機三個視窗，帶「Claude Code」名牌的游標在備忘錄裡建立一份旅行行李清單並打字，另一個游標同時在提醒事項視窗。
  - 第 7 秒：畫面換成 **Windows 的事件檢視器**，同樣是帶「Claude Code」名牌的游標在點左側樹狀清單。
  - 第 12 秒：macOS 終端機裡一個 agent 的操作紀錄：先建置並開啟一個應用程式，接著跑 `agent-desktop snapshot --app <名稱> -i`，回報找到 10 個控制項，再用 `agent-desktop click` 加 ref 點其中一個、然後檢查結果。
  - 影片沒有任何 token 或延遲數字。
- **作者留言補充**：
  - 貼文 1 的第 2 則串文是正文的後半（多游標、Linux 實測數字、「它只是手和眼，計畫與判斷還在你的 agent 裡」），內容與圖 4、圖 5 一致。
  - 貼文 2 作者只補了 repo 連結。
- **網友留言重點**：
  - 貼文 1 的技術問答多半是網友 @ Meta AI 機器人得到的回覆（不是作者或專案方的說法，僅供參考）：可以包成 skill、不會直接讀瀏覽器的 Cookie 檔但能操作已登入的頁面、和 MCP 是互補關係（有 API 走 MCP，沒 API 才點介面）。
  - `dorapen_photo` 說半年前就在自己的 agent 裡做了同樣的事（讀無障礙樹不是新點子）。
  - 貼文 2：`shawnkevin67` 提到被濫用的疑慮；`ginsengtrycatch` 貼了一支影片，主張就算 AI 會自己點介面，有 API 還是該走 API。
- **對分析的影響**：
  - **作者更正**：原筆記把 Chris Tate 寫成 `agent-desktop` 作者與主導者。依圖 2 並查 GitHub 貢獻者（`lahfir` 242 次提交居首），作者是 Lahfir，Chris Tate 是發布者。frontmatter `author`、「核心作者」與 1.2 節已改。
  - **時間更正**：1.2 節原寫「10 月 31 日正式開源」。10-31 是發布宣傳的日子；repo 建立於 2026-02-19（GitHub API 查證），發布時已是 1.0.2。已改寫。
  - **token 與延遲數字沒有出處**：2.3 節「JSON 樹約 80～200 tokens、骨架模式 50 以內、降低 90% 以上」與第 3 節「延遲毫秒級」，在兩則貼文、6 張圖卡與上游 README 都找不到（README 全文沒有 token 數字）。作者實測一次 snapshot 就有 83 個 ref，不可能只有 80～200 tokens；實測延遲是 630 毫秒與 133～170 毫秒。已在該處加註並改用實測數字。
  - **背景模式不是萬能**：原筆記把「不搶焦點」寫成全面成立。圖 5 顯示背景模式下文字輸入會失敗、要退回真實鍵盤；背景點擊的回報是「已送出、未驗證」。已補進 2.3 節。
  - **隱私與隔離**：圖 6 的三個提醒（共用登入狀態、沒有按應用程式分權限、建議放虛擬機）原筆記沒有，已補進 2.3 節。
  - 已完成任務的產出檔 [`docs/agent-desktop-computer-use-spec.md`](../docs/agent-desktop-computer-use-spec.md) 的對比表沿用了同一組沒有出處的 token 與延遲數字，已回報整合者；任務狀態不動。
  - **2026-11-17 補看影片**：影片示範的流程（snapshot → 取得 ref → `click` → 再檢查）與圖 3、圖 5 的描述一致，沒有新的數字。影片有一段是在 Windows 上操作系統工具，補強「Windows 已可用」這一點；Shell surfaces 狀態依上方官方表更正為 Windows 已支援、macOS 規劃中。兩則貼文的留言（15＋5 則）這次登入後重新核對，數量與內容沒有變。

---

## 1. 來源摘要與背景脈絡

### 1.1 傳統 Computer Use 的三大致命瓶頸
自 2024 年底 Anthropic 發布 Computer Use 以來，業界的桌面操控 Agent 大多依循「**截圖 → VLM（視覺語言模型）辨識 → 猜測點擊座標 (x, y) → 點擊 → 再次截圖確認**」的視覺閉環（Visual Loop）。此模式在生產環境中暴露了三大結構性缺陷：
1. **Token 消耗極端昂貴**：Anthropic 官方數據顯示，每張高解析度截圖約消耗 1,000～1,800 個 Input Token。連續操作 10 個步驟即燒掉近 20,000 Tokens，成本極高且容易觸發速率限制（Rate Limits）。
2. **座標漂移與高脆弱性（Fragility）**：只要視窗稍微位移、解析度縮放改變、動畫尚未播放完畢、或系統彈出無關通知，座標即刻偏離目標，導致點擊落空甚至誤點破壞性按鈕。
3. **焦點爭搶與打擾（Screen Hijacking）**：視覺方案通常需要強制將目標應用置於最上層（Foreground），並透過模擬硬體滑鼠軌跡點擊，使用者無法在同台電腦上並行工作。

### 1.2 `agent-desktop` 的破局思考：回歸 OS 語意結構
2026 年 10 月 31 日，Vercel Labs 的 Chris Tate（`agent-browser` 作者）對外發布 `agent-desktop`；專案作者是 Lahfir，repo 早在 2026-02-19 就建立，發布時已是 1.0.2 版（2026-11-16 更正）。其核心主張為：**電腦看畫面本來就不該靠肉眼截圖，而應直接存取作業系統為讀屏軟體設計的無障礙樹（Accessibility Tree）**。
- **macOS**：存取 macOS Accessibility API，維護專屬 Command Host 避免物件生命週期失效。
- **Windows**：存取 UI Automation（UIA）與 Win32 API，在相同 Integrity Level 下完全無須管理員提權。
- **Linux**：存取 `at-spi2-core`，支援 X11 與 Wayland session。

---

## 2. 架構核心解構與技術深度

```text
       ┌─────────────────────────────────────────────────────────────┐
       │                       AI Coding Agent                       │
       │           (Claude Code / Codex / Antigravity)               │
       └──────────────────────────────┬──────────────────────────────┘
                                      │
                         1. snapshot --app Slack -i
                                      ▼
       ┌─────────────────────────────────────────────────────────────┐
       │              agent-desktop CLI / FFI (Rust Core)            │
       │   - 讀取作業系統 Accessibility Tree (a11y)                   │
       │   - 建立 Snapshot ID (例: s8f3k2p9) 與 Ref 編號 (@s8f3k2p9:e8) │
       │   - 支援 --skeleton 骨架速描 / --root 區域下鑽               │
       └──────────────────────────────┬──────────────────────────────┘
                                      │
                         2. 回傳純文本結構化 JSON Tree
                                      ▼
       ┌─────────────────────────────────────────────────────────────┐
       │                     Agent 決策與派工                        │
       │   - 不猜座標，直接鎖定元素 ID: @s8f3k2p9:e8                  │
       │   - 可減少截圖輸入；成本依應用與樹大小實測                  │
       └──────────────────────────────┬──────────────────────────────┘
                                      │
                         3. click '@s8f3k2p9:e8' (Headless)
                                      ▼
       ┌─────────────────────────────────────────────────────────────┐
       │                 作業系統原生 API 調用層                     │
       │   - macOS: NSAccessibility / Private Host (15min idle)      │
       │   - Windows: UI Automation (UIA) Provider (No-focus Click)  │
       │   - Linux: AT-SPI2 Core D-Bus Engine                        │
       └──────────────────────────────┬──────────────────────────────┘
                                      │
               4. 返回結果 Envelope (帶 Disposition Retry 判定)
                                      ▼
                 成功: { ok: true, data: ... }
                 過期: { ok: false, error: { code: "STALE_REF",
                                             disposition: { retry: "safe" } } }
```

### 2.1 56 項純 Rust 運作指令集與 JSON Envelope
`agent-desktop` 封裝了 60 個指令（56 個即刻可用運作指令），全部透過標準 JSON 信封輸出，避免字串解析脆弱性：
- **Observe（觀察群組）**：`snapshot`（取得結構化樹）、`find`（條件尋找）、`get`（讀取屬性）、`is`（狀態驗證）、`screenshot`（按需局部或全螢幕截圖，僅作為驗證或多模態後備）、`list-surfaces`。
- **Act on Ref（Ref 動作群組）**：`click`、`double-click`、`type`、`set-value`、`scroll`、`expand`、`collapse`、`toggle`、`check` 等。所有操作皆指向 `@<snapshot_id>:<element_id>`。
- **Windows / Apps 管理群組**：`launch`、`close-app`、`list-apps`、`list-windows`、`focus-window`、`resize-window` 等。
- **Clipboard & System**：剪貼簿操作、通知中心監聽與互動、權限引導。

### 2.2 命名空間 Ref（Namespace Refs）與過期防禦（STALE_REF）
傳統 RPA 常常在點擊瞬間，介面因非同步更新而導致點到下一行的錯誤按鈕。`agent-desktop` 在設計上引入了嚴格的語意鎖定：
1. **Snapshot 綁定**：每個 Ref 都強制帶有其所屬的 Snapshot 雜湊命名空間（如 `@s8f3k2p9:e8`）。若是拿沒有帶命名空間的裸 ID（如 `@e8`），CLI 直接拋出 `INVALID_ARGS` 拒絕執行。
2. **STALE_REF 過期偵測**：若在 Agent 下達指令前，UI 元件已重繪或消失，底層會立即回傳 `STALE_REF` 或 `AMBIGUOUS_TARGET`，絕不靜默點擊現存具有相同識別碼的鄰近元件。
3. **Disposition Contract（重試安全性標籤）**：每個錯誤都會明確標註 `error.disposition.retry` 是否為 `"safe"`。若非安全（例如破壞性操作或表單已提交），Agent 嚴禁盲目循環重試。

### 2.3 預設 Headless 操作與 Token 極致節約
- **非搶佔式操作（Headless by default）**： Ref 動作直接透過 Accessibility API 驅動底層元件的動作事件，**無須移動系統滑鼠指標，亦無須強搶前景焦點**。使用者可以在螢幕上寫代碼，背景的 Agent 則在另一個視窗默默填寫表單或點選選單。只有明確加上 `--headed` 時才會模擬實體滑鼠軌跡。
- **Token 降維打擊**：
  - 傳統視覺方案：截圖 1,000～1,800 tokens/次。
  - `agent-desktop`：可直接送 JSON 樹，減少截圖輸入；先前固定 token 數與節省比例無來源，撤除。轉介者實測一次 snapshot 回傳 83 個 ref；實際成本須依應用、樹大小與是否使用截圖後備量測。

- **實測延遲與背景模式的限制**（依轉介者在無顯示器 Linux 上的實測）：snapshot 約 630 毫秒，點擊 133～170 毫秒。背景點擊回報的是 `delivered_unverified`（已送出、未驗證），要再 snapshot 確認；背景模式往文字框寫字失敗（`ACTION_NOT_SUPPORTED`），改用真實鍵盤輸入才成功。
- **隱私與隔離**：多個 agent 共用同一批已登入的應用程式，README 沒有按應用程式分權限的機制，snapshot 可能帶到畫面上的隱私內容；Anthropic 對 computer use 的建議是放在專用虛擬機或容器裡跑。
- **PowerShell 語法防雷規範**：在 Windows PowerShell 環境中，`@token` 是 splatting 展開運算子，因此呼叫時必須加上單引號保護（如 `agent-desktop click '@s8f3k2p9:e8'`）。

> **Windows Shell surfaces 限制**：v1.0.2 支援 `start-menu`、`taskbar`、`system-tray`、`system-tray-overflow`、`action-center`；`quick-settings` 回 `PLATFORM_NOT_SUPPORTED`。會拉起系統介面的命令需要前景，嚴格背景模式會拒絕；不支援鎖定桌面、UAC 安全桌面或其他使用者的工作階段。依據見上方 Windows 平台文件。

> **產出限制（2026-12-17）**：上述更正也適用於既有規格書與操作模板；其平台狀態、固定節省比例及重試說明尚須由整合者同步處理。本次只修筆記，未修改或重新驗證這些產出；既有完成紀錄不代表本輪已修妥。重試須依 [v1.0.2 JSON 合約](https://github.com/vercel-labs/agent-desktop/blob/v1.0.2/docs/json-output.md)，不能把 unknown 或已送達操作視為可安全自動重試。

---

## 3. 對現有系統的啟發與落差分析

| 評估維度 | `agent-desktop` 範式特徵 | 本知識庫與目前 Agent 體系現狀 | 落地借鑑與改進方向 |
| :--- | :--- | :--- | :--- |
| **GUI 操控基礎設施** | 純 Rust 底層直讀 OS 無障礙樹，不靠截圖 | 現有 Agent 操作桌面多依賴瀏覽器 Playwright 或無頭 CLI，缺乏通用 OS 級視窗操控能力 | 引入 `agent-desktop` 作為原生 OS 操作 Skill，納入跨平台桌面派工 |
| **成本與延遲** | 看介面不必送截圖；轉介者實測 snapshot 約 630 毫秒、點擊 133～170 毫秒（原寫「數十 Tokens、毫秒級」無出處） | 視覺 Computer Use 成本高昂且多模態 API 延遲動輒 3~5 秒 | 將 a11y tree 作為預設觀察路徑，僅在非標準 Canvas/DirectX 遊戲畫面時才降級為截圖 |
| **錯誤防禦與重試** | 內建 `STALE_REF`、多視窗歧義警報與 Disposition 重試安全性 | 目前部分 Agent 在 GUI 腳本失敗時常盲目重試造成無限迴圈（Doom Loop） | 制定「桌面操控安全重試規約」，嚴格檢驗 `disposition.retry == 'safe'` |
| **平台相容性** | 跨 macOS、Windows（UIA）、Linux（AT-SPI）統一信封架構 | 多數開源 GUI Agent 僅針對 macOS（如 AppleScript）或特定 Linux 沙盒設計 | 支援 Windows 11 原生 UIA 驅動，符合本環境之 Windows 原生部署前提 |

---

## 4. 具體待辦任務與落地拆解（Action Items）

為將 Vercel Labs `agent-desktop` 所確立的「無障礙樹 Computer Use」架構落實為可執行的工程規範與驗證測試，規劃以下 3 項任務：

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261101-13`**｜**[優先級：高]** 撰寫「OS 級 Computer Use 架構規格書：Accessibility Tree 無障礙樹、命名空間 Ref 與無像素匹配設計手冊」收錄於 `docs/agent-desktop-computer-use-spec.md`
  - **目標範圍**：`docs/agent-desktop-computer-use-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 深入對比視覺截圖方案（Pixel Matching）與語意無障礙樹方案（a11y Tree）在 Token 消耗、執行延遲、座標抗噪性與安全性之矩陣。
    2. 詳解 Windows UI Automation（UIA）、macOS Accessibility API 與 Linux AT-SPI2 三大作業系統節點模型之對照映射。
    3. 規範命名空間 Ref 生成算法、過期檢測（`STALE_REF`）狀態機、以及「Safe to Retry vs Unsafe」處置合約（Disposition Contract）。
  - **驗收標準（DoD）**：產出 `docs/agent-desktop-computer-use-spec.md`，具備標準 Markdown 結構與繁體中文規範；以 `Test-Path docs/agent-desktop-computer-use-spec.md` 驗證存在。
  - **完成日期**：2026-11-01
  - **實作紀錄 / 證據**：已完成規格書撰寫，詳述 a11y 樹與截圖方案之五維對比矩陣、Windows UIA / WindowStation Desktop 隔離深層實證機制、命名空間 Ref 演算法與處置重試合約；以 `Test-Path docs/agent-desktop-computer-use-spec.md` 驗證為 True。同時同步納入 `SanHsien/agent-desktop` 倉庫 `docs/agent-desktop-computer-use-spec.md`（commit `24a548cc`）。

- [x] **`T-20261101-14`**｜**[優先級：中]** 實作「Windows UI Automation 無障礙樹快照與 Ref 點擊驗證腳本」於 `tools/verify_a11y_tree_snapshot.py` 與單元測試
  - **目標範圍**：`tools/verify_a11y_tree_snapshot.py`、`tests/test_verify_a11y_tree_snapshot.py`
  - **具體做法**：
    1. 實作純 Python 模擬與驗證工具 `tools/verify_a11y_tree_snapshot.py`，支援解析標準 `agent-desktop` JSON 快照結構。
    2. 實作 Ref 解析器與狀態機，檢驗：命名空間格式合法性（包含 PowerShell 單引號跳脫檢查）、過期 Ref 攔截（回傳 `STALE_REF`）、以及重試安全標籤（`disposition.retry`）。
    3. 撰寫完整的單元測試套件 `tests/test_verify_a11y_tree_snapshot.py`，覆蓋有效 Ref 點擊、過期 Ref 檢測、多視窗歧義攔截與錯誤信封解析。
  - **驗收標準（DoD）**：執行 `python -m unittest tests/test_verify_a11y_tree_snapshot.py` 綠燈通過。
  - **完成日期**：2026-11-01
  - **實作紀錄 / 證據**：已實作 `tools/verify_a11y_tree_snapshot.py` 與 `tests/test_verify_a11y_tree_snapshot.py`，支援 Ref 格式校驗、PowerShell Splatting 防呆剝離、STALE_REF 狀態機、骨架折疊、Windows POLICY_DENIED 限制與 Disposition 合約。執行 `python -m unittest tests/test_verify_a11y_tree_snapshot.py` 13 項測試全數綠燈通過；`tests/test_cli_help_encoding.py` 通過驗證。

- [x] **`T-20261101-15`**｜**[優先級：低]** 產出標準化「Agent 桌面操控指令集與 STALE_REF 安全重試 Prompt 模板」收錄於 `templates/agent-desktop-skill-prompt.md`
  - **目標範圍**：`templates/agent-desktop-skill-prompt.md`
  - **具體做法**：
    1. 產出可直接置入 `AGENTS.md` 或 Agent Harness 系統提示詞的標準指南，規範 Agent 如何依序調用 `snapshot`、尋找目標、採取行動與二次觀察驗證。
    2. 制定嚴格的防踩坑指令：強制要求 PowerShell 使用單引號包裹 `@ref`、遇到 `STALE_REF` 必須重新執行 `snapshot` 而非盲猜、遇到 `disposition.retry: "unsafe"` 必須立即暫停並回報使用者。
    3. 提供密集介面優化策略範例（`--skeleton` 與 `--root` 區域下鑽流程）。
  - **驗收標準（DoD）**：產出 `templates/agent-desktop-skill-prompt.md`，結構清晰且包含範例工作流；以 `Test-Path templates/agent-desktop-skill-prompt.md` 驗證存在。
  - **完成日期**：2026-11-01
  - **實作紀錄 / 證據**：已產出 `templates/agent-desktop-skill-prompt.md`，以 `Test-Path` 驗證為 True。同時已建立全系統跨 Agent 技能 `~/.gemini/config/skills/agent-desktop/SKILL.md`，並在 `SanHsien/agent-assets` 完成核准登記（`skills/agent-desktop/SKILL.md`、`knowledge/agent-desktop-os-accessibility-tree.md`），通過 90 項資產合約檢驗並完成推送（commit `1c433eb`）。
