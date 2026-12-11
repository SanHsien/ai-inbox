# AI 效能 Ratchet 規格：門檻只降不升

2026-12-11；T-20261206-02。此文件是本庫設計規格，不修改業務程式／CI、不部署、不量測使用者資料。方法依據 [Anthropic 工程文章](https://claude.dev/blog/how-we-made-claude-ai-faster/)；官方的改善與案例為內部自述，不能外推成本或保證同樣加速。

## 1. 指標先證明有用

```text
固定場景與環境 -> 量代理計數＋wall-clock -> 人工確認相關性
 +-- 不穩定／與延遲無關 -> 汰除，不進 CI
 +-- 有關且可重現 -> 基準上限 -> PR 不得上修 -> 改善後受控下調
                                               +-- 體感變差 -> 關 flag／回滾
```

| 路徑 | 候選代理指標 | 採用條件與限制 |
| --- | --- | --- |
| CLI／純 JS | 可重現指令數、V8 coverage 呼叫數、啟動次數 | 固定 Node/V8、平台、輸入與 warmup；不能把執行 coverage 當完整 CPU 指令數 |
| Python 熱路徑 | 熱函式呼叫、配置次數／bytes、子程序啟動數 | 固定 Python／依賴；配置減少未必降低等待時間，先驗證 |
| React | 每次互動 render／commit 次數 | 區分 render 與 commit，固定模式，StrictMode 重複行為不可混比 |
| DOM／style | mutations、layout／style recalc 計數 | 固定互動與資料量，禁止刪功能降低計數；CSS selector 成本另觀察 |
| Browser／Electron | DevTools beginFrame 固定120Hz（每幀約8.33ms） | 固定虛擬時間、frame 數、環境；不假設所有 headful 平台支援，不以 Windows 未測功能作已驗證指標 |
| 位移 | PerformanceObserver 原始 layout-shift 的 sources、區域、phase、hadRecentInput | 另外追互動後位移，不只看 CLS；收集受控選擇器，不送出私人文字 |

本庫採用規則：先做一組有意義的 before／after 變化、記代理值及實際延遲，在相同條件多次確認方向；若資料不足或 count 降而延遲／正確性變差，拒收。wall-clock 留作分析與真實體驗監測，不因單次 noisy 毫秒直接阻擋 PR；確定性計數若本身抖動也須淘汰。

## 2. Baseline JSON 契約

以下是假資料範例，數字不是已量測的正式門檻。baseline 放在各產品自己的受版控檔案，不能把本例直接套到產品。

```json
{
  "schema_version": 1,
  "environment": "node-pinned-linux-x64-fixture-v1",
  "metrics": {
    "startup.process_count": {"unit": "count", "ceiling": 3},
    "typing.react_commits": {"unit": "count", "ceiling": 2},
    "sidebar.post_typeable_shifts": {"unit": "count", "ceiling": 0}
  }
}
```

量測 JSON 使用同 schema_version、environment，以及相同 key 的 metrics；每筆含 unit／value。CI 讀取目標分支可信 baseline B，不允許只拿 PR 自改的 B' 判斷。

- schema、環境、key 集與 unit 必須相同；少一項、新增未審指標、改名、改單位、非有限數字、負值、布林或缺輸出全部失敗，不當成0。
- count 僅接受非負整數；bytes 同樣要求整數。未完成、timeout 與收集錯誤回 incomplete，禁止算通過。
- 每項實測 M 必須 <= B；候選 baseline B' 每項也必須 <= B，且 M <= B'。PR 不能藉刪指標、調高上限或改環境放行。
- 普通程式 PR 只驗證，不寫 baseline。獨立受控 ratchet 更新在正確性與體感驗收後，以 min(B,M) 下調；有變動就留證據與審查，無變動不產生噪音 commit。
- 環境升級需另立版本、並跑舊新對照，由人批准新基準；不可靜默重設。合理功能增長需另開基準變更流程，不能由一般 PR 自行上修。

| 契約案例（假資料） | 預期 |
| --- | --- |
| B=3、M=3、B'=3 | pass，不更新 |
| B=3、M=2、B'=2 | pass，可提出下調 |
| B=3、M=4 | fail，效能回歸 |
| B=3、M=2、B'=4 | fail，禁止上修 |
| 少key／NaN／true／環境不符 | fail，證據無效 |
| 收集 timeout | incomplete，不能合併當綠燈 |

本機可重現步驟：在同一固定 runtime／fixture 啟動全新程序，執行相同互動直到明確結束標記，輸出 counts.json；驗證 key／unit／環境，再逐項與目標分支 baseline 比較。保留 command、exit code、runtime、fixture digest、原始 JSON、超時與重複性結果。此任務只定規格，未對產品執行以上測量，也未新增關鍵字型裁判。

## 3. 人類保護與停止條件

每次只改一個可說明的熱點，小 PR 配 feature flag，指定 owner、到期日與移除條件。先驗正確性、再看代理數、再看真實體驗；輸入掉字、亂序、位移、p95 惡化或無法回滾就關 flag 停止。背景工作／預載不得把成本藏到另一階段。

靜態殼與 React 交接：沿用14組視窗尺寸檢查對齊（建議每組 <=1px），交接期間連續擊鍵必須不掉字、不重複、不亂序；固定資料、輸入事件與 focus，另測 resize、捲動與慢網路。14組實際寬高需由產品版控列明，本規格不假造已存在測試。

維護成本止損：若為省2ms新增900行或額外建置層，須提出受影響人次、累積收益、維護／故障成本與可回退性；收益不及複雜度就駁回。這是審查示例，不是機械的900行上限。flag 清單每輪對帳，結案移除已選路線，避免長期雙路徑。

## 4. 前端／V8 踩坑防線

| 文章案例（官方自述） | 本庫防線與驗收 |
| --- | --- |
| 非 Latin-1 字串觸發 V8 雙位元組正則慢路徑 | fixture 同時含 ASCII／中文／emoji／長字串，固定 V8 比較；不可假設所有 Unicode 都是同一成本，不以刪除中文字元最佳化 |
| CLS 約0.008 仍有可感知跳動 | 記原始 layout-shift 區域／時序與互動旗標；可輸入後應穩定，不以總 CLS 小於0.1 當沒問題 |
| 56px 瀏覽器外框造成 prerender 幾何變化 | 區分外框與 content viewport，加入有外框實機／headful 驗收；headless 不足證明無此問題 |
| Feature flag 殘債 | owner／期限／回滾與清除 PR，禁止完成後留近似重複實作 |

文章所述數值是案例，不是每個 repo 的門檻。本次只核對官方文字，沒有在 Windows 重現 V8／CLS／prerender 問題；產品導入仍須以上述固定輸入驗證正相關與功能保護。
