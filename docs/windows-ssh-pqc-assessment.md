# Windows 11 OpenSSH 後量子加密（PQC）遷移評估與不改機檢核規格

- **對應任務**：`T-20261204-01`（來源筆記：`notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`；延伸簽章追蹤：`notes/2026-12-08-appinn-openssh-post-quantum-mldsa87-eval.md`）
- **實測日期**：`2026-12-09`（全程唯讀排查，未執行 `winget install`、未修改系統 `PATH` 或 `C:\ProgramData\ssh`）

---

## 1. 本機 Windows 11 SSH 路徑與 KEX 唯讀實測（`2026-12-09`）

| 檢查項目 | 實測指令與結果 | 說明 |
| :--- | :--- | :--- |
| **`where.exe ssh`** | `1.` `C:\Program Files\OpenSSH\ssh.exe`<br>`2.` `C:\Windows\System32\OpenSSH\ssh.exe` | 系統 `PATH` 已優先命中 `Win32-OpenSSH` MSI 安裝路徑，與 Windows 內建版本並存 |
| **預設 `ssh -V`** | `OpenSSH_for_Windows_10.4p1 Win32-OpenSSH-GitHub, LibreSSL 4.3.3` | 本機目前已有 `Win32-OpenSSH 10.4p1`（相較 `2026-12-04` 初測時命中 `9.5p2`，維護者已安裝新版） |
| **Git 內附 `ssh -V`** | `C:\Program Files\Git\usr\bin\ssh.exe` → `OpenSSH_10.6p1, OpenSSL 3.5.9 29 Sep 2026` | 較新版本，使用 OpenSSL 3.5.9 |
| **Git SSH 覆寫** | `git config --get core.sshCommand`（空）；`GIT_SSH` / `GIT_SSH_COMMAND`（空） | Git 依安裝設定使用內附或 `PATH` 解析之 SSH |
| **`ssh -G github.com` 設定首選** | 系統 `10.4p1` 與 Git `10.6p1` 之 `kexalgorithms` 首選皆為 **`mlkem768x25519-sha256`**，其次 `sntrup761x25519-sha512`、`sntrup761x25519-sha512@openssh.com` | 注意：`ssh -G` 僅代表用戶端配置首選，實際連線仍須以 `ssh -vT <host>` 的 `kex: algorithm:` 核對雙邊協商結果 |

---

## 2. 不改機唯讀檢核三步驟（診斷階層）

| 檢核層級 | 唯讀指令（PowerShell） | 證明範圍 |
| :--- | :--- | :--- |
| **1. 支援清單** | `ssh -Q kex \| Select-String "mlkem\|sntrup"` | 該執行檔是否編譯支援混合式 PQC KEX |
| **2. 設定首選** | `ssh -G github.com \| Select-String "^kexalgorithms"` | 用戶端設定優先順序（不代表伺服器接受） |
| **3. 實際協商** | `ssh -vT git@github.com 2>&1 \| Select-String "kex: algorithm:"` | 連線當下與遠端 `sshd` 實際協商生效之演算法 |

---

## 3. 三方案決策與風險權衡表

| 方案 | 做法 | 優點 | 風險與注意事項 |
| :--- | :--- | :--- | :--- |
| **A. 維持系統內建 `9.5p2` 等待 FOD 更新** | 不安裝額外 MSI，等待 Windows Update 推進 | 零外部安裝風險、系統原生 `ssh-agent` 完全相容 | 原生 PowerShell `ssh` / `scp` / Remote-SSH 不支援 PQC KEX，僅靠傳統 `curve25519-sha256` |
| **B. 指定工具改指 Git `10.6p1`** | 透過 `core.sshCommand` 或特定腳本指向 `C:\Program Files\Git\usr\bin\ssh.exe` | 已內含 `OpenSSH 10.6p1 + OpenSSL 3.5.9`，不變動系統 `PATH` | MSYS2/OpenSSL 與 Windows 原生 `ssh-agent` named pipe 整合易踩坑，且不涵蓋原生呼叫 `System32\OpenSSH` 的其他工具 |
| **C. 安裝 `Win32-OpenSSH 10.4p1` Client（本機現況）** | 經維護者同意執行 `winget install "openssh preview" --override "ADDLOCAL=Client"` | 全域 `ssh` 立即支援 `mlkem768x25519-sha256`，相容原生 `ssh-agent` | Microsoft 發行說明仍標示 **`This is a preview-release (non-production ready)`**；與 `System32\OpenSSH` 並存須以 `where.exe ssh` 確認 `PATH` 優先序；回滾可透過 Windows「已安裝的應用程式」或 `winget uninstall Microsoft.OpenSSH.Preview` 移除 |

---

## 4. OpenSSH 官方密碼學邊界與 Server 升級前備份

1. **混合式 KEX 定位（防 SNDL）**：OpenSSH 僅提供混合式 KEX（`mlkem768x25519-sha256`、`sntrup761x25519-sha512`），防禦「現在側錄、未來量子解密（Store/Harvest Now, Decrypt Later）」，即使後量子部分被攻破仍保有傳統 `x25519` 強度。
2. **雙邊支援與 `WarnWeakCrypto`**：遠端伺服器 `sshd` 亦須支援並啟用相同演算法名稱才會生效；OpenSSH `10.1+` 遇到非混合式 KEX 連線會預設顯示 `WarnWeakCrypto` 警告。
3. **金鑰交換 ≠ 身分簽章**：啟用 PQC KEX 不會替換現有 `Ed25519` / `ECDSA` / `RSA` 身分金鑰；在複合後量子簽章方面，[`OpenSSH 10.6` 官方發布說明](https://www.openssh.org/txt/release-10.6)已正式支援並預設啟用 `ssh-mldsa44-ed25519`，而更高安全等級的 `ssh-mldsa87-p384` 則屬 `10.6p1` 之後才合入上游開發版且預設未啟用（`Not yet enabled by default`）。實務上兩者皆仍待遠端託管平台（如 GitHub）與伺服器普及支援後再規劃金鑰遷移。
4. **若未來涉及 `OpenSSH Server` 升級**：動手前必先備份 `C:\ProgramData\ssh`（含 `sshd_config`、`administrators_authorized_keys`、主機私鑰與 NTFS ACL 權限）並準備斷線復原通道。

---

## 5. 2026-12 PQC 延伸生態、`git-crypt` 限制與 AI Bot 憑證反模式（2026-12-27 增補）

> 對應任務 `T-20261227-06`。來源筆記：[`notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md`](../notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md)（皆經 `2026-12-26` 官方頁面 HTTP 200 查證）。

### 5.1 個人金鑰與密碼庫 PQC 進度對照

| 工具／元件 | 2026-12 查證現況 | 安全邊界與注意點 |
| --- | --- | --- |
| [GnuPG 2.5.24](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)（2026-09-23） | LibrePGP 的 `ky1024_bp512` 與 RFC 9980 模式的 `mlk1024_bp512` 需分開驗證格式相容性 | 若採本機臨時解密資料夾，宿主機遭入侵時仍會暴露私鑰 |
| [YubiKey 硬體公測](https://www.yubico.com/pqc-beta-program/)（2026-11-03），另見 [Manager 測試版紀錄](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45) | 支援 ML-DSA（FIPS 204）＋ML-KEM（FIPS 203）之新安全元件公開測試版 | 舊款 YubiKey 5 系列無法靠韌體升級；beta 硬體不供生產使用；FIDO2 PIN 錯 `8` 次重置清空 Passkey，OpenPGP User PIN 錯 `3` 次可藉 Admin PIN 解鎖 |
| **`Bitwarden`** | [官方時程](https://bitwarden.com/blog/delivering-post-quantum-cryptography/)列新帳號預設 Argon2id，2026.11.0 起新帳號有 ML-DSA 簽章金鑰。保險庫仍採 AES-256-CBC 搭配 HMAC-SHA256，XAES-256-GCM 為下一步，混合 ML-KEM 分享規劃於 2027 年推出 | 2FA 與密碼庫應維持分離，選型須確認離線匯出能力（避免過往外洩紀錄之綁定門號服務） |
| **`git-crypt`**（`AGWA/git-crypt`） | 採 AES-256-CTR＋SHA-1 HMAC 合成 IV（**決定性加密**） | **相同明文產生相同密文，且不加密檔名、路徑、commit 訊息、symlink 與 gitlink，亦不支援撤銷權限**；敏感檔案不可置於 public repo |

### 5.2 禁止之 AI Bot 憑證反模式（與 `agent-safety-checks`／`harness-guard` 治理對齊）

1. **禁止將密碼庫（Bitwarden／1Password 等）授權給自主 AI Bot，亦嚴禁以「調用密碼庫繞過 LLM 明文密碼限制」**：提示注入可能讓工具讀出或傳送獲准存取的項目，影響範圍取決於工具實際能讀、能匯出及能傳送的資料；金鑰只能經受控環境變數注入器（不進對話上下文與指令列），高風險登入由人類於隔離瀏覽器完成後僅交出最小權限短效 token。
2. **「登入完移除 Passkey」不等於撤銷活躍 Session**：既有 session cookie 與 refresh token 仍有效，無法替代短期憑證與會話撤銷。
3. **跨筆記資安反模式收斂（詳見 `T-20261227-06` 檢核表）**：同步併入「審批疲勞自動核可」（[`2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md`](../notes/2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md)）、「同意疲勞與自鎖」（[`2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md`](../notes/2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)）、「純文字規範無法取代硬隔離」（[`2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md`](../notes/2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md)）與「第三方 Skill 裝前唯讀審查」（[`2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md`](../notes/2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)）。
