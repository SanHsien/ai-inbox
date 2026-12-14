---
id: "2026-12-13-sung-tsan-line-desktop-mcp-eval"
title: "Sung-tsan/line-desktop-mcp 評估：macOS 截圖＋Apple Vision OCR 與閒置排程分支、Windows AHK 沿用現況及與 line-summary 對照"
source_url: "https://github.com/Sung-tsan/line-desktop-mcp"
source_urls:
  - "https://github.com/Sung-tsan/line-desktop-mcp"
  - "https://github.com/dtwang/line-desktop-mcp"
source_platform: "GitHub"
author: "Sung Yeh (@Sung-tsan) / 上游 Geoffrey Wang (dtwang)"
analyzed_at: "2026-12-13"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-13"
source_images: 0
source_replies: 0
source_review_note: "2026-12-13 透過 GitHub API 與隔離淺層 clone 完整檢閱 Sung-tsan/line-desktop-mcp（HEAD 73a32cc1f1f331088989bb9bbc596a518d70e1b0，2026-07-10，MIT 授權，1 star、1 fork，fork 自 dtwang/line-desktop-mcp；本 fork 套件版本為 1.2.0-ax.1），讀取 README.md、package.json、scripts/postinstall.js、scripts/scan-once.js、src/scan/scan-engine.js、src/server.js 與 src/automation/windows-line-automation.js，並執行 verify_agent_skill_pack_safety.py --pack 完成靜態安檢（EXIT=1，FAIL 1 為 postinstall.js:111 印出 Homebrew 安裝指令字串、REVIEW 2、2 個大於 5MB GIF 未掃描）。全程未安裝依賴或觸及本機真實 LINE 視窗。"
status: archived
cluster: 1
cluster_role: "LINE桌面OCR分支"
short_title: "line-desktop-mcp評估"
tags:
  - line
  - mcp
  - cli
  - macos-ocr
  - autohotkey
  - windows-11
  - security-boundary
---

# Sung-tsan/line-desktop-mcp 評估：macOS 截圖＋Apple Vision OCR 與閒置排程分支、Windows AHK 沿用現況及與 line-summary 對照

- **開源倉庫**：[`Sung-tsan/line-desktop-mcp`](https://github.com/Sung-tsan/line-desktop-mcp)（fork 自 [`dtwang/line-desktop-mcp`](https://github.com/dtwang/line-desktop-mcp)；本 fork 套件版本為 `1.2.0-ax.1`；HEAD `73a32cc1f1f331088989bb9bbc596a518d70e1b0`、`2026-07-10`、`1` star、`1` fork、**`MIT` 授權**）
- **分析日期**：`2026-12-13`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（本機為 Windows 11 原生環境，此分支新增之 OCR／閒置排程 CLI 僅支援 macOS，Windows 路徑沿用上游 AutoHotkey v2 鍵鼠自動化；本庫既有 Windows 方案評估由 `T-20261212-01` 承接，不另開重複待辦）
- **相關交叉參照**：
  - [`notes/2026-12-12-yung13yubabie-line-summary-mcp-eval.md`](2026-12-12-yung13yubabie-line-summary-mcp-eval.md)（`T-20261212-01`：Windows 原生 `wxSQLite3` 唯讀解密 MCP 與安全邊界評估）

---

## 0. 原始資料盤點（靜態安檢、架構與平台邊界）

- **靜態安檢結果（`2026-12-13`，`73a32cc1`）**：
  - 工具：`python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <隔離暫存目錄>`
  - 結果：**退出碼 `1`（`[FAIL]`）**——已掃描 `47` 檔、`FAIL 1`、`REVIEW 2`、`未掃描 2` 個：
    1. `FAIL [REMOTE-EXEC]` `scripts/postinstall.js:111`：實碼檢閱確認該行是 macOS 找不到 `brew` 時的 `log(...)` 提示字串（印出 `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` 後即 `process.exit(1)`，**並非實際執行遠端腳本**）。
    2. `REVIEW [DYNAMIC-EXEC]`：`.git/hooks/pre-receive.sample:14` 與 `scripts/postinstall.js:111`。
    3. `UNSCANNED`：`doc_media/line-desktop-demo-4x.gif`（`35.9 MB`）與 `doc_media/line-desktop-mcp-demo-n8n-2x.gif`（`31.4 MB`）超過 5 MB 上限未掃描。
- **Fork 新增功能與加固項目（相對上游 `dtwang/line-desktop-mcp`）**：
  1. **macOS 前景截圖＋Apple Vision OCR CLI／掃描引擎（`src/scan/scan-engine.js`、`scripts/scan-once.js`、`native/*.swift`）**：
     - 針對新版 macOS LINE 訊息自繪、不進 Accessibility Tree 且失焦 1 秒即收起視窗的限制，改以 `cliclick` 點擊切換聊天室並用前景截圖＋Apple Vision OCR 擷取繁體中文訊息（**0 LLM token** 提取文字），結合 `launchd` HID 閒置門檻排程（`--idle-min`）與游標／前景視窗還原。
     - 含正規化子字串 `blocklist` 過濾（`73a32cc1` 修正，區分家族群與同字工作群）、`seen-chats` 去重，輸出結構化 JSON 與每日工作訊息日報 Markdown 至 `src/scan/state/out/`。
  2. **自動化安全與穩定性加固**：
     - `src/server.js` 將高風險 `send_message_auto` 改為預設停用，須明確設定 `LINE_MCP_ALLOW_AUTO_SEND=true` 才開放。
     - `src/automation/macos-line-automation.js` 加入 `osa()` 硬逾時包裝（防 LINE 彈窗卡死）與切換聊天室標題回讀驗證（防選錯房間）。
- **Windows 11（`win32`）實碼現況**：
  - `README.md` 與 `src/automation/windows-line-automation.js` 明確指出：**macOS OCR／閒置 CLI 為 macOS 限定**；Windows 路徑與上游相同，依賴本機安裝 **AutoHotkey v2（`autohotkey.exe`）** 透過 `WinActivate`、模擬點擊與編碼偵測（`chardet`／`iconv-lite`）操作前景 `LINE.exe` 視窗，且 `src/server.js` 首次啟動 `firstRunSetup()` 若找不到 `autohotkey.exe` 會呼叫 `scripts/setup-claude-extension.bat`。

---

## 1. 與 `yung13yubabie/line-summary` 對照及歸檔決議

| 對照維度 | `Sung-tsan/line-desktop-mcp`（本篇） | `yung13yubabie/line-summary`（`T-20261212-01`） |
| --- | --- | --- |
| **開源授權** | `MIT`（可依法保留聲明改寫／重用） | `license: null`（僅限唯讀研究，不可直接搬運碼） |
| **Windows 11 支援度** | 沿用上游 AutoHotkey v2 前景 GUI 操作；新增之零 Token OCR／閒置 CLI 為 **macOS 限定** | **Windows 11 原生專用**（掃 `LINE.exe` 記憶體金鑰唯讀解密 `wxSQLite3`） |
| **執行侵入性** | 需將 LINE 拉至前景並模擬鍵鼠點擊／截圖（macOS 具閒置門檻與焦點還原） | 不操作 UI、不搶焦點、不標記已讀 |
| **發訊與安全閘門** | `send_message_auto` 預設鎖定（`LINE_MCP_ALLOW_AUTO_SEND=true`）、`blocklist` 排除特定群組 | 純唯讀、`settings.json` 不可變白名單、`HMAC` 分頁、`_SafeCoreMCP` 錯誤遮罩 |

- **歸檔結論**：本倉庫在 Windows 11 上若要實測本機 LINE 讀取，`Sung-tsan/line-desktop-mcp` 最具特色的 Apple Vision OCR + 閒置 CLI 尚無法直接在 Windows 執行（Windows 端仍依賴 AutoHotkey v2 模擬鍵鼠，且 `firstRunSetup()` 會執行 `.bat` 設定腳本）；因此保留為集群 `1` `archived` 對照資產，與 `yung13yubabie/line-summary` 互補存檔。若後續要在 Windows 11 實測或移植此 CLI，可再針對 Windows 原生 OCR（如 Windows.Media.Ocr）／UI Automation 另案規劃。
