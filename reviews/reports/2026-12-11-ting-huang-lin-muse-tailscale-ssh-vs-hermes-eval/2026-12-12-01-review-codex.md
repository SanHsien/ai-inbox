# 獨立審查報告：2026-12-11-ting-huang-lin-muse-tailscale-ssh-vs-hermes-eval

- reviewer: codex/gpt-6.1-sol@01a2689d-cd7b-7100-87f5-c0fb4c48a925
- content_sha256: 21876e924231427dc6ebd530a3559b41da4fa88fa772200fbeb9b37a6344f16d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2689d-cd7b-7100-87f5-c0fb4c48a925

---
**結論：`changes_requested`，2 項 Blocking。** 核心問題是把 SSH 風險寫成必然取得全部機密，並把本機執行當成已有目錄隔離。

已依 `tools/review_ledger.py` 的算法確認內容雜湊符合指定值，審查期間未變動。未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。**

   未重讀 Facebook 貼文、圖片及留言；沿用作者聲明 `partial`。本次圖片數填 `0`、留言數填 `-1`，不據此列更正。

2. **事實查核：有 2 項 Blocking。**

   **F1｜SSH 存取不等於必然取得全部機密。**  
   筆記第 55 行將提示詞注入直接連到讀取全部金鑰、瀏覽器資料及憑證，省略登入帳號權限、檔案權限與加密保護。OpenSSH 以登入使用者權限執行；Chrome 的應用程式綁定加密，也使一般同帳號程式無法直接解密受保護 Cookie。這不否定高風險，但會誤導安全邊界判斷。應改為「可能存取該帳號可讀的敏感檔案；能否解密或使用憑證須另查」。[OpenSSH 登入程序](https://man.openbsd.org/sshd.8#LOGIN_PROCESS)、[Chrome 官方安全說明](https://security.googleblog.com/2024/07/improving-security-of-chrome-cookies-on.html)

   **F2｜本機執行不代表已有專案目錄隔離。**  
   第 58 行把四種工具概括為可在受限目錄執行，未附各工具的有效設定或驗證。Hermes 官方明載，檔案工具的寫入防護不構成完整隔離，終端仍以相同作業系統帳號執行；本機安裝也可使用雲端模型。應分別列明隔離設定與模型端點，未驗證前不得把它當成已成立的安全優勢。[Hermes 安全文件](https://hermesagent.com/docs/user-guide/security)、[模型設定文件](https://hermesagent.com/docs/user-guide/configuring-models)

   其餘核心機制有一手支持：Muse 可作為獨立節點加入 Tailscale、套用網路存取規則；Windows 管理員公鑰檔案的說明也正確。[Tailscale 官方說明](https://tailscale.com/blog/meta-muse-ai-agent-tailscale)、[Microsoft OpenSSH 設定](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration)

3. **證據分級：需修正上述安全推論。**

   - **一手來源已確認**：Muse／Tailscale 整合、Windows 公鑰檔案規則、Hermes 支援 Windows 原生執行。[Hermes Windows 文件](https://hermesagent.com/docs/user-guide/windows-native)
   - **二手來源**：作者的操作流程、Telegram 與換模型限制、網友評語；筆記已標為作者或留言轉述，本次不升格為官方產品結論。
   - **推算／未查證**：發文日期已明寫推算；本機工具安裝、GPU 管線及隔離現況未提供實測證據。F1、F2 將安全條件寫成既成事實，須修正。

4. **任務與產出影響：無。**

   本篇為 `archived`，沒有任務 ID 或已完成任務產出。交叉連結的 `docs/windows-ssh-pqc-assessment.md` 屬另一篇任務，未發現它建立在本篇上述錯誤前提上。`task_impact` 為空。

下一步由整合者修正 F1、F2，再只覆核修改處；不採納方案的決策本身可保留。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 55 行：本機全數 SSH 金鑰",
      "problem": "將 SSH 遭誤用直接推成可取得全部金鑰、瀏覽器資料及憑證，省略登入帳號權限、檔案權限與加密保護；可讀取檔案也不等於能解密或使用憑證。",
      "evidence": "https://man.openbsd.org/sshd.8#LOGIN_PROCESS ; https://security.googleblog.com/2024/07/improving-security-of-chrome-cookies-on.html",
      "fix": "改為可能存取登入帳號可讀的敏感檔案；區分標準帳號與管理員，並將解密、憑證使用及其他帳號資料的存取列為額外條件。"
    },
    {
      "kind": "evidence",
      "claim": "第 58 行：受限專案目錄",
      "problem": "未提供各工具的隔離設定或實測，便將本機執行概括成已有目錄限制。Hermes 官方說明終端仍以同一作業系統帳號執行，檔案寫入防護不是完整隔離；本機安裝也不代表模型資料留在本機。",
      "evidence": "https://hermesagent.com/docs/user-guide/security ; https://hermesagent.com/docs/user-guide/configuring-models",
      "fix": "將本機執行能力與隔離、模型端點分開描述；附各工具有效設定與驗證，否則改為需另行配置及驗證的建議方案。"
    }
  ],
  "task_impact": []
}
```
