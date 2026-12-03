---
id: "2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval"
title: "截圖評估：三段式對話輔助架構（Jev 判斷＋Gemini 2.5 Flash 回覆／OCR 兜底）與 Vercel AI Gateway Free Tier HTTP 400 限制"
source_url: "https://github.com/SanHsien/ai-inbox"
source_platform: "使用者直接提供截圖"
author: "SanHsien（截圖提供）"
analyzed_at: "2026-12-01"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-01"
source_review: unavailable
source_reviewed_at: "2026-12-01"
source_images: 1
source_replies: 0
source_review_note: "使用者於對話直接上傳 1 張 App 設定頁長截圖（無來源網頁 URL 或公開倉庫連結，已完整判讀圖內所有欄位與測試結果）。"
status: archived
cluster: 3
cluster_role: "Jev三段式路由"
short_title: "Jev三段對話與Vercel限制"
tags:
  - jev
  - system-one
  - vercel-ai-gateway
  - ocr-fallback
  - gemini-2-5-flash
  - privacy
---

# 截圖評估：三段式對話輔助架構（Jev 判斷＋Gemini 2.5 Flash 回覆／OCR 兜底）與 Vercel AI Gateway Free Tier HTTP 400 限制

- **來源**：使用者直接提供 1 張設定頁長截圖（無外部來源網址或公開倉庫連結）
- **分析日期**：`2026-12-01`
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)（Jev 生態、System One 原語與路由模式）
  - [`notes/2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md`](./2026-11-08-justvugg-colibri-hierarchical-moe-inference-engine.md)（Jev API `/v1/systemone` 相容本機零成本端點 Colibri）
  - [`docs/system-one-decision-model-landscape.md`](../docs/system-one-decision-model-landscape.md)（System One 決策模型技術全景）

---

## 0. 原始資料盤點（截圖欄位與實測輸出）

截圖呈現一套即時通訊輔助 App 的「設定」頁，將模型介面拆為三組獨立接口，並附帶隱私／成本開關：

1. **判斷接口（Jev）**：
   - 支援供應商選項：`OpenRouter`（提示使用 `/clone/decisions`）、`TypeSafe 直連`、`Vercel`（目前選中）及說明提及的 `OpenCode Zen`（三者提示使用 `/v1/systemone`）與 `自定義`。
   - 當前設定：Base URL `https://ai-gateway.vercel.sh/typesafe`、模型 `typesafe-ai/jev`。
   - **測試結果**：`失敗（503ms）：判斷接口 HTTP 400: {"error":{"message":"Free tier users do not have access to this model. Upgrade to paid credits at https://vercel.com/d?t..."}}`。
2. **回覆接口**：
   - 支援 `OpenRouter`、`Vercel`（目前選中）、`自定義`。
   - 當前設定：Base URL `https://ai-gateway.vercel.sh/v1`、模型 `google/gemini-2.5-flash`。
   - **測試結果**：`成功 1448ms · 範例：收到`。
3. **視覺接口（OCR 用，可先不填）**：
   - 定位：僅在無障礙讀取不到控制元件的 App 才改走截圖辨識（可選填）。
   - 當前設定：Base URL `https://ai-gateway.vercel.sh/v1`、模型 `google/gemini-2.5-flash`。
   - **測試結果**：`成功 1347ms · 範例：白色`。
4. **分析與隱私／成本控制設定**：
   - `關係描述 (給 Jev 判斷用)`：`對方可能是我親戚、朋友、同事；from-me 是我發的，from-other 是對方發的`。
   - `會話白名單 (每行一個關鍵詞，空=所有會話)`：空值。
   - `對方發訊息時自動分析`：`關`（說明稱「先由判斷（免費）決定要不要分析」以省 token；註：此「免費」說法在 Vercel AI Gateway 實測未成立，見第 1 節）。
   - `閱讀不到正文時用 OCR 兜底`：`開`（說明註記截圖**不存檔**）；`OCR 模式自動分析`：`關`。
   - `紀錄聊天歷史 (只存本機，用於接續上下文)`：`開`（只存本機 SQLite 並定時清除，不存圖片）；`注入最近歷史條數 (0-100)`：`30`。

---

## 1. 架構評估與問題診斷

```text
[訊息進入]
   ├── 無障礙元件可讀 ──▶ 純文字結構化 (from-me / from-other) ──┐
   └── 無障礙元件不可讀 ─▶ OCR 兜底 (不存檔, gemini-2.5-flash) ───┼─▶ Jev 判斷是否需分析
                                                                       │ (Vercel Free Tier 阻擋 HTTP 400)
                                                                       ▼
                                                            回覆生成 (gemini-2.5-flash + 30 條本機歷史)
```

- **立即問題診斷（Vercel AI Gateway Free Tier 阻擋 `typesafe-ai/jev`）**：截圖證實同一把 Vercel AI Gateway 金鑰下，`google/gemini-2.5-flash` 可正常通過（`1448ms` / `1347ms`），但 `typesafe-ai/jev` 被回傳 `HTTP 400` 拒絕免費層級存取。若要維持低成本或免費運作，需改接 `TypeSafe 直連`、`OpenRouter` 或本機 `/v1/systemone` 相容端點（如 `JustVugg/colibri`），同時 UI 提示文字不應將外部閘道的判斷請求標示為必然「免費」。
- **可借鏡的三項工程設計**：
  1. **無障礙讀取優先、OCR 僅作兜底**：優先抽純文字，僅在無法讀取元件時才截圖送 VLM，且不落地存圖。
  2. **本機記憶與影像分離**：聊天歷史只寫本機 SQLite、定時清除、限制注入最近 30 條且不存圖片。
  3. **預設關閉自動分析＋會話白名單**：避免所有背景訊息無差別觸發雲端呼叫。
- **本機落地時的隱私補齊**：若於本機環境（Windows 11）實作類似 OCR 兜底流程，在把任何畫面截圖送往雲端 VLM（如 `gemini-2.5-flash`）前，必須先通過全域規範規定的 `screen_privacy.py` 視窗與文字隱私閘門，避免密碼管理器或敏感視窗被送出。

---

## 2. 行動清單（Action Items）

- [ ] **`T-20261201-03`**｜**[優先級：低]** 將三段式對話輔助架構（無障礙優先＋OCR 兜底不存圖＋Jev 門檻判斷）與 Vercel AI Gateway Free Tier `HTTP 400` 實測限制補入 `docs/system-one-decision-model-landscape.md`
  - **狀態**：⚪ 不做（筆記本身已完整記錄截圖診斷，不需為單張截圖另開文件更新任務（相關全景已由 T-20261122-05 覆蓋））
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\system-one-decision-model-landscape.md`
  - **執行步驟**：
    1. 在 `docs/system-one-decision-model-landscape.md` 補充「三段式對話輔助路由（`Jev 判斷 → 視覺 OCR 兜底 → 回覆生成`）」與「會話白名單＋本機 SQLite 定時清除（不存圖）」之低耗額與隱私邊界設計。
    2. 記錄 `https://ai-gateway.vercel.sh/typesafe`（`typesafe-ai/jev`）對 Free tier 回傳 `HTTP 400` 之實測限制，標明不可假設經由第三方閘道之 Jev 呼叫必為免費，需保留 `TypeSafe 直連` / `OpenRouter` / 本機 `Colibri` 備援路徑，並附註本機 OCR 送雲前須過 `screen_privacy.py` 檢查。
    3. 引用非 legacy 筆記時須使用反引號路徑，並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：更新 `docs/system-one-decision-model-landscape.md`，納入三段式對話輔助模式與 Vercel AI Gateway Free Tier 限制註記，且 `python tools/verify_inbox.py` 驗證通過。
