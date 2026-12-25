# 2026-12 外部連結巡檢證據

巡檢日期：2026-12-25（對 `notes/*.md` 共 330 篇筆記）。這是當日查詢快照，不代表後續狀態；前次快照見 [2026-11 巡檢證據](external-refs-check-2026-11.md)（94 條）。

## 工具與範圍

一手實作來源：[工具原始碼](../../tools/check_external_refs.py)、[離線回歸測試](../../tests/test_check_external_refs.py)。
本批同步改進工具：新增 `--workers`（預設 `6`，上限 `16`）平行查詢未命中快取之 URL，輸出仍依 URL 排序保持確定性；快取改為每 25 筆與 `finally` 區塊原子寫入（先寫同目錄 `.tmp` 再 `os.replace`），中途中斷不丟失已查結果。

```text
notes/*.md (330 篇) -> 去重 (369 條) -> ThreadPoolExecutor(workers=6) -> 快取增量原子寫入 -> 排序輸出
```

## 實跑結果

1. 首輪：`python tools/check_external_refs.py --workers 6 --cache <暫存快取>` → exit 1，耗時 `109.1s`，`SUMMARY total=369 errors=10 warnings=14 online`（其中 6 條為暫時 `TimeoutExpired`：`nvidia-nemo/switchyard`、`nvidia/skillspector`、`nyosegawa/irodori-cpu`、`obra/superpowers`、`oil-oil/agy-fast-io`、`open-slide/open-slide`）。
2. 同快取補跑：`python tools/check_external_refs.py --workers 3 --cache <暫存快取>` → exit 1，耗時 `23s`，`SUMMARY total=369 errors=4 warnings=14 online`（6 條逾時全數補查為 HTTP 200）。
3. 合計：`365` 條 OK（GitHub `355`、arXiv `10`）、`4` 條 HTTP 404、`14` 條 WARNING（`9` 改名、`5` 封存）、`0` 條無法查證。

## HTTP 404 逐條處置（4 筆）

| 連結 | 出現位置 | 處置 |
| --- | --- | --- |
| `https://github.com/minimax-official/minimax` | `notes/2026-11-15-audio-first-greenscreen-ai-commercial-pipeline.md:58` | **非預期失效連結**。經 `gh api users/MiniMax-AI` 核實官方組織為 [`MiniMax-AI`](https://github.com/MiniMax-AI)（`public_repos: 45`，官網 `https://www.minimax.io`）。因該筆記屬 `governed=True`、`reviewed=True`，直接改寫將使既有獨立審查雜湊失效，故暫不修改本文；已登記於 [`ROADMAP.md`](../../ROADMAP.md) 中期，待下次重審／改稿時一併更正。 |
| `https://github.com/paul800901/k-harness` | `notes/2026-11-15-pi-hybrid-harness-codex-claude-antigravity.md:4,32` | 刻意記錄：筆記原文已明寫「目前公開不可存取，API 回 404」，不改。 |
| `https://github.com/sanhsien/glm-5` | `notes/2026-10-21-0x-alpha-glm-5-3-flash-1m-context.md:96` | 刻意記錄：筆記原文已明寫「HTTP 404 Not Found（確認目前尚未 Fork）」，不改。 |
| `https://github.com/sanhsien/strata` | `notes/2026-10-21-strata-consumer-gpu-large-llm-inference.md:150` | 刻意記錄：筆記原文已明寫「回應 404，確認目前個人帳號下尚未 Fork」，不改。 |

## WARNING 逐條清單（14 筆：9 改名、5 封存）

GitHub 改名會自動轉址，封存屬上游狀態，皆保留歷史筆記原文不改寫，於此留存 2026-12-25 快照：

| 類型 | 原連結 | 現況 |
| --- | --- | --- |
| 改名 | `https://github.com/ace-step/ace-step-1.5` | `ACE-Music/ACE-Step-1.5` |
| 改名 | `https://github.com/ace-step/ace-step-comfyui` | `ACE-Music/ACE-Step-ComfyUI` |
| 改名 | `https://github.com/ace-step/acestep.vst3` | `ACE-Music/acestep.vst3` |
| 改名 | `https://github.com/chaseai-yt/claudex-loop` | `chaseai-yt/council` |
| 改名 | `https://github.com/itsmostafa/typesafe-mcp` | `itsmostafa/system-one-connector` |
| 改名 | `https://github.com/lahfir/agent-desktop` | `vercel-labs/agent-desktop` |
| 改名 | `https://github.com/microsoft/webwright` | `microsoft/CUAWright` |
| 改名 | `https://github.com/nightly-labs/openbot` | `openbot-hub/openbot` |
| 改名 | `https://github.com/voltagent/awesome-agent-skills` | `VoltAgent/claude-code-skills` |
| 封存 | `https://github.com/0xnatoshi/jev-codex-router` | archived |
| 封存 | `https://github.com/datacommonsorg/agent-toolkit` | archived |
| 封存 | `https://github.com/opencut-app/opencut-classic` | archived（2026-11 已知） |
| 封存 | `https://github.com/qqxpee/antigravity2-cn` | archived |
| 封存 | `https://github.com/runwayml/runway-api-mcp-server` | archived |

結論：369 條唯一連結全部取得回應（0 無法查證）；除 3 筆刻意記錄的 404 外，抓到 1 筆非預期失效連結（`minimax-official/MiniMax`）與 9 筆上游改名、5 筆封存。
