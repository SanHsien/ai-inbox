---
id: "2026-12-05-cxuanai-wrong-nebula-forma-rust-3d-eval"
title: "cxuanai《Forma 純 Rust 重寫無頭 Blender》事實查核與評估：Forma-Pipe 宣告式 3D 建模、與真 bpy 邊界及 GPL-3.0 注意事項"
source_url: "https://www.threads.com/@cxuanai/post/Dgj65aymLVa"
source_platform: "Threads / GitHub"
author: "cxuanai / wrong-nebula"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-forma3d"
revised_at: "2026-12-09"
status: done
cluster: 2
cluster_role: "Agent3D建模引擎"
short_title: "Forma純Rust3D評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 3
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@cxuanai/post/Dgj65aymLVa，計 70 讚、4 轉發、3,458 瀏覽；無獨立附圖）與全部 3 則串文回覆，並直連官方 GitHub 倉庫 wrong-nebula/forma（8,815 stars，GPL-3.0，README.md）完成一手事實與基準數據核對。"
tags:
  - 3d-modeling
  - rust
  - wasm
  - blender
  - mcp
  - cli
  - glb
---

# cxuanai《Forma 純 Rust 重寫無頭 Blender》事實查核與評估：Forma-Pipe 宣告式 3D 建模、與真 bpy 邊界及 GPL-3.0 注意事項

- **來源連結**：[cxuanai Threads 貼文（@cxuanai/post/Dgj65aymLVa）](https://www.threads.com/@cxuanai/post/Dgj65aymLVa)（短網址 `https://www.threads.com/share/BAXeSZhqtn`）
- **官方一手倉庫實查（`2026-12-05`；`2026-12-07` 改名追蹤更新）**：
  - GitHub 倉庫：[`wrong-nebula/sculta`](https://github.com/wrong-nebula/sculta)（原 `wrong-nebula/forma`，於 `2026-12-07` 全面改名 **Sculta**；`2026-12-05` 快照 `8,815` stars、`714` forks、**`GPL-3.0-or-later` 授權**、建立於 `2026-12-02`）
  - 執行方式：原生 Rust 二進位（`~1.7–1.8 MB`）、跨平台 npm WASM CLI（`npx -y sculta-3d`、`~0.8–0.99 MB`；舊包 `forma-3d` 已標記 `deprecated: Renamed to sculta-3d`）、MCP Server（僅 4 個工具、`900` tokens schema）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md`](./2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md)（`bpy` 灰盒運鏡影片路線）
  - [`notes/2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md`](./2026-11-28-aiposthub-claude-four-animation-frameworks-eval.md)（Blender `bpy` 動畫與渲染框架對比）
  - [`notes/2026-10-18-cli-anything-agent-native-computer-use.md`](./2026-10-18-cli-anything-agent-native-computer-use.md)（`CLI-Anything` 呼叫真實 Blender 路線）

---

## 0. 原始資料盤點（Threads 貼文、留言與 GitHub 一手倉庫）

- **貼文與留言（`3/3` 則回覆）**：貼文轉述 `wrong-nebula/forma` 的四項核心對比指標（體積縮 `530` 倍、速度提 `77～89` 倍、記憶體 `1/16～1/36`、Token 最高降至 `1/15.5`），並提到自帶 `SKILL.md`、支援 MCP 與 CLI；下方 3 則回覆僅為網友貼圖互動（無技術勘誤）。
- **GitHub 一手實查補充（貼文簡稱「重寫 Blender 核心建模引擎」需釐清邊界）**：
  - 官方 README 準確定位為「**headless Blender's 3D mesh modeling, boolean, and studio-preview workflow**」，並非完整的 Blender 替代品（核心引擎**無骨骼動畫、無 Cycles/EEVEE 光線追蹤渲染、無材質節點樹、無影片合成輸出**；同組織另列配套引擎 `BoneDry` 負責綁骨動畫、`Jolteon` 負責打光算圖）。
  - 核心能力亮點：(1) 宣告式管線語言（原 `Forma-Pipe`，改名後屬 Sculta 管線，`box | bevel | shell | cut` + 語義邊/面選擇器，避免 `bpy` 脆弱的整數頂點索引）；(2) 水密流形（watertight manifold）CSG 布林與 `sculta lint`（原 `forma lint`，幾何接觸圖檢查 `INTERSECTING` / `CONTACT` / `NEAR_GAP` / `DISJOINT`）；(3) 零 GPU 4 視圖 Studio PNG 與尺寸標註 SVG 藍圖；(4) 支援匯出 `.glb`、`.3mf`、`.stl`、`.obj`、`.step`（`12-05` 版為平面多面體，`12-06` 起新增 opt-in 解析 B-Rep STEP）、`.svg`、`.png`。
  - **授權提醒**：專案採 **`GPL-3.0-or-later`**（貼文未提）；依一般 GPL 實務解讀，作為獨立外部 CLI 呼叫通常無傳染風險，但若將其 Rust/WASM 程式碼直接嵌入閉源商業產品則有 GPL 授權義務。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`wrong-nebula` 開源團隊，社群帳號 `cxuanai` 轉介。
- **What**：專為 AI Agent 設計的輕量純 Rust／WASM 無頭 3D 多面體建模與驗證引擎 `Forma`（CLI + MCP + WASM）。
- **Why**：讓 Agent 寫傳統 `bpy` 腳本驅動 953 MB 的 Blender 做零件／結構建模時，面臨冷啟動慢、易因整數頂點索引選錯而爆掉、以及缺乏快速幾何良率檢查（非水密／穿模）與耗費大量 token 的問題。
- **How**：

```text
Agent 撰寫精簡宣告式建模腳本 (如 box | bevel | cut)
       │
       ├──▶ npx -y sculta-3d eval --strict --out model.glb --render quad.png --draw bp.svg
       │       ├── 水密 CSG 建模 + 確定性 sculta lint (穿模/間隙/壁厚檢查)
       │       ├── 零 GPU 產出 4 視圖 PNG (供多模態 Agent 視覺驗收)
       │       └── 匯出 GLB / STL / 3MF / SVG 藍圖
       └── 若需動畫運鏡或光線追蹤算圖 ──▶ 仍須交回真 Blender (bpy)
```

- **When & Where**：適合 AI 生成結構化 3D 模型、3D 列印件（`.3mf`/`.stl`）、機械零件／空間體塊草模與 Three.js/WebGL `.glb` 資產。
- **Key Metrics / Numbers**（來自官方 README 對照 Stock Headless Blender 5.3 `bpy`）：`8,815` stars；體積 `~1.7 MB` 原生 / `~0.8 MB` WASM（對比 `953 MB`，縮小 ~530×）；冷啟動 `15.3 ms` 8 模型組（對比 `1,306.8 ms`，快 ~77–89×）；12 模型總輸出 tokens `84,551`（對比 `294,661`，平均省 `3.49×`、單模型最高 `15.5×`）；記憶體 `~6–14 MB`（對比 `223 MB`）；MCP 4 工具僅 `900` tokens（上述為專案自測基準，跨複雜有機曲面場景不適用）。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 與本庫既有 Three.js／Blender 路線（`2026-10-26-3d-model-anything`、`2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval`、`2026-11-28-aiposthub-claude-four-animation-frameworks-eval`）直接互補：

| 任務需求 | 建議引擎 | 理由 |
| :--- | :--- | :--- |
| 結構化零件／硬表面模型／3D 列印／`.glb` + 視覺多視圖驗收 | **`Sculta`（原 `Forma`，`npx -y sculta-3d`）** | 零安裝 WASM、極省 token、內建 `sculta lint` 防穿模與 4 視圖 PNG |
| 運鏡動畫、角色骨架、Cycles/EEVEE 算圖或灰盒影片參考 | **真 Blender (`bpy`)** | `Sculta` 核心引擎不支援動畫與進階著色器算圖 |

- **採納與安全邊界**：
  - 優先透過 `npx -y sculta-3d`（跨平台 WASM CLI；舊包 `forma-3d` 已棄用）在隔離暫存區驗證即可，不必預先編譯 Rust 或常駐掛載 MCP。
  - 注意 **`GPL-3.0-or-later`** 授權條款（僅作外部 CLI 呼叫產出 `.glb`/`.stl`/`.png` 資產，不內嵌原始碼至私有/閉源專案）。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-06`**｜**[優先級：低]** 在隔離暫存目錄實測 `npx -y sculta-3d`（原 `forma-3d`，WASM CLI）於 Windows 11 的 3D 建模、`.glb`／4 視圖 PNG／SVG 匯出與 `sculta lint` 檢驗，產出 `docs/sculta-rust-3d-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\sculta-rust-3d-eval.md`（收錄於集群 2；**僅於系統暫存目錄以 `npx -y sculta-3d` CLI 實測，不安裝全域 MCP Server，不內嵌 GPL-3.0-or-later 原始碼**）
  - **具體做法**：
    1. 於暫存目錄實跑官方範例與一個自訂多零件組裝案例（含 `--strict`、`--out .glb`、`--render .png`、`--draw .svg` 與 `inspect` / `sculta lint`），記錄 Windows 11 下 WASM 版實際冷啟動與耗時。
    2. 檢視產出的 4 視圖 PNG 與 `.glb` 在本機瀏覽器／Three.js 的相容性，並驗證 `sculta lint` 能否正確抓出故意製造的穿模（`INTERSECTING`）或懸空（`DISJOINT`）。
    3. 整理「`Sculta`（原 `Forma`） vs 真 `Blender (bpy)`」分工對照表與 `GPL-3.0-or-later` 合規注意至 `docs/sculta-rust-3d-eval.md`。
  - **驗收標準（DoD）**：`docs/sculta-rust-3d-eval.md` 建立完成，內含 Windows 11 實測指令輸出、4 視圖與 `sculta lint` 驗證結果及路線分工表，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/sculta-rust-3d-eval.md；依任務信改為唯讀檢閱；未跑 npx／匯出／lint／四視圖／Three.js；授權全文未逐行覆核；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md
