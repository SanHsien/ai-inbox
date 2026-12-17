---
id: 2026-10-28-grok-oauth-subscription-proxy-api-bypass
title: "軟體計價機制繞過與 Client OAuth 鑑權破綻：Grok 訂閱轉本地 OpenAI 相容 API 的技術解構與資安防禦"
source_url: "https://www.facebook.com/share/p/1DUcM7oeus/"
source_platform: "Facebook (大齡工程師 elderengineer)"
author: "大齡工程師 (elderengineer)"
written_by: "codex/gpt-6.2-sol@01a28185-7dcd-7691-bb84-caf97b4e6290"
revised_at: 2026-12-17
analyzed_at: 2026-10-28
analyzed_by: "Antigravity"
status: done
cluster: "3"
cluster_role: "端點資安與雲端基建"
short_title: "Grok OAuth 訂閱轉 API 鑑權破綻解構"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 1
source_replies: 13
tags:
  - grok-oauth
  - api-billing-bypass
  - oauth-pkce
  - coding-agent
  - security-audit
  - token-security
  - client-attestation
---

# 軟體計價機制繞過與 Client OAuth 鑑權破綻：Grok 訂閱轉本地 OpenAI 相容 API 的技術解構與資安防禦

- **來源連結**：[Facebook 粉專分享 (大齡工程師)](https://www.facebook.com/share/p/1DUcM7oeus/) ｜ [貼文原始永久連結](https://www.facebook.com/elderengineer/posts/1948273733284720/) ｜ [社群開源代表專案 (kimws/grok-oauth)](https://github.com/kimws/grok-oauth)
- **核心作者**：大齡工程師（elderengineer，資深軟體架構師，專注於系統工程、商業軟體架構與資安機制評析）
- **分析主題**：Grok 訂閱 OAuth 的本地代理行為、各 Coding Agent 的協議相容邊界，以及憑證、停權與外部端點風險。代理程式不能證明後端鑑權或計量被繞過，也不能證明全體工具相容。
- **標題限制（2026-12-17）**：沿用歷史標題；其中「計價機制繞過」與「鑑權破綻」是原分析假設，不是已確認漏洞，證據邊界見第 1、2 節。
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md`](./2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md)（Going Li 四 Agent 派工協定：雲端 GOBOT 與最小權限專用 Token）
  - [`notes/2026-10-28-thorsten-ball-how-i-work-with-agents-2026.md`](./2026-10-28-thorsten-ball-how-i-work-with-agents-2026.md)（Thorsten Ball 15 條 Agent 實戰哲學：工具配備與爆破半徑審查）
  - [`notes/2026-10-19-rea-reverse-engineer-anything-agent.md`](./2026-10-19-rea-reverse-engineer-anything-agent.md)（逆向工程規格、純淨室重建與合法邊界）
  - [`notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md`](./2026-10-26-llm-burn-rate-cache-routing-benchmark.md)（LLM 燃燒率量化、成本路由與快取命中優化）

---

## 0. 原始資料盤點

> 2026-11-16 重審：未登入瀏覽器讀 Facebook 貼文（文字、1 張作者圖、可見留言 12 則／貼文顯示 14 則；Facebook 註明「最相關」排序可能濾掉部分留言）。
>
> 2026-11-17 補讀：登入後把排序改成「所有留言」並展開全部回覆，讀到 13 則。計數寫 14，差的 1 則登入後平台也不顯示。

- **作者圖片**：
  - 圖 1 是 **magpie**（[`yetone/magpie`](https://github.com/yetone/magpie)）的 Routing 分頁截圖，不是 `grok-oauth`。畫面左邊是四個 Agent（Codex、Claude Code、Crush、OpenCode），中間是本機閘道 `127.0.0.1:3425`（Smart 模式），右邊是七個供應商（其中一個顯示限流、倒數恢復，兩個正在回答）。上方說明 Smart 的排序規則：額度最快重置的帳號先用、用到九成的先等、剛失敗的排最後。下方有三個路由群組（日常寫碼、便宜快速、長上下文）與「上一個請求怎麼被路由」的逐步說明，其中一步是因為上次快取讀取為 0 而換供應商。
- **作者留言補充**：有人問被發現會不會被刪帳號，作者以賽局回答——現在是誰比較需要誰，並舉微軟靠盜版贏過 OS/2 的例子；意思是廠商未必有動機嚴抓。
- **網友留言重點**：
  - **實際被封的回報**：Solarian Felaray 說這種玩法很久了、會被封，他自己被封過，提示詞用法太像 API、用久了就會被封。
  - Lîm Yǔn Zhōng：xAI 對這種用法的態度和 OpenAI 類似，都不太擋。
  - Paws C.：會繞過的使用者對廠商來說是一種篩選，可以標記起來觀察用法、拿去訓練。
  - 達也：Grok 的金流與授權一再出包；Eric Yuen 回說是宣傳策略。廖英凱：通路與 token 目前還是護城河，但 token 之後可能也不是。
  - 2026-11-17 登入後多讀到的 1 則是 TK Lin 推銷自己的 token 轉接平台，屬廣告，沒有技術內容。其餘是玩笑話（蕭哲安說看來請了便宜的工程師；有人指出 Solarian Felaray 的留言有錯字，他回覆道謝）。
- **對分析的影響**：
  - **工具更正**：貼文只說「有人寫了一個工具」，沒有點名；原筆記把它寫成 `kimws/grok-oauth`（查證只有 2 星）等專案。從作者附圖看，他指的是 magpie——README 寫明可以把已登入的 Claude、ChatGPT、Copilot、Gemini、Grok 訂閱當成供應商給其他 Agent 用。貼文最後一句「在任何 coding agent 裡把其他模型當原生 subagent」講的也是這種閘道。第 1 節已更正；magpie 本身的分析見 [`2026-10-18-multi-agent-factory-magpie-herdr-routing`](./2026-10-18-multi-agent-factory-magpie-herdr-routing.md)。
  - **歸屬更正**：2.3 的「四大風險」是本筆記自己的分析，貼文沒有談風險；原句「大齡工程師的發文反映出四大風險」已改。
  - **封號風險有了實證**：2.3 第 2 點補上留言的實際被封回報與「廠商不太擋」的相反觀察，兩者並列。
  - `grok-oauth` 的機制解構（第 2 節）是針對該 repo 的分析，仍然成立，但它不是貼文主角。已完成任務不受影響。
  - 2026-11-17 登入補讀沒有新的實測或反駁，分析不變。

---

## 1. 核心內容摘要：問題背景與技術運作全貌（Executive Summary）

Facebook 知名技術專頁「大齡工程師」於 2026 年 10 月發文感嘆：**「這年頭軟體還真可憐，隨便就被繞過計價機制」**。

此評述直指當前 AI 產業中普遍存在的**「消費端訂閱 vs 開發者 API 計費鴻溝」**：
1. **商業計價割裂**：xAI 針對終端用戶推出了 SuperGrok 或 X Premium/Premium+ 訂閱制（固定月費），提供充裕的模型對話額度；但對於開發者，官方 API（`api.x.ai`）採取高昂的 Pay-as-you-go（按 Token 計費），兩者帳務與憑證完全獨立。
2. **OAuth 代理行為與鑑權邊界**：官方 Grok CLI 為了讓終端使用者能在命令列登入，採用了標準的 OAuth 2.0 PKCE 授權流程，並將取得的 Bearer Token 存放在本機 `~/.grok/auth.json`。社群代理向會話端點（如 `https://cli-chat-proxy.grok.com/v1`）送出 OAuth 憑證與 CLI 特徵標頭；[代理端原始碼](https://github.com/kimws/grok-oauth/blob/main/src/upstream.ts)不能證明服務端只驗證這些資訊，後端完整鑑權與計量邏輯未確認。
3. **社群 Proxy 工具泛濫**（2026-11-16 更正：貼文沒有點名工具，作者附圖是 [`yetone/magpie`](https://github.com/yetone/magpie) 的路由畫面，magpie 可把已登入的 Grok 等訂閱當供應商給其他 Agent 用；以下列的是同類的小型專案，`kimws/grok-oauth` 查證只有 2 星，不是貼文主角）：社群開發者（如 `kimws/grok-oauth`、`dvcrn/grok-oauth-proxy`、`iCline` 等）迅速利用此機制建立本機轉接代理，將訂閱 Token 包裝成標準的 OpenAI 相容端點（`http://127.0.0.1:10541/v1`），供具備相符協議的客戶端嘗試連線；不能保證所有 Coding Agent 相容或零成本。[專案風險聲明](https://github.com/kimws/grok-oauth#security-privacy-and-operational-cautions)明示帳號額度與限制仍適用，不能認定計量被繞過。

```text
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                     Grok OAuth 本地 Proxy：已知客戶端行為與未確認的後端邊界                              │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  [ 各類 Coding Agents ]                                                                         │
│  (Claude Code / Codex / Hermes / Antigravity / Cursor)                                          │
│      │                                                                                          │
│      │ 依工具所需協議請求；相容性須逐一測試                                         │
│      ▼                                                                                          │
│  [ 本地 Proxy：grok-oauth ] (監聽 127.0.0.1:10541)                                              │
│  ├─ 讀取本機憑證：~/.grok/auth.json (Access Token + Refresh Token)                               │
│  ├─ 注入偽裝檔頭：X-XAI-Token-Auth: true, x-grok-client-version: 1.x...                         │
│  └─ 自動續期管理：Access Token 過期時向 https://auth.x.ai 重新換發                              │
│      │                                                                                          │
│      │ 帶偽裝檔頭之 HTTPS 請求 (Streamable SSE)                                                 │
│      ▼                                                                                          │
│  [ xAI 內部端點：cli-chat-proxy.grok.com/v1 ] ──(後端完整驗證未確認)──► [ Grok 模型推理 ]  │
│                                                                                                 │
│  ─────────────────────────────────────────────────────────────────────────────────────────────  │
│  [ 證據邊界 ]：代理送出 OAuth 與 CLI 標頭；不證明繞過鑑權、額度或計量。     │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. 深入技術拆解：三層機制與安全/營運隱患（Deep Dive）

### 2.1 機制解構一：Client OAuth PKCE 與內部會話端點的鑑權邏輯
- **授權流轉流程**：
  1. 使用者執行 `grok login` 或 `grok-oauth login`，在瀏覽器開啟 `https://auth.x.ai` 完成帳號驗證。
  2. 瀏覽器回呼先帶回授權碼；客戶端再以授權碼與 PKCE verifier 向 token endpoint 換取 `access_token`、`refresh_token`，最後儲存至 `~/.grok/auth.json`（見[登入程式](https://github.com/kimws/grok-oauth/blob/main/src/oauth-login.ts)）。
  3. 一般官方開發者 API 預期呼叫 `https://api.x.ai/v1` 並使用靜態 `XAI_API_KEY`；但 CLI 專屬的 `cli-chat-proxy.grok.com/v1` 則接受上述 OAuth `access_token`。
- **檔頭偽裝要素**：
  Proxy 工具在轉發請求時，注入了官方 CLI 相同的特徵檔頭：
  ```http
  POST /v1/chat/completions HTTP/1.1
  Host: cli-chat-proxy.grok.com
  Authorization: Bearer <oauth_access_token>
  X-XAI-Token-Auth: true
  x-grok-client-version: 0.1.x
  x-grok-client-mode: cli
  Content-Type: application/json
  ```
  上述僅描述代理送出的請求，不足以還原後端驗證或計量流程；不能斷言只驗有效 token 或已繞過扣費。

### 2.2 機制解構二：本地相容層與各工具的協議邊界
- **雙向協議轉換（Protocol Translation）**：
  - 本地 Proxy（如 `grok-oauth`）提供標準的 `/v1/chat/completions`、`/v1/models` 端點，並將下游 Coding Agent 發送的 OpenAI 格式請求轉換為 upstream 格式。
  - 串流透傳不等於完整相容。以下均未記錄客戶端版本、未做端對端測試，不能宣稱可直接使用：
    - Claude Code：須滿足[官方閘道協議要求](https://code.claude.com/docs/en/llm-gateway-protocol#api-formats)，包含 Anthropic Messages；只提供 Chat Completions 不足，所需轉換層未驗證。
    - Codex：現行[設定文件](https://developers.openai.com/codex/config-reference/)使用 Responses；代理雖有對應路由（見[server.ts](https://github.com/kimws/grok-oauth/blob/main/src/server.ts)），工具呼叫與串流功能仍未測。
    - Hermes Agent：版本、所選供應商協議及所需轉換層未核實。
    - Antigravity：版本、協議及所需轉換層未核實。
    - Cursor：版本、協議及所需轉換層未核實。
- **自動 Token 續期（Silent Token Refresh）**：
  - 當 upstream 回傳 `401 Unauthorized` 或 Access Token 即將過期時，Proxy 自動讀取 `auth.json` 中的 Refresh Token 發送 POST 至 `https://auth.x.ai/oauth/token`，並將更新後的憑證持久化回本機檔案，實現 Agent 側的完全無感。

### 2.3 風險剖析：資安威脅與架構脆弱性（Threat & Risk Analysis）
貼文只點出計價被繞過，沒有談風險；以下四點是本筆記的分析。其中封號風險有留言佐證：一位網友回報自己因用法太像 API 被封過，也有網友認為 xAI 與 OpenAI 一樣不太擋（見第 0 節）：

```text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                      Grok OAuth Proxy 四大架構與安全風險分析                           │
├─────────────────────┬──────────────────────────────────────────────────────────────────┤
│ 風險面向            │ 具體威脅與衝擊 (Consequences)                                    │
├─────────────────────┼──────────────────────────────────────────────────────────────────┤
│ 1. 憑證外洩風險     │ auth.json 含有明文 Refresh Token，若本機惡意程式讀取或誤加入 Git │
│                     │ 可能遭授權範圍內的服務濫用；完整 X 帳號與付款資料權限未查證。            │
├─────────────────────┼──────────────────────────────────────────────────────────────────┤
│ 2. 服務條款與封號   │ 使用訂閱代理可能涉及違規停權風險；沒有資料確認封號發生率，   │
│                     │ 不能由單一回報推成極易封禁；官方條款設有停權申訴途徑。          │
├─────────────────────┼──────────────────────────────────────────────────────────────────┤
│ 3. 上游架構脆弱性   │ cli-chat-proxy 是未公開的內部端點，廠商隨時可加 WAF 驗證碼、更新 │
│                     │ TLS 指紋或關閉端點，導致依賴該代理的工作流全面瞬間斷線（TBR）。  │
├─────────────────────┼──────────────────────────────────────────────────────────────────┤
│ 4. 本地未鑑權漏洞   │ 本機 Proxy 預設監聽 127.0.0.1 且無密碼，本機任何進程或惡意腳本   │
│                     │ 均可任意濫用該連線發送請求，消耗用戶額度或刺探敏感提示詞。      │
└─────────────────────┴──────────────────────────────────────────────────────────────────┘
```

憑證風險取決於授權資源與 scope（權限範圍），不能擴張為整個帳號控制，見 [RFC 6749 §1、§3.3](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3)。如認為帳號遭誤停權，可依[官方條款第 9 節 Appeals](https://x.ai/legal/terms-of-service)聯絡條款所列申訴窗口；不能寫成無法申訴。

---

## 3. 本地化評估與採用決策（Adoption Decision）

- **架構原則與合規底線（SSOT 契約）**：
  1. **堅守合法合規與最小授權**：
     - 本專案與生產管線**嚴禁在生產環境中依賴未授權之內部偽裝代理**作為主線依賴，避免因廠商封控導致服務中斷或主帳號被封。
     - 若在研究或測試環境評估此類工具，必須嚴格落實本地 `auth.json` 的權限隔離（Windows ACL / POSIX 0600）與非同步備援機制。
  2. **逆向啟示：如何設計健康的 API 鑑權與防繞過架構**：
     - **客戶端認證（Client Attestation）**：現代客戶端應結合平台級硬體密鑰（如 WebAuthn、Apple DeviceCheck、Android Play Integrity）或 mTLS，而非純粹信任可被任意偽造的 HTTP Headers。
     - **Token 範圍綁定（Scope Isolation）**：OAuth Token 必須限定 Audience 與 Scope，禁止互動式訂閱 Token 通用於批次推理端點。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261028-13`**｜**[優先級：高]** 撰寫「SaaS 訂閱與 API 鑑權防繞過架構設計規範」收錄於 `docs/saas-subscription-and-api-defense-spec.md`
  - **目標範圍**：`docs/saas-subscription-and-api-defense-spec.md`（規範文檔；不修改其他專案程式）
  - **具體做法**：
    1. 分析 Header-based 鑑權之脆弱性成因與攻防案例。
    2. 制定現代 API 雙軌架構防禦指引：Client Attestation（客戶端認證）、設備綁定、OAuth Token Audience 嚴格校驗與異常併發風控模型。
    3. 針對 Coding Agent 調用場景，提出健康、透明且可持續的商業計費與驗證模式。
  - **驗收標準（DoD）**：產出 `docs/saas-subscription-and-api-defense-spec.md`，內含防禦架構拓撲、OAuth Token Scope 隔離規則與檢驗清單；以 `Test-Path docs/saas-subscription-and-api-defense-spec.md` 驗證存在。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：docs/saas-subscription-and-api-defense-spec.md：Token 隔離規則 R1～R10 對應 RFC 條款，DPoP／mTLS／Play Integrity 的能與不能，未驗證項目分開列；獨立審查抽查 RFC 9700、8252、6749、6750 與廠商文件相符，未含繞過或偽裝客戶端細節。

- [x] **`T-20261028-14`**｜**[優先級：中]** 實作「本地 OAuth 憑證檔安全審查工具」於 `tools/audit_oauth_credentials.py`
  - **目標範圍**：`tools/audit_oauth_credentials.py` 與 `tests/test_audit_oauth_credentials.py`
  - **具體做法**：
    1. 實作安全審查 CLI，掃描常見 AI 工具目錄（`~/.grok/`、`~/.codex/`、`~/.claude/`）之憑證檔案權限與存儲狀態。
    2. 檢查規則：檢測是否以明文形式存儲未受保護的 Refresh Token、檔案權限是否過於寬鬆（非 0600）、是否包含可被外部網卡存取之代理監聽設定。
    3. 撰寫單元測試覆蓋安全與高風險組態。
  - **驗收標準（DoD）**：產出 tools/audit_oauth_credentials.py 與單元測試，執行 `python -m unittest discover -s tests` 全綠通過。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：tools/audit_oauth_credentials.py＋tests/test_audit_oauth_credentials.py：只查權限、ACL、git 追蹤、欄位種類，不輸出 token 值。獨立審查兩輪修正中文路徑 ACL 漏報、UTF-16、NUL 填充、IPv6 scope 回顯；zh-TW 機器實測授權 Everyone 報 acl-broad。已知限制：非英文 Windows 主體名稱、無 BOM 的非 ASCII UTF-16。 **搬移註記（2026-11-14）**：工具與測試已移至 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks)（保留 git 歷史）。

- [x] **`T-20261028-15`**｜**[優先級：低]** 產出標準化「Coding Agent 外部端點可用性與風控回退策略範本」收錄於 `templates/upstream-proxy-fallback-policy.md`
  - **目標範圍**：`templates/upstream-proxy-fallback-policy.md`
  - **具體做法**：
    1. 撰寫模型路由層的容錯切換策略（Fallback Policy）：當非官方內部代理出現 401/403/429 或網路逾時時，自動平滑降階切換至官方標準 API 或本機模型。
    2. 明確標示各供應商（xAI、Anthropic、OpenAI）之合規紅線與風控特徵。
  - **驗收標準（DoD）**：產出 `templates/upstream-proxy-fallback-policy.md`，具備完整配置範例與容錯狀態機；以 `Test-Path templates/upstream-proxy-fallback-policy.md` 驗證存在。
  - **完成日期**：2026-11-02
  - **實作紀錄 / 證據**：templates/upstream-proxy-fallback-policy.md：依維護者政策偏離筆記，只在官方 API 與本機模型間切換、不寫風控特徵。classify() 依 Anthropic rate-limits 頁的 400 訊息前綴與 enforced_spend_limit_reached 判斷，22 條斷言隨文件可執行，審查後實跑通過。

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **多 Agent 協同與權限邊界**：
  - [Going Li 四 Agent 派工協定與五路工具流](./2026-10-28-multi-agent-team-dispatch-five-roads-going-li.md) ｜ 關聯任務：`T-20261028-10`、`T-20261028-11`
  - [Thorsten Ball 15 條 Agent 實戰哲學](./2026-10-28-thorsten-ball-how-i-work-with-agents-2026.md) ｜ 關聯任務：`T-20261028-04`、`T-20261028-05`
- **逆向工程與安全規範**：
  - [REA 逆向工程 Agent 與乾淨室重建分析](./2026-10-19-rea-reverse-engineer-anything-agent.md) ｜ 關聯任務：`T-20261019-01`、`T-20261019-02`
- **成本與計費工程**：
  - [LLM 燃燒率與快取路由基準測試](./2026-10-26-llm-burn-rate-cache-routing-benchmark.md) ｜ 關聯任務：`T-20261026-04`、`T-20261026-05`
