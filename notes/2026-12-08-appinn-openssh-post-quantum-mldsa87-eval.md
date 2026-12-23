---
id: "2026-12-08-appinn-openssh-post-quantum-mldsa87-eval"
title: "小眾軟體評估：《OpenSSH 新增 ML-DSA-87 + ECDSA P-384 複合後量子簽章》與本機 10.6p1 實測"
source_url: "https://www.appinn.com/openssh-post-quantum-mldsa87/"
source_urls:
  - "https://www.appinn.com/openssh-post-quantum-mldsa87/"
  - "https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94"
  - "https://ecdlp.live/"
source_platform: "appinn.com (小眾軟體) / GitHub (openssh-portable)"
author: "青小蛙"
analyzed_at: "2026-12-08"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 4
source_replies: 7
source_review_note: "2026-12-23 補讀後共看過 4 張畫面或圖片、7 則留言／平台顯示 7。先前紀錄：2026-12-08 透過瀏覽器完整讀取 appinn.com 正文與全部 4 張配圖，並透過 gh api 查證 openssh/openssh-portable commit fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94 與執行本機 Windows 11 ssh -Q key 唯讀實測；僅文章底部外連至 meta.appinn.net/t/topic/97930 的 7 則社區評論（文章頁未內嵌）未展開讀取。因屬尚未正式發布／預設未啟用的上游演算法追蹤，且已有同系列 PQC 筆記承接後續遷移評估，本篇歸檔不重複開立待辦。"
status: archived
cluster: 3
cluster_role: "PQC簽章追蹤"
short_title: "OpenSSH ML-DSA-87評估"
tags:
  - openssh
  - post-quantum-cryptography
  - ml-dsa
  - ecdsa-p384
  - ssh-keygen
  - windows-11
---

# 小眾軟體評估：《OpenSSH 新增 ML-DSA-87 + ECDSA P-384 複合後量子簽章》與本機 10.6p1 實測

- **來源文章**：[OpenSSH 新增更强的后量子算法，这次轮到 SSH 密钥了（小众软件）](https://www.appinn.com/openssh-post-quantum-mldsa87/)（`2026-12-07T13:00:15+08:00` 發布，`2026-12-07T13:28:32+08:00` 更新；作者：`青小蛙`）
- **上游提交**：[`openssh/openssh-portable` commit `fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94`](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94)（`2026-12-05T09:43:34Z`，`OpenBSD-Commit-ID: 0075372b7bb07ffdacc69f9ef429803b86e65e01`）
- **分析日期**：`2026-12-08`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（上游開發版動態追蹤，尚未正式發布與預設啟用，目前無須更換現有 SSH 金鑰）
- **關聯筆記**：[`2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`](2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md)（同系列 OpenSSH 後量子金鑰交換 KEX 與本機 PQC 評估）

---

## 0. 原始資料盤點（文章重點、上游 Commit 與本機實測）

- **文章核心重點**：
  - 說明 SSH 的三道安全防線：**密鑰交換（ML-KEM，已先支援）**、**伺服器身份認證（ML-DSA）**、**用戶身份認證（ML-DSA）**；前篇聚焦密鑰交換，本篇聚焦數位簽章與身分認證金鑰。
  - 介紹 OpenSSH 於 `2026-12-05` 在開發版合入更高安全等級的後量子複合簽章方案 **`ML-DSA-87 + ECDSA P-384`**（NIST 等級 `5`、傳統部分約 `192` 位強度），相較此前已在開發代碼中的 **`ML-DSA-44 + Ed25519`**（NIST 等級 `2`、約 `128` 位強度），代價是公鑰與簽章體積更大。
  - 未來生成指令為 `ssh-keygen -t mldsa87-p384`；驗證本機支援演算法的指令為 `ssh -Q key | Select-String mldsa`（PowerShell）或 `ssh -Q key | grep mldsa`（macOS/Linux）。
  - 整理 OpenSSH 新演算法進入 Ubuntu LTS 週期：`Ed25519`（3 個月、但近 10 年後才成預設）、`sntrup761`（13 個月）、`ML-KEM-768`（19 個月），原文章作者推估 `ML-DSA-87` 至少要到 `Ubuntu 28.04 LTS` 才可能普及（屬媒體預估，非官方發布承諾），且後量子簽章同樣需要**雙邊（客戶端與伺服器）共同支援**。
  - 補充 `ML-DSA` 矩陣命名（`44`→`4×4`、`65`→`6×5`、`87`→`8×7`）與 [`ecdlp.live`](https://ecdlp.live/) 挑戰時間對比（尚無提交解答且網站本身明示該狀態不代表不存在解法；生產級線性對數演算法仍維持傳統安全邊界）。
- **4 張配圖盤點**：封面指令示意圖（`ssh-keygen -t mldsa87-p384`）、SSH 三道防線圖、ECDLP 挑戰平台截圖（`2026-12-07`）、終端機 `ssh -Q key | grep mldsa` 輸出圖（顯示 `ssh-mldsa44-ed25519@openssh.com` 與 `cert-v01`）。
- **上游 Commit 一手查證（`gh api`）**：
  - 提交訊息明確註記：`Add support for composite ML-DSA 87 / ECDSA p384 signatures based on draft-ietf-sshm-composite-sigs-01 as "ssh-mldsa87-p384" with the corresponding "ssh-mldsa87-p384-cert" certificate type`，並明確標示 **`Not yet enabled by default.`**，橫跨 19 個核心原始碼檔案（含 `libcrux-mlkem-mldsa.c`、`ssh-mldsa-eddsa.c`、`ssh-keygen.c`、`sshkey.c`）。
- **本機 Windows 11 唯讀實測（`2026-12-08` 初測，經 `2026-12-13` 重測更正）**：
  - 系統內建 `ssh.exe`（`OpenSSH_for_Windows_9.5p2`）：`ssh -Q key | Select-String mldsa` **無任何結果**。
  - Git for Windows 隨附套件 `C:\Program Files\Git\usr\bin\ssh.exe`（`& "C:\Program Files\Git\usr\bin\ssh.exe" -V` 實測輸出：`OpenSSH_10.6p1, OpenSSL 3.5.9 29 Sep 2026`）：`& "C:\Program Files\Git\usr\bin\ssh.exe" -Q key | Select-String mldsa` 實測實際輸出為 **2 筆**：`ssh-mldsa44-ed25519`、`ssh-mldsa44-ed25519-cert`（符合 [OpenSSH 10.6 官方發布說明](https://www.openssh.org/txt/release-10.6) 已移除舊 `@openssh.com` 後綴之變更；前版誤將文章配圖中的舊版 `@openssh.com` 名稱併入本機紀錄，予以更正。另 `ssh-mldsa87-p384` 於 `10.6p1` 之後才合入上游開發版，故此版尚未收錄）。註：本機歷史檢測結果僅屬實測快照。

---

## 1. 對現有系統的啟發與歸檔決議

- **無須立即更換現有 SSH 金鑰**：`ssh-mldsa87-p384` 仍屬剛合入開發版、預設未啟用的草案實作（`draft-ietf-sshm-composite-sigs-01`），且遠端託管平台（如 GitHub）與常見伺服器 LTS 發行版尚需時間跟進支援。
- **與既有 PQC 路線銜接**：相較 KEX（`ML-KEM`，防禦「現在側錄、未來量子解密」的立即風險），簽章防線主要防禦量子電腦普及後的即時冒充攻擊；本機後續遷移評估仍統一由 [`2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`](2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md) 的既有待辦承接，本篇歸檔留存實測基準即可。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 4 張畫面或圖片、7 則留言／平台顯示 7。
- 影響：補強原結論，未推翻。
- meta.appinn.net 評論（Florian）：新產生 mldsa87-p384 金鑰不會讓 ed25519 失效；伺服器不認得新類型時只提供該把會登入失敗，兩端支援前 ed25519 與 authorized_keys 舊行別刪
- meta.appinn.net（Florian）：身分金鑰與金鑰交換是兩回事、不能互相替代，換身分金鑰不改變會話金鑰協商
- meta.appinn.net（qianlongzt）：Debian 可用 apt install -t trixie-backports ssh 取得 10.6p2（個人回報，未查證）
- meta.appinn.net（RachelSherman）：目前發行版釋出版本多半還用不了，含先前的 mldsa44-ed25519，可能要到 10.6 左右
- 其餘為作者回應補時間表與換金鑰閒聊
