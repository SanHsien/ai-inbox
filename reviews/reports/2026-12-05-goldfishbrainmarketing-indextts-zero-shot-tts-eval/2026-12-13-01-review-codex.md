# 獨立審查報告：2026-12-05-goldfishbrainmarketing-indextts-zero-shot-tts-eval

- reviewer: codex/gpt-6.1-sol@01a26b4f-5440-7580-b8c6-0a7b9b816d2c
- content_sha256: 300792d6cb28a12066c4fdcd085bd18bbfb86e2161498e93bce49cc7f52b54fd
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a26b4f-5440-7580-b8c6-0a7b9b816d2c

---
結論：`changes_requested`，有 1 項會影響選型的核心能力誤述。依 repo 排除狀態欄位的算法計算，內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言；保留作者聲明 `source_review: full`，不視為本次重新驗證。

2. **事實查核：1 項 Blocking**

   IndexTTS-2.5 的發布日期、五語支援、發音控制與 vLLM 部署均有[官方 README](https://github.com/index-tts/index-tts#readme)支持；三篇論文的版本對應也正確。

   **須更正：語速倍率控制不等於指定秒數的精準時長控制。** 筆記將本案定位於需精準對齊時長的配音流程，但官方文件僅說明 `duration_factor` 調整相對時長；[推論程式](https://github.com/index-tts/index-tts/blob/main/indextts/infer_v2_5.py#L762)也是依生成序列長度乘上倍率計算，並非接收目標秒數。另有精準時長控制的論文設計，不能直接當成目前介面已提供的能力。

   建議改為：可調整相對語速／時長；指定秒數與影音同步能力仍須另外驗證。

3. **證據分級**

   - **一手已確認**：版本與主要功能；Bilibili 自訂授權判斷正確。[LICENSE](https://github.com/index-tts/index-tts/blob/main/LICENSE)另明列大型業者另行授權、下游義務及改善其他模型的限制。
   - **一手已確認**：VoxCPM2 程式碼與權重採 Apache-2.0；正式倉庫為 [`OpenBMB/VoxCPM`](https://github.com/OpenBMB/VoxCPM)。Edge-TTS 使用[線上合成服務](https://github.com/rany2/edge-tts)，與筆記描述相符。
   - **二手轉述**：「優於多數開源方案」已明寫為貼文宣稱，未冒充獨立實測。
   - **未查證／Minor**：歷史星數等統計缺當日快照；本機指定聲線及「繁中自然度高」缺設定或測試證據。未因此列 Blocking。

4. **任務與產出影響：已審完**

   本篇已封存，沒有新增任務或已完成產出。交叉引用的 `T-20261031-24` 確實標為「不做」，理由與本文一致。已讀合規清單，未見它建立在本篇時長控制誤述上；無須回報受影響產出。

下一步由整合者修正時長能力描述，再只複核改動處。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節將 IndexTTS-2.5 定位為適用於需精準對齊時長的語音合成工作流，並以 duration_factor 說明控制方式。",
      "problem": "將相對語速／時長倍率控制延伸為精準對齊目標秒數的能力。官方介面與程式顯示 duration_factor 依生成序列長度縮放，不能據此保證指定秒數或影音同步。",
      "evidence": "https://github.com/index-tts/index-tts/blob/main/README.md ; https://github.com/index-tts/index-tts/blob/main/indextts/infer_v2_5.py#L762",
      "fix": "明確區分論文的精準時長控制設計與已發布介面的相對倍率控制；將指定秒數及嚴格影音同步標為待驗證。"
    }
  ],
  "task_impact": []
}
```
