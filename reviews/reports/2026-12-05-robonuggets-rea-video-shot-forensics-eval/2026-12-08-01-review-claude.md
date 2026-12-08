# 獨立審查報告：2026-12-05-robonuggets-rea-video-shot-forensics-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: bb4f8baa1c75999cfdf623ca5b1399c31f480a78047e20f81ea6d18510622ee8
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-robonuggets-rea-video-shot-forensics-eval

- 筆記：`notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md`
- 內容雜湊：以 `tools/review_ledger.py` 的 `content_hash` 重算，得到 `bb4f8baa…0622ee8`，與派工的雜湊一致。
- 範圍：facts、evidence、task_impact

## 1. 原始資料讀完度（source）

不在本次範圍。Threads 貼文和留言我讀不到，作者聲明的 `full` 照抄。

## 2. 事實查核（facts）

一手來源：`gh api repos/JuneYaooo/rea-video`、該 repo 的 README（https://github.com/JuneYaooo/rea-video ）和 `pyproject.toml`（https://github.com/JuneYaooo/rea-video/blob/main/pyproject.toml ）。

| 筆記主張 | 一手來源結果 | 判定 |
|---|---|---|
| 擁有者 JuneYaooo，授權 Apache-2.0 | API 回傳 owner 為 JuneYaooo、license 為 Apache-2.0；根目錄有 LICENSE 和 NOTICE | 正確 |
| 16,508 stars、2,378 forks（2026-12-05） | 2026-12-08 查到 17,161 stars、2,465 forks。12-05 的快照無法回溯，增長方向一致 | 快照無法查證（minor） |
| 逐鏡頭判定實拍／AI／程式渲染／混合，輸出 VIDEO.md，並附 prompt 和重製計畫 | `pyproject` 的 description；README 第 10–12、84–87 行 | 正確 |
| 需要 Python >= 3.10 和 ffmpeg | `requires-python = ">=3.10"`；README 第 43 行 | 正確 |
| 有 `.claude-plugin`、`.codex-plugin`、`.agents` | 根目錄清單都有；README 第 45–60 行 | 正確 |
| 核心依賴是 numpy、opencv-python-headless、Pillow、PyYAML、videomd>=1.2、onnxruntime>=1.16 | `pyproject` 的 dependencies 完全相符 | 正確 |
| 分離模型：UVR MDX-Net 約 67 MB、BandIt v2 約 149 MB，首次執行時自動下載 | `pyproject` 註解原文 | 正確 |
| 可選套件 sherpa-onnx：SenseVoice 約 160 MB、pyannote 約 35 MB | `pyproject` 的 asr 註解 | 正確；任務寫 216–411 MB，與 67+149 和再加 160+35 的總和一致 |
| 「Python 3.13+ 須用 rapidocr>=3.4 避開與 headless cv2 衝突」 | `pyproject` 註解說明兩件事：rapidocr-onnxruntime 沒有 3.13 以上的版本，所以 3.13+ 改用 rapidocr 3；cv2 衝突是 rapidocr-onnxruntime 會連帶裝上 GUI 版 opencv 造成的 | 因果寫得太簡略，結論方向正確（minor） |
| 要產出完整的鏡頭 prompt，須搭配能理解影片的模型（例如 Gemini） | README 第 67 行：接上 Gemini 或 Doubao 會替每個鏡頭補上逆向 prompt。沒有接也能跑，能看圖的 agent 會自己檢查不確定的鏡頭 | 大致正確；「須」偏強，但不影響任務（minor） |
| 程式渲染的鏡頭可以接 Remotion | README 第 87、124、249 行 | 正確 |

我沒有找到 blocking 的事實錯誤。

Minor：
- frontmatter 的 `author: "JuneYaooo / Robonuggets"` 把工具作者和貼文分享者寫在一起。一手來源只能證明 JuneYaooo 是 repo 擁有者。Robonuggets 跟這個專案有沒有關係，這次沒有查證。建議改成「工具：JuneYaooo；貼文：robonuggets」。
- 本機的 `code-as-video-studio` 確實存在於 `C:\GitHub\`，交叉引用有效。

## 3. 證據分級（evidence）

- 一手來源已確認：授權、依賴、模型大小、plugin 結構、Remotion 串接（都來自 `pyproject` 和 README）。
- 二手：貼文的互動數和 star 快照。筆記有標示來源。
- 推算：任務寫的「Windows 11／Python 3.14 相容性」和「下載的模型來源是否安全」都寫成待驗證，沒有當成事實寫。

筆記沒有把二手資料或推算寫成事實語氣。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-15`：README 任務表標為 🔴 未做，`docs/rea-video-windows-eval.md` 不存在，所以沒有受影響的產出檔。

## 結論

結論：pass，更正數 0。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
