# 獨立審查報告：2026-11-27-openai-chatgpt-pets-mini-mode-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: f581d079dd71277987f26730c56c2ac5277783f260005fb1f9f777ba5095209f
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-12-02
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 partial）

---
# 獨立審查（Chrome 道，source）：2026-11-27-openai-chatgpt-pets-mini-mode-eval

- 審查者：claude/opus-5.5（Claude in Chrome，維護者 Chrome 已登入 X）
- 審查日：2026-12-02
- 範圍：`source`

## 1. 原始資料讀完度（source）

重新打開 https://x.com/ChatGPT/status/2098533675050672134 （登入狀態），不採信筆記第 0 段的自述。

- **貼文文字**：全文讀完，和筆記第 0 段引用的原文一致。頁面現值 272 則回覆、454 轉貼、6,496 讚、2,030 書籤、785,438 瀏覽（筆記寫 6,499 讚、2,033 書籤，屬時間差，不列更正）。
- **作者影片**：1 支，長 10.45 秒，沒有其他圖片。我把影片停在 0.5、3、6.5、9.8 秒逐格看：
  - 0.5 秒：右上角膠囊列只有開新對話與語音兩鍵。
  - 3 秒：展開成輸入框，正在輸入「I need to focus.」。
  - 6.5 秒：輸入框有 `+`、`Start new chat`、送出、語音與下拉鍵，下方狀態卡寫完整指令與 `Thinking`。
  - 9.8 秒：主列收合成三鍵，狀態卡變成 `Clear today's 1:1s`／`OK. I moved your 1:1s to tomorrow.` 加綠色勾。
  - 和筆記第 0 段的逐格描述相符。
- **作者續樓**：沒有。兩種排序都沒有 @ChatGPT 的回覆，和筆記「無作者後續串文補充」相符。
- **回覆**：
  - 「Relevant」排序捲到底，畫面上的「Show more replies／probable spam」都點開；再用 `?sort_replies=recency` 切到最新排序捲到底。
  - 兩種排序合併，以帳號＋內文開頭去重，共讀到 **262 則**。少數是回覆者引用自己舊貼文，可能重複算到 1～2 則。
  - 貼文計數 272 則，差 10 則登入後也不顯示。
  - 約 11 則只有圖或 GIF，其餘多為反應、玩笑或要求恢復 4o。
- **筆記沒有收錄、但和第 1、2 節有關的網友回覆**（網友說法，本次未查證）：
  - **寵物卡住、點不到**：@vixi626 說寵物卡在同一個位置，好幾週都點不到動作；@dawoodkhan 說在 Windows 電腦上幾週來都點不到也拖不動；@scarfbarf6 說點不到寵物。
  - **寵物和 Codex／工作對話綁在一起**：@Zken101 希望一般 ChatGPT 對話也能用寵物，不只工作或 Codex；@electr1fy0 說想要一般對話，不是工作對話；@BeatzCreativeHQ 說寵物只在 Codex 裡有動畫，沒在用時也會跳出來；@victormorenos 說移動寵物時會自動切到 Codex 視窗。
  - **平台與用量**：@MelansonIndus 抱怨只更新 Mac，Windows、Linux 沒有；另有十多則抱怨用量上限。
  - 其他：有人希望能隱藏語音寵物、調整彈出位置，也有人分享自製的 Codex 寵物。
- **判定**：兩種排序都到底，所有可點開的回覆按鈕都點過，讀到 262／272，差額是平台不顯示，依 SOP 第 3 節可標 `full`。作者標的 `partial`（未登入只看到 3 則）在當時是誠實標註。

### 更正（1 處）

1. **留言盤點需要補上（第 0 段「留言區重點」；第 1 節 Who／What）**：補讀後，回覆裡有和筆記分析直接相關的網友回報：
   - 寵物在 Windows 上卡住、點不到；
   - 寵物和 Codex／工作對話綁在一起，一般 ChatGPT 對話用不到；
   - 抱怨只更新 Mac。
   
   筆記第 1 節寫「Windows 端實際上線時間與外觀差異未於本貼文說明」，第 0、1 節把功能寫成追蹤「會話」進度。這些都應該補上網友回報，並標明是網友說法、未查證。讀完度也要改成 `full`，`source_replies` 改為 262。

## 2. 事實查核（facts）

不在本次範圍。

## 3. 證據分級（evidence）

不在本次範圍。上面的網友回覆只證明有人這樣說，不證明內容屬實。

## 4. 已完成任務的產出檔（task_impact）

不在本次範圍（筆記沒有任務）。

## 結論

`changes_requested`，1 處更正。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 262, "corrections": 1, "scope": ["source"],
 "findings": [{"kind": "source", "claim": "第 0 段「留言區重點（可見 3 則）」、source_review: partial、source_replies: 3；第 1 節 Who「Windows 端實際上線時間與外觀差異未於本貼文說明」", "problem": "登入後兩種排序合併可讀 262／272 則。其中有和分析相關的網友回報沒有收錄：寵物在 Windows 上卡住點不到（@vixi626、@dawoodkhan、@scarfbarf6）、寵物和 Codex／工作對話綁定（@Zken101、@electr1fy0、@BeatzCreativeHQ、@victormorenos）、抱怨只更新 Mac（@MelansonIndus）", "evidence": "https://x.com/ChatGPT/status/2098533675050672134（Relevant 與 ?sort_replies=recency 兩種排序捲到底）", "fix": "第 0 段改寫留言區重點，補上這三類網友回報並標「網友說法，未查證」；第 1 節 Who／What 加註網友回報 Windows 版已有寵物但有操作問題、寵物偏向 Codex／工作對話；source_review 改 full、source_images 1、source_replies 262、source_reviewed_at 2026-12-02，source_review_note 寫「貼文計數 272 則，平台顯示 262 則（Relevant＋Recent 兩種排序合併去重）已全部讀完，差 10 則登入後也不顯示」"}],
 "task_impact": []}
```
