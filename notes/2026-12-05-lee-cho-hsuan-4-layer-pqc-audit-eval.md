---
id: "2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval"
title: "李卓軒《九大廠 + NSA/CISA PQC 聯合聲明與四層加密健檢》評估：從 SSH 擴展至邊緣回源、IaC、OpenSSL 3.5 與用戶端握手"
source_url: "https://www.facebook.com/549213528/posts/10165778907773529/"
source_platform: "Facebook / Anthropic / OpenAI / NSA-CISA"
author: "李卓軒 (有駭客科技)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-pqcaudit"
status: archived
cluster: 3
cluster_role: "四層PQC加密健檢"
short_title: "四層PQC健檢評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 5
source_review_note: "2026-12-05 已完整讀取 Facebook 貼文全文（李卓軒 posts/10165778907773529，分享短網址 1ECYQPaapa，計 443 心情、10 留言、172 分享）及 5 則可見留言，並透過即時網路查證 Anthropic / OpenAI 2026-12-02 聯合聲明原文、Reuters 與 The Record 報導（補齊貼文漏列之 Meta，實際為九家大廠聯署＋ONCD/NSA/CISA 聯合聲明）。"
tags:
  - post-quantum-cryptography
  - security
  - tls
  - cloudflare
  - openssl
  - openssh
  - iac
---

# 李卓軒《九大廠 + NSA/CISA PQC 聯合聲明與四層加密健檢》評估：從 SSH 擴展至邊緣回源、IaC、OpenSSL 3.5 與用戶端握手

- **來源連結**：
  - Facebook 貼文：[李卓軒貼文（posts/10165778907773529）](https://www.facebook.com/549213528/posts/10165778907773529/)（短網址 `https://www.facebook.com/share/1ECYQPaapa/`，`2026-12-04` 發表）
  - 一手官方聲明（`2026-12-02` 聯署查證）：
    - [Anthropic: Joint statement on transition to post-quantum cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
    - [OpenAI: Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/)
    - [The Record: ONCD/NSA/CISA 聯合警告與 EO 14412 時程報導](https://therecord.media/CISA-ONCD-NSA-CRYPTOGRAPHY-WARNINGS-QUANTUM-RESISTANCE-GUIDANCE)
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚪ 已封存 (Archived)`（衍生任務已併入 `T-20261125-07`）
- **相關交叉參照**：
  - [`notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`](./2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md)（Windows 11 本機 OpenSSH PQC 與 `T-20261204-01` 評估）
  - [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md)（上線前安全檢查表）

---

## 0. 一手聲明查證與貼文核心重點

- **新聞背景查證（修正貼文名單人數）**：
  - 貼文提及八家科技大廠聯署，經查證 `2026-12-02` Anthropic 與 OpenAI 官方原文，實際聯署名單為 **九家（Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle）**，支持美國政府（ONCD、NSA、CISA）呼籲各界加速遷移至 NIST 後量子密碼（PQC）標準。
  - 官方定調：**AI 模型在數學問題求解上的進展已對現行部分密碼系統產生實質隱憂（「先錄後解 Harvest Now, Decrypt Later」），雖尚不構成立即廣泛威脅，但已無法只看量子硬體進度**；美國聯邦系統依 `EO 14412` 須於 `2030` 年底前完成高價值資產金鑰交換 PQC 遷移、`2031` 年底前完成數位簽章遷移。
- **貼文的四層實務檢查架構（可立即著手前三層）**：
  1. **第一層（門口 CDN / 負載平衡 / IaC）**：
     - **Cloudflare**：訪客到 Cloudflare 端早已預設 PQC，但**回源（Origin）連線僅約 15% 啟用**，最省事是走最新版 `cloudflared`（Cloudflare Tunnel）。
     - **GCP / AWS**：GCP SSL policy 設 `post-quantum key exchange = ENABLED`（避免 `DEFERRED`）；AWS ALB/NLB 換用帶 `PQ` 之 security policy，**特別須回頭檢查 CloudFormation / CDK / CLI / Terraform 範本**（Console 預設有開但 IaC 未指定會退回 2016 舊政策）。
  2. **第二層（主機本身 OpenSSL / OpenSSH）**：
     - OpenSSH 升至 `10.0+`（採 NIST 標準 ML-KEM）；系統底層 OpenSSL 升至 `3.5 LTS`（Nginx/PHP/Python 多跟隨系統 OpenSSL，底層沒升上層開不出來，且不支援會**靜默退回傳統模式不報錯**）。
  3. **第三層（用戶端對外呼叫）**：
     - 現代瀏覽器（Chrome/Edge 131+、Firefox 132+、Apple 26 OS）已預設開啟 `X25519MLKEM768`；**真正盲點是「自家伺服器作為用戶端去呼叫金流、物流或外部 AI API 時」的 TLS 握手**。
  4. **第四層（硬體與身分憑證體系）**：
     - RSA/ECDSA 憑證、晶片與長期簽章屬多年期工程，須立即開始盤點使用位置，但優先順序在「金鑰交換（`X25519MLKEM768`）」之後。

---

## 1. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本庫昨日剛針對「Windows 本機 SSH（`T-20261204-01`）」建立評估，但**尚未覆蓋 Cloudflare 回源、AWS/GCP IaC 範本、伺服器 OpenSSL 3.5 LTS 與對外 API 用戶端 TLS 握手**這四層全貌。
  - 貼文文末附帶的「唯讀 PQC 四層健檢 Prompt（只讀不改、禁印金鑰、root/對外指令先問）」非常適合收斂為本庫 [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md) 的標準附錄檢查項目。

---

## 2. 拆解待辦事項（Action Items）

- [ ] **`T-20261205-16`**｜**[優先級：低]** 彙整四層 PQC（`X25519MLKEM768` / OpenSSL 3.5 / Cloudflare Tunnel 回源 / IaC 政策）唯讀健檢清單至 `docs/production-smoke-security-checklist.md`（銜接 `T-20261204-01`）
  - **狀態**：⚪ 不做（已併入 `T-20261125-07` 統一更新 `docs/production-smoke-security-checklist.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\production-smoke-security-checklist.md`（收錄於集群 3；**僅增補唯讀健檢清單與風險分級規範，嚴禁擅自升級本機或遠端主機之 OpenSSL/OpenSSH、變更雲端 LB 設定或輸出任何金鑰內容**）
  - **具體做法**：
    1. 在 `docs/production-smoke-security-checklist.md` 新增「後量子密碼（PQC）四層唯讀健檢」專節，涵蓋門口（Cloudflare 回源、`cloudflared`、AWS/GCP IaC 範本）、主機（OpenSSL `>=3.5`、OpenSSH `>=10.0`）、用戶端對外 API 握手（`X25519MLKEM768`）與憑證盤點（RSA/ECDSA）。
    2. 明確列出檢查順序（「先處理混合式金鑰交換，再盤點身分憑證」）、靜默降級驗證方式（需從外部實測協商結果，不可只看畫面），並與 `T-20261204-01` 本機 SSH 評估互鏈。
  - **驗收標準（DoD）**：`docs/production-smoke-security-checklist.md` 完成增補且維持原有結構完整，包含四層唯讀健檢項目與「只讀不改、禁印金鑰」安全紅線，且 `python tools/verify_inbox.py` 驗證通過。
