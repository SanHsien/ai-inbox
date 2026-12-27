# AI 剪輯工作流選型診斷器

雙擊 [index.html](index.html)，選擇成片類型、熟悉環境、版本數和交付要求。所有計算在本機完成。按「複製設定」，把井號及其後的內容接在另一份 index.html 網址末端，即可重現選項。也可使用 `?t=motion&f=react&n=many&p=video`。網址片段優先，重複或未知值會退回該欄第一項。

## 如何判斷

先滿足時間軸交付。其餘情況依序考慮實拍混搭、批次轉檔、動態圖卡、口播。圖卡依開發環境和版本數分流，口播依人工核可和批次需求分流。建議只用來選第一個試做方案，實際成本取決於素材與環境。

## 來源與授權

感謝凱文大叔的[選型題材](https://aicut.mov/advisor/)。Clean-Room 獨立實作、未複製 `aicut.mov`／`kevintsai1202/ai-video-advisor`（`NO_LICENSE`）程式碼。依本庫需求自行設計問題、優先順序、文案與介面。只引用選型概念，沒有沿用原站權重、圖像或素材。

感謝 AI 極簡析的[實測整理](../../notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)與 Dean Lin 的[剪輯工作區案例](../../notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md)。工具各自適用原授權，包含 [HyperFrames](https://github.com/heygen-com/hyperframes)（Apache-2.0）、[Remotion](https://www.remotion.dev/license)（依使用情境）、[auto-edit-workspace](https://github.com/dean9703111/auto-edit-workspace)（程式 MIT、模板與圖庫 CC BY 4.0，示範素材另有限制）及 [FFmpeg](https://ffmpeg.org/legal.html)（依建置選項）。本頁沒有打包這些工具。

在倉庫根目錄執行 `node --test tests/video_advisor.test.cjs` 檢查規則。安裝 Python Playwright 與 Chromium 後，在 PowerShell 設定 `$env:AI_INBOX_BROWSER_TESTS = "1"`，再執行 `python -m unittest discover -s tests -p test_video_advisor.py` 檢查離線頁面。

以下指令在四種視窗點選動態圖卡，檢查表單的位置和尺寸。兩次量測相隔至少 250 毫秒，預設容許差異為 0px。這項檢查只比較切換前後，無法偵測期間發生又復原的位移。僅在可信測試頁指定 `--click`，避免誤觸送出或刪除。

```powershell
python tools/verify_visual_qa.py assets/ai-video-workflow-advisor/index.html --click 'label:has(input[value=motion])' --stable '#settings' --out-dir (Join-Path $env:TEMP 'video-advisor-qa')
```
