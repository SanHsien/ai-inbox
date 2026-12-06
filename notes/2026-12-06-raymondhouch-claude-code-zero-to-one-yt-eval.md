---
id: "2026-12-06-raymondhouch-claude-code-zero-to-one-yt-eval"
title: "雷蒙三十《Claude Code 零基礎入門（上＋下）69 分鐘完整教學》（雙集官方字幕、留言實測回饋與既有資源庫整合對照）歸檔備查"
source_url: "https://www.youtube.com/watch?v=xo7dE80ktu4"
source_urls:
  - "https://www.youtube.com/watch?v=xo7dE80ktu4"
  - "https://www.youtube.com/watch?v=80kCvbsuniw"
source_platform: "YouTube (柚智夫妻 X 雷蒙三十)"
author: "侯智薰（雷蒙 / Raymond Hou）"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 0
source_replies: 30
source_review_note: "2026-12-06 已透過 yt-dlp --compat-options no-certifi 取得兩支同日（2026-04-08）發布之系列影片完整中繼資料、章節目錄、雙集共 30 則置頂與熱門留言（各 15 則），並完整讀取官方 zh-TW 字幕全文（xo7dE80ktu4 共 775 行 / 10,545 字；80kCvbsuniw 共 691 行 / 9,056 字）；影片操作畫面未逐幀截圖觀看，介面操作與配置步驟依講者口述逐字稿與已審查之對應 GitHub 資源庫互證。"
status: archived
cluster: 1
cluster_role: "CC零基礎入門雙集"
short_title: "雷蒙CC零基礎上下集"
tags:
  - claude-code
  - mcp
  - skills
  - claude-md
  - onboarding
  - youtube
  - archived-eval
---

# 雷蒙三十《Claude Code 零基礎入門（上＋下）69 分鐘完整教學》（雙集官方字幕、留言實測回饋與既有資源庫整合對照）歸檔備查

> [!NOTE] 資料來源：本篇合併評估同日發布的上下兩集教學影片，已完整讀取官方 `zh-TW` 字幕全文（上集 [`xo7dE80ktu4`](https://www.youtube.com/watch?v=xo7dE80ktu4) `2,108` 秒／`775` 行；下集 [`80kCvbsuniw`](https://www.youtube.com/watch?v=80kCvbsuniw) `2,051` 秒／`691` 行）與雙集各前 `15` 則留言（含作者置頂回覆）；**未逐幀觀看影片畫面**，介面外觀細節依講者口述為準。另其配套資源站 [`cc.lifehacker.tw`](https://cc.lifehacker.tw/)／[`Raymondhou0917/claude-code-resources`](https://github.com/Raymondhou0917/claude-code-resources) 與跨工具遷移設計已分別於本庫既有筆記完整審查收錄（見下方交叉參照）。

- **來源連結**：
  - **上集（`2026-04-08`，`35:08`，觀看 `826,711` 次）**：[`Claude Code 零基礎入門（上）｜詳細配置教學`](https://www.youtube.com/watch?v=xo7dE80ktu4)
  - **下集（`2026-04-08`，`34:11`，觀看 `137,975` 次）**：[`Claude Code 零基礎入門（下）｜實戰應用`](https://www.youtube.com/watch?v=80kCvbsuniw)
  - **說明欄／置頂延伸連結**：學習資源站 [`cc.lifehacker.tw`](https://cc.lifehacker.tw/)、Notion 教材 [`raymondhouch.notion.site/cc-tutoring`](https://raymondhouch.notion.site/cc-tutoring)、部署文 [`zeabur-cloudflare-deploy-guide`](https://raymondhouch.com/lifehacker/digital-workflow/zeabur-cloudflare-deploy-guide/)（`2026-04-01` 發布，付費課程升級包推銷段落已略過）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 已封存 (Archived)`（本系列對應之開源倉庫與全套 Issue／PR 已於 [`2026-11-15`](./2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md) 完成實查、跨代理 SSOT 與 MCP 對等盤點已由 [`2026-12-04`](./2026-12-04-raymondhouch-claude-code-codex-migration-eval.md) 的 `T-20261204-02` 追蹤、HTML 設計與多代理記憶規範亦各歸既有任務，因此歸檔保留影片口述要點與留言安全警訊，不另開重複任務）
- **相關交叉參照**：
  - [`notes/2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md`](./2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md)（`done`：`Raymondhou0917/claude-code-resources` 授權 `CC BY-NC-SA 4.0` 與 39 則 Issue/PR 踩坑紀錄）
  - [`notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](./2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)（`pending`，`T-20261204-02`：跨代理 SSOT 與 MCP 對等檢查）
  - [`notes/2026-10-23-zeabur-october-2026-security-incident.md`](./2026-10-23-zeabur-october-2026-security-incident.md)（本庫已記錄 Zeabur 資安事件與 `2026-12-31` 停運，下集置頂部署文僅作 `2026-04` 歷史參考）

---

## 0. 雙集結構與留言區關鍵回饋盤點

```text
[上集 xo7dE80ktu4 (35m08s)：零基礎 Mac 實機配置]
  ├── 定位演進：Chat (無手腳圖書館) ─▶ Cowork (外包整理) ─▶ Code (本地資料＋API＋Skill 團隊)
  ├── 防釣魚與計費：Google 廣告搜尋陷阱提醒 (認明 claude.ai / claude.com)、新手先訂閱 $20 Pro 而非 API Pay-as-you-go
  ├── 終端機與專案隔離：改用 Mac Cmux（修 Shift+Enter 換行／反白自動複製／多視窗分割）、禁於系統根目錄開啟、設 cc + No Flicker 別名
  ├── 權限與記憶搬家：ChatGPT/Gemini 記憶轉存 CLAUDE.md、安裝 23 條防誤刪黑名單＋四段權限切換（Plan/Default/Accept Edits/Bypass）
  └── 連網與工作區分：WordPress 簡單頁面直接抓 vs 動態網站靠 Firecrawl（500/月免費）+ Playwright MCP

[下集 80kCvbsuniw (34m11s)：從工作流實作到團隊整合]
  ├── 長貼文輸入與認證痛點：終端機外接編輯器解決壓行、/mcp 貼回 OAuth URL 時留意多餘換行/空白、憑證放 .env 禁上傳
  ├── 武器庫自覺：「先給能力 → 呼叫盤點權限 → 明令寫回 CLAUDE.md」防 AI 遺忘已裝工具（Gmail / Calendar / Notion / WordPress / Figma）
  ├── 兩個無手寫碼實戰：
  │     ├── Skill /morning ＋ Figma→HTML 固定版型換字換數據生封面圖（1920x1080，不動 CSS 結構）
  │     └── 截圖做「雙公司切換報價單合約單檔 HTML 產生器」（3 分鐘改完＋左側歷史清單＋PDF 匯出）
  └── 上下文與資產檢視：截圖複刻彩色 Statusline（>80% / ~50萬中文字主動 /compact）＋ Obsidian 掛載資料夾看表格與日報
```

- **留言區重點回饋（雙集前 30 則熱門／置頂）**：
  - **Windows 門檻落差（`@mrwenz99`）**：直言影片全示範 macOS＋`Cmux`，Windows 使用者安裝 `WSL`、`Node.js` 與連接 IDE 障礙極高（作者於置頂導向 `cc.lifehacker.tw` 補充 Windows 指引；對照本庫 `2026-11-15` 筆記，Windows PowerShell 實測亦暴露出缺資源回收筒、`Desktop` 版 MCP 失敗等差異）。
  - **新手直開 `Bypass` 的安全張力（`@JingFeiYang`）**：肯定教學詳盡同時明確質疑影片「為教學不煩直接開啟 `Bypass permissions`、把完整 Google Analytics／Terminal 權限授權下去」的誤刪與越權風險——這與本庫全域規範「嚴禁隨意下放無保護全自動寫刪權限，且安全護欄不靠 prompt 或單純 23 條黑名單字串」立場完全吻合。
  - **學習曲線與實用正向（`@linlu01`、`@藍湘潔`、`@IngemarV`）**：多名非工程背景觀眾實測跟做（包含民宿業者做出電子鎖＋PMS＋LINE@ 派工原型），印證「把文章／踩坑包寫給 AI 讀（`Raw` Markdown）」與「先花 1 週喂好工作偏好＋工具權限當新人帶」心法對非技術者的高度說服力。

---

## 1. 與本庫既有知識的對照與補充價值（歸檔摘要）

1. **「將採購與踩坑文件寫給 AI 讀（Human Summary ＋ Raw Markdown 給 AI 執行）」**：
   - 上集（`450–521` 行）與下集（`553–566` 行）清楚示範教學文檔雙層結構：**前半寫給人看決策脈絡與注意事項，後半附 GitHub `Raw` 連結直接丟給 Coding Agent 依環境安裝除錯**；對照維護者現行規則與規格管理完全契合。
2. **「截圖複刻終端機 UI 與單檔模板結構（只換文不動版）」**：
   - 下集示範將理想 HTML 圖卡／Statusline 截圖貼進對話並明確約束「**只修改內容文字與數據、不動既有 CSS 與排版結構**」，能有效避免每週重新微調生圖跑版；與本庫現有單檔 HTML 規範及 `T-20261129-03`／`T-20261206-08` 互補。
3. **版本演進時效提醒**：
   - 本系列錄於 `2026-04-08`，文末置頂之 `Zeabur` 部署指南已早於 `2026-10` 兩起資安事故與 `2026-12-31` 平台停運公告；後續自架／公開部署應改循本庫 `2026-10-23` 資安筆記與 Cloudflare Tunnel／VPS 方案，不沿用舊部署建議。
