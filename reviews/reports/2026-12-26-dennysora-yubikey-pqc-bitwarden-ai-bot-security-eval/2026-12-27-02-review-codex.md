# 獨立審查報告：2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval

- reviewer: codex/gpt-6.2-sol@01a2b5d7-0b48-73b0-80c7-a2a127facb49
- content_sha256: 41c19ceec38dbc7ff164f04e121ba4a5d79ca9688c0b34ba4e2c68c4161dd93b
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2b5d7-0b48-73b0-80c7-a2a127facb49

---
## 本次修改範圍

```diff
--- notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md
+++ notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md
@@ -14,7 +14,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "codex/gpt-6.2-sol@01a2b5ca-48a6-75a2-a668-34ad6e1b317e"
+revised_by: "codex/gpt-6.2-sol@01a2b5d7-0b48-73b0-80c7-a2a127facb49"
 revised_at: "2026-12-27"
 source_review: full
 source_reviewed_at: "2026-12-26"
@@ -69,7 +69,7 @@
 | `GnuPG 2.5.24` ＋ `ky1024_bp512` | **混合 KEM 屬實，發布日期更正** | [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)載明 2.5.24 於 `2026-09-23` 發布。`ky1024_bp512` 是 LibrePGP 的 Kyber／ML-KEM-1024 與 Brainpool P-512 組合。`mlk1024_bp512` 屬 RFC 9980 模式，兩者的金鑰格式及相容性須分開確認。 [GnuPG 演算法實作](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/g10/keygen.c#L4171-L4236) |
 | YubiKey OpenPGP、FIDO2 與 PQC | **可確認傳統 ECC 與 PIV Beta 工具支援** | YubiKey 5 的 OpenPGP Brainpool P-512 屬傳統 ECC。FIDO2 `hmac-secret` 提供每組憑證的衍生祕密，檔案加密及第二把金鑰的復原須由應用程式另行處理。[YubiKey Manager 6.0.0-beta.0 公告](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)記載 `2026-11-03` 新增 **PIV** 的 ML-DSA 與 ML-KEM 工具支援。硬體公測日期、適用機型及升級條件須有 Yubico 硬體公告才能確認。 [OpenPGP 實作](https://github.com/Yubico/yubikey-manager/blob/5.8.0/yubikit/openpgp.py#L501-L510) [W3C PRF 說明](https://github.com/w3c/webauthn/blob/main/explainers/prf-extension.md#privacy) |
 | YubiKey「打錯太多次 PIN 就永久被鎖」 | **需區分應用與恢復路徑** | Yubico 文件：FIDO2 預設 **`8` 次**錯誤即鎖定，須重置並會清空所有 Passkey；OpenPGP User PIN 預設 **`3` 次**錯誤鎖定，但若有 Admin PIN／Reset Code 可解鎖而不刪金鑰（兩者皆遺失才須重置 OpenPGP 區，且不影響 FIDO2） |
-| `Bitwarden` 採 `AES-256-CBC + HMAC` 或 `XAES-GCM`、`Argon2id` | **屬實** | `bitwarden.com/blog/delivering-post-quantum-cryptography/`（HTTP 200）確認導入 **`XAES-256-GCM`**（保留 `AES-256-CBC` 相容）、`Argon2id`／`PBKDF2` 與 `ML-KEM` 混合金鑰分享 |
+| `Bitwarden` 採 `AES-256-CBC + HMAC` 或 `XAES-GCM`、`Argon2id` | **官方分階段導入** | [Bitwarden 2026-12-07 公告](https://bitwarden.com/blog/delivering-post-quantum-cryptography/)的現況表列出保險庫採 `AES-256-CBC`＋`HMAC-SHA256`，下一步為 `XAES-256-GCM`。新帳號預設 `Argon2id`，仍支援 `PBKDF2`。自 `2026.11.0` 起，新帳號已有 `ML-DSA` 簽章金鑰。金鑰分享當時採 `RSA-OAEP`，混合 `ML-KEM` 金鑰交換規劃於 `2027` 年推出。 |
 | 「`1Password` 最近有些事件」 | **事件細節未查證** | 依本篇第 0 節，這是貼文作者的說法。[審前記載](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md#L73)未附 1Password 的事件公告或 RCA。所述日期、資料範圍及保險庫是否受影響均列為未查證，選型評估暫不引用。 |
 | 以 `Authy` 作為分離式 2FA 範例 | **受影響門號數未查證** | 分開保管密碼及第二因素可降低單一密碼庫外洩的影響。[審前記載](https://github.com/SanHsien/ai-inbox/blob/552dcfdf52ff0314e3927736010c7e95fbea3bf7/notes/2026-12-26-dennysora-yubikey-pqc-bitwarden-ai-bot-security-eval.md#L74)未列 Twilio 的桌面版停用公告或事件通報。停用時間與受影響門號的數量暫列未查證，選型時仍可評估備援及匯出能力。 |
 | `Cloudflare` 轉寄建立每站獨立 Email | **方向正確，補兩項實務限制** | `developers.cloudflare.com/email-routing/` 現已整併導向 **`Cloudflare Email Service`**（HTTP 200）：除收信轉寄外另有 `Email Sending Beta`，惟 **Free 方案僅可寄送給已驗證地址**，無法任意以 `網站名@自訂網域` 回信給外部窗口。此外，所有別名共用**同一自訂網域**，資料商仍可藉網域跨站關聯帳號，與隨機網域中繼別名不同 |
@@ -95,7 +95,7 @@
 - [ ] **`T-20261227-06`**｜**[優先級：中]** 將 2026-12 PQC 延伸生態、`git-crypt` 風險與 AI Bot 憑證／審批疲勞反模式合併至 `docs/windows-ssh-pqc-assessment.md` 與 `agent-safety-checks`／`harness-guard`／`SkillSpector` 檢核清單
   - **目標範圍**：`docs/windows-ssh-pqc-assessment.md`（新增 §5）＋`SanHsien/agent-safety-checks`／`SanHsien/harness-guard`／`SanHsien/SkillSpector` 之威脅模型與反模式對照筆記
   - **具體做法**：
-    1. 於 `docs/windows-ssh-pqc-assessment.md` 新增 §5：依 [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)標註 `GnuPG 2.5.24` 的發布日期及 LibrePGP／RFC 9980 相容邊界。說明 `Bitwarden` 的 `XAES-256-GCM`／`ML-KEM` 實作與適用版本。依 [YubiKey Manager 發行紀錄](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)標註 PQC 支援所屬的 PIV 應用，硬體公測時程與相容性以硬體公告為準。補錄 `git-crypt` 決定性加密與中繼資料（檔名／路徑／commit 訊息）未加密邊界。
+    1. 於 `docs/windows-ssh-pqc-assessment.md` 新增 §5：依 [GnuPG 發行紀錄](https://github.com/gpg/gnupg/blob/gnupg-2.5.24/NEWS#L1-L27)標註 `GnuPG 2.5.24` 的發布日期及 LibrePGP／RFC 9980 相容邊界。依 [Bitwarden 2026-12-07 公告](https://bitwarden.com/blog/delivering-post-quantum-cryptography/)記載保險庫加密與金鑰分享的部署狀態及升級時程。註明 `2026.11.0` 起新帳號已有 `ML-DSA` 簽章金鑰，`XAES-256-GCM` 為下一步，混合 `ML-KEM` 金鑰分享規劃於 `2027` 年推出。依 [YubiKey Manager 發行紀錄](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)標註 PQC 支援所屬的 PIV 應用，硬體公測時程與相容性以硬體公告為準。補錄 `git-crypt` 決定性加密與中繼資料（檔名／路徑／commit 訊息）未加密邊界。
     2. 整合本篇「禁止 AI Bot 直連密碼庫繞過護欄」與另外 4 篇安全封存筆記——[`2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md`](2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)（ToxicSkills 13.4% 裝前審查）、[`2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md`](2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md)（審批疲勞自動核可）、[`2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md`](2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)（同意疲勞與技術隔離）、[`2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md`](2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md)（純文字規範無法執法）——比對 `SanHsien/agent-safety-checks`、`SanHsien/harness-guard` 與 `SanHsien/SkillSpector` 現行規則覆蓋率，補齊缺漏之檢核條目或規則文件。
     3. 全程不修改維護者既有本機安全設定、不放寬任何既定閘門，僅強化文件與機械防線對照。
   - **驗收標準（DoD）**：`docs/windows-ssh-pqc-assessment.md` 完成 §5 且 `verify_inbox.py`、`build_index.py --check` `[PASS]`；產出 `agent-safety-checks`／`harness-guard`／`SkillSpector` 規則對照表與具體缺口修補項（若改動規則腳本須附對應單元測試通過證據）。
```

1. **來源**　不在本次範圍。沿用作者聲明 `full`。
2. **事實**　Bitwarden 將 `XAES-256-GCM` 列為保險庫的下一步，混合 `ML-KEM` 分享規劃於 2027 年推出。Yubico 確認採新安全元件的次世代 YubiKey 於 11 月 3 日開放測試。1Password 確認部分美區帳號紀錄遭下載，官方未發現保險庫遭存取的證據。 [Bitwarden 公告](https://bitwarden.com/blog/delivering-post-quantum-cryptography/) · [Yubico 公測公告](https://www.yubico.com/pqc-beta-program/) · [1Password 調查報告](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)
3. **證據**　硬體公測以 Yubico 公告為據，Manager 發行紀錄支持 PIV 工具功能。YubiKey 5 升級條件與 Authy 受影響門號數仍待確認。 [Yubico 硬體說明](https://www.yubico.com/pqc/) · [Manager 發行紀錄](https://github.com/Yubico/yubikey-manager/blob/2ff558fd5d78c61653c5e05137a1c581d6d9225e/NEWS#L31-L45)
4. **任務影響**　更正涵蓋 `T-20261227-06` 的 Bitwarden 部署前提。依附文與前報的 §5 紀錄，硬體公測日期已有獨立出處，GnuPG 發布日及 Bot 外洩範圍仍是產出的核對項目。 [產出文件 §5](https://github.com/SanHsien/ai-inbox/blob/main/docs/windows-ssh-pqc-assessment.md#L49-L65)

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "Bitwarden 已導入 XAES-256-GCM 與 ML-KEM 混合金鑰分享。",
      "problem": "2026-12-07 官方現況表列保險庫採 AES-256-CBC-HMAC，金鑰分享採 RSA-OAEP。XAES-256-GCM 屬下一步，混合 ML-KEM 金鑰分享屬 2027 年規劃。",
      "evidence": "https://bitwarden.com/blog/delivering-post-quantum-cryptography/",
      "fix": "更正事實表與 T-20261227-06 的 §5 撰寫前提，標明當時部署、2026.11.0 起新帳號已有的 ML-DSA 簽章金鑰及後續升級規劃。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-06",
      "file": "docs/windows-ssh-pqc-assessment.md",
      "issue": "§5.1 的 Bitwarden 說明須標明現行保護與升級時程。前報所列 GnuPG 2.5.24 發布日應依發行紀錄核對。YubiKey 的 2026-11-03 硬體公測日期有 Yubico 獨立公告可引。前報所列 §5.2 整庫外洩敘述須依 Bot 實際權限表述。"
    }
  ]
}
```
