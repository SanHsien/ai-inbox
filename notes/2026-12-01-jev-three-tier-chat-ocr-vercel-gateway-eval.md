---
id: "2026-12-01-jev-three-tier-chat-ocr-vercel-gateway-eval"
title: "截圖評估：三段式對話輔助架構（Jev 判斷＋Gemini 2.5 Flash 回覆／OCR 兜底）與 Vercel AI Gateway Free Tier HTTP 400 限制"
source_url: "https://github.com/SanHsien/ai-inbox"
source_platform: "使用者直接提供截圖"
author: "SanHsien（截圖提供）"
analyzed_at: "2026-12-01"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-04"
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
- **當前狀態**：`⚪ 已封存 (Archived)`（衍生任務已併入 `T-20261122-05`）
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
   - `會話白名單 (每行一個關鍵詞，空=所有會話)`：截圖中為空值（表示當前尚未設定關鍵詞過濾，對所有會話生效；尚無過濾效果）。
   - `對方發訊息時自動分析`：截圖當下設定為 `關`（UI 說明稱「先由判斷（免費）決定要不要分析」以省 token；惟此「免費」說法在 Vercel AI Gateway 實測未成立，且截圖僅反映當下設定狀態，不證明出廠預設值）。
   - `閱讀不到正文時用 OCR 兜底`：截圖當下為 `開`（UI 說明註記截圖不存檔，實際行為未查證程式碼）；`OCR 模式自動分析`：截圖當下為 `關`。
   - `紀錄聊天歷史 (只存本機，用於接續上下文)`：截圖當下為 `開`（UI 說明寫明只存本機 SQLite 並定時清除、不存圖片，均屬設定頁宣告，實際寫入與清除實作未查證）；`注入最近歷史條數 (0-100)`：`30`。

---

## 1. 架構評估與問題診斷

```text
[建議設計架構（App 實際實作路由尚待原始碼或執行紀錄核對）]
[訊息進入]
   ├── 無障礙元件可讀 ──▶ 純文字結構化 (from-me / from-other) ──┐
   └── 無障礙元件不可讀 ─▶ OCR 兜底 (UI 宣稱不存檔, gemini-2.5-flash) ─┼─▶ Jev 判斷是否需分析
                                                                       │ (截圖顯示 Vercel Free Tier 回應 HTTP 400)
                                                                       ▼
                                                            回覆生成 (gemini-2.5-flash + 30 條歷史設定)
```

- **立即問題診斷（Vercel AI Gateway Free Tier 阻擋 `typesafe-ai/jev`）**：依使用者提供截圖轉述之測試結果，`https://ai-gateway.vercel.sh/v1` 上的 `google/gemini-2.5-flash` 測試回報通過（`1448ms` / `1347ms`），而 `https://ai-gateway.vercel.sh/typesafe` 的 `typesafe-ai/jev` 回報 `HTTP 400` 拒絕免費層級存取（以上僅為截圖轉述結果、尚未獨立驗證，亦無請求紀錄可證明三組測試共用同一把 API 金鑰）。依 [Vercel AI Gateway 定價](https://vercel.com/docs/ai-gateway/pricing)，可評估的解法包括：**保留 Vercel 並購買 Gateway credits**，或改評估 `TypeSafe 直連`、`OpenRouter` 或本機 `/v1/systemone` 相容端點（如 `JustVugg/colibri`）；注意 [TypeSafe 官方定價](https://docs.typesafe.ai/models)（依輸入 token 計費）與 [OpenRouter Jev 說明](https://openrouter.ai/blog/insights/what-is-jev/) 亦存在計費或試用額度限制，不可統稱為免費，須分開評估**付費 API、試用額度與本機運算成本**，且 UI 提示文字不應將外部閘道判斷標示為必然免費。
- **可參考的三項介面設定意圖（均依設定頁 UI 文字整理，實際程式碼實作／預設值／清除行為均未查證）**：
  1. **無障礙讀取優先、OCR 僅作兜底**：設定意圖為優先抽純文字，僅在無法讀取元件時才截圖送 VLM（設定頁宣稱不存檔）。
  2. **本機記憶與影像分離宣稱**：設定頁宣稱聊天歷史只寫本機 SQLite、定時清除、限制注入最近 30 條且不存圖片（實際實作未查證）。
  3. **手動觸發與會話白名單欄位**：截圖當下自動分析開關皆設為 `關`（是否為出廠預設未確認），且會話白名單欄位目前為空值（尚未設定關鍵詞限制，須另填寫才會生效）。
- **本機落地時的隱私補齊**：若於本機環境（Windows 11）實作類似 OCR 兜底流程，在把任何畫面截圖送往雲端 VLM（如 `gemini-2.5-flash`）前，必須先通過全域規範規定的 `screen_privacy.py` 視窗與文字隱私閘門，避免密碼管理器或敏感視窗被送出。

---

## 2. 行動清單（Action Items）

- [ ] **`T-20261201-03`**｜**[優先級：低]** 將三段式對話輔助建議架構（無障礙抽出／必要時 OCR 兜底 → Jev 門檻判斷 → 回覆生成）與 Vercel AI Gateway Free Tier `HTTP 400` 截圖診斷補入 `docs/system-one-decision-model-landscape.md`
  - **狀態**：⚪ 不做（已併入 `T-20261122-05` 統一更新 `docs/system-one-decision-model-landscape.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\system-one-decision-model-landscape.md`
  - **執行步驟**：
    1. 在 `docs/system-one-decision-model-landscape.md` 補充截圖呈現之三段式對話輔助建議架構：**`無障礙文字抽出（不可讀時 OCR 兜底）→ Jev 門檻判斷 → 回覆生成`**（明註 App 實際執行路由與本機 SQLite 定時清除／不存圖行為尚待原始碼或執行紀錄核對），並記錄會話白名單與手動分析開關之隱私與耗額設計意圖。
    2. 記錄 `https://ai-gateway.vercel.sh/typesafe`（`typesafe-ai/jev`）於截圖中回報 Free tier `HTTP 400` 之限制，標明不可假設經由第三方閘道之 Jev 呼叫必為免費；並列「保留 Vercel 購買 credits」、「`TypeSafe 直連`／`OpenRouter`（分開標註計費與試用額度）」與「本機 `Colibri` 推論成本」備選方案，同時附註本機 OCR 送雲前須過 `screen_privacy.py` 檢查。
    3. 引用非 legacy 筆記時須使用反引號路徑，並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：更新 `docs/system-one-decision-model-landscape.md`，納入「無障礙抽出／OCR 兜底 → Jev 判斷 → 回覆生成」建議架構（標明未核對 App 實作）與 Vercel AI Gateway Free Tier 限制及計費備選註記，且 `python tools/verify_inbox.py` 驗證通過。
