# 獨立審查報告：2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline

- reviewer: codex/gpt-6.1-sol@01a28082-79ec-7bf2-ae99-9b15f637564e
- content_sha256: 54fcd975b5cbaa5378f99511de0c60408f73ef66b30439ac0ba31a6d87fb1fda
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a28082-79ec-7bf2-ae99-9b15f637564e

---
結論：`changes_requested`，共 4 項阻擋問題。未修改任何檔案；依 repo 規則計算的內容雜湊與指定值一致。

1. **原始資料讀完度**

   不在本次範圍。沿用作者聲明 `unavailable`；作者圖片未檢視，留言數填 `-1`。

2. **事實查核**

   專案與創作者身分可確認；本地語音生成、克隆及 MCP 也有官方資料支持。[官方 repo](https://github.com/debpalash/VoiceStudio)

   發現三項核心技術問題：

   - **克隆流程寫錯**：第 3.1 節把 OmniVoice 描述為固定 512 維音色向量管線。官方程式使用參考音訊 token、參考文字及音量資訊；不能用一般 speaker encoder 流程代替實際架構。[模型原始碼](https://github.com/k2-fsa/OmniVoice/blob/master/omnivoice/models/omnivoice.py)
   - **隔離架構過度概括**：第 2 節宣稱每個引擎都有獨立虛擬環境，且崩潰不影響系統。官方明確區分行程內與子行程引擎；OmniVoice 子行程可共用主程式的 Python，並非每個引擎都隔離相依套件。[官方隔離說明](https://github.com/debpalash/VoiceStudio/blob/main/docs/engines/omnivoice-subprocess.md)
   - **API 範例不可當實作規格**：第 4 節的兩個路徑與現行官方介面不符；官方列出 `POST /generate`、`POST /v1/audio/speech`、`GET /v1/audio/voices`。[官方 API](https://voicestudio.sh/docs/api-reference/audio)

   限制：未取得分析日版本，以上介面與隔離差異以現行官方資料為準；筆記須補版本依據，不能直接當通用契約。

3. **證據分級**

   - **一手來源已確認**：專案身分、基本功能；VoiceStudio 指南也支持以 5–15 秒乾淨單人錄音起步。[克隆指南](https://voicestudio.sh/docs/guides/voice-cloning)
   - **二手來源**：本次沒有取得可採用的 Jenjen 實測紀錄。
   - **推算／未查證**：第 4 節仍把 Jenjen 的 Skill 整合寫成實證，但筆記第 0 節明認這是推測。這是核心證據歸屬錯誤，列為第 4 項阻擋問題。
   - SNR、音質達 ElevenLabs 級別、全面零拷貝等主張未取得充分依據，不應當成已驗證保證。原始碼雖有低音量提升邏輯，也不等於全部音訊一律正規化至固定值。

4. **任務產出影響**

   `T-20261031-22`、`T-20261031-23`、`T-20261031-24` 全部標為「不做」。下列指定產出均不存在，沒有已完成產出可回報受影響：

   - `docs/voicestudio-local-voice-cloning-spec.md`
   - `tools/audit_voice_clone_sample.py`
   - `tests/test_audit_voice_clone_sample.py`
   - `templates/voicestudio-agent-skill.md`

下一步：整合者修正這 4 項後，只複審修改處。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 3.1 節將 OmniVoice 克隆描述為固定 512 維音色向量管線。",
      "problem": "官方實作使用參考音訊 token、參考文字與 ref_rms，筆記的固定維度 speaker encoder 流程不符合所指模型。",
      "evidence": "https://github.com/k2-fsa/OmniVoice/blob/master/omnivoice/models/omnivoice.py",
      "fix": "依官方實作重畫流程，移除固定 512 維說法；區分模型原生輸出與後續音訊處理。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節宣稱每個語音引擎均有獨立 Python 虛擬環境，任何單一引擎崩潰都不影響整體。",
      "problem": "現行官方文件區分行程內與子行程引擎；OmniVoice 子行程可共用主程式解譯器。相依隔離、崩潰隔離與全面故障保證被混為一談，且未提供分析日版本依據。",
      "evidence": "https://github.com/debpalash/VoiceStudio/blob/main/docs/engines/omnivoice-subprocess.md",
      "fix": "補明確版本，逐引擎區分執行行程與虛擬環境；移除全面隔離及故障不影響系統的保證。"
    },
    {
      "kind": "fact",
      "claim": "第 4 節以 GET /api/voices 與 POST /api/tts/generate 作為 VoiceStudio 呼叫介面。",
      "problem": "這些路徑未由筆記提供版本或來源支持，與現行官方列出的介面不同，會誤導 Skill 實作。",
      "evidence": "https://voicestudio.sh/docs/api-reference/audio",
      "fix": "改用所選版本的官方介面與參數；若僅為設計示意，明確標示不可直接呼叫。"
    },
    {
      "kind": "evidence",
      "claim": "第 4 節把 Jenjen 的 Agent Skill 整合描述為已實證成果。",
      "problem": "同篇第 0 節明認從未讀過原貼文，作者整合與實測均屬推測；正文仍將其寫成核心實證。",
      "evidence": "notes/2026-10-31-voicestudio-local-ai-voice-cloning-skill-pipeline.md（第 0、1、4 節）",
      "fix": "撤除實證歸屬，改列分析者提出的整合構想；取得可核對的實測來源後再恢復作者歸屬。"
    }
  ],
  "task_impact": []
}
```
