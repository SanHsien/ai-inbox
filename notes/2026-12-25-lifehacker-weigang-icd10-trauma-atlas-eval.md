---
id: "2026-12-25-lifehacker-weigang-icd10-trauma-atlas-eval"
title: "偉剛《台灣 ICD-10 外傷代碼快查》案例評估：單檔離線人體圖、資料／規則／入口分離排查與不預選防呆設計"
source_url: "https://ai.lifehacker.tw/work/project-c518e0f1-3c44-4710-9952-17095dc31941/"
source_urls:
  - "https://ai.lifehacker.tw/work/project-c518e0f1-3c44-4710-9952-17095dc31941/"
  - "https://icd10-trauma-atlas.zestylake67.chatgpt.site/"
  - "https://data.gov.tw/dataset/177507"
source_platform: "ai.lifehacker.tw (超級 AI 個體)"
author: "偉剛"
analyzed_at: "2026-12-25"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-25"
source_images: 4
source_replies: 0
source_review_note: "2026-12-25 已完整讀取正文（發布日 2026-11-21）、4/4 張文章配圖，並實查線上成品頁（8,136,619 bytes，HTTP 200）與政府資料開放平臺來源 dataset/177507；作品介紹影片（icd10-glow-720p）未逐幀觀看，頁尾 GitHub 帳號留言區未登入讀取。"
status: archived
cluster: 4
cluster_role: "離線單檔工具"
short_title: "ICD-10外傷快查離線案例"
tags:
  - codex
  - offline-html
  - medical-coding
  - icd-10
  - ai-agent-case
  - lifehacker-tw
---

# 偉剛《台灣 ICD-10 外傷代碼快查》案例評估

- **來源連結**：[台灣 ICD-10 外傷代碼快查（`ai.lifehacker.tw`）](https://ai.lifehacker.tw/work/project-c518e0f1-3c44-4710-9952-17095dc31941/)（移除原網址之訂閱者追蹤參數 `ck_subscriber_id`）
- **線上成品實查**：[`icd10-trauma-atlas.zestylake67.chatgpt.site`](https://icd10-trauma-atlas.zestylake67.chatgpt.site/)（HTTP `200`、`8,136,619` bytes，約 `8.1 MB`）
- **資料來源核對**：[政府資料開放平臺 — `2023年版_中文版ICD-10-CM/PCS(正式版)`](https://data.gov.tw/dataset/177507)
- **發布平台 / 作者**：`ai.lifehacker.tw (超級 AI 個體)` / `偉剛`（醫美及急診專科醫師，發布日 `2026-11-21`）
- **分析日期**：`2026-12-25`
- **當前狀態**：`⚪ 已封存 (Archived)`（非工程領域專業人員用 Codex 開發離線單檔查詢工具之標竿案例，無對應開源倉庫或本機缺口待辦，不強湊任務）
- **相關交叉參照**：
  - [`notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)（同來源體系《雷蒙三十》跨 Agent 搬家評估）
  - [`notes/2026-12-25-lifehacker-momo-catlendar-workstation-eval.md`](2026-12-25-lifehacker-momo-catlendar-workstation-eval.md)（同批離線單檔 HTML 工作站案例）

---

## 0. 原始資料盤點

- **作者圖片（`4/4` 張文章配圖，不含頁尾推薦作品封面）**：
  - 圖 1：外傷大類／種類下拉篩選介面（表淺與傷口 → 挫傷 Contusion，右上標示「免登入使用」），明確註明「選取後會並列三種照護階段；不預選、不猜碼」。
  - 圖 2：正／背面人體 SVG 部位點擊圖（依病人自身左右側標註），另附頭頸、胸腹／背、左右手／足、會陰部局部放大與底部文字清單備援入口。
  - 圖 3：關節／韌帶扭傷（Sprain）篩選畫面，顯示 663 個完整代碼、221 組診斷細節，官方分類標題不可複製、僅完整碼可複製。
  - 圖 4：左欄骨折篩選畫面（`S52.501A/B/C` 等 16 種完整碼變體），右欄骨盆 7 個構造捷徑（骶骨、尾骨、髂骨、髖臼、恥骨、坐骨、其他骨盆），切換側別時保留原構造條件。
- **作者留言補充**：頁尾留言區需 GitHub 帳號登入（未讀取）；文章內含 `ai.lifehacker.tw` 課程導流區塊。
- **網友留言重點**：未登入讀取。
- **一手成品與來源實查影響**：
  - 抓取線上版 HTML 檢查外部 `src`/`href`，**僅有 `https://data.gov.tw/dataset/177507` 與 `https://data.gov.tw/license` 兩條外部參照連結**，無外部字型、JS CDN 或 API 請求，證實單檔離線宣稱屬實。
  - 程式碼內帶引號 `T` 開頭代碼前綴為 `T07`、`T14`、`T20`–`T28`、`T30`–`T32`（與文章「T 類限 T07、T14、T20–T32」一致；`T29` 在 ICD-10-CM 中不存在）。
  - 程式碼內帶引號 `S` 開頭代碼共 `39,438` 筆（包含不可申報之上層分類標題碼），與文章所稱 `30,917` 個完整碼屬不同口徑（標題碼 vs 完整碼），兩者無衝突。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：偉剛（醫美及急診專科醫師），以非程式專長搭配 Codex 製作工具，定位為「AI 協助開發與驗收，日常查詢不呼叫生成式 AI」。
- **What**：「ICD-10 快查 完整外傷版」，涵蓋 26 類外傷入口與 `33,513` 個完整代碼（含 `30,917` 個 S 類完整碼），提供單檔離線 HTML 與 `chatgpt.site` 靜態網址版。
- **Why**：外傷編碼需交叉確認部位、傷口類型、側別、照護階段與骨折條件（開放／閉鎖、移位、癒合），且院內電腦受限權限，不便安裝瀏覽器擴充功能。
- **How**：
  - **交付優先順序調整**：從瀏覽器擴充功能退回「單檔離線 HTML」（可帶進封閉電腦），再加免登入網址版方便手機開啟。
  - **三層除錯法**：排查手肘／大腿扭傷遺漏時，發現是英文開頭字串比對規則漏掉以韌帶／其他描述開頭的代碼，故明確區分「原始資料／分類規則／操作入口」。
  - **可發現性修正**：骨盆代碼原已收錄，但藏在「腹部、下背與骨盆」大類裡找不到，另補人體圖骨盆入口與 7 個構造捷徑。
- **When & Where**：醫療院所離線核對外傷診斷碼；亦屬「高風險領域決定性工具（非即時生成）」的典型範例。
- **Key Metrics / Numbers**：26 類外傷、33,513 個完整碼（含 30,917 個 S 類）、線上成品約 `8.1 MB`、390px 模擬無溢出；**作者明確揭露尚未進行院內計時對照，拒絕虛報節省時間百分比**。

---

## 2. 啟發與適用性評估

- **值得採納的方法論**：
  1. **開發期用 AI、執行期零幻覺**：高正確性需求（醫療編碼）只在開發階段用 Codex 整理官方資料與寫回歸測試，執行期為純本機確定性篩選，「不預選、不猜碼、標題碼禁複製」。
  2. **三層排查與誠實邊界**：明確區分「資料沒收」vs「規則漏配」vs「入口找不到」，且主動區分功能測試／桌面模擬／實機臨床驗收，不誇大省時宣稱。
  3. **先確認部署環境限制**：封閉內網環境下，單檔離線 HTML 比擴充功能或 SaaS 更容易落地。
- **不適用 / 注意事項**：
  - 本工具未公開原始碼與獨立授權倉庫，無法稽核其分類規則回歸測試；`8.1 MB` 單檔在低階行動裝置或舊版院內瀏覽器之載入體感尚未公開實測數據。
  - 若要參考其架構自建類似查詢頁，應直接引用官方 `data.gov.tw` 授權來源並維持人工核對責任。

---

## 3. 歸檔決議

- **維持 `archived`**：屬於優質的領域專家 × AI 員工交付案例（核心價值在於「開發期 AI、執行期確定性」與「不預選、不誇大成效」），本機無對應醫療編碼專案需求，不另開待辦。
