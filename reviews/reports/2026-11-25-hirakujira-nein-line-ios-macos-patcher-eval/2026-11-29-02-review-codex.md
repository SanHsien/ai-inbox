# 獨立審查報告：2026-11-25-hirakujira-nein-line-ios-macos-patcher-eval

- reviewer: codex/gpt-6.1-sol@01a22335-4237-7fb0-b27f-6cde95a542b5
- content_sha256: 357f1d29a1490b6c386140c81fd9adbdd2625518aac737c8c594c0e8016f4d76
- role: review；lane: codex；scope: source, facts, evidence
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22335-4237-7fb0-b27f-6cde95a542b5

---
結論：`changes_requested`，共 1 處更正。筆記內容雜湊與指定值一致。全程唯讀，未執行修補程式或修改檔案。

### 1. 原始資料（source）

已讀指定的 repo metadata、兩份 README 與完整檔案樹，並核對公開來源。本次來源為 GitHub 專案文件，沒有作者附圖或串內留言，判定 `full`：圖片 0、留言 0。

原網址確實轉到 [`Black-Magic-Lab/NEIN`](https://github.com/hirakujira/NEIN)。

### 2. 事實（facts）

- **版本**：指定快照與現行 [iOS README](https://github.com/Black-Magic-Lab/NEIN/blob/master/README.md) 均列 LINE `26.19.0`、iOS 18 以上，與筆記列出的三個版本不同。但未取得分析當日的歷史文件，不能因此判定原筆記寫錯。
- **授權**：指定 API 資料為 `license: null`，完整樹未見標準授權檔。可支持「未找到明確授權」，不能推論為可自由使用。[公開 API](https://api.github.com/repos/Black-Magic-Lab/NEIN)
- **macOS 相容性**：版本與 build 數字符合文件；雙層 App、權限及廣告驗證限制也有作者文件支持。[macOS README](https://github.com/Black-Magic-Lab/NEIN/blob/master/README-macOS.md)

**更正 1：`shops_skipped` 歸屬錯置。**  
筆記在 macOS 段落列入此欄位，但它是 iOS README 描述的小舖功能紀錄；macOS 程式的 manifest 欄位沒有它。應移到 iOS 段落。[iOS README](https://github.com/Black-Magic-Lab/NEIN/blob/master/README.md)、[macOS manifest 定義](https://github.com/Black-Magic-Lab/NEIN/blob/master/tools/mac_main.py#L219-L249)

### 3. 證據（evidence）

- **一手已確認**：轉址、文件所列版本、功能限制及 manifest 欄位。
- **作者實測聲明**：登入、商店與相容性結果；有一手文件記載，但本次未獨立重現。
- **未查證**：分析當日的版本白名單、星數與更新日期。現況差異不列為更正。
- 未使用二手實測資料；歸檔、不另開工單屬作者評估。

### 4. 任務產出（task_impact）

不在本次範圍。下一步由整合者修正欄位歸屬後送再審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 1,
  "scope": ["source", "facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "macOS 段落將 shops_skipped 列為 manifest 欄位",
      "problem": "shops_skipped 是 iOS 小舖功能的跳過紀錄；macOS manifest 定義沒有此欄位。",
      "evidence": "https://github.com/Black-Magic-Lab/NEIN/blob/master/README.md ; https://github.com/Black-Magic-Lab/NEIN/blob/master/tools/mac_main.py#L219-L249",
      "fix": "從 macOS 段落移除 shops_skipped，改在 iOS 段落說明其用途。"
    }
  ],
  "task_impact": []
}
```
