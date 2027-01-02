# 獨立審查報告：2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval

- reviewer: claude/opus-5.6@22e2b661-01fb-4e36-9f36-585ca84f110c
- content_sha256: c3a7ff2bb408efb895613e670bee2a6f9914ef20a5d6d658310b63937ea424bc
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2027-01-02
- verdict: pass；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: claude session 22e2b661-01fb-4e36-9f36-585ca84f110c

---
## 本次修改範圍

```diff
--- notes/2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval.md
+++ notes/2027-01-01-letsbuildchloe-sfx-kit-ai-sound-design-eval.md
@@ -23,6 +23,8 @@
   - cc0
   - code-as-video
   - threads
+revised_at: "2027-01-02"
+revised_by: "claude/opus-5.6@22e2b661-01fb-4e36-9f36-585ca84f110c"
 ---
 
 # SFX Kit：320 個 CC0 音效與 AI 可讀的對點資料，讓程式做影片時知道聲音何時放、放多大聲
@@ -40,11 +42,21 @@
 最有用的是一條簡單規則：
 
 ```text
-音效開始時間 = 畫面動作時間 - 音效的對點時間
-例：動作在 5.0 秒，音效重點在第 0.1 秒 --> 從 4.9 秒開始播放
+音效開始時間 = 要對準的畫面時刻 - 音效的對點時間（sync.at）
+例：按鈕在 5.0 秒按下，音效重點在第 0.1 秒 --> 從 4.9 秒開始播放
 ```
 
 如果直接把音效開頭放在 5.0 秒，聽起來就會慢半拍。
+
+「要對準的畫面時刻」不一定是動作開頭，要看資料裡的 `sync.meets`（[官方指南第 2 節](https://github.com/wyzowl/sfx-kit/blob/main/GUIDE.md#2-place)）：
+
+| `sync.meets` | 對準哪一刻 | 例子 |
+| --- | --- | --- |
+| `instant` | 事件發生那一格 | 撞擊、點擊、彈出 |
+| `action-start` | 動作開始 | 打字、書寫、數字跳動 |
+| `move-peak` | 移動最快的那一刻；先慢後快再慢的移動是在中間 | whoosh、swish |
+| `arrival` | 鋪陳的終點，例如揭曉或切換 | riser |
+| `release` | 放開或送出的那一格 | 下墜聲 |
 
 ---
 
@@ -63,7 +75,7 @@
 | --- | --- |
 | 320 個音效、28 類 | 正確，`sounds.json` 有 320 筆 |
 | 可商用、不必標示來源 | 正確，授權為 CC0 1.0 |
-| 有對點與音量資料 | 正確。例如 `whoosh-fast-hard` 的對點是 0.092 秒，配旁白時建議降低 4 dB |
+| 有對點與音量資料 | 正確。例如 `whoosh-fast-hard` 的對點是 0.092 秒，與旁白重疊時降低 4 dB；但它的 `avoid_for` 也寫明，旁白上應改用較柔和的版本（[`sounds.json`](https://github.com/wyzowl/sfx-kit/blob/main/sounds.json)） |
 | 每個都是原創 | 官方說全部以程式合成，沒有使用錄音或其他音效庫，並由人試聽；本篇無法獨立證明 |
 
 檔案為 48 kHz、24-bit WAV，合計約 67 MB。repo 有 1,142 星，最後更新為 2026-10-20。本篇只讀文件與資料，沒有下載音檔或試聽。
@@ -74,8 +86,8 @@
 
 | 專案 | 現況 | 可以補上的部分 |
 | --- | --- | --- |
-| [`code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio) | 規範要求音效對齊拍點 | 補上「扣掉對點時間」的算法 |
-| [`video-autopilot-kit`](https://github.com/SanHsien/video-autopilot-kit) | 已能自行合成五種基本音效 | 種類不夠時再選用，不必取代現有功能 |
+| [`code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio) | 規範要求音效對齊拍點，但沒說是音效的哪個位置要對齊 | 補上「扣掉對點時間」的算法：對齊拍點的是音效的對點，不是檔案開頭 |
+| [`video-autopilot-kit`](https://github.com/SanHsien/video-autopilot-kit) | 已能自行合成五種基本音效；[`premium-motion-fx.md` 第 5 節](https://github.com/SanHsien/video-autopilot-kit/blob/main/knowledge/premium-motion-fx.md)也已有「切點時間扣掉音效瞬態位移」、音量與密度規則 | 規則不必重做；種類不夠時再選用音檔 |
 
 **注意**：
 
@@ -90,11 +102,11 @@
 - [ ] **`T-20270101-01`**｜**[優先級：中]** 在程式化影片規範加入音效對點與音量規則
   - **目標範圍**：`C:\GitHub\code-as-video-studio` 的 `docs/cinetic-motion-dictionary.md` 與 `templates/video-studio-harness.md`；不新增 repo
   - **具體做法**：
-    1. 寫入「開始時間 = 動作時間 − 對點時間」，並附 60 FPS 換算例子。算出負數時，要延後動作或換用較短的音效。
-    2. 要求音效清單列出：畫面動作、檔名、對點時間、開始時間、有旁白時的音量。
-    3. 規定沒有對應動作就不放音效，避免整支影片塞滿特效聲。
+    1. 寫入「開始時間 = 要對準的畫面時刻 − 對點時間」，附上 `sync.meets` 五種時刻的對照與 60 FPS 換算例子。算出負數時，依官方指南從 0 秒播放，並把超出的長度從音效開頭剪掉，剪點加 10～30 毫秒淡入。改變播放速度時，對點時間要除以速度倍率。
+    2. 要求音效清單列出：畫面動作、要對準的時刻與類型、檔名、對點時間、開始時間、與旁白重疊時的音量。
+    3. 規定沒有對應動作就不放音效，避免整支影片塞滿特效聲。音量與密度先參考 `video-autopilot-kit` 的 `knowledge/premium-motion-fx.md` 第 5 節，不另訂互相衝突的數字。
     4. 將 SFX Kit 列為選用來源，註明 CC0、出處與致謝；不提交音檔。
   - **驗收標準（DoD）**：
-    1. 用一支 10 秒的虛構分鏡算出至少 3 個音效的開始時間，數字可由公式重算。
-    2. 其中一例涵蓋開始時間小於 0 的處理方式。
+    1. 用一支 10 秒的虛構分鏡算出至少 3 個音效的開始時間，寫進 `templates/video-studio-harness.md`，數字可由公式重算；其中至少一個是 `move-peak`，對準移動最快的時刻而不是動作開頭。
+    2. 其中一例的開始時間小於 0，寫出從音效開頭剪掉幾秒，且對點仍落在原本的畫面時刻。
     3. repo 既有測試通過，且沒有新增音訊檔。
```

# 獨立審查報告：SFX Kit 音效庫筆記

結論：音效庫的基本事實正確；但對點規則少了關鍵條件、負數處理與官方做法不同，也漏記相關 repo 已有同樣規則。三處都已在修正稿改好。

## 1. source

不在本次範圍。沒有重讀貼文、圖片與留言，`source_review`、圖片數沿用作者聲明。

## 2. facts

| 筆記說法 | 結果 | 出處 |
| --- | --- | --- |
| 320 個音效、28 類 | 正確；`sounds.json` 有 320 筆、28 類，repo 內有 320 個 WAV | https://github.com/wyzowl/sfx-kit/blob/main/sounds.json |
| CC0 1.0、不必標示來源 | 正確 | https://github.com/wyzowl/sfx-kit/blob/main/LICENSE |
| 48 kHz、24-bit、約 67 MB | 正確；WAV 合計 67,486,986 bytes | https://github.com/wyzowl/sfx-kit/blob/main/README.md |
| `whoosh-fast-hard` 對點 0.092 秒、旁白下降 4 dB | 數值正確 | 同 `sounds.json` |
| 最後更新 2026-10-20 | 正確 | https://github.com/wyzowl/sfx-kit/commits/main |
| 1,142 星 | 審查時為 1,181；分析日為前一天，屬正常變動，不列錯誤 | GitHub API |
| 程式合成、無錄音、經人試聽 | 與官方說法相符，筆記也已標明無法獨立證明 | 同 README |
| 開始時間 = 畫面動作時間 − 對點時間 | **不完整，已修**（更正 1） | https://github.com/wyzowl/sfx-kit/blob/main/GUIDE.md |
| `video-autopilot-kit` 只有五種合成音效 | 五種正確，但**漏記既有對點規則，已修**（更正 3） | `video-autopilot-kit` 的 `src/longform_maker/fx_lib.py`、`knowledge/premium-motion-fx.md` 第 5 節 |

## 3. evidence

- **更正 1**：公式裡的「畫面動作時間」沒有定義。官方用 `sync.meets` 分成五種時刻；whoosh 類（`move-peak`，12 個）要對準移動最快的時刻，riser 類（`arrival`，22 個）要對準揭曉。照原文用動作開頭計算，這些聲音會太早出現。已補對照表。
- **更正 2**：負數時「延後動作或換較短的音效」不是官方做法。官方指南第 2 節寫的是從 0 秒播放、剪掉開頭超出的長度；第 4 節要求剪點加 10～30 毫秒淡入。已改。
- **更正 3**：`premium-motion-fx.md` 第 5 節已有「切點時間扣掉瞬態位移」、比旁白低 6～10 dB、每分鐘最多 5 個。已補上，並要求任務參考它，避免兩套規則衝突。

Minor（已順手補，不計入更正）：

- `whoosh-fast-hard` 的 `avoid_for` 寫明旁白上應改用較柔和的版本，只引用「降低 4 dB」容易誤會。
- 改變播放速度時，對點時間也要除以速度倍率。

沒有試聽音檔，音質與「由人試聽」的說法未驗證。

## 4. task_impact

- `T-20270101-01` 的兩個目標檔案都存在，本機副本與遠端 main 同為 `0800c86`。
- `docs/cinetic-motion-dictionary.md` 第 87 行確實要求音效對齊拍點，但沒說對齊音效的哪個位置；兩個目標檔案都沒有扣除對點時間的規則，所以任務不重複。
- 修正後的做法與驗收條件已補上對準時刻類型、負數剪法與範例存放位置，可以判斷通過或失敗。
- 任務尚未開工，沒有已完成的產出檔受影響。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 10,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "音效開始時間 = 畫面動作時間 - 音效的對點時間",
      "problem": "沒有說明要對準動作的哪一刻。官方以 sync.meets 分五種；whoosh 要對準移動最快處、riser 要對準揭曉，照動作開頭計算會太早播放。",
      "evidence": "https://github.com/wyzowl/sfx-kit/blob/main/GUIDE.md#2-place",
      "fix": "公式改為「要對準的畫面時刻」，補 sync.meets 對照表，任務做法與驗收條件同步要求。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "算出負數時，要延後動作或換用較短的音效。",
      "problem": "與官方做法不同，會讓實作者不必要地改動畫面時間。官方是從 0 秒播放，並剪掉音效開頭超出的長度。",
      "evidence": "https://github.com/wyzowl/sfx-kit/blob/main/GUIDE.md#2-place",
      "fix": "改為從 0 秒播放、剪掉超出長度並加 10～30 毫秒淡入，驗收條件同步修改。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "video-autopilot-kit 現況：已能自行合成五種基本音效",
      "problem": "漏記該 repo 已有扣除瞬態位移的對點規則，以及音量與密度上限；照原任務做可能另訂互相衝突的規則。",
      "evidence": "https://github.com/SanHsien/video-autopilot-kit/blob/main/knowledge/premium-motion-fx.md",
      "fix": "現況欄補上既有規則，任務要求先參考該節，不另訂衝突數字。",
      "fixed": true
    }
  ],
  "task_impact": []
}
```
