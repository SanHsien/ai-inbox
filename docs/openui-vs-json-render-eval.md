# OpenUI Lang 與 json-render：唯讀選型

2026-12-11；T-20261205-05。依任務信改為唯讀檢閱，未實測、未安裝套件、未呼叫付費模型、未接 observability-cloud。下列 token 數為官方已存樣本的自測報告，不冒稱本機實測。

## 格式差異與三個對照場景

[OpenUI benchmark](https://raw.githubusercontent.com/thesysdev/openui/main/benchmarks/README.md) 的方法是先生成 OpenUI Lang，再解析成共同 AST，投影成 RFC 6902 JSONL 等格式；使用 tiktoken 的 gpt-5 encoder。不是讓兩個框架各自生成再比真實產品延遲；60 token/s 的耗時是估算。

| 場景（官方已存樣本） | JSON-Render JSONL tokens | OpenUI Lang tokens | 官方差異 | 本次自訂場景字元／token |
| --- | ---: | ---: | ---: | --- |
| dashboard（對應統計卡片＋圖表） | 2247 | 1226 | -45.4% | 未實測 |
| simple-table（最接近比較表，但不等於自訂多欄比較需求） | 340 | 148 | -56.5% | 未實測 |
| contact-form（輸入表單） | 893 | 294 | -67.1% | 未實測 |

七場景加總 10180 → 4800，-52.8%，個別 -45.4% 至 -67.1%。不能把最好案例寫成普遍節省；只量輸出格式，不代表整輪系統提示、輸入、推理與失敗重試的總成本。以上是官方數據重述，本次沒有獨立重算。

真實自訂對照待驗收：固定同一 catalog、欄位、資料、元件樹與動作；保存三組雙格式原文、UTF-8 bytes、Unicode 字元數、encoder 名稱／版本及 token 數，分清 minified JSON spec 與串流 JSONL。公式為 (OpenUI - JSON) / JSON，分母為零要拒絕，不用字元除以4猜 token；先比語意相等，再比數量。

## 能力與嵌入

[OpenUI README](https://raw.githubusercontent.com/thesysdev/openui/main/README.md) 列出 browser-bundle，含 renderer、UI、React、styles 的 script／stylesheet，適合 CDN／iframe／no-build。這不等於完全離線單一 HTML：離線需固定並安檢所有資產，檢查字型、圖示、網路載入與版本；本次未讀到該套件 README、未打包或測 CSP。

[json-render README](https://raw.githubusercontent.com/vercel-labs/json-render/main/README.md) 有 catalog／schema、prompt 與 SpecStream 串流；React renderer 需要 React 19／Zod 4。不能把 Zod、提示產生或串流列為 OpenUI 獨有；主要差異是輸出語法與元件生態。

| 路線 | 本庫選型建議 | 邊界 |
| --- | --- | --- |
| 單檔 HTML Artifact | 一次性交付、離線展示、少量受控互動 | 維持現有 assets 規範，避免新增整套 renderer |
| json-render | 已有 JSON catalog／schema／前端整合 | 驗證 spec 與 action，外部 URL／資料仍須控管 |
| OpenUI | 大量串流 UI，緊湊輸出值得量測 | 先證明 catalog 覆蓋與整輪成本，再評估 bundle |

```text
一次性離線展示 -> 單檔 HTML
持續生成互動 UI -> 現有 JSON catalog? -> 是：json-render
                                      -> 否：對照 OpenUI 總成本與能力
```

安全要求（本庫設計）：只允許受控元件與 props；禁任意 HTML／eval／模型提供的 JS；URL 協定和 action 需伺服器白名單與授權。iframe 採獨立 origin 與最小 sandbox，不同時放寬同源及執行權；postMessage 驗 origin、source、資料格式。CSP 明列 script/style/connect/frame 來源，不為方便加 unsafe-eval；串流半成品與 XSS payload 另測。元件 catalog 不會自動消除實作中的 XSS。

未測：三個自訂場景的字元與 token、離線 bundle、iframe／CSP／XSS，以及實際生成延遲。後續若做，需另獲授權且先安檢，不執行上游生成腳本來補假證據。
