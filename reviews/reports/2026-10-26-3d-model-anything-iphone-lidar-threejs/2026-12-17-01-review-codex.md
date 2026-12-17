# 獨立審查報告：2026-10-26-3d-model-anything-iphone-lidar-threejs

- reviewer: codex/gpt-6.1-sol@01a2814c-456c-7b60-994d-77d975e1cc25
- content_sha256: b46b9df11242e09d559de3e0d87ecd05eadf9d991085537c187b5529b8d83188
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2814c-456c-7b60-994d-77d975e1cc25

---
結論：`changes_requested`，1 項 Blocking。內容雜湊符合派工值，審查期間未改檔案。

1. **原始資料讀完度：不在本次範圍。**  
   `source_review` 照抄作者聲明 `full`，不代表本次重新確認圖片與留言。

2. **事實查核：完成。**
   - 官方文件支持 LiDAR／RoomPlan 採集、定位照片、Three.js 漸進建模、米制／+Y／地面零點及相機比對流程。[官方技能文件](https://github.com/wesbos/3d-model-anything/blob/main/.agents/skills/scan-to-threejs/SKILL.md)
   - **Blocking：Overlay 功能描述錯誤。** 筆記第 1.1 節與架構圖把它描述為照片疊合。實際程式將重建模型與掃描參考層一起顯示；照片則由 `cmp_photo.sh` 另做同視角並排圖。兩者混淆會誤導視覺驗證流程。[檢視器原始碼](https://github.com/wesbos/3d-model-anything/blob/main/apps/room-viewer/src/main.ts#L239-L294)、[照片比對腳本](https://github.com/wesbos/3d-model-anything/blob/main/.agents/skills/scan-to-threejs/scripts/cmp_photo.sh)
   - Minor：目前官方已提供 App Store 下載；筆記的 Mac 編譯門檻應保留為歷史紀錄。MIT 適用程式碼與技能，展示素材另有條款，建議補清楚。[App 文件](https://github.com/wesbos/3d-model-anything/blob/main/apps/house-capture/README.md#download)、[素材條款](https://github.com/wesbos/3d-model-anything/blob/main/ASSETS-LICENSE.md)

3. **證據分級：完成。**
   - 一手已確認：上述技術流程、座標契約、比對腳本不自動評估相似度。
   - 二手：網友對 Android 精度、重現難度等回報，筆記已有標明留言出處。
   - 未查證：本次無法開啟 YouTube，未確認模型名稱、合作標示、耗時與額度說法；不因此列為筆記錯誤。
   - 「零依賴」用詞不準確，上游有 Three.js 等依賴；屬 Minor，建議改寫為瀏覽器端運行。[依賴清單](https://github.com/wesbos/3d-model-anything/blob/main/package.json)

4. **已完成任務產出：三項均已讀取。**
   - `T-20261026-11`：已讀 `docs/scan-to-threejs-spatial-agent-spec.md`。文件第 3、6 節其實要求標註測得／建模／估計，與開頭所述缺口互相矛盾，應由整合者釐清。
   - `T-20261026-12`：已讀工具與測試，確認有 34 個測試方法，未重跑完整套件。另以記憶體資料確認：凹形房間中，家具四角都在內仍可能跨越缺口，工具卻回傳無問題。這限制了「完全位於房間內」的保證，列入任務影響。
   - `T-20261026-13`：已讀 `assets/spatial-room-viewer/index.html`，未發現依賴上述 Overlay 錯誤前提；本次未重做瀏覽器驗收。

下一步：修正 Overlay 描述，另處理產出文件矛盾與凹形邊界漏判；只複審改動處。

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
      "claim": "模型與相片對齊疊合檢查",
      "problem": "第 1.1 節與架構圖混淆 Overlay 與照片比對。Overlay 顯示重建模型與掃描參考層；照片比對是另一條同相機視角的並排圖流程。",
      "evidence": "https://github.com/wesbos/3d-model-anything/blob/main/apps/room-viewer/src/main.ts#L239-L294 ; https://github.com/wesbos/3d-model-anything/blob/main/.agents/skills/scan-to-threejs/scripts/cmp_photo.sh",
      "fix": "將兩處 Overlay 描述改為重建模型與掃描參考層疊合，並明確區分 cmp_photo.sh 的照片與模型同視角並排比對。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261026-11",
      "file": "docs/scan-to-threejs-spatial-agent-spec.md",
      "issue": "開頭宣稱未要求逐元素區分量測與推測，但第 3 節流程及第 6 節驗收已要求每個細節標註測得／建模／估計；應釐清缺口是缺少結構化欄位或自動檢查，而非沒有文件要求。"
    },
    {
      "task": "T-20261026-12",
      "file": "tools/verify_spatial_alignment.py",
      "issue": "check_objects 第 201 行僅檢查底面四角，不能保證家具完全位於凹多邊形內。以 footprint=[[0,0],[5,0],[5,5],[3,5],[3,2],[2,2],[2,5],[0,5]]、家具 center=[2.5,0.5,3.5]、size=[4,1,1] 重現：四角皆在內、中心在外，verify 仍回傳 []。現有 tests/test_verify_spatial_alignment.py 未涵蓋此跨缺口案例。"
    }
  ]
}
```
