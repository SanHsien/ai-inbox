# `open-slide`（`@open-slide/cli`）Windows 11 架構審查與簡報匯出路線評估

> **2026-12-27 已補測**。Windows 11 上的五頁中文範例通過離線網頁、可抽取文字的 PDF 和可編輯文字的 PPTX 檢查。需要在 PowerPoint 直接改圖表數據時，建議使用原生圖表路線。
>
> **定位**：收錄於知識圖譜集群 2，來源筆記 [`2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md`](../notes/2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md)（`T-20261205-01`）。
> 沿用 [Open Slide](https://github.com/open-slide/open-slide) 的 MIT 授權 CLI 與匯出工具，感謝維護團隊。本庫自行設計測試內容，未安裝全域技能或發佈網站。

## 1. 一手原始碼唯讀核對摘要（`open-slide/open-slide`）

- **專案資訊**：[`open-slide/open-slide`](https://github.com/open-slide/open-slide)（原 `1weiho/open-slide` 移轉，MIT 授權），`pnpm` + `Turbo` Monorepo，涵蓋 `packages/core`（`@open-slide/core@2.6.0`）、`packages/cli`（`@open-slide/cli@2.0.1`）、`apps/demo`、`apps/web` 與 `apps/desktop`。
- **核心技術棧**（核對自 `packages/core/package.json`）：React 19 + Vite 8 + Tailwind CSS v4 + `@babel/parser` / `@babel/types`（畫布操作雙向寫回 `.tsx`）+ `fflate`（ZIP/OOXML 封裝）+ `html-to-image`。
- **Windows 相容性修復紀錄（核對自 `packages/core/CHANGELOG.md`）**：
  - **PR #54**（`v1.0.6`）：修復 Windows 磁碟機路徑 `/@fs/` 正規化問題。
  - **PR #172**：修復 Inspect overlay 在 Windows 的路徑分隔符處理。
  - **PR #604**：修復 Windows command shims 尋找本機 agent CLI（`claude` / `codex`）的問題。

## 2. Windows 11 五頁中文實測

2026-12-27 使用 Windows 11（組建 26300）、Node.js 26.12.1 和 Chromium 159.0.8154.6。測試檔只含自製文字及 CSS 圖形，五頁依序是中英封面、三卡片、四列三欄表格、三條橫向長條和結尾。中文字型指定 Microsoft JhengHei。初版（2026-12-08，`f5d3959`）只檢閱原始碼，以下是補做的實測。

### 執行範圍

1. 檢閱 npm 發行包 [CLI 2.0.1](https://www.npmjs.com/package/@open-slide/cli/v/2.0.1) 和 [Core 2.6.0](https://www.npmjs.com/package/@open-slide/core/v/2.6.0)。在系統暫存目錄用固定版本 CLI 執行 `init fixture --no-install --no-git --use-npm`，用 Node 檔案權限限制範本複製範圍。將產出的檔案複製到獨立測試目錄，以 `npm install --save-exact @open-slide/core@2.6.0 --ignore-scripts` 裝入專案依賴，未執行安裝腳本或啟用套件技能。
2. 將自製五頁寫入 `slides/getting-started/index.tsx`。執行 `node node_modules/@open-slide/core/dist/cli/bin.js dev --host 127.0.0.1 --port <暫用連接埠> --no-skills-check`。首頁 HTTP 200，改掉封面標題再還原，兩次都看見更新且 `performance.timeOrigin` 不變，確認沒有重載整份文件。另執行同一支 `bin.js build`，退出碼 0。
3. 用 Playwright 點選 Download 下的三種匯出選項。PDF 會要求列印，測試程式在 `window.print` 觸發、五頁列印容器就緒後，由 Chromium `printToPDF` 依 CSS 頁面大小存檔。沒有操作 Windows 列印對話框。未開啟 Agent Panel，瀏覽器測試只允許本機資源。

| 輸出 | 驗證方式 | 觀察結果 |
| --- | --- | --- |
| HTML | 解壓 Download 產生的 ZIP（110,012 bytes），Chromium 離線開啟，逐頁按方向鍵 | 5 頁中文標題皆可見，表格保留 12 個 `td`。此結果只涵蓋隨包資源與本機字型 |
| PDF | PyMuPDF 檢查每頁的文字、圖片和繪圖物件 | 80,584 bytes，5 頁，每頁 1440 × 810 pt。五個中文標題均可抽取，含 Microsoft JhengHei 一般與粗體子集，各頁圖片數皆為 0，保留文字與向量圖形 |
| 可編輯 PPTX | python-pptx 1.0.2 與 OOXML 檢查 | 12,624 bytes，5 頁共 38 個非空文字方塊。字型指定 Microsoft JhengHei，表格內容、45%／70%／90% 皆可抽取。原生表格 0、原生圖表 0、內嵌媒體 0，表格和長條以文字及形狀組成 |

三種格式均查核了測試內容及本機路徑。未用 PowerPoint 桌面版逐頁比對換行、動畫或缺字型時的替代效果。外部字型、影片、濾鏡和其他裝置的結果仍待實測。測試專案與匯出檔留在隔離目錄，未加入本庫。
## 3. 三條簡報路線的取捨

另兩條路線的結果出自[先前的五頁簡報實測](claude-artifact-slides-export-test.md)。各次測試使用相近的頁型，檔案大小不宜作為壓縮效率排名。

| 需求 | Claude Artifact Slides | pptxgenjs | Open Slide |
| --- | --- | --- | --- |
| 可用環境 | 使用雲端服務 | 可在本機產生 PowerPoint 文件 | 本機建立 React 專案，這次的網頁匯出可離線閱讀 |
| PDF | 整頁點陣圖及隱形文字層 | 另由簡報軟體轉存 | 本次文字可抽取，長條保留為向量圖形 |
| PowerPoint | 原生文字框和表格，圖表轉為 PNG | 原生文字框、表格及具資料的圖表 | 文字可編輯，這次未產生原生表格或資料圖表 |

要離線傳閱網頁或保留 React 原始碼，可選 Open Slide。接收方要改表格結構或重算圖表時，選 pptxgenjs。適合交由雲端處理、主要以 PDF 發送的內容，可用 Claude Artifact Slides。

## 4. 匯出機制與版本限制

固定版本的 `export-html.ts` 會收集樣式與資源，必要時打包 ZIP。`export-pdf.ts` 透過 `os-print-root` 建立列印版面，可能移除陰影等效果。`export-pptx.ts` 提供可編輯與整頁圖片兩條路徑，本次選用前者。`pptx/fonts.ts` 將 CSS 字型清單解析為單一字型名稱。交付給其他電腦前仍應確認字型與版面。
