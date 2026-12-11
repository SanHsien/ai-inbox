# Sculta（原 Forma）：唯讀 3D 選型備忘

2026-12-11；T-20261205-06。依任務信不跑 npx、第三方腳本或隔離實測；未實測，僅唯讀檢閱。未安裝全域 MCP，未內嵌第三方原始碼。

## 官方能力與命名

一手來源：[wrong-nebula/sculta README](https://raw.githubusercontent.com/wrong-nebula/sculta/main/README.md) 與[官方 repo](https://github.com/wrong-nebula/sculta)。目前名稱為 Sculta、npm 套件 sculta-3d；Forma 是歷史名稱。README 說明 Rust／WASM、宣告式 pipe、GLB 匯出、quad 四視圖 PNG 與 SVG 技術圖，以及幾何 lint。冷啟動／體積／省 token 數字是專案自測，不是本機 Windows 結果。

| 待驗項 | 官方入口／預期 | 本次證據 |
| --- | --- | --- |
| 多零件模型 | eval --strict，含接觸／布林與明確零件名 | 文件可讀；範例及自訂案例均未執行 |
| GLB／PNG／SVG | --out、--render、--draw 匯出 | 未產出檔案，無四視圖畫面證據 |
| 幾何品質 | inspect、lint；INTERSECTING／CONTACT／NEAR_GAP／DISJOINT | 文件有列型別；故意穿模／懸空偵測未實測 |
| Windows WASM | 冷啟動及整段耗時分開 | 未測，不能套用 macOS／Linux 原生基準 |
| GLB 相容性 | 本機瀏覽器／Three.js 材質、座標、零件變換 | 未測，不能以副檔名存在認定相容 |

## 日後驗收規格（本次未執行）

固定並安檢版本後，另獲授權才可在隔離測試目錄執行以下命令範型；model.pipe 必須依該版官方語法建立，不把範型當已跑輸出：

```text
npx -y sculta-3d eval --strict <官方範例參數> --out model.glb --render quad.png --draw model.svg
npx -y sculta-3d inspect model.glb
npx -y sculta-3d lint model.glb
```

透過 npx 的 lint 應用 sculta-3d 套件入口，不能假設已全域安裝 sculta bin。實際參數需先對照固定版 help；本次沒有呼叫 help。驗收一個正常多零件組裝與一個刻意穿模／懸空變體，保留 JSON／CLI 結果，再人工看 quad 與 GLB；DISJOINT 對獨立組件可能合理，不能一律視為錯誤。

## 與 Blender 的分工（本庫分析）

| 需求 | Sculta 候選 | Blender bpy 候選 |
| --- | --- | --- |
| 小型參數化硬表面與幾何檢查 | 短 pipe、headless 匯出 | 需既有 bpy 生態時 |
| 綁骨／動畫／高階材質 | 不假設內建完整能力，外部引擎另評估 | 沿用成熟動畫與算圖流程 |
| 互動建模／人工修模 | CLI 不是完整桌面替代 | Blender UI 較合適 |

授權採 GPL-3.0-or-later（依來源筆記／官方 repo 標示；本次未逐行讀 LICENSE），不把 MIT 或純 WASM 當免除 GPL。散布、修改或整合 binary／程式碼前需覆核 GPL 義務；單純產出模型也不能一概宣稱受到或不受 GPL，須看產物是否含受保護素材。本文不嵌入 GPL 原始碼，不作個案法律判斷。
