# x-post-reader：FxEmbed 唯讀評估

2026-12-11；T-20261205-04。未實測，僅唯讀檢閱；未下載執行第三方腳本、未讀 Cookie、未修改全域 skill／MCP。

## 原始碼查核

已讀 [scripts/xpost.py](https://raw.githubusercontent.com/escape9th/x-post-reader/main/scripts/xpost.py)（main 為浮動來源，本次未取得固定 commit，採納前須釘選）。程式使用 Python 標準函式庫；stdout／stderr 嘗試設成 UTF-8，urllib 沿用系統／HTTP_PROXY／HTTPS_PROXY 設定，單請求 timeout 預設 30 秒。未見讀瀏覽器 Cookie 的程式；batch 模式會讀使用者指定檔案，不可推成完全不讀本機檔。

```text
tweet -> api.fxtwitter.com -> api.vxtwitter.com -> cdn.syndication.twimg.com
thread／replies／user -> api.fxtwitter.com/2 對應 endpoint
```

單篇貼文具三路 fallback；不能推論 thread／replies／user 也有相同備援。程式會印 cursor 提示，不能當成已抓完所有回覆。來源回傳空陣列不證明貼文不存在或沒有留言。

端點清單是程式所建構的初始請求網址，不是網路出口強制白名單：urllib 可能跟隨 redirect，系統 proxy 也可能改變路徑。正式採納需另外限制重導向與出口，公開資料仍受平台條款、刪文與隱私限制。

## 安檢與 Windows 11 清冊

安檢結果：未執行 SkillSpector／verify_agent_skill_pack_safety.py，因任務限制不可執行 worktree 外工具；無掃描結束碼，不宣稱整包安全。人工唯讀已核對 import、請求 URL、Cookie 與輸出分支；依賴、redirect、代理和實際資料完整度未實測。

以下是未執行的測試指令，僅供日後另獲授權且固定版安檢後使用；tweet URL 應選同一筆公開、可合法閱讀資料，不引入私人 Cookie。

```powershell
python scripts/xpost.py tweet <公開貼文URL>
python scripts/xpost.py replies <公開貼文URL> --count 20
python scripts/xpost.py thread <公開貼文URL>
python scripts/xpost.py user <公開帳號>
```

| 路線 | 成功需保留 | 本次結果／回退 |
| --- | --- | --- |
| tweet | tweet ID、來源標籤、正文與媒體欄位、耗時 | 未實測；三路均失敗轉公開閱讀 |
| thread／replies | 根貼文、作者續文、回覆分開計數；cursor 與缺頁標示 | 未實測；缺頁不稱全串，必要時使用者登入後公開 UI 取證 |
| user | 回傳欄位與查詢時間 | 未實測；不能用個人資料查詢代替貼文證據 |
| Windows UTF-8／代理 | 中文重新導向輸出與有無代理各一次、錯誤和延遲 | 未實測；不記代理機密、不自行改系統設定 |

## 選型結論

可列為 agent-reach 的免 Cookie 公開閱讀候選，尚不能正式取代。vxtwitter 是外部服務，穩定性未查證；無 SLA、限流與可見範圍需以實際回傳為準，不採用宣稱流量作保證。不執行 configure --from-browser、不啟用主帳號登入平台；也不把 agent-reach 仍有手動 twitter-cookies 路線誤稱成完全不支援 Cookie。

`公開 ID -> 最少一次查詢 -> 缺欄位／空值標記 -> 公開 UI 備援 -> 仍不可見即記未查證`。本次未呼叫鏡像 API，無延遲、成功率或完整度數據。
