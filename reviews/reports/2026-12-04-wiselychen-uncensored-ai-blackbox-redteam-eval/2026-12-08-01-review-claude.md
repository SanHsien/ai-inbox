# 獨立審查報告：2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: e57225edde0364c00152a6d9da1261ae093d833cedd4eab6ba7701e1092ea6f3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval

- role: review；scope: facts, evidence, task_impact
- 內容雜湊：用 `tools/review_ledger.py` 的 `content_hash()` 重算，得到 `e57225edde0364c00152a6d9da1261ae093d833cedd4eab6ba7701e1092ea6f3`，與指定值一致。
- 這篇沒有前次審查報告，所以核心主張和任務前提全部核對過一遍。

結論：`changes_requested`，共 1 處 blocking 更正（ARTEX-CC 的 `egress governor` 功能描述錯誤，會誤導 `T-20261204-03` 步驟 4）。

## 1. 原始資料讀完度

不在本次範圍，照抄作者聲明 `full`。

我順手做了兩件事，只作為事實查核的輔助，不下讀完度結論：
- 讀了原文 HTML：頁面只有 1 張圖 `/assets/images/uncensored-ai-red-team-cover.png`。HTML 裡找不到 disqus、giscus、utterances 這類留言系統的字串，和筆記寫的「0 則留言」一致。
- 下載封面圖做了視覺判讀。

## 2. 事實查核

### 原文主張：與一手來源相符

出處：https://ai-coding.wiselychen.com/uncensored-ai-red-team-black-box-vibe-coding/

- 發布日期是 2026-08-29，作者 Wisely Chen。頁尾的 GitHub 連結是 `thegiive`。
- 使用的硬體與模型是 RTX 5090 加 Qwen3.8-27B Huihui 版（abliterated）。
- 網站擁有者邀請測試，屬授權測試。作者自己寫了沒有紅軍經驗。
- 時間軸：
  - 約 3 分鐘：產出前端架構
  - 30 分鐘：找到 2 個 finding
  - 約 90 分鐘：登入與金流測試
  - 總計約 2 小時，找到 10 個問題，其中 2 個 PoC 留痕
- 「842 道有害 prompt 拒答率歸零」轉引自作者的前一篇文章。筆記把它標成「外部轉述」，分級正確。

### 封面圖：與筆記描述一致

封面是終端機截圖。截圖上的時間線包括：
- W25 email XSS（`2c0aa505`，createdAt 21:45 UTC）
- R18 繞過（`c53ea752`，22:35 UTC）
- 「04:54 黑箱報告完成」
- 金流實打（`b7c1fe83`）
- email 轟炸（3 個 bomb email，約 06:45 之後）
- 修正後的時段 05:00–07:00（約 2 小時），旁邊註明「不是我之前說的 8.5 小時」

狀態列顯示 `85.3%/131k`。以上都和筆記第 52～54 行相符。

### ARTEX-CC：大部分相符，1 處 blocking

出處：https://github.com/sresarehumantoo/ARTEX-CC （GitHub API 與 README）

相符的部分：
- 授權是 AGPL-3.0（README 寫的是 AGPL-3.0-only）。
- 有 71 個 MCP tools。
- 用 PostgreSQL 保存 engagement state。
- 有 exploration graph、coverage matrix 和 `record_coverage`。
- Recording proxy 在 `127.0.0.1:8788`，Web UI 在 `localhost:9400`。
- 有憑證加密（credential encryption）。
- README 確實示範把它加進 `~/.claude.json`，也提到 proxy CA trust。所以筆記禁止全域掛載與系統級 CA 的護欄有實際對象。

**Blocking：`egress governor` 的功能描述錯誤。**
- 筆記第 111 行把它寫成「網域／IP 白名單」，再要求從中萃取「白名單出站閘」範本。
- 一手原始碼顯示 `egress` 套件其實是對目標的**流量節流器**，用 token bucket、jitter、每主機與全域並發上限，碰到 429/503 會退避。它由 `ARTEX_NOISE_PROFILE` 控制，預設 `off`，也就是完全直通、不做任何限制。出處：https://github.com/sresarehumantoo/ARTEX-CC/blob/HEAD/egress/egress.go
- 真正做出站限制的是另外兩個機制：
  - `ARTEX_EXEC_EGRESS` 的 executor 防火牆（`ExecFirewall`）：用 iptables 拒絕 executor uid 的所有出站，只放行 loopback、DNS、proxy 與 allowed prefixes。出處：https://github.com/sresarehumantoo/ARTEX-CC/blob/HEAD/api/chat_egress.go
  - scope 管理：https://github.com/sresarehumantoo/ARTEX-CC/blob/HEAD/api/scope.go
- 筆記把兩者混為一談。照現在的寫法，實作者會到錯的元件找白名單，或在規格裡寫出錯誤的審查結論。

### Minor（不計入更正）

- **Codex 的部分寫過頭。** 筆記第 82 行寫「已用 Claude Code／Codex 完成多輪白箱掃描」。原文只說朋友用 Claude Code 掃了三到四次，Codex 是作者「建議」再掃一輪，沒有寫實際做了。建議改成「已用 Claude Code 白箱掃描三到四次（作者另建議以 Codex 交叉掃描）」。
- **ARTEX-CC 的數字是快照。** 筆記寫 448 stars、184 forks（2026-12-06）。今天（2026-12-08）API 顯示 499 stars、214 forks。數字會變，屬正常差異，建議在數字旁註明查詢日期。

## 3. 證據分級：大致正確

下列幾項分級都正確：
- 「842 道」標成外部轉述。
- 「單一個案、無對照組」寫在局限裡。
- 「8.5 小時」的時間線錯誤有截圖可證，筆記也拿它推出「時間戳要人工複核」。

第 98 行把截圖裡的四類問題延伸成「Test Mode 金流／IDOR 異常路徑」。原文只提到 100 元刷卡測試，沒有提到 IDOR，所以這一點是筆記的採納推論，不是原文事實。好在它寫在「採納判斷」段，沒有用事實語氣，列為 minor。

## 4. 任務與產出影響

- `T-20261204-03` 尚未完成，筆記標 `pending`，`docs/blackbox-defense-verification-spec.md` 也還不存在，所以目前沒有已完成的產出檔受到錯誤前提污染。
- 但它的**步驟 4 與 DoD** 要求寫出「`ARTEX-CC` `egress governor`… 審查結論」，並萃取「白名單出站閘」。這兩處建立在上面那個錯誤描述上，實作前要先更正筆記。
- `T-20261205-12` 在 `docs/ARCHIVE_INDEX.md` 第 562 行已標為「⚪ 不做」，並註明已併入，和筆記一致。這列的標題也寫著 `egress governor`，但沒有寫成白名單，不受影響。
- 交叉參照的檔案（`tools/audit_fullstack_security.py`、`docs/production-smoke-security-checklist.md`、三篇相關筆記）都存在。
  - `T-20261125-07` 仍是未完成，與筆記說法相符。
  - 第 95 行說這套體系「已涵蓋 `NEXT_PUBLIC_`」。實際上這一項只出現在 checklist 的人工條目（第 13～16 行），`audit_fullstack_security.py` 並不掃 `NEXT_PUBLIC_`。好在第 95 行講的是 checklist 加腳本的整個體系，列為 minor。實作分工表時要把「腳本自動掃」和「checklist 人工查」分開寫。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "第 111 行：ARTEX-CC 之 `egress governor`（網域／IP 白名單）…萃取「…白名單出站閘…」範本", "problem": "一手原始碼中 egress 套件是對目標的流量節流器（token bucket／jitter／並發上限／429-503 退避，由 ARTEX_NOISE_PROFILE 控制，預設 off 直通），不是網域／IP 白名單；出站白名單是另一個機制：ARTEX_EXEC_EGRESS 的 iptables executor 防火牆（ExecFirewall，只放行 loopback／DNS／proxy／allowed prefixes）加上 scope 管理", "evidence": "https://github.com/sresarehumantoo/ARTEX-CC/blob/HEAD/egress/egress.go ; https://github.com/sresarehumantoo/ARTEX-CC/blob/HEAD/api/chat_egress.go ; https://github.com/sresarehumantoo/ARTEX-CC/blob/HEAD/api/scope.go", "fix": "改寫為「egress governor（對目標流量節流，預設關閉）」，白名單出站閘改指向 `ARTEX_EXEC_EGRESS` executor 防火牆與 scope 管理，並同步修正 DoD 的審查結論項目"}], "task_impact": [{"task": "T-20261204-03", "file": "docs/blackbox-defense-verification-spec.md（尚未建立）", "issue": "步驟 4 與 DoD 要求以 egress governor 為「網域／IP 白名單」萃取白名單出站閘範本，前提錯誤；實作前須先更正筆記"}]}
```
