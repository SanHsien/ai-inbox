---
id: "2027-01-02-tedh-control-ai-chat-gateway-eval"
title: "Control AI Chat（TED-H-com）：自架企業 AI 閘道、七段處置策略、雜湊鏈稽核與程式金鑰代理評估"
source_url: "https://www.facebook.com/groups/vibecodingtaiwan/posts/1163448309876972/"
source_platform: "Facebook (Vibe Coding Taiwan) / GitHub"
author: "黃仁靖 (Ted Huang / TED-H-com)"
analyzed_at: "2027-01-02"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 3
cluster_role: "企業AI治理閘道"
short_title: "Control AI Chat閘道"
source_review: full
source_reviewed_at: "2027-01-02"
source_images: 6
source_replies: 1
source_review_note: "公開社團 Vibe Coding Taiwan 主貼文全文、全部 6 張附圖（含 1 張重複上傳之稽核截圖）與唯一 1 則作者留言皆已完整讀取。官方倉庫 TED-H-com/Control-AI-Chat 之 README.md、LICENSE 與根目錄結構已唯讀查核（未啟動 Docker 或執行實測）。"
tags:
  - ai-gateway
  - dlp
  - audit-log
  - budget-control
  - api-key-proxy
  - self-hosted
  - facebook
---

# Control AI Chat（TED-H-com）：自架企業 AI 閘道、七段處置策略、雜湊鏈稽核與程式金鑰代理評估

- **來源貼文**：[Facebook Vibe Coding Taiwan — 黃仁靖](https://www.facebook.com/groups/vibecodingtaiwan/posts/1163448309876972/)（分享短鏈：`https://www.facebook.com/share/p/1QPoEpkt6h/`，`2026-12-29`，`21` 讚／`1` 留言／`2` 分享／`6` 張附圖）
- **專案入口**：[orgslave.com 介紹頁](https://orgslave.com/repos/TED-H-com/Control-AI-Chat) ｜ [Demo](https://ted-h-com.github.io/Control-AI-Chat/)
- **官方開源 Repo**：[TED-H-com/Control-AI-Chat](https://github.com/TED-H-com/Control-AI-Chat)（MIT，建於 `2026-10-15`，最近推送 `2026-12-28`，2027-01-02 查為 `2` stars / `2` forks / `0` open issues）
- **分析日期**：`2027-01-02`
- **當前狀態**：`🗄️ 已歸檔（純架構與資安設計參考，不部署、不開新 repo、不新增待辦）`

## 結論

**架構觀念紮實、非常適合當作「企業／團隊自架 AI 治理閘道」的參考藍圖**（MIT 授權）。亮點在於把「瀏覽器聊天」與「程式 API 呼叫（`/api/gateway/v1`）」收斂到同一道閘門，實作五類檢測、七段處置、預算預留／結算、雜湊鏈稽核日誌，以及「真實供應商 API Key 不落地、對外發自簽可撤銷金鑰」。

但這套屬於 **Docker Compose + 長駐行程 + 本機檔案資料庫** 的多人公司內控系統，**不符合單人本機開發情境**（且社群尚未廣泛實戰驗證，目前 `2` stars），只保留設計模式供未來需要團隊閘道或寫入防護時參考。

---

## 0. 原始資料盤點

- **主貼文**：作者於「社畜救星 12 天開源分享第五天」介紹 `Control-AI-Chat`（別名「百發百中個資攏抓手」），痛點是員工混用 Claude／ChatGPT／Gemini／Grok 造成預算失控、個資與信用卡號外流、資料分散與腳本 API key 難管。
- **作者留言（1/1 則）**：附 `orgslave.com`、`github.com/TED-H-com/Control-AI-Chat` 與 GitHub Pages Demo 三個連結，標明 MIT 開源。
- **附圖（6 張，實為 5 張不重複畫面 + 1 張重複稽核截圖）**：
  - 圖 1：黃黑主題落地頁與插畫（`自由工坊`／`Behold! The Privacy Claw!`）。
  - 圖 2：`社畜救星` 首頁截圖。
  - 圖 3 & 圖 6（重複截圖，不同 `fbid`）：政策閘道阻擋事件詳情（`機密分級標頭 · 資料分級 · 阻擋`）。
  - 圖 4：`Control AI Chat 管理主控台` 唯讀示範儀表板（標註用量為示意數值）。
  - 圖 5：聊天室 Demo 將 email 單向遮蔽為 `[EMAIL]`（`已遮蔽 1`）再交由模型回覆。

---

## 1. 一手原始碼／文件架構查核

```text
browser / API client (/api/gateway/v1)
  --> pre-flight gate (個資 / 秘密金鑰 / 原始碼 / 機密標頭 / prompt injection)
  --> budget reservation (先預留額度，回覆後結算)
  --> provider (OpenAI / Anthropic / Google / xAI / Venice / OpenRouter / NVIDIA / 自訂 HTTPS)
  --> post-flight gate
  --> user
       |
       +--> append-only hash-chained audit log (可匯出 CSV / JSON / NDJSON)
```

| 設計模組 | 一手 `README.md` 核實內容與邊界 |
| --- | --- |
| **七段處置策略** | `Allow` → `Flag` → `Redact`（單向佔位符，不自動還原）→ `Substitute` → `Warn` → `Block` → `Require approval`（需角色與 MFA 核准）。 |
| **雜湊鏈稽核日誌** | append-only + hash-chained；**官方誠實標註限制**：無外部 hash anchor，若攻擊者取得整個資料庫寫入權限並重算雜湊鏈，則超出防竄改保證範圍。 |
| **預算引擎** | 呼叫前先預留（reserve），結束後依實際用量結算（中途關分頁亦結算）；超額結算會記帳待對帳。 |
| **金鑰與密碼學隔離** | 供應商憑證以 **AES-256-GCM** 加密並綁定 workspace 與 provider，HTTP 不回傳完整金鑰；**加密金鑰與稽核鏈金鑰分離**（可輪替外洩之供應商金鑰而不毀損稽核歷史）；支援金鑰版本檢查（`check-key-coverage`）fail-closed 啟動與輪替演練腳本 `scripts/rotation-rehearsal.sh`。 |
| **程式金鑰代理** | `/api/gateway/v1` 相容 Chat Completions 子集，以自簽 program key 綁定模型、傳檔、工具與額度上限，可隨時撤銷並記入稽核。 |
| **部署限制** | 需 Docker Compose（Caddy HTTPS 或 Cloudflare Tunnel）；**無法部署至 Cloudflare Workers / Vercel serverless**（因需本機檔案型資料庫、定時背景 worker 與記憶體內解密政策狀態）。 |
| **合規聲明** | 官方明言**未取得任何認證**（不宣稱 SOC 2 / HIPAA / ISO 認證），且偵測器仍有漏檢可能。 |

---

## 2. 啟發與適用性評估

- **值得借鑑的工程模式**：
  - **七段風險處置分級**：取代二分法「放行 vs 擋下」，避免過度阻擋引發使用者繞過或同意疲勞。
  - **憑證金鑰與稽核金鑰分離 + 版本 fail-closed + 輪替演練腳本**：可作為自建工具處理敏感密鑰的標準做法。
  - **預算「先預留、後結算」與超額顯式記帳**：防併發爆量扣款與斷線漏記帳。
  - **真實誠實聲明**：主動揭露無外部 hash anchor、無合規認證、偵測器可漏檢。
- **不直接部署原因**：維護者為單人開發環境，已有 `agent_secrets.py` 與 `SanHsien/agent-safety-checks` 處理金鑰隔離與呼叫前驗證，不需要額外養一座 Docker Compose 團隊閘道。

---

## 3. 待辦事項

無（純架構與資安設計參考，設為 `status: archived`）。
