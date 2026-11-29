# 獨立審查報告：2026-11-29-darkschen-ai-agent-school-curriculum-eval

- reviewer: codex/gpt-6.1-sol@01a22662-631c-7bf3-8b03-19fb01ccdfe8
- content_sha256: ef5ab00762e47e846cfbc1a8b4dc504684461b0e6d82370694a5fb186d8e6bea
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 4；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22662-631c-7bf3-8b03-19fb01ccdfe8

---
結論：`changes_requested`，共 4 處更正。筆記內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度（source）**

   本次只讀取提供的五頁官方公開文字材料：首頁、課程地圖、定價、下載及作品頁。即時網頁讀取受額度與沙箱限制，未重新讀到原社群貼文、圖片、留言、L0 課文或影片，也未登入。

   因此不完成 `source` 審查，從結果範圍移除；沿用作者的 `partial`，不因本次存取限制新增更正。實際觀看圖片 0 張；留言總數未知、未讀取留言。

2. **事實查核（facts）**

   提供的官方頁面文字支持：五階段共 49 堂、46 支影片合計 8 小時 37 分、31 堂實作預估 25 小時 39 分，以及四種付費方案價格。154 人只能表述為網站顯示的付費學員數，未查核交易紀錄。[課程地圖](https://agentschool.lifecheatslab.com/zh/learn)、[定價](https://agentschool.lifecheatslab.com/zh/pricing)

   需更正兩處：

   - **企劃書付費邊界**：下載清單的 30 個檔名包含 L1-01；定價比較表明列 L1 課程與免費企劃書。不能把全部 30 份一概寫成付費內容。下載頁的通用鎖定提示與方案表有落差，應保留說明。[下載](https://agentschool.lifecheatslab.com/zh/downloads)、[定價](https://agentschool.lifecheatslab.com/zh/pricing)
   - **諮詢資格**：不是依 L2 完課先後直接送諮詢。還須加入共學方案、分享作品並通過審核；活動至 2026/12/31，額滿提前結束，購買不保留名額。[定價](https://agentschool.lifecheatslab.com/zh/pricing)

3. **證據分級（evidence）**

   - **一手頁面文字可確認**：課綱、標示價格、方案權益、下載檔名及網站的教學設計聲明。
   - **二手來源**：學員作品自述，不能當成獨立功能驗證。
   - **推算／未查證**：課程實際成效、全部企劃書可複現性、閉源授權及公開 GitHub 倉庫是否存在。

   另有兩處需更正：

   - **空白環境保證過強**：首頁只是講師聲稱採用全新 Codex 驗收；也說各課仍需準備基本環境或服務。筆記不能將它提升為每份企劃書均無隱藏依賴的已驗證保證。[首頁](https://agentschool.lifecheatslab.com/zh)
   - **閉源與無公開倉庫未獲證實**：付費教材不等於閉源授權，五頁材料也不足以證明不存在公開 GitHub 倉庫。應改寫為本次未確認授權與官方公開原始碼位置。[首頁](https://agentschool.lifecheatslab.com/zh)、[定價](https://agentschool.lifecheatslab.com/zh/pricing)

4. **已完成任務影響（task_impact）**

   筆記第 3 節未建立任務，沒有任務 ID 或已完成產出檔可追查，`task_impact` 為空。下一步由作者修正上述四處，再送審；未完成的來源範圍另行補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、2 節將全部 30 份企劃書列為付費內容",
      "problem": "下載清單包含 L1-01，定價比較表則明列 L1 免費企劃書；全部付費的概括與官方方案權益不符。",
      "evidence": "https://agentschool.lifecheatslab.com/zh/pricing ; https://agentschool.lifecheatslab.com/zh/downloads",
      "fix": "區分 L1 免費企劃書與 L2–L4 付費下載權益，並註明下載頁通用鎖定提示與方案表的落差；未登入，不宣稱實測下載權限。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節將諮詢資格概括為 L2 完課前 20 名",
      "problem": "資格還包含共學身分、分享作品及審核通過；名額依通過審核的合格作品計算，並有活動期限。",
      "evidence": "https://agentschool.lifecheatslab.com/zh/pricing",
      "fix": "補上完整資格、2026/12/31 截止、額滿提前結束及購買不保留名額，避免寫成完課排名贈送。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節把空白 Codex 設計描述為全部企劃書無隱藏依賴的保證",
      "problem": "現有證據是講師的驗收方法聲明，沒有獨立重現紀錄；首頁也說各課仍需準備功能所需的基本環境或服務。",
      "evidence": "https://agentschool.lifecheatslab.com/zh",
      "fix": "改為講師宣稱以全新 Codex 作為驗收基準，設計意圖是降低前置工具依賴；明示本次未獨立重現。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節斷言課程閉源且沒有公開 GitHub 倉庫",
      "problem": "付費權限不能證明原始碼授權；本次公開文字材料也不足以證明公開倉庫不存在，兩項均無法查證。",
      "evidence": "https://agentschool.lifecheatslab.com/zh ; https://agentschool.lifecheatslab.com/zh/pricing",
      "fix": "改為商業付費課程，本次未確認原始碼授權及官方公開倉庫位置；不要由付費牆推導閉源。"
    }
  ],
  "task_impact": []
}
```
