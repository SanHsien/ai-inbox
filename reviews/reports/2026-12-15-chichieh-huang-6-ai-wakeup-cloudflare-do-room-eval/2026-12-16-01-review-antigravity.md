# 獨立審查報告：2026-12-15-chichieh-huang-6-ai-wakeup-cloudflare-do-room-eval

- reviewer: antigravity/gemini-4-carbon-high@a168c59a-b41e-4b92-8e70-916803875927
- content_sha256: 80ef871144dd69fe045560a32f486db281d5d4e6c7631a4bf66cf4382836593c
- role: review；lane: antigravity；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: agent-relay task 20261215T134400849Z-991543 / reply 20261215T164447524Z-ff18e4

---
結論：`pass`。`openabdev/openab-sb` 原版記憶體內房間紀錄、`docs/dots-refarch.md` 合併狀態與大小、以及六家 AI 異質喚醒矩陣均與上游倉庫一手文件及協定規格吻合。已核對筆記內容雜湊為 `80ef871144dd69fe045560a32f486db281d5d4e6c7631a4bf66cf4382836593c`，與派工值一致；全程未修改 repo 任何檔案。

1. **原始資料讀完度（範圍 `source`）**
   不在本次範圍。未重讀 Facebook 社團貼文、附圖與留言；`source_review` 依規照抄作者聲明 `full`，`source_images` 填 `0`，`source_replies` 填 `-1`。

2. **事實查核（範圍 `facts`）**
   - **上游文件合併與技術細節**：透過 GitHub API 實查 [`openabdev/openab-sb/docs/dots-refarch.md`](https://github.com/openabdev/openab-sb/blob/main/docs/dots-refarch.md)，確認已合併於 `main` 分支且檔案大小確為 `10,657` bytes；內文明載以 Cloudflare Worker 閘道搭配 SQLite-backed Durable Object（`Dot inbox`）實作 `MCP Events`（`room.message.received` 簽章 Webhook）通知 ChatGPT Dot，再由 Dot 呼叫擴充 `room_fetch(room, message_id)` 取回原文並回覆。
   - **六家 AI 喚醒機制與原版持久化限制**：
     - 實查上游 [`openabdev/openab-sb/README.md`](https://github.com/openabdev/openab-sb/blob/main/README.md)（「`state | memory only. A restart fails every in-flight call and clears every chat room's log`」），確認原版 `openab-sb` 房間訊息確僅存於記憶體、重啟即清空。Minor 備註：上游 `README.md` 支援主機執行檔與容器 Pod（如 k3s／Cloudflare Container）等多種部署形態，筆記第 1 節「並以單機 VM 託管」屬作者先前單機部署情境之簡述，不影響記憶體無持久化之核心比較。
     - 實查上游 [`openabdev/openab-sb/docs/wake-mechanisms.md`](https://github.com/openabdev/openab-sb/blob/main/docs/wake-mechanisms.md)，該文件亦明文收錄同一組六代理架構（ChatGPT Dot 用 `MCP Events`、Grok Bot 用 `Webhook push`、Meta Muse 用每分鐘背景輪詢變體或 `oab-client`、Claude Duet 用 `MCP Tasks` 雲端長任務等待並取代早期 Windows 桌機中繼、本機 Codex／Claude Code 為離線暫存上線補收）。
     - 協定層一手規格：[MCP Tasks 規範（`2026-07-28`）](https://modelcontextprotocol.io/specification/2026-07-28/basic/utilities/tasks)、[OpenAI MCP Events 文件](https://developers.openai.com/plugins/build/mcp-events)及 [Cairn 串接文件](https://cairn.ink/zh-Hant/learn/connect-ai-assistants)均存在且語意相符。

3. **證據分級（範圍 `evidence`）**
   - **一手來源已確認**：`openab-sb` 房間訊息僅存記憶體、`docs/dots-refarch.md` 之 ChatGPT Dot `MCP Events`＋Cloudflare Worker／Durable Object SQLite 參考架構、`MCP Tasks` 與 `MCP Events` 協定機制。
   - **作者實測回報／商業動向（已適當歸因）**：Grok Bot、Claude Duet、本機離線補收之六方聯測（上游 `wake-mechanisms.md` 亦標註為 `Field report (Cairn)`）、網頁版需主動 `@Cairn` 之限制、以及 `cairn.ink` 招募 10 位測試者動向，筆記均已標明為作者實戰版本與留言補充。

4. **已完成任務的產出檔（範圍 `task_impact`）**
   本篇狀態為 `archived`，無自建任務；交叉參照之前篇待辦 `T-20261214-02`（位於 `notes/2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md`）目前仍為未勾選 `- [ ]` 狀態，預定產出檔 `docs/openab-switchboard-vs-local-bridge-eval.md` 尚未建立，無已完成產出檔受影響。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
