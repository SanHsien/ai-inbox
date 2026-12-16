# 獨立審查報告：2026-11-06-fengxue-ida-pro-ai-mcp-reverse-engineering-concern

- reviewer: codex/gpt-6.1-sol@01a28070-8c58-7f60-b3f1-dd7019839834
- content_sha256: fe6fedbfcff5f1d0f85254f4e74eb73f87702dd3f00321b951bde42ffcd97746
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28070-8c58-7f60-b3f1-dd7019839834

---
**結論：pass。未發現 blocking 錯誤，corrections = 0。** 全程唯讀；審查前後依 repo 算法計算的內容雜湊均符合指定值。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Facebook 貼文、圖片及留言。`source_review` 照抄作者聲明 `full`，不代表本次已重新確認；圖片填 0、留言填 -1。

2. **事實查核：通過，有歷史資料限制。**

   - `ida-pro-mcp` 的 Python 3.11+、IDA Pro 8.3+、建議 IDA 9、排除 IDA Free，以及反編譯、改名、型別、呼叫圖、選用除錯與無介面模式，均有[官方 README](https://github.com/mrexodia/ida-pro-mcp/blob/main/README.md) 支持；[授權為 MIT](https://github.com/mrexodia/ida-pro-mcp/blob/main/LICENSE)。
   - GhidraMCP 的反編譯與改名功能符合[官方 README](https://github.com/LaurieWired/GhidraMCP)，[授權為 Apache-2.0](https://github.com/LaurieWired/GhidraMCP/blob/main/LICENSE)。
   - REA 的原生分析引擎與 Android／JADX 支援，分別可由[官方 README](https://github.com/morluto/rea)及[支援目標文件](https://github.com/morluto/rea/blob/main/docs/reference/supported-targets.md)確認。
   - 2026-11-06 的精確星數、最近推送日期及建立日期，本次未取得當日官方 API 留存，列為**未重新確認**；不能用目前數字判定歷史快照錯誤。
   - 防守建議大致成立。[OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html)支持避免把機密嵌入二進位；但所有私鑰都必須放伺服器的說法過廣，硬體保護的用戶端金鑰應另論。此處屬表述邊界，未影響本篇待辦決策，列 minor。

3. **證據分級：通過。**

   - **一手確認**：上述官方工具功能、需求與授權。
   - **repo 內部紀錄**：207 項工具、Ghidra／JDK 雜湊、Electron 分析與 CDP 觀測，來自 `docs/rea-sandbox-evaluation-evidence.md`，本次未重跑。工具列舉不等於全部工具均實測。
   - **二手轉述**：社群留言中的使用經驗已有歸屬，未當成本次實測。
   - **推算／未查證**：原貼文對應哪個 repo，筆記已明示為推測；歷史精確數字限制如上。
   - **Minor 更新建議**：目前 ida-pro-mcp 官方 README 已推薦 Hex-Rays 官方 MCP；這是後續現況，不據此否定筆記當時的評估。

4. **任務影響：已審完，無受錯誤前提影響的產出。**

   本篇已封存且沒有任務 ID。另已打開交叉引用的已完成任務產出：

   - `T-20261019-09`：`docs/rea-sandbox-evaluation-evidence.md`。支持有限範圍的沙箱驗證，不能延伸成 IDA／JADX 全部實測。
   - `T-20261019-10`：`docs/reverse-engineering-pipeline-spec.md`。文件已區分實跑案例與未涵蓋範圍；未發現由本篇錯誤前提造成的受影響句子。

下一步可交整合者入帳，無須因上述 minor 重跑整套審查。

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
