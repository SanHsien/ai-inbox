# 獨立審查報告：2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: b7a88a0a6654d8a34c5124c0d889f78003904f2b1979143e28ebedaa1038ed91
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立複審報告：2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera

結論：**pass**。前次報告（`reviews/reports/2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera/2026-12-11-01-review-codex.md`）的 4 項 blocking 都已在 commit `88526db` 修正，修正處沒有新的 blocking 錯誤。本次只核對退修項目與修改處，其餘部分沿用前次審查。

內容雜湊：用 repo 的 `tools/review_ledger.py` `content_hash()` 算出 `b7a88a0a…ed91`，跟派工值相同。

### 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `full`。

### 2. 事實查核（只查退修項目）

- **F1（語意搜尋版本）已修正**：C2 改成「v0.15 起」，並附上 [v0.15.0 發布紀錄](https://github.com/blakeblackshear/frigate/releases/tag/v0.15.0)。前次審查已確認這個版本，本次接受。
- **F2（GHSA-93xj-hg88-ffg7）已修正，新增的細節也正確**：從 `gh api repos/blakeblackshear/frigate/security-advisories/GHSA-93xj-hg88-ffg7` 查到：
  - 嚴重度是 critical。
  - 受影響版本是 `>= 0.18.0, <= 0.18.1`，`0.18.2` 已修補。
  - 三條路徑 `/live/mse/api/ws`、`/live/webrtc/api/ws`、`/api/go2rtc/webrtc` 由 nginx 經 `auth_request /auth` 直接轉給 go2rtc，沒有經過 `is_restricted_go2rtc_source()` 過濾。
  - 預設的 `viewer` 角色就能利用，結果是在容器內以 root 執行指令。

  筆記新寫的版本、權限、路徑與「關 5000 埠不能取代升級」都跟公告一致。[官方安全公告](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-93xj-hg88-ffg7)
- **F3（shm_size／tmpfs）已修正**：[官方安裝文件](https://docs.frigate.video/frigate/installation/)寫的是：
  - 2 台鏡頭以 720p 偵測約需 210MB；
  - logs 與 nginx cache 最多再佔 50MB；
  - Docker 預設 64MB；
  - Compose 範例的 `"512mb"` 附註要依計算調整；
  - `/tmp/cache` 用 tmpfs 是「recommended」。

  筆記的新寫法跟這些一致。64MB 出錯也已改成只限有實測證據的環境。

### 3. 證據分級

- **F4（C1 硬體穩定性）已修正**：C1 改成「硬體相容性成立，容量與穩定性待實測」，並明寫 8GB 加第 6 代內顯只能當評估起點。現在官方文件只支撐相容性，沒有被拿來背書效能。
- Minor（不計入）：前次提到的 C3「需獨顯」寫法這次沒改，仍建議改成效能建議。這是語氣層級的問題，不退修。

### 4. 已完成任務影響

`T-20261108-01` 的產出（`tools/video_transcript.py`、`tests/test_video_transcript.py`、`docs/video-transcript-howto.md`）跟這次修正的 Frigate 事實無關，前次也確認沒有受影響。沒有新的 task_impact。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
