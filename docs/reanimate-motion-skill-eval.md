# reanimate：短動效唯讀評估

2026-12-11；T-20261205-14。未實測，僅唯讀檢閱；未安裝 Bun／ffmpeg／Chromium，未啟用第三方 skill，未截圖或錄影。

## 一手查核與 Windows 邊界

[README](https://raw.githubusercontent.com/NiazMorshed2007/reanimate/main/README.md) 明示 Bun 1.1+、macOS／Linux，Windows 未測；首跑下載靜態 ffmpeg 到 skill 目錄、Chromium 到 Playwright 一般快取。無 API key 不等於無外連。[SKILL.md](https://raw.githubusercontent.com/NiazMorshed2007/reanimate/main/skills/reanimate/SKILL.md) 的 setup 明寫 bash scripts/setup.sh，不能因 Bun 支援 Windows 就宣稱原流程可直接用 PowerShell。

| 檢核面 | 唯讀發現／待補 |
| --- | --- |
| POSIX shell | 已讀 [setup.sh](https://raw.githubusercontent.com/NiazMorshed2007/reanimate/main/skills/reanimate/scripts/setup.sh)：使用 set -euo pipefail、BASH_SOURCE、command -v、head -1；PowerShell 不能直接執行，不推導可用 WSL 就算 Windows 原生通過 |
| 路徑與 symlink | setup 硬編 node_modules/ffmpeg-static/ffmpeg 並檢查 -x，未處理 Windows .exe 名稱；空白、磁碟代號、symlink 與 cleanup 尚未實測 |
| 二進位下載來源 | setup 使用 bun install 與 bunx playwright install chromium；實際轉接下載 host、鎖定版本、digest 與套件安裝腳本未查證 |
| 網路外傳 | 未覆核所有腳本及依賴，不能宣稱無未知外傳 |
| Windows 執行 | 未執行 Bun、錄製或比較，無成功率／速度數據 |

安檢結果：SkillSpector 與 verify_agent_skill_pack_safety.py 均未執行，因本次不能讀／執行 worktree 外工具。無掃描結束碼，不標通過；本次只有 README／SKILL.md／setup.sh 人工唯讀，採納前須固定 SHA、全包雙重掃描及人工覆核下載鏈。

## 2–3 秒 Frame-Diff 規格（本庫自訂）

2–3 秒是本庫保守成本上限，不是上游限制。上游示例有12秒與25秒，不代表本次有同等成本預算。單次只選一個有權使用的元件、同 viewport／DPR／fps／裁切／觸發／字型，參考與重建都使用相同時間軸與 seed。

```text
權利與隱私檢查 -> 選2–3秒單元件 -> 固定錄製條件
 -> 參考／重建各錄一次 -> frame diff＋位移／時間差
 -> 只修最大差異 -> 有限複核 -> 報告殘差並停止
```

建議預算：先10fps，僅必要才30fps；一次讀一張聯絡表與最差幀，機器比較可涵蓋全幀，不把所有圖塞進模型。最多2次修正，總上限3輪；這是本庫更緊的成本規範，上游通常2–5輪、5輪仍不過就報殘差。保留每輪數字，不降低門檻換綠燈。時間誤差、位移與像素 mismatch 各列，不能用單一平均掩蓋尖峰；門檻依功能需求事先設定。

## Remotion／UI 整合（本庫構想）

上游沿用 CSS／Framer Motion／GSAP／three.js，不直接輸出 Remotion。若自行借鏡，Remotion 必須以 frame/fps 對齊同一時間軸、固定字型／隨機源，再用相同裁切比對 render；UI 視覺回歸則固定輸入事件與載入完成條件。兩者都須測 reduced motion、鍵盤／焦點與互動是否仍有效，不能僅靠像素差判定功能正確。本次未整合、未驗證。

MIT 僅涵蓋工具本身，不授權複製第三方商用動畫、字型、影片、貼圖或品牌素材。只用自有或明確授權參考；不下載受保護 shader／模型再公開散布。未獲權利或隱私許可就停在文字設計。未取圖，故無截圖隱私掃描證據；未來擷取本機畫面必須先依專案規則檢查。
