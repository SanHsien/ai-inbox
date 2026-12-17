# 獨立審查報告：2026-10-24-ai-influencer-ig-story-chatgpt-heygen-elevenlabs

- reviewer: codex/gpt-6.1-sol@01a28152-7796-7e41-839d-454fde0c79d5
- content_sha256: 4ffab9966481871b8f5ae2360ddf02a502b74bb8ecb07cbd767f899df163e96c
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28152-7796-7e41-839d-454fde0c79d5

---
結論：`changes_requested`，1 項 blocking。筆記把指定方案的費用合計，誤寫成官方證實的最低成本。未修改任何檔案；審查前後內容雜湊均符合派工值。

1. **原始資料讀完度：不在本次範圍。**  
   YouTube 原頁無法開啟，未重新核對影片畫面、作者、發布日期與聲音名稱；不因此判定筆記有錯。`source_review` 照抄作者聲明 `full`。

2. **事實查核：完成可取得官方依據的核心項目。**  
   HeyGen Creator 月繳 US$29、ElevenLabs Starter 常態月繳 US$6，與官方定價相符；兩者免費方案的非商用限制也有條款依據。[HeyGen 定價](https://www.heygen.com/pricing)、[ElevenLabs 定價](https://elevenlabs.io/pricing)、[HeyGen 條款第 4 節](https://www.heygen.com/terms)、[ElevenLabs 條款第 1 節](https://elevenlabs.io/terms-of-use)

   **Blocking：US$35 不是已證實的最低成本。** 筆記自己允許錄音，並把 ElevenLabs 列為選用；兩個指定月繳方案的加總，不能代表所有商用流程的必要支出。官方另提供年繳價格，也無法僅憑訂閱價證明額度足夠每日發布。

3. **證據分級：完成。**
   
   - **一手來源已確認**：上述價格、免費方案商用限制，以及 Eleven v3 支援音訊標記。[官方音訊標記說明](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4)
   - **二手轉述**：生成速度、還原度與收益承諾；筆記已有歸屬或未查證標示，不退修。
   - **推算／未查證**：US$35 最低成本，須改為有條件的方案試算。
   
   Minor：`[1.2]` 不是本次找到的官方語速用法；官方將數值 1.2 說明為 Speed 設定值，建議另標為講者用法、效果未驗證。[官方語速說明](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/can-i-change-the-pace-of-the-voice)

   Instagram 官方公告本次無法直接讀取，不另下政策結論；但筆記的結案摘要尚未同步產出檔內 2026-11-22 的修訂，應由整合者核對。

4. **已完成任務產出：兩項均已讀。**
   
   - `T-20261024-05`：`docs/ai-influencer-claims-check.md` 延續最低成本推論，影響預算建議，須改為條件式估算。
   - `T-20261024-06`：`docs/ai-persona-compliance-checklist.md` 要求肖像授權包含不可撤銷條款，卻未交代 HeyGen 明定演員可隨時要求移除肖像；兩者不得混為同一平台要求。[HeyGen 政策第 2.1 節](https://www.heygen.com/moderation-policy)

下一步由整合者修正成本結論與受影響產出，再針對改動複審。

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
      "kind": "evidence",
      "claim": "T-20261024-05 結案摘要將 US$35 以上列為官方證實的每月基本商用固定成本。",
      "problem": "官方支持指定方案的價格，未證實這是流程的最低成本。筆記第三步允許自行錄音，流程圖也將 ElevenLabs 列為選用；兩個月繳方案的加總不能推成必要支出，亦未驗證額度足夠每日發布。",
      "evidence": "https://www.heygen.com/pricing ; https://elevenlabs.io/pricing ; notes/2026-10-24-ai-influencer-ig-story-chatgpt-heygen-elevenlabs.md 第 1、2、4 節",
      "fix": "改為條件式試算：若同時採用 HeyGen Creator 與 ElevenLabs Starter 的常態月繳方案，訂閱合計 US$35；明列 ElevenLabs 可選、年繳差異及產量額度尚未驗證，不再稱為官方證實的最低成本。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261024-05",
      "file": "docs/ai-influencer-claims-check.md",
      "issue": "第 1 節 (c) 列、第 3 節預算建議把指定方案合計當成必要成本底線，應隨筆記改為條件式試算。"
    },
    {
      "task": "T-20261024-06",
      "file": "docs/ai-persona-compliance-checklist.md",
      "issue": "類別二要求肖像授權包含不可撤銷條款，未交代 HeyGen 政策第 2.1 節允許演員隨時要求移除肖像，且要求使用者配合移除；應區分自訂合約要求與平台規則。官方依據：https://www.heygen.com/moderation-policy"
    }
  ]
}
```
