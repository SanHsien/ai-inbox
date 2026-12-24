---
id: "2026-12-24-will-fans-token-burn-cognitive-load-eval"
title: "Will 保哥《為何有人燒光 $500–$1,000 Token？》討論串：認知負荷與 AI 垃圾 vs 驗證／多代理／3D 剛性耗損"
source_url: "https://www.facebook.com/will.fans/posts/pfbid0b8ftqu6w8C9cpcuxbG4gRXxS8mQu9zorF1829g6FSVqgqdQzcj8WHPjivc8Br4Kol"
source_urls:
  - "https://www.facebook.com/will.fans/posts/pfbid0b8ftqu6w8C9cpcuxbG4gRXxS8mQu9zorF1829g6FSVqgqdQzcj8WHPjivc8Br4Kol"
source_platform: "Facebook (Will 保哥的技術交流中心)"
author: "Will 保哥"
analyzed_at: "2026-12-24"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-24"
source_images: 0
source_replies: 164
source_review_note: "2026-12-24 透過已登入瀏覽器完整讀取主貼文（1644192084401541，1,986 讚／217 留言／270 分享）與「所有留言」可見 164 則技術討論；無 GitHub 倉庫或技術外連（僅純文字書籍連結與 linux.do 提及）。"
status: archived
cluster: 3
cluster_role: "Token耗損思辨"
short_title: "Token耗損與認知負荷辯論"
tags:
  - token-cost
  - cognitive-load
  - ai-slop
  - verification
  - multi-agent
  - facebook
---

# Will 保哥《為何有人燒光 `$500–$1,000` Token？》討論串思辨

- **來源貼文**：[Facebook Will 保哥的技術交流中心](https://www.facebook.com/will.fans/posts/pfbid0b8ftqu6w8C9cpcuxbG4gRXxS8mQu9zorF1829g6FSVqgqdQzcj8WHPjivc8Br4Kol)（`2026-12-24`，`1,986` 讚／`217` 留言／`270` 分享）
- **分析日期**：`2026-12-24`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（AI 成本分配、認知負荷與驗證深度的社群正反辯證紀錄，無工具或開源倉庫，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-24-boris-cherny-claude-code-12-tips-eval.md`](2026-12-24-boris-cherny-claude-code-12-tips-eval.md)（Boris Cherny 雲端＋`Projects`＋`Routines` 高用量工作流與社群質疑）
  - [`notes/2026-11-08-google-research-harness2-recursive-agent-harnessing.md`](2026-11-08-google-research-harness2-recursive-agent-harnessing.md)（`Harness²` 遞迴探測耗 Token 問題）

---

## 0. 主貼文核心論點（Will 保哥）

- **能用程式解決的就不該燒 Token**：重複、結構化工作應寫腳本。
- **避免製造「AI 垃圾」**：作者自述曾為燒完額度而分析十幾萬封舊郵件、上千個 Teams 聊天室與 300 多個舊專案文件，結論是「沒走過冗餘思考過程的壓縮摘要無法產生洞見，人類認知負荷有上限，看不完的產出都是 AI 垃圾」。

---

## 1. 留言區正反歸納（164 則技術討論）

### A. 合理的高 Token 剛性消耗（反駁「燒光＝沒效率」）
1. **研發／硬體整合／科學與金融分析**：機器視覺＋硬體模擬、跨專案論文除錯、數百份財報分析（`Jason Chou`、`楊宗諭`、`林冠民`）。
2. **驗證與測試防線（關鍵反例）**：`林瀚埕` 指出若省略 `eval`、回測、mutation testing、狀態機掃描與形式驗證，用量自然低；`Sky Lee` 亦指寫碼便宜，**跑 subagent 審查與 mutation testing 才真正吃額度**。
3. **平行探索與多代理編排**：`antigravity /swarm`、`chatgpt /subagents` 一次展開 16 個調參計畫（5 分鐘耗盡 5 小時額度）、30 代理 Git worktree、`harness2` 5 輪優化。
4. **多媒體／3D／影音製作**：長片剪輯、生圖／生影試錯、3D 建模（`Morris Jao` 回報 `6.3 astra max` API 不到 1 小時燒 `$100`）。

### B. 確實屬於浪費／虛胖的高 Token 來源
1. **Context 與快取失效**：未裁剪 prompt/context 推高輸入量；會話擱置超過 5 小時冷卻導致 prompt cache 失效重讀。
2. **規格不清引發重試迴圈**：需求模糊導致反覆 retry（「Do Loop」→ 產出 AI Slop）。
3. **計費差異**：API 按量計費（如 Cursor 月燒 `$4,000`）遠比訂閱制帳面數字容易衝高。
4. **「Token Maxing」炫耀／賣課行銷**：部分高用量截圖被視為賣課流量素材而非產值指標。

---

## 2. 歸檔決議

- **維持 `archived`**：判斷 Token 花得值不值得，不能單看總金額，應區分**「剛性驗證／探索／多媒體算力」**與**「未裁剪 context／快取失效／無規格重試／無人檢視的 AI 垃圾」**。
