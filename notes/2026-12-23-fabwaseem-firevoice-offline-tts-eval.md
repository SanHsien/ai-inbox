---
id: "2026-12-23-fabwaseem-firevoice-offline-tts-eval"
title: "Waseem Anjum（@fabwaseem）《FireVoice》離線語音工作室評估：MIT 軟體本體、多款非商用模型權重與 cloud.rs 掃描"
source_url: "https://www.threads.com/@fabwaseem/post/DhOCrE-CIdk"
source_urls:
  - "https://www.threads.com/@fabwaseem/post/DhOCrE-CIdk"
  - "https://github.com/fabwaseem/firevoice"
  - "https://firevoice.fabwaseem.com"
source_platform: "Threads"
author: "Waseem Anjum (@fabwaseem)"
analyzed_at: "2026-12-23"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-23"
source_images: 5
source_replies: 3
source_review_note: "2026-12-23 透過未登入瀏覽器完整讀取主貼文（DhOCrE-CIdk，2026-12-22 01:43 UTC+8，5,365 瀏覽／53 讚／3 留言／81 分享）、5 張輪播圖卡與 3 則直接留言（並記錄相關串文 @kingai.au 之非商用授權提醒）；以 gh api 查驗 fabwaseem/firevoice 中繼資料，shallow clone（-c core.hooksPath=NUL -c core.symlinks=false）後檢視 README.md、src-tauri/src/cloud.rs、模型授權表與執行 verify_agent_skill_pack_safety.py --pack 靜態掃描，完成後刪除暫存目錄。"
status: archived
cluster: 2
cluster_role: "離線語音工作室評估"
short_title: "FireVoice離線語音與授權核對"
tags:
  - tts
  - voice-cloning
  - dictation
  - offline-ai
  - mcp-server
  - license-risk
  - security-audit
---

# Waseem Anjum（`@fabwaseem`）《FireVoice》離線語音工作室評估

- **來源貼文**：[Threads `@fabwaseem`（`DhOCrE-CIdk`）](https://www.threads.com/@fabwaseem/post/DhOCrE-CIdk)（`2026-12-22 01:43 UTC+8`，5,365 瀏覽／53 讚／3 留言／10 轉發／81 分享）
- **官方倉庫**：[`fabwaseem/firevoice`](https://github.com/fabwaseem/firevoice)（`14` stars、`4` forks、`MIT`、HEAD `77a9773`、`pushed_at: 2026-12-22`）｜官網：[firevoice.fabwaseem.com](https://firevoice.fabwaseem.com)
- **分析日期**：`2026-12-23`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（功能完整且支援 MCP，但目前星數極低、首度啟動需下載數 GB 模型且含多款非商用權重與雲端事件模組，僅存參備查，不予安裝）

---

## 0. 功能定位與硬體門檻

- **定位**：跨平台桌面端（Windows 10/11、macOS Apple Silicon、Linux）本機語音工作室，整合 TTS（100+ 聲音）、聲音克隆／設計、全域聽寫（hold-to-talk）、多角色對話、影片配音、音效／背景音樂生成、語音轉文字（含時間戳／講者分離）與 **MCP 整合**（供 Claude / Cursor 呼叫）。
- **硬體與安裝**：首次啟動會下載數 GB 引擎與語音庫至自有資料夾（不污染本機 Python）；有 NVIDIA GPU 可跑較完整引擎，無獨顯則退回 CPU 引擎。

---

## 1. 原始碼實查與靜態安全掃描

- **`verify_agent_skill_pack_safety.py --pack` 結果**：**`EXIT=1`（`FAIL 6`、`REVIEW 4`、`UNSCANNED 73`，掃 490 檔）**
  - `FAIL [REMOTE-EXEC]`：`docker/linux/Dockerfile:19,23`（安裝 Node 22 與 Rustup）、`scripts/test-linux.sh:11`（安裝 `uv`）、`src/components/settings/ApiSection.tsx:9`（TS 型別宣告誤報）。
  - `FAIL [CRED-ACCESS]`：`src-tauri/src/cloud.rs:174,185` 呼叫 Windows DPAPI `CryptUnprotectData`（搭配 `CryptProtectData`，entropy 標籤 `"FireVoice cloud v1"`，屬 App 自有資料加解密，非讀取瀏覽器 Cookie）。
  - `REVIEW [DYNAMIC-EXEC]`：`backend/src/firevoice/server.py:150`（`eval(p.annotation, ...)`）與 `.git/hooks/pre-receive.sample`。
  - `REVIEW [DEFENSE-OFF]`：`README.md:101` 與 `docs/DEVELOPMENT.md:202` 指示 macOS 使用者執行 `xattr -cr /Applications/FireVoice.app` 繞過未簽章隔離標記。
  - `UNSCANNED`：73 個 `.wav`/`.mp3`/`.webp`/`.png`/`.bmp` 音訊與圖示二進位檔。
- **貼文宣稱核對（「Nothing leaves your computer」）**：主推論確實在本地執行，但 `src-tauri/src/cloud.rs` 存在 **`cloud-queue.json` 雲端事件佇列**（受 `consent` 旗標控管，設為 `false` 時刪除）。

---

## 2. 授權與商用風險核對（印證 `@kingai.au` 警告）

- **軟體本體**：目前為 **`MIT`**（`CHANGELOG.md` 記載曾於舊版改為 proprietary 後重新開源為 MIT）。
- **底層下載模型（不可一概商用）**：實查 `backend/README.md` 與各引擎腳本，以下引擎權重明確標示為 **非商用（non-commercial / CC-BY-NC）**：
  - `omnivoice`（OmniVoice 0.6B，`CC-BY-NC`）
  - `f5`（F5-TTS v1 Base，`CC-BY-NC`）
  - `breeze`（Breeze TTS 2 3B，研究／非商用）
  - `indextts`（IndexTTS-2，Bilibili 非商用授權）
  - `AudioLDM 2` / `MusicGen`（音效與音樂，僅限非商用）

---

## 3. 歸檔決議

- **維持 `archived`**：專案尚屬極早期（`14` stars），且商用影片／配音前必須逐一核對所選底層引擎權重授權；若未來需要「離線語音＋MCP」或「繁中聽寫」，再比對既有開源方案並確認是否具備商用許可權重。
