---
id: "2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval"
title: "Dennysora《YubiKey＋PQC 兩層套娃、Bitwarden、git-crypt 與 AI Bot 機密管理》貼文查證與風險評估"
source_url: "https://www.facebook.com/groups/vibecodingtaiwan/permalink/1158316117056858/"
source_urls:
  - "https://www.facebook.com/groups/vibecodingtaiwan/permalink/1158316117056858/"
  - "https://www.facebook.com/share/p/1ACy2Wn6DZ/"
  - "https://raw.githubusercontent.com/AGWA/git-crypt/master/README.md"
  - "https://bitwarden.com/blog/delivering-post-quantum-cryptography/"
  - "https://gnupg.org/index.html"
  - "https://developers.cloudflare.com/email-service/"
source_platform: "Facebook (Vibe Coding Taiwan 社團)"
author: "Dennysora 空羽ノ境 - 來點學習筆記"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_by: "codex/gpt-6.2-sol@01a2b5d7-0b48-73b0-80c7-a2a127facb49"
revised_at: "2026-12-27"
source_review: full
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 0
source_review_note: "2026-12-26 透過已登入瀏覽器讀取完整展開之主貼文（1158316117056858，顯示發布時間為 12月24日下午9:24，依文內提及 2026-11 事件判定為 2026-12-24；15 互動／0 留言／2 分享）、全部 1/1 張 AI 生成配圖與 0/0 則留言（尚無留言）；無外連網址或 GitHub 倉庫。另直連核對 AGWA/git-crypt README、Bitwarden PQC 部落格、gnupg.org 與 Cloudflare Email Service 官方頁（皆 HTTP 200），並以搜尋查證 Yubico 文件、1Password 2026-11 事件與 Authy 2024 事件。"
status: done
cluster: 3
cluster_role: "YubiKey與金鑰備份"
short_title: "YubiKey/Bitwarden與Bot機密"
tags:
  - yubikey
  - bitwarden
  - git-crypt
  - post-quantum-cryptography
  - gnupg
  - 1password
  - cloudflare-email-routing
  - ai-bot-security
  - facebook
---

# Dennysora《YubiKey＋PQC 兩層套娃、Bitwarden、git-crypt 與 AI Bot 機密管理》查證

- **來源貼文**：[Facebook `Vibe Coding Taiwan` 社團（`1158316117056858`）](https://www.facebook.com/groups/vibecodingtaiwan/permalink/1158316117056858/)（原短網址 [`share/p/1ACy2Wn6DZ`](https://www.facebook.com/share/p/1ACy2Wn6DZ/)；作者：`Dennysora 空羽ノ境 - 來點學習筆記`，頁面標示 `AI 內容`；`15` 互動／`0` 留言／`2` 分享）
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：雖不採納 YubiKey 套娃或 Bot 直連 Bitwarden 做法，但其 PQC 生態更新、`git-crypt` 決定性加密與中繼資料未加密風險，以及其餘 4 篇安全反模式筆記可合併進 `docs/windows-ssh-pqc-assessment.md` 與 `SanHsien/agent-safety-checks`／`harness-guard`／`SkillSpector`，開立 `T-20261227-06`）
- **相關交叉參照**：
  - [`notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`](2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md)（Windows OpenSSH 後量子加密遷移與四層加密健檢）
  - [`notes/2026-12-02-schirano-donotsabotage-claude-research-guard-eval.md`](2026-12-02-schirano-donotsabotage-claude-research-guard-eval.md)（研究型 Agent 安全護欄與隔離邊界）
  - [`docs/windows-24x7-agent-ops-spec.md`](../docs/windows-24x7-agent-ops-spec.md)（本機常駐 Agent 權限與憑證隔離原則）

---

## 0. 貼文主張與配圖盤點

- **配圖（`1/1`）**：AI 生成動漫風插圖（左下浮水印 `DennySORA`），標題「別人在過聖誕節，我在跟網友扯 密碼、資料安全、AI Bot」。無技術架構圖或實作截圖。
- **貼文五段核心主張**：
  1. 用 `GitHub + git-crypt` 加密備份 SSH／GPG 私鑰與醫療紀錄，但 GPG 金鑰保管麻煩。
  2. 買兩把 `YubiKey` 綁 Passkey／FIDO2，並以「`FIDO2 hmac-secret` 外層＋`OpenPGP Brainpool P-512` 內層＋本機 `GnuPG 2.5.24` `ky1024_bp512`（ML-KEM-1024＋Brainpool P-512）」兩層套娃補後量子能力；另提醒 PIN 鎖死與身故後家人難以取用之問題。
  3. 推薦開源 `Bitwarden`（`AES-256-CBC + HMAC` 或 `XAES-GCM`、`PBKDF2-SHA256` 或 `Argon2id`），稱不推 `LastPass`、Google 內建密碼與「最近有些事件」的 `1Password`；強調 2FA（舉例 `Authy`）應與密碼庫分離。
  4. **AI Bot 登入與機密方案**：為 Bot 另開 `Bitwarden` 帳號，把網站 Passkey 放進該庫讓 Bot 登入、登入完移除 Passkey，並聲稱「LLM 會阻止打明文密碼但調用 Bitwarden 不會，你繞過了 LLM 的限制」。
  5. 以自訂網域＋`Cloudflare` 轉寄建立「每站獨立 Email（`網站名@domain`、`網站名.bot@domain`）」，文末提及 DNS 污染、ISP 竄改與 Cookies 仍待後續處理。

---

## 1. 逐項事實查證（CQR）

| 貼文主張 | 查證結果 | 一手依據／關鍵細節 |
| --- | --- | --- |
| `git-crypt` 把醫療紀錄、SSH／GPG 私鑰丟 GitHub 加密備份 | **可用但有明確密碼學與中繼資料限制** | `AGWA/git-crypt` README（HTTP 200）載明：採 **AES-256-CTR＋SHA-1 HMAC 合成 IV（決定性加密）**，相同明文會產生相同密文（洩漏檔案相等性）；**不加密檔名、路徑、commit 訊息、symlink 目標與 gitlink**，亦**不支援撤銷存取權**。若放敏感資料，絕不應推至 public repo，或應評估加密中繼資料之方案 |
| `GnuPG 2.5.24` ＋ `ky1024_bp512` | **混合 KEM 屬實，發布日期更正** | [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)載明 2.5.24 於 `2026-09-23` 發布。`ky1024_bp512` 是 LibrePGP 的 Kyber／ML-KEM-1024 與 Brainpool P-512 組合。`mlk1024_bp512` 屬 RFC 9980 模式，兩者的金鑰格式及相容性須分開確認。 [GnuPG 演算法實作](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/g10/keygen.c#L4171-L4236) |
| YubiKey OpenPGP、FIDO2 與 PQC | **可確認傳統 ECC 與 PIV Beta 工具支援** | YubiKey 5 的 OpenPGP Brainpool P-512 屬傳統 ECC。FIDO2 `hmac-secret` 提供每組憑證的衍生祕密，檔案加密及第二把金鑰的復原須由應用程式另行處理。[YubiKey Manager 6.0.0-beta.0 公告](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)記載 `2026-11-03` 新增 **PIV** 的 ML-DSA 與 ML-KEM 工具支援。硬體公測日期、適用機型及升級條件須有 Yubico 硬體公告才能確認。 [OpenPGP 實作](https://github.com/Yubico/yubikey-manager/blob/5.8.0/yubikit/openpgp.py#L501-L510) [W3C PRF 說明](https://github.com/w3c/webauthn/blob/main/explainers/prf-extension.md#privacy) |
| YubiKey「打錯太多次 PIN 就永久被鎖」 | **需區分應用與恢復路徑** | Yubico 文件：FIDO2 預設 **`8` 次**錯誤即鎖定，須重置並會清空所有 Passkey；OpenPGP User PIN 預設 **`3` 次**錯誤鎖定，但若有 Admin PIN／Reset Code 可解鎖而不刪金鑰（兩者皆遺失才須重置 OpenPGP 區，且不影響 FIDO2） |
| `Bitwarden` 採 `AES-256-CBC + HMAC` 或 `XAES-GCM`、`Argon2id` | **官方分階段導入** | [Bitwarden 2026-12-07 公告](https://bitwarden.com/blog/delivering-post-quantum-cryptography/)的現況表列出保險庫採 `AES-256-CBC`＋`HMAC-SHA256`，下一步為 `XAES-256-GCM`。新帳號預設 `Argon2id`，仍支援 `PBKDF2`。自 `2026.11.0` 起，新帳號已有 `ML-DSA` 簽章金鑰。金鑰分享當時採 `RSA-OAEP`，混合 `ML-KEM` 金鑰交換規劃於 `2027` 年推出。 |
| 「`1Password` 最近有些事件」 | **事件細節未查證** | 依本篇第 0 節，這是貼文作者的說法。[審前記載](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md#L73)未附 1Password 的事件公告或 RCA。所述日期、資料範圍及保險庫是否受影響均列為未查證，選型評估暫不引用。 |
| 以 `Authy` 作為分離式 2FA 範例 | **受影響門號數未查證** | 分開保管密碼及第二因素可降低單一密碼庫外洩的影響。[審前記載](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md#L74)未列 Twilio 的桌面版停用公告或事件通報。停用時間與受影響門號的數量暫列未查證，選型時仍可評估備援及匯出能力。 |
| `Cloudflare` 轉寄建立每站獨立 Email | **方向正確，補兩項實務限制** | `developers.cloudflare.com/email-routing/` 現已整併導向 **`Cloudflare Email Service`**（HTTP 200）：除收信轉寄外另有 `Email Sending Beta`，惟 **Free 方案僅可寄送給已驗證地址**，無法任意以 `網站名@自訂網域` 回信給外部窗口。此外，所有別名共用**同一自訂網域**，資料商仍可藉網域跨站關聯帳號，與隨機網域中繼別名不同 |

---

## 2. 高風險反模式與架構警示

1. **禁止將 Bitwarden 授權給自主 AI Bot，亦不應「繞過 LLM 限制」**：
   - 貼文把讓 Bot 呼叫密碼庫描述為繞過模型的明文限制。若 Bot 接觸不受信任的網頁、郵件或 Skill，提示注入可能觸發其權限內的讀取、匯出、登入或後續操作。外洩範圍取決於工具及服務帳號實際可讀或可匯出的資料。具備 Passkey 登入能力時，也應個別確認未授權登入與私鑰匯出的風險。 [OWASP LLM06](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md) [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)
   - **較穩妥做法**：金鑰／密碼透過受控注入器（如單次、限定指令環境變數注入，不進對話上下文與指令列）處理；高風險登入由人類在隔離瀏覽器設定檔中完成，僅交出最小權限、可隨時撤銷之短效 OAuth token。
2. **「登入完移除 Passkey」並不會立即踢掉活躍會話**：
   - 刪除網站端 Passkey 通常不影響既有的 browser session cookie 或 refresh token（作者文末亦自承尚未處理 Cookies 問題），反而迫使每次過期都須人工重新綁定。
3. **「兩層套娃」的本機落地暴露窗口與單點失敗**：
   - 第二層在電腦臨時隔離資料夾釋出 `ky1024_bp512` 私鑰時，若宿主機已被惡意程式監控，私鑰仍會暴露；且高複雜度套娃架構若缺乏「離線紙本救援說明與受託人程序」，在人員失能或裝置故障時會造成不可逆資料遺失（原文雖點出遺產問題但未給可行解）。

---

## 3. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：不採納外部高風險工具本身，不代表其**威脅模型與反模式檢核規則**無須落地。核對 `docs/windows-ssh-pqc-assessment.md`（止於 `2026-12-09` OpenSSH 實測）與 `SanHsien/agent-safety-checks` 現行文件，皆尚未吸收本篇之 2026-12 PQC 延伸查證與 `git-crypt`／Bitwarden AI Bot 憑證反模式，亦未與本庫另外 4 篇安全封存筆記（審批疲勞、同意疲勞、純文字假防線、ToxicSkills 裝前審查）彙整對照。重啟並開立收斂任務。

- [x] **`T-20261227-06`**｜**[優先級：中]** 將 2026-12 PQC 延伸生態、`git-crypt` 風險與 AI Bot 憑證／審批疲勞反模式合併至 `docs/windows-ssh-pqc-assessment.md` 與 `agent-safety-checks`／`harness-guard`／`SkillSpector` 檢核清單
  - **目標範圍**：`docs/windows-ssh-pqc-assessment.md`（新增 §5）＋`SanHsien/agent-safety-checks`／`SanHsien/harness-guard`／`SanHsien/SkillSpector` 之威脅模型與反模式對照筆記
  - **具體做法**：
    1. 於 `docs/windows-ssh-pqc-assessment.md` 新增 §5：依 [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)標註 `GnuPG 2.5.24` 的發布日期及 LibrePGP／RFC 9980 相容邊界。依 [Bitwarden 2026-12-07 公告](https://bitwarden.com/blog/delivering-post-quantum-cryptography/)記載保險庫加密與金鑰分享的部署狀態及升級時程。註明 `2026.11.0` 起新帳號已有 `ML-DSA` 簽章金鑰，`XAES-256-GCM` 為下一步，混合 `ML-KEM` 金鑰分享規劃於 `2027` 年推出。依 [YubiKey Manager 發行紀錄](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)標註 PQC 支援所屬的 PIV 應用，硬體公測時程與相容性以硬體公告為準。補錄 `git-crypt` 決定性加密與中繼資料（檔名／路徑／commit 訊息）未加密邊界。
    2. 整合本篇「禁止 AI Bot 直連密碼庫繞過護欄」與另外 4 篇安全封存筆記——[`2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md`](2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)（ToxicSkills 13.4% 裝前審查）、[`2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md`](2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md)（審批疲勞自動核可）、[`2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md`](2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)（同意疲勞與技術隔離）、[`2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md`](2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md)（純文字規範無法執法）——比對 `SanHsien/agent-safety-checks`、`SanHsien/harness-guard` 與 `SanHsien/SkillSpector` 現行規則覆蓋率，補齊缺漏之檢核條目或規則文件。
    3. 全程不修改維護者既有本機安全設定、不放寬任何既定閘門，僅強化文件與機械防線對照。
  - **驗收標準（DoD）**：`docs/windows-ssh-pqc-assessment.md` 完成 §5 且 `verify_inbox.py`、`build_index.py --check` `[PASS]`；產出 `agent-safety-checks`／`harness-guard`／`SkillSpector` 規則對照表與具體缺口修補項（若改動規則腳本須附對應單元測試通過證據）。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：docs/windows-ssh-pqc-assessment.md §5（87046c4 更正 GnuPG 2.5.24 發布日、YubiKey 公測連結與 Bitwarden PQC 時程）；SanHsien/agent-safety-checks@0333402 新增 docs/ai-bot-credential-and-fatigue-antipatterns.md 並補齊 +886 手機規則（Py 3.14/3.11.15 各 375 tests OK，遠端 CI/CodeQL success）。
