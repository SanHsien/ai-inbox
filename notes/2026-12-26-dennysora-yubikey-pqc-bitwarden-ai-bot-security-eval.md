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
revised_by: "antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_at: "2026-12-27"
source_review: full
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 0
source_review_note: "2026-12-26 透過已登入瀏覽器讀取完整展開之主貼文（1158316117056858，顯示發布時間為 12月24日下午9:24，依文內提及 2026-11 事件判定為 2026-12-24；15 互動／0 留言／2 分享）、全部 1/1 張 AI 生成配圖與 0/0 則留言（尚無留言）；無外連網址或 GitHub 倉庫。另直連核對 AGWA/git-crypt README、Bitwarden PQC 部落格、gnupg.org 與 Cloudflare Email Service 官方頁（皆 HTTP 200），並以搜尋查證 Yubico 文件、1Password 2026-11 事件與 Authy 2024 事件。"
status: pending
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
| `GnuPG 2.5.24` ＋ `ky1024_bp512`（ML-KEM-1024＋Brainpool P-512） | **屬實** | `gnupg.org`（HTTP 200）確認 **`GnuPG 2.5.24`** 已於 `2026-11-20` 發布；GnuPG 2.5 系列支援 `ky1024_bp512` 混合 KEM 演算法 |
| YubiKey OpenPGP 支援 `Brainpool P-512` 與目前不支援 PQC | **主體屬實，補最新動態** | Yubico 文件顯示 YubiKey 5 系列韌體 `5.2.3+` 支援 `brainpoolP512r1`；Yubico 已於 `2026-11-03` 開放支援 **ML-DSA（FIPS 204）＋ML-KEM（FIPS 203）** 的次世代 PQC YubiKey **公開測試版**（需新安全元件硬體，舊 5 系列無法靠韌體升級，且 beta 版不供生產環境使用） |
| YubiKey「打錯太多次 PIN 就永久被鎖」 | **需區分應用與恢復路徑** | Yubico 文件：FIDO2 預設 **`8` 次**錯誤即鎖定，須重置並會清空所有 Passkey；OpenPGP User PIN 預設 **`3` 次**錯誤鎖定，但若有 Admin PIN／Reset Code 可解鎖而不刪金鑰（兩者皆遺失才須重置 OpenPGP 區，且不影響 FIDO2） |
| `Bitwarden` 採 `AES-256-CBC + HMAC` 或 `XAES-GCM`、`Argon2id` | **屬實** | `bitwarden.com/blog/delivering-post-quantum-cryptography/`（HTTP 200）確認導入 **`XAES-256-GCM`**（保留 `AES-256-CBC` 相容）、`Argon2id`／`PBKDF2` 與 `ML-KEM` 混合金鑰分享 |
| 「`1Password` 最近有些事件」 | **確有事件，但保險庫未失守** | `2026-11-19` 偵測、`11-25` 披露、`12-17` 發布 RCA：攻擊者以遭竊員工 GitHub token 推入惡意程式至美國區後端（`24` 分鐘回滾），下載部分用戶帳號紀錄（姓名、Email、內部 ID、邀請／救援 token）；官方稱**客戶保險庫、主密碼與 Secret Key 未遭存取或外洩**（零知識架構），風險主要為後續針對性釣魚 |
| 以 `Authy` 作為分離式 2FA 範例 | **須補歷史風險提醒** | Twilio Authy 已於 `2024` 年停用桌面版，且同年遭未認證 API 濫用外洩約 **`3,300 萬`筆綁定門號**（增加釣魚／SIM 交換風險）；分離存放原則正確，但選型宜留意廠商紀錄與離線匯出能力 |
| `Cloudflare` 轉寄建立每站獨立 Email | **方向正確，補兩項實務限制** | `developers.cloudflare.com/email-routing/` 現已整併導向 **`Cloudflare Email Service`**（HTTP 200）：除收信轉寄外另有 `Email Sending Beta`，惟 **Free 方案僅可寄送給已驗證地址**，無法任意以 `網站名@自訂網域` 回信給外部窗口。此外，所有別名共用**同一自訂網域**，資料商仍可藉網域跨站關聯帳號，與隨機網域中繼別名不同 |

---

## 2. 高風險反模式與架構警示

1. **禁止將 Bitwarden 授權給自主 AI Bot，亦不應「繞過 LLM 限制」**：
   - 作者主張「LLM 會擋明文密碼，但調用 Bitwarden 不會，等於繞過限制」。這在安全模型上是**擴大爆炸半徑而非解決風險**：一旦該 AI Bot 讀取含 Prompt Injection 的網頁、郵件或第三方 Skill，攻擊者即可誘導 Bot 讀取並外傳獨立 Bitwarden 庫內之全部機密與 Passkey。
   - **較穩妥做法**：金鑰／密碼透過受控注入器（如單次、限定指令環境變數注入，不進對話上下文與指令列）處理；高風險登入由人類在隔離瀏覽器設定檔中完成，僅交出最小權限、可隨時撤銷之短效 OAuth token。
2. **「登入完移除 Passkey」並不會立即踢掉活躍會話**：
   - 刪除網站端 Passkey 通常不影響既有的 browser session cookie 或 refresh token（作者文末亦自承尚未處理 Cookies 問題），反而迫使每次過期都須人工重新綁定。
3. **「兩層套娃」的本機落地暴露窗口與單點失敗**：
   - 第二層在電腦臨時隔離資料夾釋出 `ky1024_bp512` 私鑰時，若宿主機已被惡意程式監控，私鑰仍會暴露；且高複雜度套娃架構若缺乏「離線紙本救援說明與受託人程序」，在人員失能或裝置故障時會造成不可逆資料遺失（原文雖點出遺產問題但未給可行解）。

---

## 3. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：不採納外部高風險工具本身，不代表其**威脅模型與反模式檢核規則**無須落地。核對 `docs/windows-ssh-pqc-assessment.md`（止於 `2026-12-09` OpenSSH 實測）與 `SanHsien/agent-safety-checks` 現行文件，皆尚未吸收本篇之 2026-12 PQC 延伸查證與 `git-crypt`／Bitwarden AI Bot 憑證反模式，亦未與本庫另外 4 篇安全封存筆記（審批疲勞、同意疲勞、純文字假防線、ToxicSkills 裝前審查）彙整對照。重啟並開立收斂任務。

- [ ] **`T-20261227-06`**｜**[優先級：中]** 將 2026-12 PQC 延伸生態、`git-crypt` 風險與 AI Bot 憑證／審批疲勞反模式合併至 `docs/windows-ssh-pqc-assessment.md` 與 `agent-safety-checks`／`harness-guard`／`SkillSpector` 檢核清單
  - **目標範圍**：`docs/windows-ssh-pqc-assessment.md`（新增 §5）＋`SanHsien/agent-safety-checks`／`SanHsien/harness-guard`／`SanHsien/SkillSpector` 之威脅模型與反模式對照筆記
  - **具體做法**：
    1. 於 `docs/windows-ssh-pqc-assessment.md` 新增 §5：補錄 `GnuPG 2.5.24`（`ky1024_bp512`）、`Bitwarden`（`XAES-256-GCM`／`ML-KEM`）、YubiKey PQC Beta 硬體世代限制、`git-crypt` 決定性加密與中繼資料（檔名／路徑／commit 訊息）未加密邊界。
    2. 整合本篇「禁止 AI Bot 直連密碼庫繞過護欄」與另外 4 篇安全封存筆記——[`2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md`](2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval.md)（ToxicSkills 13.4% 裝前審查）、[`2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md`](2026-12-08-will-claude-in-chrome-muse-ai-in-the-loop-eval.md)（審批疲勞自動核可）、[`2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md`](2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)（同意疲勞與技術隔離）、[`2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md`](2026-12-21-mannyyhl-muse-glottis-safety-design-eval.md)（純文字規範無法執法）——比對 `SanHsien/agent-safety-checks`、`SanHsien/harness-guard` 與 `SanHsien/SkillSpector` 現行規則覆蓋率，補齊缺漏之檢核條目或規則文件。
    3. 全程不修改維護者既有本機安全設定、不放寬任何既定閘門，僅強化文件與機械防線對照。
  - **驗收標準（DoD）**：`docs/windows-ssh-pqc-assessment.md` 完成 §5 且 `verify_inbox.py`、`build_index.py --check` `[PASS]`；產出 `agent-safety-checks`／`harness-guard`／`SkillSpector` 規則對照表與具體缺口修補項（若改動規則腳本須附對應單元測試通過證據）。
