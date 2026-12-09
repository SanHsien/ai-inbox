---
id: "2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval"
title: "後量子加密（PQC）遷移評估與本機實測：Windows OpenSSH 10.6p1／Preview、九大廠聯合聲明與四層加密健檢"
source_url: "https://www.appinn.com/windows-ssh-post-quantum-cryptography/"
source_urls:
  - "https://www.appinn.com/windows-ssh-post-quantum-cryptography/"
  - "https://www.facebook.com/549213528/posts/10165778907773529/"
  - "https://www.anthropic.com/news/joint-statement-post-quantum-cryptography"
  - "https://openai.com/index/joint-statement-post-quantum-cryptography/"
source_platform: "appinn.com (小眾軟體) ＋ Facebook (李卓軒) ＋ Anthropic/OpenAI 聯合聲明"
author: "青小蛙 ＋ 李卓軒 (有駭客科技)"
analyzed_at: "2026-12-04"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; codex/gpt-6.2-sol@01a21765-3f7c-7ed1-93a3-ae4311b8a38b; hermes/gemini-4-hydrogen@20261205-pqcaudit"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 5
source_replies: 5
source_review_note: "2026-12-04 已完整讀取 appinn.com 正文、5 張實測截圖、Discourse 串（0 外部回覆）與本機 Win11 唯讀實測；2026-12-06 併入李卓軒 Facebook 貼文 posts/10165778907773529（5 則可見留言）及 Anthropic/OpenAI 2026-12-02 九大廠 PQC 聯合聲明查證。"
status: done
cluster: 3
cluster_role: "PQC與SSH加密評估"
short_title: "Windows SSH與四層PQC評估"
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
- **當前狀態**：`🟢 已完成 (Done)`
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
     - 上游 OpenSSH 9.0 預設採用 `sntrup761x25519-sha512@openssh.com`。9.9 新增無後綴名稱 `sntrup761x25519-sha512` 及 `mlkem768x25519-sha256`，後者在 10.0 成為預設。10.1 起對未採用混合式 KEX 的連線預設提示 `WarnWeakCrypto`。兩端須有共同啟用的完整演算法名稱。[OpenSSH 9.9 發布說明](https://www.openssh.org/txt/release-9.9) · [OpenSSH 後量子說明](https://www.openssh.org/pq.html)
     - OpenSSH 實作的皆為**混合式（hybrid）KEX**（例如 ML-KEM 搭配 ECDH/x25519），確保即使後量子演算法遭新密碼分析突破，安全性也不低於既有最佳傳統演算法。
     - **兩項限制**：(a) 遠端伺服器也須支援並啟用共同的混合式 KEX；(b) 金鑰交換與認證簽章各自協商，啟用混合式 KEX 不會改換原有 RSA、ECDSA 或 Ed25519 金鑰。上游 OpenSSH 10.4 引入實驗性混合簽章支援，10.6 啟用混合簽章，實際採用情況仍取決於部署版本、金鑰和設定。[OpenSSH 10.6 發布說明](https://www.openssh.org/txt/release-10.6)
  5. **`PATH` 與多版本檢查**：Windows 內建與 MSI 版本可能並存。安裝前後應用 `where.exe ssh` 與 `ssh -V` 核對命中路徑及版本。這台主機尚未實測 Preview MSI 安裝後的 `PATH` 或內建版本保留狀態。若涉及 Server 元件，先備份 `C:\ProgramData\ssh`、管理員授權金鑰、主機金鑰和 ACL，並安排連線中斷的復原方式。[MSI 安裝指南](https://github.com/PowerShell/Win32-OpenSSH/wiki/Install-Win32-OpenSSH-Using-MSI)

---

## 1. 本機 Windows 11 實測對照與架構判斷

> 以下為 `2026-12-04` 在維護者 Windows 11 主機執行**唯讀查詢指令**之實際輸出（未安裝 Preview 套件、未修改系統設定）：

| 本機檢查項目 | 實際路徑與執行結果 | PQC KEX 支援與預設行為 |
| :--- | :--- | :--- |
| **系統 `PATH` 優先 `ssh`** | `where.exe ssh` -> `C:\Windows\System32\OpenSSH\ssh.exe` | 命中 Windows 內建客戶端 |
| **系統內建 OpenSSH 版本** | `OpenSSH_for_Windows_9.5p2, LibreSSL 3.8.2`（`9.5.6.4`） | `ssh -Q kex` 列出 12 個傳統 KEX 名稱；`ssh -G github.com` 的設定首選為 `curve25519-sha256` |
| **Git for Windows 內附 `ssh`** | `C:\Program Files\Git\usr\bin\ssh.exe` → `OpenSSH_10.6p1, OpenSSL 3.5.9` | 3 種混合式 KEX 對應 4 個名稱：`mlkem768x25519-sha256`、`mlkem768nistp256-sha256`，以及同一 SNTRUP 實作的 `sntrup761x25519-sha512` 與 `sntrup761x25519-sha512@openssh.com`。`ssh -G github.com` 的設定首選為 `mlkem768x25519-sha256`。[OpenSSH 名稱對照](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/kex-names.c#L65-L80) |
| **本機 Git SSH 覆寫設定** | 當時 `core.sshCommand` 與 `GIT_SSH` 為空，另未記錄 `GIT_SSH_COMMAND` 或 Git 子程序的完整 SSH 路徑 | Git 是否使用內附版本取決於覆寫、安裝及有效路徑。當前 PowerShell 直接執行 `ssh` 的命中路徑已另行確認。[Git SSH 呼叫程式碼](https://github.com/git/git/blob/v2.56.0/connect.c#L1096-L1105) |

```text
[本機 Windows 11 SSH 路徑與設定首選（2026-12-04）]
  ├── 直接執行 Git 內附 ssh (10.6p1) ──▶ 設定首選 mlkem768x25519-sha256
  └── PowerShell 執行 ssh (9.5p2) ─────▶ 設定首選 curve25519-sha256
```

- **對本機工作流的實際影響**：
  1. Git 內附 `OpenSSH_10.6p1` 已支援混合式 KEX。若確認 Git 實際使用這支程式，無須只為 Git 安裝 Preview MSI。`ssh -G` 僅顯示配置，應用實際連線的 `kex: algorithm:` 訊息確認協商結果。[ssh 手冊](https://man.openbsd.org/ssh#G)
  2. 但若維護者使用 Windows Terminal / PowerShell 原生 `ssh`、`scp`、SSH Tunnel、VS Code Remote-SSH，或 `SanHsien/agent-relay` 跨機連線依賴系統 `PATH` 的 `ssh.exe`，當前仍落在沒有 PQC 的 `9.5p2`——須在「接受 Microsoft `10.4.0.0p1-Preview` 非生產標籤安裝 `ADDLOCAL=Client`」、「手動把特定工作改指 `Git\usr\bin\ssh.exe`」與「等待 Windows 內建 FOD 更新」三者間做明確風險取捨（不可未經維護者核准逕自替主機安裝 Preview MSI 或變動系統 `PATH`）。

---

## 2. 行動清單（Action Items）

- [x] **`T-20261204-01`**｜**[優先級：低]** 產出 Windows 11 OpenSSH 後量子加密（PQC）遷移評估與不改機檢核規格 `docs/windows-ssh-pqc-assessment.md`（對照系統 `9.5p2`、Git `10.6p1` 與 `Win32-OpenSSH 10.4 Preview` 三方案）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\windows-ssh-pqc-assessment.md`（收錄於集群 3；**僅做唯讀排查分析與撰寫決策文件，嚴禁未經維護者明確同意擅自執行 `winget install`、修改系統 `PATH` 或變動 `C:\ProgramData\ssh`**）
  - **執行步驟**：
    1. 盤點 SSH 呼叫路徑。分別記錄 `where.exe ssh`、`ssh -V`、Git 的 `GIT_SSH_COMMAND`／`core.sshCommand`／`GIT_SSH` 覆寫及實際啟動的 SSH 完整路徑。診斷表區分 `ssh -Q kex` 的支援清單、`ssh -G <host>` 的設定首選與實際連線的 `kex: algorithm:`。
    2. 建立三方案決策權衡表：(A) 維持系統 `9.5p2` 等待 Windows Update FOD、(B) 將需 PQC 的工具（如 Git／指定 host）指向既有 `Git for Windows` `10.6p1`（注意 OpenSSL vs LibreSSL 與 Windows 系統 `ssh-agent` named pipe 整合差異）、(C) 經維護者手動執行 `winget install "openssh preview" --override "ADDLOCAL=Client"`（明註 Microsoft `This is a preview-release (non-production ready)` 警告、與 `System32\OpenSSH` 並存時的 `PATH` 優先序及 MSI 回滾方式）。
    3. 依據 OpenSSH `pq.html` 與 Microsoft 升級指南補充關鍵密碼學邊界：混合式 KEX 防 SNDL 限制、遠端 `sshd` 須雙邊支援才生效、`10.1+` `WarnWeakCrypto` 行為、傳統簽章金鑰不在 KEX 保護範圍，以及若未來含 `Server` 升級時 `C:\ProgramData\ssh` 與主機金鑰 ACL 備份步驟。
    4. 產出 `docs/windows-ssh-pqc-assessment.md`（引用非 legacy 筆記時須使用反引號路徑），並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：產出 `docs/windows-ssh-pqc-assessment.md`，包含本機路徑對照實測、三方案決策與風險表、不改機唯讀檢核步驟與 OpenSSH 官方 KEX／簽章邊界說明，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/windows-ssh-pqc-assessment.md (2026-12-09 Win11 read-only check)

- [ ] **`T-20261205-16`**｜**[優先級：低]** 彙整四層 PQC（`X25519MLKEM768` / OpenSSL 3.5 / Cloudflare Tunnel 回源 / IaC 政策）唯讀健檢清單至 `docs/production-smoke-security-checklist.md`（銜接 `T-20261204-01`）
  - **狀態**：⚪ 不做（已併入 `T-20261125-07` 統一更新 `docs/production-smoke-security-checklist.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\production-smoke-security-checklist.md`（收錄於集群 3；**僅增補唯讀健檢清單與風險分級規範，嚴禁擅自升級本機或遠端主機之 OpenSSL/OpenSSH、變更雲端 LB 設定或輸出任何金鑰內容**）
  - **具體做法**：
    1. 在 `docs/production-smoke-security-checklist.md` 新增「後量子密碼（PQC）四層唯讀健檢」專節，涵蓋門口（Cloudflare 回源、`cloudflared`、AWS/GCP IaC 範本）、主機（OpenSSL `>=3.5`、OpenSSH `>=10.0`）、用戶端對外 API 握手（`X25519MLKEM768`）與憑證盤點（RSA/ECDSA）。
    2. 明確列出檢查順序（「先處理混合式金鑰交換，再盤點身分憑證」）、靜默降級驗證方式（需從外部實測協商結果，不可只看畫面），並與 `T-20261204-01` 本機 SSH 評估互鏈。
  - **驗收標準（DoD）**：`docs/production-smoke-security-checklist.md` 完成增補且維持原有結構完整，包含四層唯讀健檢項目與「只讀不改、禁印金鑰」安全紅線，且 `python tools/verify_inbox.py` 驗證通過。

---

## 3. 九大廠 PQC 聯合聲明與四層加密健檢整併（原 `2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval` 併入）

> 原獨立筆記 `2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval`（李卓軒 FB [`posts/10165778907773529`](https://www.facebook.com/549213528/posts/10165778907773529/)，`5` 則留言，`2026-12-02` 聯署查證）已於 `2026-12-06` 整併至此。

- **一手聲明查證**：`2026-12-02` [Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)／[OpenAI](https://openai.com/index/joint-statement-post-quantum-cryptography/) 與 ONCD/NSA/CISA（[The Record 報導 EO 14412](https://therecord.media/CISA-ONCD-NSA-CRYPTOGRAPHY-WARNINGS-QUANTUM-RESISTANCE-GUIDANCE)）實際聯署為 **九家大廠**（Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle；原貼文漏列 Meta），定調 AI 數學求解進展與 Harvest Now, Decrypt Later 促發 `2030`（KEX）／`2031`（簽章）聯邦 PQC 遷移目標。
- **四層加密健檢全景**（接軌 `T-20261204-01` 本機 SSH 與 [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md)）：
  1. **門口 CDN / LB / IaC**：Cloudflare 回源僅約 15% 啟用（優先走最新版 `cloudflared`）；GCP SSL policy 設 `post-quantum key exchange = ENABLED`；AWS ALB/NLB 檢查 CloudFormation / CDK / Terraform 範本避免退回 2016 舊政策。
  2. **主機系統層**：OpenSSH `10.0+`、底層 OpenSSL `3.5 LTS`（Nginx/PHP/Python 追隨系統庫，不支援會靜默降級）。
  3. **伺服器對外 API 用戶端握手**：檢核自家程式呼叫金流／外部 AI API 時 TLS `X25519MLKEM768` 協商。
  4. **憑證與簽章層**：RSA/ECDSA 憑證及簽章盤點排在金鑰交換遷移之後進行。
