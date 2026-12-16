# 獨立審查報告：2026-10-26-toml-v11-specification-and-config-engineering

- reviewer: codex/gpt-6.1-sol@01a280f1-1476-7bd1-ab41-6a6e7c932016
- content_sha256: f7595c7157b962a9fc77eafa22b8b3670f62b6621d9c704e72085fda27a402f0
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280f1-1476-7bd1-ab41-6a6e7c932016

---
結論：`changes_requested`，有 2 處核心事實需修正。未修改任何檔案。

已依 repo 的 `content_hash()` 核對，結果符合指定雜湊：
`f7595c7157b962a9fc77eafa22b8b3670f62b6621d9c704e72085fda27a402f0`。

1. **原始資料讀完度：不在本次範圍**

   繁中首頁與規格頁無法透過網頁工具開啟；改用 TOML 官方英文規格查核技術內容。未因此下修作者聲明，`source_review` 保留 `full`；圖片未檢視，留言數填 `-1`。

2. **事實查核：2 處需修正**

   - **任務仍列錯誤的新特性。** 第 4 節 `T-20261026-04` 仍把「Unicode 無引號鍵」列為 v1.1 新特性，與第 0、2.1 節的更正矛盾。官方 v1.1 裸鍵仍限 ASCII 字母、數字、底線與連字號。應同步修正任務敘述，避免後續照錯誤清單實作。[官方鍵名規格](https://toml.io/en/v1.1.0#keys)

   - **`\xHH` 不是位元組跳脫。** 第 2.1 節稱它為「單字節十六進位跳脫」，但它表示 U+0000～U+00FF 的 Unicode 字元。例如 `\xE9` 表示 `é`，UTF-8 編碼為兩個位元組。這會影響字串與二進位資料的處理前提，應改稱 Unicode 碼位跳脫。[官方字串規格](https://toml.io/en/v1.1.0#string)

   其餘主要新特性——內嵌表格換行、尾隨逗號、`\e`、省略秒數——符合[官方變更紀錄](https://github.com/toml-lang/toml/blob/1.1.0/CHANGELOG.md)。

3. **證據分級：已完成**

   - **一手來源確認：** 上述語法規則；`tomllib` 自 Python 3.11 加入、只能讀取；Python 3.14 支援 TOML 1.0，3.15 加入 1.1 支援。[Python 3.14 文件](https://docs.python.org/3.14/library/tomllib.html)、[Python 3.15 文件](https://docs.python.org/3.15/library/tomllib.html)
   - **作者實測紀錄：** 工程指引中的歷史 Python／PyYAML 輸出及「33 tests OK」。本次讀過程式與測試，未重跑，不將它們列為本次實測。
   - **未查證：** `agent-relay` 等跨 repo 的全面採用狀態，以及繁中網站的翻譯者與語言版本清單。
   - **Minor：** YAML 比較應限定版本與解析器；`NO`／`yes` 轉布林並非 YAML 1.2 Core 的通則。工程指引已限定為 PyYAML／YAML 1.1，筆記宜同步補上限制，不另列退修項。[YAML 1.2 Core](https://yaml.org/spec/1.2.2/#1032-tag-resolution)

4. **已完成任務產出：已檢視，未發現上述錯誤已落入產出**

   - `T-20261026-04`：已讀 `docs/toml-config-engineering-spec.md`。文件正確要求中文鍵加引號、將 `\xHH` 說明為碼位 ≤255，並記錄 Python 解析器版本限制。需修的是筆記內的任務敘述。
   - `T-20261026-05`：已讀 `tools/toml_validator.py`、`tests/test_toml_validator.py`。工具使用 `tomllib` 解析，並探測 1.1 語法支援；未自行採用 Unicode 裸鍵或位元組跳脫的錯誤規則。

下一步：整合者修正兩處後，只需核對修訂差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 4 節 T-20261026-04 的具體做法仍將 Unicode 無引號鍵列為 TOML v1.1 新特性。",
      "problem": "TOML v1.1 裸鍵仍限 ASCII 字母、數字、底線與連字號。此任務敘述與已更正的正文矛盾，會使後續實作或驗收沿用錯誤規格。",
      "evidence": "https://toml.io/en/v1.1.0#keys",
      "fix": "移除 Unicode 無引號鍵這項新特性，改為說明非 ASCII 鍵名必須加引號，並同步整理任務清單。"
    },
    {
      "kind": "fact",
      "claim": "第 2.1 節將 \\xHH 稱為單字節十六進位跳脫。",
      "problem": "\\xHH 表示 U+00HH 的 Unicode 字元，不是原始位元組；例如 \\xE9 表示的字元在 UTF-8 中需要兩個位元組。原描述會誤導編碼及二進位資料處理。",
      "evidence": "https://toml.io/en/v1.1.0#string",
      "fix": "改為兩位十六進位的 Unicode 碼位跳脫，範圍 U+0000 至 U+00FF；註明不代表原始位元組。"
    }
  ],
  "task_impact": []
}
```
