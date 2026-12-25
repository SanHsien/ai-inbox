---
id: "2026-12-25-lifehacker-julia-line-bp-bot-eval"
title: "Julia《自動血壓紀錄 LINE AI 機器人》案例評估：零元隱私選型核對、Gemma 4 thinking 吃光上限與不亂猜防呆"
source_url: "https://ai.lifehacker.tw/work/project-2f54842f-18e5-4e28-afb4-4cfb74c9c6be/"
source_urls:
  - "https://ai.lifehacker.tw/work/project-2f54842f-18e5-4e28-afb4-4cfb74c9c6be/"
  - "https://developers.cloudflare.com/workers-ai/platform/data-usage/"
  - "https://developers.cloudflare.com/workers-ai/platform/pricing/"
  - "https://developers.cloudflare.com/workers-ai/models/gemma-4-26b-a4b-it/"
  - "https://aistudio.google.com/docs/pricing"
source_platform: "ai.lifehacker.tw (超級 AI 個體)"
author: "Julia（小孟）"
analyzed_at: "2026-12-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-25"
source_images: 11
source_replies: 0
source_review_note: "2026-12-25 已完整讀取正文（發布日 2026-11-21）、11/11 張文章配圖，並直連查證 Cloudflare Workers AI（data-usage / pricing / gemma-4-26b-a4b-it）與 Google AI Studio pricing 官方條款及台灣 LINE OA／Notion API 免費額度規則；無公開原始碼倉庫，頁尾 GitHub 留言區未登入讀取。"
status: archived
cluster: 3
cluster_role: "零元隱私自動化"
short_title: "LINE血壓辨識零元隱私架構"
tags:
  - line-bot
  - cloudflare-workers-ai
  - gemma-4
  - notion-api
  - privacy
  - ai-agent-case
  - lifehacker-tw
---

# Julia《自動血壓紀錄 LINE AI 機器人》案例評估

- **來源連結**：[自動血壓紀錄：打造 LINE AI 機器人，每天提醒爸媽拍照（`ai.lifehacker.tw`）](https://ai.lifehacker.tw/work/project-2f54842f-18e5-4e28-afb4-4cfb74c9c6be/)（移除原網址之訂閱者追蹤參數 `ck_subscriber_id`）
- **發布平台 / 作者**：`ai.lifehacker.tw (超級 AI 個體)` / `Julia（小孟）`（發布日 `2026-11-21`）
- **分析日期**：`2026-12-25`
- **當前狀態**：`⚪ 已封存 (Archived)`（極具參考價值的家庭零元自動化與隱私條款查證案例；無開源倉庫可供審計，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-21-chiachengh-linebridge-4-ways-eval.md`](2026-12-21-chiachengh-linebridge-4-ways-eval.md)（LINE 官方 Messaging API 免費額度與非官方協定封號風險對照）

---

## 0. 原始資料盤點與官方條款核對

- **作者圖片（`11/11` 張文章配圖，不含頁尾推薦作品封面）**：
  - 圖 1–3：封面與爸媽早 8 點推送提醒＋拍照回覆實測截圖（敏感數字與機型已遮蔽）。
  - 圖 4：完整架構流程圖（LINE Webhook → Cloudflare Worker 簽章驗證 → 註冊確認 → Gemma 4 辨識 → 數字範圍檢查 → 寫入 Notion 或只存照片標「待人工」→ Reply 不嚇長輩）。
  - 圖 5–6：實測辨識 `128/80, 脈搏 66` 成功截圖，以及拍攝馬克杯防呆測試（僅回「收到照片了 ✅」，不亂填數字）。
  - 圖 7：Notion 血壓記錄表看板（`2026/10/24` 當日序號 `-1`）。
  - 圖 8–9：LINE Official Account 後台截圖，證實為「輕用量」方案；`2026/10/01–10/23` 總計 21 則訊息中，計費額度僅計 `Push 1 (Paid)`，`Reply 19` 與歡迎訊息不計額度。
  - 圖 10–11：未來規劃之週報／月報趨勢圖範例（參考 2022 台灣高血壓治療指引家庭血壓平均 `130/80`）。
- **官方條款一手查證（`2026-12-25`）**：
  - **Cloudflare Workers AI 隱私條款**：[`data-usage`](https://developers.cloudflare.com/workers-ai/platform/data-usage/) 明確載明 **`No training: Cloudflare does not use Customer Content processed by Workers AI to train AI models.`**，且標準推論請求採 **`Zero data retention`**（但若接入 R2/KV/D1/Vectorize 或開啟 AI Gateway 紀錄則例外）。
  - **Cloudflare Workers AI 免費額度**：[`pricing`](https://developers.cloudflare.com/workers-ai/platform/pricing/) 提供每日 **`10,000 Neurons` 免費額度**（超額才需升級 Workers Paid，`$0.011 / 1,000 Neurons`）。
  - **Gemma 4 模型規格**：[`@cf/google/gemma-4-26b-a4b-it`](https://developers.cloudflare.com/workers-ai/models/gemma-4-26b-a4b-it/) 具備 `Vision: Yes`、`Reasoning: Yes`、`Zero data retention: Yes`、`Context Window: 256,000 tokens`、參數含 **`chat_template_kwargs`**（與文章踩坑 #1 關閉 thinking 模式相符）；單價 `$0.10 / M input tokens`、`$0.30 / M output tokens`。
  - **Gemini API 免費層條款**：[`aistudio.google.com/docs/pricing`](https://aistudio.google.com/docs/pricing)（由 `ai.google.dev/gemini-api/docs/pricing` 轉址）確認免費層載明 **`used to improve our products`**（與作者因此排除 Gemini 免費版的決定一致；付費層或 EEA/UK/CH 除外）。
  - **台灣 LINE OA 輕用量免費額度**：月費 NT$0，每月 `200` 則免費主動推播（不可加購）；本案 2 位長輩 × 每日早 8 點 1 則 × 31 天 = `62` 則／月，低於上限，且被動 `Reply API` 不計額度。
  - **Notion API 檔案上傳上限**：官方規定免費工作區單檔上限 **`5 MiB`（`5,242,880 bytes`）**，且整間免費工作區檔案儲存池亦有限額（`512 MB` 左右），長期每日上傳高解析照片需留意容量或壓縮。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Julia（小孟，照護父母健康之非工程背景學員）＋ Claude Code 分身「蔡小孟」。
- **What**：「蔡家血壓小幫手」——LINE 官方帳號＋Cloudflare Worker＋Workers AI（Gemma 4 視覺辨識）＋Notion 資料庫。
- **Why**：先前直接給爸媽 Notion 頁面手動登記很快荒廢，改將長輩操作門檻降到「像傳長輩圖一樣拍照傳 LINE」，同時滿足 `0 元` 與 `健康照片不拿去訓練 AI` 兩個硬條件。
- **How**：
  ```text
  早 8 點 Cron Push ──▶ 爸媽拍照傳 LINE ──▶ Worker 驗證簽章 & 註冊身分
                                                │
                             Gemma 4 (關 thinking) 辨識高壓／低壓／脈搏
                                                │
                         ┌── 合理範圍通過 ──▶ Notion 寫入數字＋照片 ──▶ Reply 確認數字
                         └── 失敗／異常值 ──▶ 只存照片標「待人工」──▶ Reply「收到照片了」
  ```
- **開發期關鍵坑與治理**：
  1. **動工前先查條款與寫計畫書**：明確鎖死「免費＋不訓練」條件，先排除 Gemini 免費層。
  2. **金鑰不經過 AI**：所有 LINE / Notion / Cloudflare token 皆由作者本人填入 Secrets，AI 全程未接觸值。
  3. **Gemma 4 預設 thinking 模式導致 0/8**：初次測試 8 張全空白，因推理過程吃光 `max_tokens`；關閉 thinking 並拉高上限後變為 `8/8`（另加外地機型 1 張共 `9/9`）。
  4. **當日序號防撞**：同日多筆紀錄採「當天最大號 + 1」，刪除中間筆不撞號。
- **Key Metrics / Numbers**：實測 `9` 張血壓計照片全對（2 種機型）、1 張馬克杯正確退回「待人工」、端到端回覆約 `5` 秒、費用 `0` 元。

---

## 2. 啟發與適用性評估

- **值得採納的設計模式**：
  1. **先審隱私與免費條款再寫程式**：在涉及醫療／個資照片時，將「免費層資料是否用於模型訓練」當成硬閘門，與本機金鑰安全規範一致。
  2. **推理模型做 OCR／結構化萃取時的預設坑**：Gemma 4 等具內建 thinking 之視覺模型，若未透過 `chat_template_kwargs` 關閉思考或拉足 `max_tokens`，會出現輸出欄位全空的靜默失敗，未來串接同類 VLM 可直接列入檢查清單。
  3. **不確定即標「待人工」且訊息去恐慌化**：避免在健康情境中因 OCR 誤讀或幻覺嚇到長輩。
- **風險與長期維運盲點**：
  - 9 張樣本僅屬小規模概念驗證（POC），尚未涵蓋反光、斜拍、低電量液晶缺筆劃或血壓計歷史記憶畫面誤拍等邊界案例。
  - 若「待人工」目前尚未自動通知開發者（作者已列為待改進項），可能造成異常漏看。
  - 免費 Notion 工作區長期上傳照片存在儲存上限壓力，建議後續加圖檔壓縮或定期歸檔。

---

## 3. 歸檔決議

- **維持 `archived`**：完整示範了「零元＋隱私優先＋金鑰隔離＋安全降級」的個人 AI 自動化實務；本機無對應家庭醫療機器人專案，留作未來 VLM 與 LINE Messaging API 架構參照。
