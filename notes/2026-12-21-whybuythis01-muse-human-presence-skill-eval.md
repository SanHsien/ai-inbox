---
id: "2026-12-21-whybuythis01-muse-human-presence-skill-eval"
title: "大叔的Ai新手村（@whybuythis01）《大叔活人感 Skill（v1.0.0＋v1.1.0／2.0 台灣口音版）》評估：Minimal Delta、聲卡分離與安檢結論"
source_url: "https://www.threads.com/@whybuythis01/post/Dgzs1XlErfe"
source_urls:
  - "https://www.threads.com/share/BAX3u-M9Zh"
  - "https://www.threads.com/@whybuythis01/post/Dgzs1XlErfe"
  - "https://drive.google.com/file/d/1qNr4Wa_McDolRknvem0qqK2tx0CbA5eY/view"
  - "https://www.threads.com/share/_ql4GvcJ_"
  - "https://www.threads.com/@whybuythis01/post/Dg0Q8dNk2Y7"
  - "https://drive.google.com/file/d/1dzo6dXPo7Tgsvhnwej79345fhSYHw2zq/view"
source_platform: "Threads (@whybuythis01) / Google Drive"
author: "大叔的Ai新手村 (@whybuythis01)"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 1
source_replies: 8
source_review_note: "2026-12-21 透過未登入瀏覽器完整讀取兩則系列主貼文（v1.0.0：Dgzs1XlErfe，2026-12-11；2.0／實際套件版號 v1.1.0：Dg0Q8dNk2Y7，2026-12-12 01:27 +08:00，2.9 萬瀏覽、296 讚、43 留言、291 分享）、示範短影片與可見回覆；另將兩個 Google Drive ZIP（v1.0.0：20,367 bytes / 7 檔；v1.1.0：28,537 bytes / 8 檔）唯讀下載至隔離暫存區完成檢閱與安全掃描（均 EXIT=0）。"
status: archived
cluster: 1
cluster_role: "活人感Skill"
short_title: "Muse大叔活人感Skill"
tags:
  - muse-bot
  - meta-muse
  - agent-skill
  - video-prompt
  - character-acting
  - threads
---

# 大叔的Ai新手村（@whybuythis01）《大叔活人感 Skill（v1.0.0＋v1.1.0／2.0 台灣口音版）》評估：Minimal Delta、聲卡分離與安檢結論

- **來源串文**：
  - 第 1 彈（`v1.0.0`）：[Threads `Dgzs1XlErfe`](https://www.threads.com/@whybuythis01/post/Dgzs1XlErfe)（短網址 `https://www.threads.com/share/BAX3u-M9Zh`，`2026-12-11`）｜[Google Drive ZIP（7 檔）](https://drive.google.com/file/d/1qNr4Wa_McDolRknvem0qqK2tx0CbA5eY/view)
  - 第 2 彈（貼文稱 `2.0`，ZIP 內 `CHANGELOG.md` 版號為 `1.1.0`）：[Threads `Dg0Q8dNk2Y7`](https://www.threads.com/@whybuythis01/post/Dg0Q8dNk2Y7)（短網址 `https://www.threads.com/share/_ql4GvcJ_`，`2026-12-12 01:27 +08:00`；`2.9 萬` 瀏覽、`296` 讚、`43` 留言、`291` 分享）｜[Google Drive ZIP（8 檔）](https://drive.google.com/file/d/1dzo6dXPo7Tgsvhnwej79345fhSYHw2zq/view)
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純文字提示詞表演框架，品質紮實且安檢全過；惟透過 Google Drive 散布且無 SPDX 授權檔，加上目前無短片角色提示詞改版需求，先歸檔備查不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval.md`](2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval.md)（同屬 Muse 角色視覺／互動創作案例）

---

## 0. 套件內容與核心提示詞技法

套件包含 `SKILL.md`（449 行）、`README.md`、`CHANGELOG.md` 與 4 份 `references/`（`workflow-and-templates.md`、`model-adapters.md`、`qa-and-regression.md`、`examples-and-tests.md`），適用於真人、動漫／2D 與 3D 角色的圖片／影片生成與提示詞 QA：

1. **Reference First — Minimal Delta**：有參考圖或參考影片時，**禁止逐項重寫圖片已清晰展現的外貌、服裝、背景與光線**；文字僅用於補齊遺漏、不明確或要求改變的細節，避免文字描述與視覺參考互相衝突。
2. **可觀察行為取代抽象形容詞**：禁用空洞情緒詞（「自然」、「害羞」、「有活人感」），強制改寫為具體可見訊號：視線目標與轉移、開口前停頓、眼周／嘴角微調、呼吸與吞嚥、重心移轉與肩膀放鬆。
3. **因果表演鏈**：`Stimulus → Attention → Micro-expression → Breath / Body Response → Gesture / Action → Settled End State`，避免角色無動機跳動作。
4. **雙視覺模式與不亂燒點數規範**：區分 `Natural Presence` 與 `Poetic Cinematic`；明定未經另外授權不得直接生圖／生片花費點數，且「提示詞 QA 不等於實際成片 QA」。

---

## 1. `v1.1.0`（貼文稱 `2.0`）新增重點：`references/voice-direction.md`

第 2 彈新增 `references/voice-direction.md`（42 行），主打「人物外型／氣質與聲線自動配對」及「台灣口音優化」：
1. **分離角色聲卡與單鏡表演**：區分長期 `Voice Identity`（音域、音色、共鳴、咬字、基準語速，鎖定後不隨服裝或鏡頭改變）與單鏡 `Voice State/Delivery`，嚴禁從外貌／膚色／服裝推論真實種族或口音（由角色背景與明確指示決定）。
2. **自然台灣華語對白與雙路線策略**：明言「繁體中文措辭不等於台灣口音驗證」；若平台原生音畫（Route A）口音不佳，應切至外部 TTS＋對嘴／後製配音（Route B），並列舉研究參考模型：聯發科 [`mtkresearch/BreezyVoice`](https://github.com/mtkresearch/BreezyVoice)（`Apache-2.0`，支援注音校正）與 [`OpenFormosa/BlueMagpie-TTS`](https://github.com/OpenFormosa/BlueMagpie-TTS)（中英混讀台灣華語）。
3. **對 Muse 原生配音的實測坦承**：作者於留言區明言「**Muse 原生配音的中文就有點殘缺，所以哪怕優化完還是…**」；網友 `@code.with.renfu` 亦補充 Muse 短片結尾常誤加不自然的笑聲，英／日語表現優於中文。

---

## 2. 唯讀安全掃描與限制提醒

- **安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：
  - `v1.0.0`（`20,367` bytes）：掃描 `7` 個純 Markdown 檔，**`FAIL 0`、`REVIEW 0`、`UNSCANNED 0`（`EXIT=0`，`[PASS]`）**。
  - `v1.1.0`（`28,537` bytes）：掃描 `8` 個純 Markdown 檔，**`FAIL 0`、`REVIEW 0`、`UNSCANNED 0`（`EXIT=0`，`[PASS]`）**；無執行腳本、無 Hook、無外部 API 依賴。
- **已知限制**：
  1. **Muse 一致性弱點**：作者本人明確提醒「Muse 缺點就是一致性不太行，要拿來做短劇比較困難」。
  2. **散布與授權邊界**：僅透過 Google Drive ZIP 散布（無 GitHub 版控，無法追蹤後續版本差異，亦未附標準 SPDX 授權檔）；套件含可選「Sensual Storytelling（曖昧／浪漫）」模組，預設需使用者確認才會啟動。
