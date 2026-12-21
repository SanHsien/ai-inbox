---
id: "2026-12-21-gnimnek-wang-gemini-rdc-remote-mcp-eval"
title: "Gnimnek Wang《Gemini + Remote Desktop Commander（RDC）》評估：OpenAI 12/14 合併額度查核、第三方中繼資安邊界"
source_url: "https://www.facebook.com/groups/1713764039757273/permalink/1909871490146526/"
source_urls:
  - "https://www.facebook.com/groups/1713764039757273/permalink/1909871490146526/"
  - "https://mcp.desktopcommander.app/"
  - "https://desktopcommander.app/help/getting-started/connect-to-gemini"
  - "https://community.openai.com/t/please-keep-chatgpt-and-codex-usage-limits-separate-in-december-2026/1411466"
source_platform: "Facebook (Codex 中文社群)"
author: "Gnimnek Wang"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 1
source_replies: 6
source_review_note: "2026-12-21 透過已登入瀏覽器完整讀取 Codex 中文社群貼文（1909871490146526，2026-12-07 18:42，144 讚／14 留言／58 分享）、附圖 Gemini 網頁版操作 D:\\PARA 截圖與「所有留言」串；另透過網頁搜尋查證 OpenAI 2026-12 額度合併公告與 Desktop Commander Remote MCP 架構，未執行 npx 遠端安裝。"
status: archived
cluster: 1
cluster_role: "Gemini接RDC評"
short_title: "Gemini接RDC與額度合併查核"
tags:
  - gemini
  - mcp-server
  - remote-desktop-commander
  - openai-codex
  - quota
  - security-boundary
---

# Gnimnek Wang《Gemini + Remote Desktop Commander（RDC）》評估

- **來源貼文**：[Facebook Codex 中文社群 — Gnimnek Wang（`1909871490146526`）](https://www.facebook.com/groups/1713764039757273/permalink/1909871490146526/)（`2026-12-07 18:42`，144 讚／14 留言／58 分享）
- **工具來源**：[Desktop Commander Remote MCP](https://mcp.desktopcommander.app/) ｜ [Gemini 連接說明](https://desktopcommander.app/help/getting-started/connect-to-gemini)
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（本機已另有 `shino369/gemini-local-mcp` 評估待辦 `T-20261214-01`；本方案透過第三方雲端中繼控管本機檔案與終端機，僅留存架構與額度事實查核，不予安裝）
- **相關交叉參照**：
  - [`notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md`](2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)（Gemini Web 自訂 MCP + Tailscale Funnel 本地橋接評估 `T-20261214-01`）

---

## 0. 核心用法與事實查核

1. **玩法核心**：在 Google Gemini 網頁版（附圖模型為 `Neon 中等`）透過 `Desktop Commander Remote MCP` 存取本機檔案系統與執行 Windows/Linux/WSL 指令（如 `gh`、`FFmpeg`），藉此與 Antigravity 基本額度分流。
2. **OpenAI 額度合併說法查核（貼文 vs 留言 vs 官方）**：
   - 貼文預估 `12/10` 合併；留言 `CarefreeElk3350` 稱「已不合併」並附社群請願串。
   - **實查官方公告**：OpenAI 確實自 **`2026-12-14`** 起陸續將 **Plus / Pro / Business** 之 ChatGPT 與 Codex（及 Work／進階推理／語音／生圖）併入**單一共用 token 池**（Free / Go / Enterprise / Edu 除外）；一般 **`Instant` 即時對話維持不限額**（與留言 `Max Wang` 回報一致）。

---

## 1. 資安與信任邊界（與自建本機橋接之差異）

- **第三方中繼風險**：Remote Desktop Commander 採 `https://mcp.desktopcommander.app/mcp` 託管中繼搭配本機 `npx @wonderwhy-er/desktop-commander@latest remote`（OAuth 裝置配對）；等於授權**第三方雲端中繼**轉發對本機檔案系統與 shell 的指令，風險高於自建且僅綁定必要目錄之本機 MCP。
- **留言雜訊略過**：留言 `GenuinePapaya8314` 夾帶之 punycode 下載連結（`xn--gwc-corp-...`）屬不明推廣雜訊，不予採納。

---

## 2. 歸檔決議

- **維持 `archived`**：不於本機執行 `npx @wonderwhy-er/desktop-commander@latest remote`；若未來需要將 Gemini Web 接回本機唯讀資料，優先參考既有 [`T-20261214-01`](2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md) 的自建橋接路徑。
