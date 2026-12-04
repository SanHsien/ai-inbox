# 獨立審查報告：2026-11-26-guijilab-gpt-6-astra-computer-use-eval

- reviewer: codex/gpt-6.1-sol@01a2416e-76b7-7040-b371-b25b235c3f63
- content_sha256: 775dde30a694c8ee2f9560f02be3e5d88d47fb8178f89f1d0410381c0ca29b2f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2416e-76b7-7040-b371-b25b235c3f63

---
結論：`changes_requested`，1 處更正。內容雜湊與指定值相符；未修改任何檔案。

### 1. 原始資料讀完度（source）

已讀完提供的公開欄位、說明及字幕。[原影片](https://www.youtube.com/watch?v=bq5cxNqzzeY)直接開啟失敗，未觀看影片畫面。

- 本次公開資料：留言計數 0、取得留言 0、實讀留言 0。
- 本次觀看圖片／影片截圖：0。
- 本次資料為 243 次觀看；筆記記錄 242 次，屬不同時間快照，不列更正。
- 字幕不能代替觀看畫面，因此移除 `source` 範圍，保留作者的 `full` 聲明，不代表本次已確認完整。

### 2. 事實查核（facts）

最近退修的兩項已修正：

- Work 與 Astra 的推出日期已分別寫成 2026-07-09、2026-09-03，符合[官方更新紀錄](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)。
- 舊系統操作能力已加上網站支援、權限與逐流程驗證限制，符合[官方瀏覽器說明](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)。

**更正 1：授權邊界仍過度簡化。**

筆記第 57 行將可讀檔案、新建及對外發送能力歸於安裝時的授權勾選框。官方文件區分服務商授權、原系統帳號權限、工作區限制與 ChatGPT 操作核准；勾選授權不足以單獨決定可執行範圍。[帳號連線說明](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt)、[操作權限說明](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)

建議改為：授權範圍是其中一道限制，實際可讀寫及發送能力仍須合併核對帳號、工作區、整合功能與操作核准設定。這是現行規則查核，不反推影片當日介面。

### 3. 證據分級（evidence）

- **一手確認：** Astra 現行輸入／輸出／快取費率為每百萬 token 10／50／1 美元；長上下文、加速與批次倍率也符合筆記數字。但不能據此證明 2026-09-03 的歷史價目表。[Astra 官方文件](https://developers.openai.com/api/docs/models/gpt-6-astra)
- **一手確認＋算術推算：** Terra、Luna 現行輸出費率為 12、1.2 美元；4.2、41.7 倍換算正確。[Terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra)、[Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna)
- **影片轉述：** 字幕支持會後三份產物（02:46–03:10）、9.9 億 token／10 路並跑（04:11–04:20）、確認清單與技能重用（05:20–05:57）的口播內容；未獨立確認畫面或上游官方案例。[原影片](https://www.youtube.com/watch?v=bq5cxNqzzeY)
- **條件式推算：** 990、49,500 美元算術正確，現稿已明示假設及非真實帳單。
- 歷次退修要求的歷史費率分級、安全保證降格、移除固定比例與指數增長斷言，現稿均已處理。

### 4. 任務影響（task_impact）

本篇為 `archived`，沒有任務 ID、已完成任務或指定產出檔，無驗收項目。相關筆記連結不視為本篇已完成任務。

下一步：整合者修正授權邊界說法；影片畫面另補 `source` 審查。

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
      "claim": "第57行將可讀檔案、新建與對外發送能力歸於安裝整合時的授權勾選框。",
      "problem": "服務商授權、原系統帳號權限、工作區限制與ChatGPT操作核准是不同控制；安裝時勾選不足以單獨決定實際可執行範圍。現行官方文件可確認此區別，但不能反推影片當日介面。",
      "evidence": "https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt ; https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt",
      "fix": "保留影片轉述，另說明授權範圍只是其中一道限制；實際能力須合併核對原系統帳號權限、工作區政策、整合支援功能與操作核准設定。"
    }
  ],
  "task_impact": []
}
```
