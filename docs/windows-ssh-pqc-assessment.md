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
