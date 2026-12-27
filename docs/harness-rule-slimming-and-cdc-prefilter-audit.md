# 多 Agent 規則與定時巡檢唯讀瘦身盤點（三分桶宣告式分類＋本機水位線預過濾提案）

- **對應任務**：`T-20261227-04`
- **盤點日期**：`2026-12-27`（全程**純唯讀審計**，未修改任何外部共用規則正本、Hook 或排程；報告已去敏化，不揭露私有路徑或憑證）
- **核心參考來源**：
  - [`notes/2026-12-19-dustin-gmat-harness-imperative-to-declarative-eval.md`](../notes/2026-12-19-dustin-gmat-harness-imperative-to-declarative-eval.md)（可逆性三分桶重構法與三行終態對齊）
  - [`notes/2026-12-25-imchars-seed-radar-cdc-polling-eval.md`](../notes/2026-12-25-imchars-seed-radar-cdc-polling-eval.md)（本機游標差集前置濾網，零 LLM 判斷無變更）
  - 收斂之 6 篇架構／規則瘦身封存筆記：
    1. [`notes/2026-11-29-ponytail-yagni-decision-order-eval.md`](../notes/2026-11-29-ponytail-yagni-decision-order-eval.md)（六步減法決策序與 YAGNI）
    2. [`notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md`](../notes/2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap.md)（避免無必要的多層編排泡沫）
    3. [`notes/2026-12-02-charliehills-claude-code-18-part-harness-eval.md`](../notes/2026-12-02-charliehills-claude-code-18-part-harness-eval.md)（過多 Hook 帶來延遲與誤攔風險）
    4. [`notes/2026-12-05-libknowsai-anthropic-8-agent-patterns-eval.md`](../notes/2026-12-05-libknowsai-anthropic-8-agent-patterns-eval.md)（Single-Loop 優先、固定流程 Hardcode 成腳本）
    5. [`notes/2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md`](../notes/2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval.md)（極簡 `AGENTS.md` 原則）
    6. [`notes/2026-12-08-woshipm-yian-graph-engineering-org-work-eval.md`](../notes/2026-12-08-woshipm-yian-graph-engineering-org-work-eval.md)（Org 組織邊界與 Work 執行圖分離）

---

## 1. 唯讀量測現況（`2026-12-27` 去敏彙總）

| 資產層級 | 檔案數 | 非空行數 | 條列數 | 字元量 | 觀察重點 |
| --- | :---: | :---: | :---: | :---: | --- |
| 共用核心必守規則（簡版注入各 Agent） | `1` | `33` | `31` | `3,137` | 已相對精簡，但內含多條可拆回「附錄／腳本」之工具指令細節 |
| 共用完整規則正本（含實例與理由） | `1` | `38` | `11` | `9,410` | 屬按需閱讀文件，結構良好，重點在避免把整份背景直接常駐塞進系統提示 |
| 本庫專案規則（`AGENTS.md`） | `1` | `64` | `22` | `4,086` | 規則聚焦契約與命令，屬健康規模 |
| 共用技能庫（`SKILL.md` 全體） | `25` | — | — | `128,048` | 前 5 大技能單檔介於 `8.2K–15.7K` 字元（佔總體 `44.3%`），最容易吃掉 Level 2 上下文 |

---

## 2. 三分桶分類盤點（「錯了收得回來嗎？」）

```text
既有規則／技能條文
  ├─ 桶 1：不可逆／安全紅線（約 30%）──▶ 原封保留硬閘門＋優先轉 Hook／驗證器（嚴禁放寬）
  ├─ 桶 2：可逆且確定性步驟（約 35%）──▶ 移出自然語言提示詞，改由單一確定性腳本執行
  └─ 桶 3：可逆且需彈性判斷（約 35%）──▶ 主檔改為「終態＋紅線＋驗收」宣告式，舊細節搬附錄
```

| 分桶 | 代表項目 | 具體瘦身動作（須維護者批准後分階段執行） | 風險與回滾 |
| --- | --- | --- | --- |
| **桶 1：不可逆硬閘門（不動搖）** | 禁推上游、禁洩金鑰／憑證、禁 `--dangerously-skip-permissions`、禁 force-push／`reset --hard`、截圖隱私審查、刪除／花錢須當次同意 | **原封保留並維持機械防線**；絕不因追求極簡而把安全紅線改成軟性提示 | 零放寬風險；既有測試與 Hook 繼續鎖死 |
| **桶 2：確定性步驟（腳本化）** | 索引重建＋契約驗證順序、多 repo 遠端／預設倉庫檢查、技能包裝前安全掃描指令串接、筆記 frontmatter 欄位查核 | 把「先跑 A、再跑 B、檢查輸出 C」的長段教學替換成單一入口指令（如 `dev_check.ps1`／`verify_inbox.py`），主規則僅留指令名稱與退出碼語意 | 可靠度上升、省提示詞字數；舊條文留 Git 歷史可即時還原 |
| **桶 3：彈性指引（宣告式＋附錄）** | 前 5 大超過 `8K` 字元之共用 `SKILL.md` 內含的長篇教學範例與反覆強調語句 | 將主 `SKILL.md` 壓縮至 `3K–4K` 字元（僅留觸發條件、終態契約、禁做紅線與驗收標準），詳細範例拆入同目錄 `references/` 按需讀取（對齊 `docs/agent-skills-curation-and-context-budget-spec.md`） | 採單一技能逐批重構並保留 `git tag` 還原點，確認任務品質無退步再推下一個 |

---

## 3. 本機水位線（CDC 思路）零 LLM 前置過濾提案

參考 `seed-radar` 的做法，先由本機腳本核對雜湊、時間戳、遠端提交及已排定的到期工作。**只有查驗完整、沒有差異且沒有到期項目，才能直接結束。** 這是巡檢提案，尚未變更排程或 Hook。

```text
逐項查驗
  +-- 讀取失敗或缺頁 -> 保留該項上次成功紀錄，回報失敗並安排重試
  +-- 有差異或已到期 -> 列出待處理項目，處理成功後才更新該項紀錄
  +-- 查驗成功且未到期、無差異 -> 略過該項
```

### 3 處具體候選與落地草圖

1. **候選 A：跨 repo 上游更新與依賴新鮮度巡檢**
   - **現況痛點**：定期喚醒 Agent 逐座檢查數十座 fork 的 upstream commit／PR／issue 與 manifest，大多數 repo 當週零異動卻消耗大量工具呼叫與上下文。
   - **前置濾網**　比對 `upstream_baseline.json` 的 SHA、PR、issue 水位與 GitHub API ETag。首次執行或基準遺失時完整盤點。有效的 `304` 只表示該次請求的內容沒有改變，仍要查其他分頁及到期的依賴檢查。若限流、逾時、權限不足或解析失敗，依 [GitHub REST API 官方建議](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api)處理，另列未查完的項目。即使 `changed_repos.json` 為空，也不能把查驗失敗當成無異動。
2. **候選 B：`ai-inbox` 外部連結與 `partial` 筆記補讀巡檢**
   - **現況痛點**：`notes/` 已達 `350` 篇，若由 Agent 逐篇讀取判斷哪些需要補查或重審，成本隨筆記數線性膨脹。
   - **前置濾網**　分開記錄筆記 `sha256`、來源讀取程度 `source_review`、最後成功檢查日與已排定的連結複查日。檔案異動或連結檢查到期時，先由腳本查連結。依[來源審查 SOP](source-review-sop.md)，`partial` 只在有新證據時補讀，例如原先失效的來源恢復可讀。任務狀態 `pending` 不代表來源未讀完，不能據此或僅因時間經過批次派審。
3. **候選 C：前 5 大高字數共用 `SKILL.md` 體積守門（機械檢查）**
   - **現況痛點**：技能持續疊加補丁容易無感膨脹至 `>10K` 字元。
   - **前置濾網**：在既有共用資產檢查腳本中加入字數警戒門檻（例如 `SKILL.md > 6,000` 字元印出 `WARN`，提示拆出 `references/`），不阻斷緊急修補但阻止無聲膨脹。

---

## 4. 分階段改造清單與審批邊界

1. **Phase 1（零風險，建議優先）**：只新增純腳本前置濾網與字數統計警告，**不刪任何既有規則或 Hook**。
2. **Phase 2（低風險，需維護者審閱 diff）**：挑選 1–2 支超過 `10K` 字元的共用 `SKILL.md` 拆出 `references/`，並記錄前後 Level 2 載入字元數差異。
3. **Phase 3（須明確批准）**：將共用規則中屬「桶 2 確定性步驟」的重複操作敘述改為指向腳本入口，保留「桶 1 不可逆硬閘門」一字不動。
