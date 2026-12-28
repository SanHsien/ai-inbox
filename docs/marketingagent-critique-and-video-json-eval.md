# MarketingAgent：`video.json`、`critique` 與中文配音評估

評估日期：2026-12-22。任務：T-20261219-01；集群 2。

結論：

- **不安裝**。目前只適合英文短片。
- **中文配音不能靠 `recorded` 模式接上**。純中文台詞拿不到字詞時間，語音軌還會被截到只剩開頭。
- **借用兩個做法**：影片用一份資料檔描述並留版本；驗收時同時看「全片量測」與「抽幀」，不只看其中一種。

## 查核範圍與證據限制

- 讀的是 [avivgerz-hue/MarketingAgent@2786691](https://github.com/avivgerz-hue/MarketingAgent/tree/2786691) 的原始碼與文件（MIT）。
- 沒有安裝、沒有下載約 350 MB 的語音模型，也沒有渲染影片。中文的結論來自逐行追程式，不是實跑結果。
- 靜態掃描：`FAIL 5`（遠端腳本接管線執行，含安裝說明與 `doctor`）、`REVIEW 15`、未掃描 341。
- 安裝腳本除了 clone 與建置，還會改使用者 `PATH`，並把技能裝進所有 agent 的使用者層級（[install.ps1](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/scripts/install.ps1)）。

## 確定性的 `video.json`

```text
一句需求 -> video.json（資料 + seed）-> 語音／配樂／音效 -> 渲染 -> critique
                ^                                                  |
                +---------------- 只改 video.json <-----------------+
```

| 機制 | 作用 |
| --- | --- |
| 資料加 `seed` | [規格](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/docs/SPEC.md)要求同樣輸入得到同樣畫面與聲音；檢查器禁止沒有 seed 的亂數 |
| [`edit "<需求>"`](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/skills/marketingagent/references/edits.md) | 只改被要求的部分；加 `--dry-run` 只預覽、不寫檔 |
| 改動防護 | 比對每個場景的內容雜湊，不該變的場景變了就拒絕寫入 |
| 版本 | 每版存完整快照與 JSON Patch；`restore` 是把舊版複製成新版，不改寫歷史 |
| 聽不懂的需求 | 直接拒絕並列出最接近的選項，不猜 |

限制：版本只管 `video.json`。語音、配樂等產物沒有版本，還原後要重新產生。另外 `SKILL.md` 的「尚未完成」清單仍列著版本編輯，和程式碼矛盾；這裡以程式碼為準。

值得借用的是「改動防護」：批次產生的文件或設定也能用同一招，確認只動到該動的區塊。

## `critique` 與 0.5 秒抽幀的比較

比較對象是[動態工作室提示詞評估](../notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md)的驗收法：每 0.5 秒抽一張靜幀，對照分鏡表。

| 面向 | [`critique`](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/skills/marketingagent/references/critique.md) | 0.5 秒抽幀 |
| --- | --- | --- |
| 檢查依據 | 動畫資料、渲染畫面、混音檔 | 渲染後的靜幀與分鏡表 |
| 動態問題 | 疊影圖（`strips/`）與位移曲線（`graphs/`）看得出緩動、同時起動、停滯 | 兩張之間的事看不到 |
| 畫面問題 | `sheet.png`、`attention.png`；量對比、裁切、黑幀、凍結 | 由看圖的人判斷 |
| 聲音 | `audio.png` 頻譜與響度；量削波、空白、人聲被蓋、音畫誤差 | 不檢查 |
| 是否符合需求 | 弱：只知道類型與通用規則 | 強：逐格對照分鏡 |
| 停止條件 | 零錯誤且評分平均至少 8.5，最多三輪 | 只修嚴重度 1–2，最多三輪 |
| 防止沒看就說看過 | `--verify` 要求列出開過的圖；低於 9 分要附影格編號 | 每個缺陷記時間碼、預期與實際 |
| 能不能搬走 | 綁定它的資料格式與渲染流程 | 任何影片都能用 |

判讀：

- 兩者互補。`critique` 擅長找通用缺陷，抽幀擅長確認「做的是不是要的東西」。
- 評分由做影片的 agent 自己填，8.5 分不算獨立驗收。`--verify` 只查有沒有填，不能證明真的看過。
- 上游也寫明它聽不見：量得到響度，判斷不了音樂合不合適。
- 上游的 48 份測試需求平均 84.7 分，是自家量測規則的分數，不是觀眾評價。

不導入工具也能用的驗收組合：

1. 先跑機器量測：黑幀、凍結、響度、削波、音畫長度。
2. 每 0.5 秒抽幀對照分鏡；轉場與快速動作前後加密抽幀。
3. 缺陷記時間碼、預期、實際、嚴重度。
4. 最多三輪；到上限仍有嚴重缺陷就標記失敗。
5. 由沒參與製作的人或 agent 做最後判定。

## 中文配音：`recorded` 對接可行性

本機已有 `edge-tts` 可以產生台灣華語語音，問題出在接進去之後：

```text
中文台詞 + 錄音檔
  -> 英文字典與拼字規則找音素：中文字查不到，結果是空字串
  -> 強制對齊：沒有可對齊的音素，直接回傳空結果
  -> 字詞清單為空，總長只算到開頭留白
  -> voice.wav 被截到「開頭留白 + 0.5 秒」
```

依據：[lts.py](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/lts.py) 對不認得的字母回傳空字串；[align.py](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/align.py) 只載入 `en-us` 模型，沒有音素就回傳空結果；[synth.py](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/audio/marketingagent_audio/voice/synth.py) 用最後一個字的結束時間決定總長並截斷。中英混合的台詞只會有英文字的時間，而且可能對到錯的位置。

這條路徑沒有報錯，只會提示「請檢查這些字的發音」。**風險是照樣產出幾乎沒有聲音的檔案**，不是停下來。

其他中文缺口：

- 台詞用空白切字，中文整句會被當成一個字，逐字字幕沒有意義。
- 內建字型[只有 Latin 子集](https://github.com/avivgerz-hue/MarketingAgent/blob/2786691/docs/DECISIONS.md)，畫面文字也要另外處理。
- 官方把英文以外的語言列為尚未完成。

| 做法 | 可行性 | 代價 |
| --- | --- | --- |
| 中文錄音直接放進 `audio/recorded/` | 不可行 | 見上 |
| 在專案字典替每個詞手填英文音素 | 不建議 | 音素表沒有聲調，對齊不可靠，維護成本高 |
| 只用它做無聲畫面，中文配音與字幕在外部合成 | 理論可行，未測 | 場景長度要手動配合語音，拿不到自動對時、音效對點與音畫檢查 |
| 改上游，接受外部提供的字詞時間 | 技術上最乾淨 | 要維護分支，還要處理斷詞與中文字型 |

`edge-tts` 能輸出語音的時間邊界，所以第三種做法可以用它的時間來排場景長度。這時 MarketingAgent 只剩畫面模板的價值，不如直接使用底層的 HyperFrames。

## 後續條件

符合任一項再重新評估：

- 上游正式支援中文，或 `recorded` 能接受外部字詞時間。
- 真的有英文短片需求，而且能在隔離環境固定到 commit 安裝。

在那之前，中文影片沿用既有流程，只採用上面的驗收組合。

## 2026-12-29 落實

影片技術檢查在 `SanHsien/video-autopilot-kit` 原本就有，不另外實作。理由與驗證見[落實結果](evidence/written-evals-implemented-20261229.md)。
