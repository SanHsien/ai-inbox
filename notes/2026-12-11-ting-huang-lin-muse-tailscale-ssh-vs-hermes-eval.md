---
id: "2026-12-11-ting-huang-lin-muse-tailscale-ssh-vs-hermes-eval"
title: "丁煌霖《放棄 Hermes 改用 Muse + Tailscale + 本機 OpenSSH》評估：雲端代建 SSH 金鑰風險與本地自架對照"
source_url: "https://www.facebook.com/groups/1004632619386221/permalink/1018763611306455/"
source_urls:
  - "https://www.facebook.com/groups/1004632619386221/permalink/1018763611306455/"
source_platform: "Facebook (台灣 Grok Taiwan)"
author: "丁煌霖"
analyzed_at: "2026-12-11"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-23"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 22
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 22 則／平台顯示 27，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-11 透過未登入瀏覽器完整讀取社團貼文全文（頁面顯示相對時間 2 天，推算約 2026-12-09 發表；107–112 讚、25 留言、46 分享，0 外部 repo URL，含 tailscale.com 連結）與 1/1 張五步驟圖卡；受 Facebook 強制登入牆限制，貼文頁僅展開 6/17 則主留言＋2 則子回覆，圖片頁另見 1 則主留言（合計 9 筆可見留言／回覆），無法取得作者帳號連結與精確時間戳記。"
status: archived
cluster: 1
cluster_role: "Muse+SSH遠控評估"
short_title: "放棄Hermes改Muse+SSH評估"
tags:
  - muse-bot
  - hermes-agent
  - tailscale
  - openssh
  - security-boundary
  - facebook
---

# 丁煌霖《放棄 Hermes 改用 Muse + Tailscale + 本機 OpenSSH》評估：雲端代建 SSH 金鑰風險與本地自架對照

- **來源貼文**：[台灣 Grok Taiwan 社團貼文（丁煌霖）](https://www.facebook.com/groups/1004632619386221/permalink/1018763611306455/)（相對時間 `2 天`，推算約 `2026-12-09` 發表；`107–112` 讚、`25` 留言、`46` 分享）
- **分析日期**：`2026-12-11`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（個人工作流取捨分享，向閉源雲端開放本機互動 SSH 具高風險權限暴露疑慮，且本機已有本地 Hermes 等可控方案，不予採納）
- **相關交叉參照**：
  - [`notes/2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md`](2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md)（`Muse + Tailscale + Agentic Windows MCP` 整機權限暴露評估）
  - [`docs/windows-ssh-pqc-assessment.md`](../docs/windows-ssh-pqc-assessment.md)（Windows 11 OpenSSH 安全與 `C:\ProgramData\ssh` ACL 邊界）

---

## 0. 原始資料盤點（貼文主張、5 步驟作法與留言區反饋）

- **核心轉換主張**：作者因認為自架 `Hermes` / `OpenClaw`（龍蝦）須自行維護 gateway、模型端點、API key 與排程除錯過於繁瑣，改為在主力電腦安裝 **Tailscale（免費版）＋ 開啟 OpenSSH Server（Windows）／遠端登入（Mac）**，讓雲端 **Muse** 以獨立裝置加入 Tailscale 私人網路、**代建 SSH 金鑰並將公鑰寫入本機 `authorized_keys`**，再從雲端透過 SSH 遠端下指令呼叫本機轉檔、轉錄與影片渲染（同時以 Chrome 插件操作本機已登入 Chrome）。
- **作者自承之 Muse 限制**：無法綁定 Telegram、關機即無法操作本機、不能自由更換或接免費/低價模型、資料須經 Meta 雲端處理、客製度受產品限制。
- **留言區關鍵回饋（`9/25` 則可見訊息）**：
  - **`陳秉宏`**：直言「感覺一整個就是把自己電腦的門打開讓黑客進來參觀的 feeling」。
  - **`Jason Lin`**：指出「Hermes 設定難度已經比 OpenClaw 簡單多了，尤其是 gateway，你這個（Tailscale + OpenSSH）看起來更複雜」。
  - **`魏近庭`**：指出「Hermes 用同樣的設定也是可以執行」。

---

## 1. 安全與架構評估（不採納決議）

1. **「由雲端閉源 Agent 代建公鑰＋寫入主力機 `authorized_keys`」之權限過寬風險**
   - 與 [`2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md`](2026-12-10-hao0321-muse-tailscale-windows-mcp-editkin-eval.md) 的 Windows MCP 橋接同屬高風險暴露模式：OpenSSH 會以登入之作業系統帳號權限執行（見 [OpenSSH `sshd(8)` LOGIN_PROCESS](https://man.openbsd.org/sshd.8#LOGIN_PROCESS)；須區分標準帳號與使用 `administrators_authorized_keys` 之 Windows 管理員帳號）。一旦雲端提示詞遭注入或誤操作，遠端指令**可能存取該登入帳號權限可讀的敏感檔案**；至於能否進一步解密或濫用受保護的瀏覽器 Cookie（例如 Chrome 採應用程式綁定加密，見 [Chrome 安全說明](https://security.googleblog.com/2024/07/improving-security-of-chrome-cookies-on.html)）、具密語保護的私鑰或跨帳號資料，仍取決於額外加密保護與系統權限條件。對主力工作機而言，直接放行互動 Shell 仍屬過寬攻擊面。
   - 若真需跨機遠端執行，必須配合 **獨立低權限隔離帳號／隔離 VM＋Tailscale ACL 限制僅連指定埠／指令白名單**，而非以主力使用者帳號直接開通完整 SSH 並放行雲端金鑰。
2. **本機執行能力 vs 隔離與模型端點邊界**
   - 在 Windows 11 原生執行 **Hermes / Antigravity / Claude Code / Codex** 等本機工具，可直接調用本機 GPU（如 Whisper 轉寫、影片渲染），並免去「Meta 雲端 → Tailscale → 本機 OpenSSH」多跳開放連入埠的遠端通道，同時保留模型端點選擇與控制權。
   - 但須明確區分：**本機安裝執行並不等於自動具備完整作業系統目錄隔離或資料不出境**。以 [Hermes 官方安全文件](https://hermesagent.com/docs/user-guide/security)與 [模型設定文件](https://hermesagent.com/docs/user-guide/configuring-models)為例，檔案寫入防護不等於完整沙盒，終端仍以同一作業系統帳號執行，且若設定使用雲端模型端點，上下文仍會送往對應供應商。受限工作區與本地模型隔離須另行配置與實機驗證，未驗證前不當作既成安全保證。
- **歸檔結論**：維持 `archived` 存檔備查，不建立待辦任務。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 22 則／平台顯示 27，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- 留言者：已照做讓 Muse 走 SSH 執行本機指令，並把 Muse、Hermes、Codex 接進同一個 Slack 頻道，由 Muse 指揮
- 留言者：Muse 資安嚴格、出處要授權，沒有 YOLO 模式
- 多位留言者：質疑把雲端 agent 加進 Tailscale 權限過大，存銀行往來資料的筆電尤其不該接
- 留言者：不舒服之後所有 token 消費都交給 Meta；留言者 認為依賴的人多了必然收費
- 以上留言內容為個人說法，未另行查證。
