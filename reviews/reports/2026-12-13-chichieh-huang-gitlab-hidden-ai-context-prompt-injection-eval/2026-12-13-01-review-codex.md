# 獨立審查報告：2026-12-13-chichieh-huang-gitlab-hidden-ai-context-prompt-injection-eval

- reviewer: codex/gpt-6.1-sol@01a26f81-40e3-77f0-9892-17cc7c925577
- content_sha256: 23948daa8144cf397bfe78420637604788d38e494c5bc9ef68d0e21a034e9622
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a26f81-40e3-77f0-9892-17cc7c925577

---
結論：**pass**。未發現影響核心事實或待辦實作的 blocking 錯誤。依 repo 算法核對，內容雜湊符合指定值，審查期間未變；未修改檔案。

1. **原始資料讀完度：不在本次範圍。**  
   未重讀 Facebook 圖片與留言；`source_review` 依要求保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：通過。**
   - 隱藏區塊、外部工具連結、群組指引與無 Duo／feature flag 檢查，符合指定 commit 的[官方 helper 原始碼](https://gitlab.com/gitlab-org/gitlab/-/raw/0cf55527da21f0bb5e70577feceb6c6e9af6b365/app/helpers/ai_context_helper.rb)。
   - 引入版本與官方紀錄一致：[!240378 為 19.2](https://gitlab.com/api/v4/projects/278964/merge_requests/240378)、[!245563 為 19.4](https://gitlab.com/api/v4/projects/278964/merge_requests/245563)。
   - [!280416 官方差異](https://gitlab.com/api/v4/projects/278964/merge_requests/280416/changes)確認措辭與連結改動；[合併紀錄](https://gitlab.com/api/v4/projects/278964/merge_requests/280416)確認時間及 commit，符合筆記。
   - 評測確有強調前綴及 `glab` 評分項目；相關[測試素材](https://gitlab.com/gitlab-org/developer-relations/contributor-success/ai-contribution-evals/-/raw/main/cassettes/contrib_platform_ai_context/ai_context_block.html)使用 `gl-sr-only`。見[官方評測說明](https://gitlab.com/gitlab-org/developer-relations/contributor-success/ai-contribution-evals/-/raw/main/README.md)。

3. **證據分級：通過，附限制。**
   - 程式碼與修補差異已有官方一手證據。
   - 採購案例已標明社群自述、未查證；長期記憶殘留也以條件式風險呈現，未冒充重現結果。
   - README 改動 12 次與 nginx 緩解效果，本次僅確認[揭露文確有記載](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/)，未獨立重算或實測。筆記已揭露查證邊界。
   - **Minor**：第 0.2 節宜補列 `repository.exists?` 條件，並說明 `read_code` 限制的是儲存庫資訊，並非整個區塊；不影響核心結論。

4. **任務產出與影響：通過。**  
   唯一任務 `T-20261213-03` 尚未完成，指定產出 `docs/hidden-dom-prompt-injection-and-memory-taint-defense.md` 尚不存在；無已完成產出受錯誤前提影響。下一步可由整合者入帳本報告。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
