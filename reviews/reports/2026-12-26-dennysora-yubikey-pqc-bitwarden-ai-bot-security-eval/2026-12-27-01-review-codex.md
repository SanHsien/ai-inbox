# 獨立審查報告：2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval

- reviewer: codex/gpt-6.2-sol@01a2b5ca-48a6-75a2-a668-34ad6e1b317e
- content_sha256: 39b212d5b98a9580db2492ba62582483eb3e64c4aafa07f06a53f025a5b008b9
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 5；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2b5ca-48a6-75a2-a668-34ad6e1b317e

---
## 本次修改範圍

```diff
--- notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md
+++ notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md
@@ -14,7 +14,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
+revised_by: "codex/gpt-6.2-sol@01a2b5ca-48a6-75a2-a668-34ad6e1b317e"
 revised_at: "2026-12-27"
 source_review: full
 source_reviewed_at: "2026-12-26"
@@ -66,12 +66,12 @@
 | 貼文主張 | 查證結果 | 一手依據／關鍵細節 |
 | --- | --- | --- |
 | `git-crypt` 把醫療紀錄、SSH／GPG 私鑰丟 GitHub 加密備份 | **可用但有明確密碼學與中繼資料限制** | `AGWA/git-crypt` README（HTTP 200）載明：採 **AES-256-CTR＋SHA-1 HMAC 合成 IV（決定性加密）**，相同明文會產生相同密文（洩漏檔案相等性）；**不加密檔名、路徑、commit 訊息、symlink 目標與 gitlink**，亦**不支援撤銷存取權**。若放敏感資料，絕不應推至 public repo，或應評估加密中繼資料之方案 |
-| `GnuPG 2.5.24` ＋ `ky1024_bp512`（ML-KEM-1024＋Brainpool P-512） | **屬實** | `gnupg.org`（HTTP 200）確認 **`GnuPG 2.5.24`** 已於 `2026-11-20` 發布；GnuPG 2.5 系列支援 `ky1024_bp512` 混合 KEM 演算法 |
-| YubiKey OpenPGP 支援 `Brainpool P-512` 與目前不支援 PQC | **主體屬實，補最新動態** | Yubico 文件顯示 YubiKey 5 系列韌體 `5.2.3+` 支援 `brainpoolP512r1`；Yubico 已於 `2026-11-03` 開放支援 **ML-DSA（FIPS 204）＋ML-KEM（FIPS 203）** 的次世代 PQC YubiKey **公開測試版**（需新安全元件硬體，舊 5 系列無法靠韌體升級，且 beta 版不供生產環境使用） |
+| `GnuPG 2.5.24` ＋ `ky1024_bp512` | **混合 KEM 屬實，發布日期更正** | [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)載明 2.5.24 於 `2026-09-23` 發布。`ky1024_bp512` 是 LibrePGP 的 Kyber／ML-KEM-1024 與 Brainpool P-512 組合。`mlk1024_bp512` 屬 RFC 9980 模式，兩者的金鑰格式及相容性須分開確認。 [GnuPG 演算法實作](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/g10/keygen.c#L4171-L4236) |
+| YubiKey OpenPGP、FIDO2 與 PQC | **可確認傳統 ECC 與 PIV Beta 工具支援** | YubiKey 5 的 OpenPGP Brainpool P-512 屬傳統 ECC。FIDO2 `hmac-secret` 提供每組憑證的衍生祕密，檔案加密及第二把金鑰的復原須由應用程式另行處理。[YubiKey Manager 6.0.0-beta.0 公告](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)記載 `2026-11-03` 新增 **PIV** 的 ML-DSA 與 ML-KEM 工具支援。硬體公測日期、適用機型及升級條件須有 Yubico 硬體公告才能確認。 [OpenPGP 實作](https://github.com/Yubico/yubikey-manager/blob/5.8.0/yubikit/openpgp.py#L501-L510) [W3C PRF 說明](https://github.com/w3c/webauthn/blob/main/explainers/prf-extension.md#privacy) |
 | YubiKey「打錯太多次 PIN 就永久被鎖」 | **需區分應用與恢復路徑** | Yubico 文件：FIDO2 預設 **`8` 次**錯誤即鎖定，須重置並會清空所有 Passkey；OpenPGP User PIN 預設 **`3` 次**錯誤鎖定，但若有 Admin PIN／Reset Code 可解鎖而不刪金鑰（兩者皆遺失才須重置 OpenPGP 區，且不影響 FIDO2） |
 | `Bitwarden` 採 `AES-256-CBC + HMAC` 或 `XAES-GCM`、`Argon2id` | **屬實** | `bitwarden.com/blog/delivering-post-quantum-cryptography/`（HTTP 200）確認導入 **`XAES-256-GCM`**（保留 `AES-256-CBC` 相容）、`Argon2id`／`PBKDF2` 與 `ML-KEM` 混合金鑰分享 |
-| 「`1Password` 最近有些事件」 | **確有事件，但保險庫未失守** | `2026-11-19` 偵測、`11-25` 披露、`12-17` 發布 RCA：攻擊者以遭竊員工 GitHub token 推入惡意程式至美國區後端（`24` 分鐘回滾），下載部分用戶帳號紀錄（姓名、Email、內部 ID、邀請／救援 token）；官方稱**客戶保險庫、主密碼與 Secret Key 未遭存取或外洩**（零知識架構），風險主要為後續針對性釣魚 |
-| 以 `Authy` 作為分離式 2FA 範例 | **須補歷史風險提醒** | Twilio Authy 已於 `2024` 年停用桌面版，且同年遭未認證 API 濫用外洩約 **`3,300 萬`筆綁定門號**（增加釣魚／SIM 交換風險）；分離存放原則正確，但選型宜留意廠商紀錄與離線匯出能力 |
+| 「`1Password` 最近有些事件」 | **事件細節未查證** | 依本篇第 0 節，這是貼文作者的說法。[審前記載](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md#L73)未附 1Password 的事件公告或 RCA。所述日期、資料範圍及保險庫是否受影響均列為未查證，選型評估暫不引用。 |
+| 以 `Authy` 作為分離式 2FA 範例 | **受影響門號數未查證** | 分開保管密碼及第二因素可降低單一密碼庫外洩的影響。[審前記載](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md#L74)未列 Twilio 的桌面版停用公告或事件通報。停用時間與受影響門號的數量暫列未查證，選型時仍可評估備援及匯出能力。 |
 | `Cloudflare` 轉寄建立每站獨立 Email | **方向正確，補兩項實務限制** | `developers.cloudflare.com/email-routing/` 現已整併導向 **`Cloudflare Email Service`**（HTTP 200）：除收信轉寄外另有 `Email Sending Beta`，惟 **Free 方案僅可寄送給已驗證地址**，無法任意以 `網站名@自訂網域` 回信給外部窗口。此外，所有別名共用**同一自訂網域**，資料商仍可藉網域跨站關聯帳號，與隨機網域中繼別名不同 |
 
 ---
@@ -79,7 +79,7 @@
 ## 2. 高風險反模式與架構警示
 
 1. **禁止將 Bitwarden 授權給自主 AI Bot，亦不應「繞過 LLM 限制」**：
-   - 作者主張「LLM 會擋明文密碼，但調用 Bitwarden 不會，等於繞過限制」。這在安全模型上是**擴大爆炸半徑而非解決風險**：一旦該 AI Bot 讀取含 Prompt Injection 的網頁、郵件或第三方 Skill，攻擊者即可誘導 Bot 讀取並外傳獨立 Bitwarden 庫內之全部機密與 Passkey。
+   - 貼文把讓 Bot 呼叫密碼庫描述為繞過模型的明文限制。若 Bot 接觸不受信任的網頁、郵件或 Skill，提示注入可能觸發其權限內的讀取、匯出、登入或後續操作。外洩範圍取決於工具及服務帳號實際可讀或可匯出的資料。具備 Passkey 登入能力時，也應個別確認未授權登入與私鑰匯出的風險。 [OWASP LLM06](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md) [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)
    - **較穩妥做法**：金鑰／密碼透過受控注入器（如單次、限定指令環境變數注入，不進對話上下文與指令列）處理；高風險登入由人類在隔離瀏覽器設定檔中完成，僅交出最小權限、可隨時撤銷之短效 OAuth token。
 2. **「登入完移除 Passkey」並不會立即踢掉活躍會話**：
    - 刪除網站端 Passkey 通常不影響既有的 browser session cookie 或 refresh token（作者文末亦自承尚未處理 Cookies 問題），反而迫使每次過期都須人工重新綁定。
@@ -95,7 +95,7 @@
 - [ ] **`T-20261227-06`**｜**[優先級：中]** 將 2026-12 PQC 延伸生態、`git-crypt` 風險與 AI Bot 憑證／審批疲勞反模式合併至 `docs/windows-ssh-pqc-assessment.md` 與 `agent-safety-checks`／`harness-guard`／`SkillSpector` 檢核清單
   - **目標範圍**：`docs/windows-ssh-pqc-assessment.md`（新增 §5）＋`SanHsien/agent-safety-checks`／`SanHsien/harness-guard`／`SanHsien/SkillSpector` 之威脅模型與反模式對照筆記
   - **具體做法**：
-    1. 於 `docs/windows-ssh-pqc-assessment.md` 新增 §5：補錄 `GnuPG 2.5.24`（`ky1024_bp512`）、`Bitwarden`（`XAES-256-GCM`／`ML-KEM`）、YubiKey PQC Beta 硬體世代限制、`git-crypt` 決定性加密與中繼資料（檔名／路徑／commit 訊息）未加密邊界。
+    1. 於 `docs/windows-ssh-pqc-assessment.md` 新增 §5：依 [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)標註 `GnuPG 2.5.24` 的發布日期及 LibrePGP／RFC 9980 相容邊界。說明 `Bitwarden` 的 `XAES-256-GCM`／`ML-KEM` 實作與適用版本。依 [YubiKey Manager 發行紀錄](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)標註 PQC 支援所屬的 PIV 應用，硬體公測時程與相容性以硬體公告為準。補錄 `git-crypt` 決定性加密與中繼資料（檔名／路徑／commit 訊息）未加密邊界。
     2. 整合本篇「禁止 AI Bot 直連密碼庫繞過護欄」與另外 4 篇安全封存筆記——[`2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md`](2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)（ToxicSkills 13.4% 裝前審查）、[`2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md`](2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md)（審批疲勞自動核可）、[`2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md`](2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)（同意疲勞與技術隔離）、[`2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md`](2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md)（純文字規範無法執法）——比對 `SanHsien/agent-safety-checks`、`SanHsien/harness-guard` 與 `SanHsien/SkillSpector` 現行規則覆蓋率，補齊缺漏之檢核條目或規則文件。
     3. 全程不修改維護者既有本機安全設定、不放寬任何既定閘門，僅強化文件與機械防線對照。
   - **驗收標準（DoD）**：`docs/windows-ssh-pqc-assessment.md` 完成 §5 且 `verify_inbox.py`、`build_index.py --check` `[PASS]`；產出 `agent-safety-checks`／`harness-guard`／`SkillSpector` 規則對照表與具體缺口修補項（若改動規則腳本須附對應單元測試通過證據）。
```

1. **來源**　不在本次範圍。沿用作者的 `full`。
2. **事實**　GnuPG 2.5.24 於 **2026-09-23** 發布。`git-crypt` 的決定性加密與中繼資料限制，以及 Cloudflare 免費方案的寄件限制，均有官方依據。網頁搜尋回傳 429，硬體公測與事件細節未能查完，`facts` 未列入完成範圍。 [GnuPG](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS) · [git-crypt](https://github.com/AGWA/git-crypt#security) · [Cloudflare](https://developers.cloudflare.com/email-service/platform/pricing/)
3. **證據**　審前雜湊相符。YubiKey Manager 的公告可證實 PIV 工具支援。筆記未附硬體公測公告，也未附可核對 1Password 事件細節與 Authy 門號數的原廠通報。Bot 曝險已按工具實際權限修正。
4. **任務影響**　已核對 `T-20261227-06`、現有 §5 與四篇交叉參照。§5.1 沿用了 GnuPG 日期與 YubiKey 硬體公測主張，§5.2 的整庫外洩敘述需補上權限條件。 [產出文件](https://github.com/SanHsien/ai-inbox/blob/main/docs/windows-ssh-pqc-assessment.md#L49-L65)

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 5,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "GnuPG 2.5.24 於 2026-11-20 發布",
      "problem": "官方版本紀錄載明發布日期為 2026-09-23。筆記也缺少 LibrePGP 與 RFC 9980 金鑰格式的相容性說明。",
      "evidence": "https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27",
      "fix": "更正日期，補上兩種格式的對照，並更新待辦的查證前提。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "Yubico 於 2026-11-03 開放次世代 PQC YubiKey 硬體公測",
      "problem": "可追溯到該日的紀錄是 YubiKey Manager 軟體 Beta，列出 PIV 的 ML-DSA 與 ML-KEM 支援。筆記未附硬體公測時程、機型或升級條件的公告。",
      "evidence": "https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45",
      "fix": "保留已確認的 PIV 工具支援，交代 OpenPGP 與 FIDO2 各自的能力，將硬體主張列為待確認。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "1Password 確有 2026 年 11 月事件，且保險庫未失守",
      "problem": "筆記未附可核對偵測日期、回滾時間、受影響資料及保險庫狀況的 1Password 公告或 RCA。",
      "evidence": "notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md:73",
      "fix": "保留貼文作者的說法，將事件細節列為未查證，暫不作為選型依據。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "Authy 外洩約 3,300 萬筆綁定門號",
      "problem": "筆記以確定語氣列出規模，未附 Twilio 通報，也未交代數字的來源或確認狀態。",
      "evidence": "notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md:74",
      "fix": "將外洩規模與桌面版停用時間列為未查證，保留分開保管第二因素的原則。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "提示注入即可讓 Bot 外傳密碼庫內全部機密與 Passkey",
      "problem": "實際影響取決於 Bot 的工具能力與授權。能觸發 Passkey 登入與能匯出私鑰是不同權限。",
      "evidence": "https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md",
      "fix": "依實際權限說明可讀取、可匯出及可觸發的操作，保留最小權限要求。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-06",
      "file": "docs/windows-ssh-pqc-assessment.md",
      "issue": "§5.1 沿用 GnuPG 2.5.24 的錯誤發布日，並把 YubiKey Manager Beta 日期寫成硬體公測日期。§5.2 將整庫外洩寫成必然結果，需依實際工具權限描述。"
    }
  ]
}
```
