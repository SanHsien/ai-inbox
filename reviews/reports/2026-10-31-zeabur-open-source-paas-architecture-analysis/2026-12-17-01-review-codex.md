# 獨立審查報告：2026-10-31-zeabur-open-source-paas-architecture-analysis

- reviewer: codex/gpt-6.1-sol@01a2807f-9383-73d2-8526-193889128116
- content_sha256: d7f55e3b9a14de2b9af733687d3183b672b735ccf77ba2dfb374be169f840d98
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2807f-9383-73d2-8526-193889128116

---
結論：`changes_requested`，共 1 項 Blocking 更正：關站時程把「停用續約、暫停服務」誤寫成「停止新註冊」。

依 repo 的內容雜湊算法核對，與派工值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未讀 Threads 圖片與留言。`source_review` 依要求保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：1 項 Blocking**

   第 4.1 節的「停止新註冊」時程錯誤。官方公告區分：

   ```text
   10/17：停止購買新專用伺服器與網域
   12/01：停用專用伺服器續約、暫停共享叢集服務
   12/31：全部專用伺服器與共享叢集停止運作
   ```

   專用伺服器會按各自到期日提前停機；共享服務可手動重啟以備份。這會影響遷移期限判斷，應更正。[官方關站公告](https://zeabur.com/blogs/zeabur-is-shutting-down)

   其餘核心描述有一手依據：[`zbpack`](https://github.com/zeabur/zbpack) 的免 Dockerfile 打包、[`stratus`](https://github.com/zeabur/stratus) 的 S3 後端 registry、[Wonder Mesh](https://zeabur.com/docs/en-US/wonder-mesh) 的 WireGuard 網路，以及 [`zbplan`](https://github.com/zeabur/zbplan) 的建置失敗回饋修正。

3. **證據分級**

   - **一手確認**：Kubernetes 作為管理資料來源、Identity 的 Passkey 登入，分別有[架構文件](https://oss.zeabur.com/docs/zeabur/reference/architecture/)與 [Identity README](https://github.com/zeabur-oss/identity) 支持。
   - **資安主張有程式碼支持**：變數注入 `ENV` 見 [`injection.go`](https://github.com/zeabur/zbpack/blob/main/pkg/zeaburpack/injection.go)；登入 token 寫入除錯日誌見 [`login.go`](https://github.com/zeabur/cli/blob/main/internal/cmd/auth/login/login.go)。特權建置與共享快取限制見 [Builder README](https://github.com/zeabur-oss/builder)；叢集信任邊界與未限制出向連線見[官方安全文件](https://oss.zeabur.com/docs/zeabur/reference/security/)。
   - **二手轉述**：作者讀六個 repo、八個內部 Skill 等敘述，筆記已標明出自[作者文章](https://cablate.com/articles/zeabur-open-source-read-with-ai/)。
   - **分析建議**：gVisor、Firecracker、SSRF 等已標成通用防護清單，未當成 Zeabur 已實作功能。
   - **限制**：本次未逐一確認 MCP（模型工具介面）的租機與 WebSocket 日誌能力，也未重建歷史安裝網址的 404 狀態；不把這些未確認項目列為錯誤。

4. **任務與產出影響**

   `T-20261031-13`、`T-20261031-14`、`T-20261031-15`、`T-20261031-19`、`T-20261031-20`、`T-20261031-21` 全為「不做」，沒有已完成任務。

   已確認六項任務列出的八個產出檔均不存在，因此沒有既有產出受錯誤前提影響，`task_impact` 為空。下一步由整合者修正第 4.1 節時程，複審只核對此項改動。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 4.1 節將 2026-12-01 描述為停止新註冊。",
      "problem": "官方公告的 12 月 1 日措施是停用專用伺服器續約，並暫停共享叢集服務；新專用伺服器與網域購買在 10 月 17 日公告時即停止。筆記混淆措施與日期，會誤導備份及遷移期限判斷。",
      "evidence": "https://zeabur.com/blogs/zeabur-is-shutting-down",
      "fix": "改為：10 月 17 日停止購買新專用伺服器與網域；12 月 1 日停用專用伺服器續約，既有伺服器依到期日停機，共享叢集服務暫停但可手動重啟備份；12 月 31 日全部專用伺服器與共享叢集停止運作。"
    }
  ],
  "task_impact": []
}
```
