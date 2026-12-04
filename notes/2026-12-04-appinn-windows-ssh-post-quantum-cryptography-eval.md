---
id: "2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval"
title: "小眾軟體《Windows SSH 啟用後量子加密》查證與本機環境實測：Win32-OpenSSH Preview 邊界、PATH 優先序與 Git for Windows 10.6p1 對照"
source_url: "https://www.appinn.com/windows-ssh-post-quantum-cryptography/"
source_platform: "appinn.com (小眾軟體)"
author: "青小蛙"
analyzed_at: "2026-12-04"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-04"
source_review: full
source_reviewed_at: "2026-12-04"
source_images: 5
source_replies: 0
source_review_note: "2026-12-04 已完整讀取 appinn.com 文章正文、5 張文章圖片（封面圖 1 張＋Windows Terminal 實測截圖 4 張；未計入頁尾微信二維碼與相關推薦縮圖）與關聯 Discourse 討論串 meta.appinn.net/t/topic/97697.json（posts_count=1，僅自動同步主貼，0 則外部留言）；並已查證 GitHub PowerShell/Win32-OpenSSH Releases、OpenSSH pq.html、Microsoft 官方升級指南與本機 Windows 11 實況。"
status: pending
cluster: 3
cluster_role: "SSH後量子加密"
short_title: "Windows SSH PQC評估"
tags:
  - windows-11
  - openssh
  - post-quantum-cryptography
  - ml-kem
  - sntrup761
  - git-for-windows
  - winget
---

# 小眾軟體《Windows SSH 啟用後量子加密》查證與本機環境實測：Win32-OpenSSH Preview 邊界、PATH 優先序與 Git for Windows 10.6p1 對照

- **來源文章**：[向 PQC 迁移：一行配置，为 Windows 的 SSH 连接启用后量子加密（小众软件）](https://www.appinn.com/windows-ssh-post-quantum-cryptography/)（發布時間 `2026-12-04T14:20:15+08:00`；作者：`青小蛙`）
- **一手官方核對（`2026-12-04`）**：
  - [`PowerShell/Win32-OpenSSH` Releases](https://github.com/PowerShell/Win32-OpenSSH/releases)（[`10.4.0.0p1-Preview`](https://github.com/PowerShell/Win32-OpenSSH/releases/tag/10.4.0.0p1-Preview) 發布於 `2026-10-20`；[`10.0.0.0p2-Preview`](https://github.com/PowerShell/Win32-OpenSSH/releases/tag/10.0.0.0p2-Preview) 發布於 `2025-10-27`）
  - [OpenSSH Official Post-Quantum Cryptography](https://www.openssh.org/pq.html)
  - [Microsoft Learn: Upgrade in-box OpenSSH to the latest OpenSSH release](https://learn.microsoft.com/en-us/troubleshoot/windows-server/system-management-components/upgrade-in-box-openssh-to-latest-openssh-release)
- **分析日期**：`2026-12-04`
- **當前狀態**：`🔴 未做 (Pending)`
- **相關交叉參照**：
  - [`docs/windows-24x7-agent-ops-spec.md`](../docs/windows-24x7-agent-ops-spec.md)（Windows 11 原生執行與不擅改系統設定原則）
  - [`notes/2026-10-21-agent-relay-pipeline-phase4.md`](./2026-10-21-agent-relay-pipeline-phase4.md)（`SanHsien/agent-relay` SSH 簽章與跨機器協作）

---

## 0. 原始資料盤點（正文、5 張圖片、討論串與一手官方及本機實測核對）

- **文章正文與討論串**：
  - 文章主張 Windows 10/11 系統內建 OpenSSH 版本偏舊（實測為 `9.5p2`）不支援後量子金鑰交換（PQC KEX），建議透過 `winget install "openssh preview" --override "ADDLOCAL=Client"` 升級至 `Win32-OpenSSH 10.4` 以抵禦「現在收集、未來解密（Harvest Now, Decrypt Later）」風險；並指出預載之 `Git for Windows` 常已內含較新支援 PQC 之 `ssh.exe`。
  - **討論串（`0` 則外部回覆）**：文章留言區連結至 [`meta.appinn.net/t/topic/97697`](https://meta.appinn.net/t/topic/97697)（`posts_count: 1`，僅作者自動同步主貼，尚無網友回覆或實測補充）。
- **圖片逐張盤點（`5/5` 張文章圖，皆已下載並視覺判讀）**：
  1. **圖 1（文章封面）**：標語「一行命令，启用 SSH 后量子加密」，圖示 `winget install "openssh preview"` 與 `OpenSSH 10.4 安装完成`。
  2. **圖 2（`1.30.31-PM`）**：Windows PowerShell 5.1 執行 `ssh -vT git@github.com 2>&1 | Select-String "kex: algorithm:"`，顯示 `debug1: kex: algorithm: curve25519-sha256`（傳統非 PQC 演算法）。
  3. **圖 3（`1.52.24-PM`）**：Windows 11 專業版 Insider Preview `26H2`（`OsBuildNumber 26340`）實測 `ssh -V` 為 `OpenSSH_for_Windows_9.5p2, LibreSSL 3.8.2`，`ssh -Q kex` 僅列 12 項傳統 KEX，無 `sntrup` 或 `mlkem`。
  4. **圖 4（`2.09.26-PM`）**：執行 `winget install "openssh preview" --override "ADDLOCAL=Client"`，顯示自 `PowerShell/Win32-OpenSSH/releases/download/10.4.0.0p1-Preview/OpenSSH-Win64-v10.4.0.0.msi`（`6.57 MB`）下載並驗證雜湊後進入 MSI 安裝精靈。
  5. **圖 5（`2.11.26-PM`）**：重開終端後 `ssh -V` 為 `OpenSSH_for_Windows_10.4p1 Win32-OpenSSH-GitHub, LibreSSL 4.3.3`，`ssh -Q kex` 新增 `sntrup761x25519-sha512`、`sntrup761x25519-sha512@openssh.com`、`mlkem768x25519-sha256`；重測 `ssh -vT git@github.com` 協商採用 `mlkem768x25519-sha256`。
- **一手官方核對與文章漏項釐清（`2026-12-04`）**：
  1. **「一行配置」屬標題誤植**：與 macOS 姊妹篇修改 `~/.ssh/config` 不同，Windows 實作為透過 `winget` 安裝新版 `Win32-OpenSSH` 用戶端（且須視權限以系統管理員身分安裝 MSI），並非單純改動設定檔。
  2. **10.x 版本目前仍屬 Microsoft Preview（非生產正式版）**：透過 `gh api` 檢查 [`PowerShell/Win32-OpenSSH`](https://github.com/PowerShell/Win32-OpenSSH/releases) 與 `winget search Microsoft.OpenSSH`，`10.0.0.0p2-Preview`（`2025-10-27`）與 `10.4.0.0p1-Preview`（`2026-10-20`）之發行說明首行皆明確標示 **`This is a preview-release (non-production ready)`**，且 `winget` 目前僅提供 `Microsoft.OpenSSH.Preview`（`10.4.0.0`），尚未見 `10.x` 非 Preview 正式版。
  3. **AI 威脅說法缺依據、核心威脅為量子 SNDL**：文章順帶提及「AI 对算法的研究」帶來的加密威脅但未附技術證據；依 [OpenSSH 官方 PQ 說明](https://www.openssh.org/pq.html)，推動 PQC KEX 遷移的明確威脅模型是量子電腦的 **「Store/Harvest Now, Decrypt Later」**。
  4. **上游能力、雙邊協商與簽章金鑰邊界（OpenSSH `pq.html`）**：
     - 上游 OpenSSH 自 **9.0（2022-04）** 預設提供 `sntrup761x25519-sha512`，**9.9** 新增 `mlkem768x25519-sha256` 並於 **10.0（2025-04）** 成為預設，**10.1** 起對未使用 PQC KEX 的連線預設印出 `WarnWeakCrypto` 警告（可用 `WarnWeakCrypto no-pq-kex` 選擇性關閉）。
     - OpenSSH 實作的皆為**混合式（hybrid）KEX**（例如 ML-KEM 搭配 ECDH/x25519），確保即使後量子演算法遭新密碼分析突破，安全性也不低於既有最佳傳統演算法。
     - **兩項限制**：(a) 僅更換本機客戶端不夠，**遠端 SSH 伺服器亦須支援相同 PQC KEX** 才能成功協商；(b) 本次升級僅保護連線**金鑰交換機密性**，使用者驗證與主機認證之**數位簽章金鑰**（RSA / ECDSA / Ed25519）仍屬傳統演算法（對歷史錄製流量無 SNDL 解密風險，但未來仍須在實用量子電腦出現前輪替）。
  5. **`PATH` 雙版本並存與備份規範（Microsoft 官方升級指南）**：系統內建 OpenSSH 位於 `C:\Windows\System32\OpenSSH`，GitHub MSI 版安裝於 `C:\Program Files\OpenSSH`（或 `OpenSSH-Win64`）並修改系統 `PATH`——是否命中新版取決於 `PATH` 排序，舊版 `System32\OpenSSH` 預設仍會並存（若改裝含 `Server` 元件須先備份 `C:\ProgramData\ssh`、`administrators_authorized_keys`、主機金鑰與 ACL，並注意連線暫斷風險）。

---

## 1. 本機 Windows 11 實測對照與架構判斷

> 以下為 `2026-12-04` 在維護者 Windows 11 主機執行**唯讀查詢指令**之實際輸出（未安裝 Preview 套件、未修改系統設定）：

| 本機檢查項目 | 實際路徑與執行結果 | PQC KEX 支援與預設行為 |
| :--- | :--- | :--- |
| **系統 `PATH` 優先 `ssh`** | `where.exe ssh` -> `C:\Windows\System32\OpenSSH\ssh.exe` | 命中 Windows 內建客戶端 |
| **系統內建 OpenSSH 版本** | `OpenSSH_for_Windows_9.5p2, LibreSSL 3.8.2`（`9.5.6.4`） | **`ssh -Q kex` 僅列 12 項傳統 KEX**（無 `sntrup`/`mlkem`）；`ssh -G github.com` 預設 `curve25519-sha256` |
| **Git for Windows 內附 `ssh`** | `C:\Program Files\Git\usr\bin\ssh.exe` -> `OpenSSH_10.6p1, OpenSSL 3.5.9` | **已支援 4 項混合 PQC KEX**（含 `mlkem768x25519-sha256`、`sntrup761x25519-sha512`、`sntrup761x25519-sha512@openssh.com`、`mlkem768nistp256-sha256`）；`ssh -G github.com` 預設首位為 `mlkem768x25519-sha256` |
| **本機 Git SSH 覆寫設定** | `git config --get core.sshCommand` 與 `$env:GIT_SSH` 皆為空值；`winget list --id Microsoft.OpenSSH` 未安裝 | Git `ssh://` 遠端預設沿用 Git 內附 `10.6p1`（註：本機 `ai-inbox` 等目前主採 `https://` 遠端）；PowerShell／Win32 工具直接呼叫 `ssh` 仍走 `9.5p2` |

```text
[本機 Windows 11 當前 SSH 呼叫分流（2026-12-04 實測）]
  ├── Git CLI (ssh:// 遠端) ──────────▶ C:\Program Files\Git\usr\bin\ssh.exe (10.6p1) ──▶ 預設 PQC (mlkem768x25519-sha256)
  └── PowerShell / 終端機 / Win32 工具 ─▶ C:\Windows\System32\OpenSSH\ssh.exe (9.5p2) ──▶ 僅傳統 KEX (curve25519-sha256)
```

- **對本機工作流的實際影響**：
  1. 若維護者使用 Git over SSH，本機 `Git for Windows` 的 `OpenSSH_10.6p1` 已開箱具備 PQC 支援（甚至比 `Win32-OpenSSH 10.4 Preview` 更新），無須立即引入 Preview MSI 只為了 Git。
  2. 但若維護者使用 Windows Terminal / PowerShell 原生 `ssh`、`scp`、SSH Tunnel、VS Code Remote-SSH，或 `SanHsien/agent-relay` 跨機連線依賴系統 `PATH` 的 `ssh.exe`，當前仍落在沒有 PQC 的 `9.5p2`——須在「接受 Microsoft `10.4.0.0p1-Preview` 非生產標籤安裝 `ADDLOCAL=Client`」、「手動把特定工作改指 `Git\usr\bin\ssh.exe`」與「等待 Windows 內建 FOD 更新」三者間做明確風險取捨（不可未經維護者核准逕自替主機安裝 Preview MSI 或變動系統 `PATH`）。

---

## 2. 行動清單（Action Items）

- [ ] **`T-20261204-01`**｜**[優先級：低]** 產出 Windows 11 OpenSSH 後量子加密（PQC）遷移評估與不改機檢核規格 `docs/windows-ssh-pqc-assessment.md`（對照系統 `9.5p2`、Git `10.6p1` 與 `Win32-OpenSSH 10.4 Preview` 三方案）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\windows-ssh-pqc-assessment.md`（收錄於集群 3；**僅做唯讀排查分析與撰寫決策文件，嚴禁未經維護者明確同意擅自執行 `winget install`、修改系統 `PATH` 或變動 `C:\ProgramData\ssh`**）
  - **執行步驟**：
    1. 盤點本機 Windows 11 涉及 SSH 的工具路徑與實際命中的可執行檔（PowerShell `where.exe ssh`、`OpenSSH_for_Windows_9.5p2`、`Git\usr\bin\ssh.exe` `10.6p1`、VS Code / Agent SSH 設定與 `agent-relay` 呼叫路徑），彙整只讀診斷指令集（`ssh -V`、`ssh -Q kex`、`ssh -G <host> | Select-String kexalgorithms`、連線 `kex: algorithm:` 檢查）。
    2. 建立三方案決策權衡表：(A) 維持系統 `9.5p2` 等待 Windows Update FOD、(B) 將需 PQC 的工具（如 Git／指定 host）指向既有 `Git for Windows` `10.6p1`（注意 OpenSSL vs LibreSSL 與 Windows 系統 `ssh-agent` named pipe 整合差異）、(C) 經維護者手動執行 `winget install "openssh preview" --override "ADDLOCAL=Client"`（明註 Microsoft `This is a preview-release (non-production ready)` 警告、與 `System32\OpenSSH` 並存時的 `PATH` 優先序及 MSI 回滾方式）。
    3. 依據 OpenSSH `pq.html` 與 Microsoft 升級指南補充關鍵密碼學邊界：混合式 KEX 防 SNDL 限制、遠端 `sshd` 須雙邊支援才生效、`10.1+` `WarnWeakCrypto` 行為、傳統簽章金鑰不在 KEX 保護範圍，以及若未來含 `Server` 升級時 `C:\ProgramData\ssh` 與主機金鑰 ACL 備份步驟。
    4. 產出 `docs/windows-ssh-pqc-assessment.md`（引用非 legacy 筆記時須使用反引號路徑），並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：產出 `docs/windows-ssh-pqc-assessment.md`，包含本機路徑對照實測、三方案決策與風險表、不改機唯讀檢核步驟與 OpenSSH 官方 KEX／簽章邊界說明，且 `python tools/verify_inbox.py` 驗證通過。
