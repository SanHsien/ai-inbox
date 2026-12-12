# 獨立審查報告：2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval

- reviewer: codex/gpt-6.1-sol@01a269dc-d78a-7060-bf63-923c368c7ce5
- content_sha256: aca7210ef3729592630ea9f23361c55a4819c9c6caf7c635bd1f48d278473e8f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a269dc-d78a-7060-bf63-923c368c7ce5

---
結論：**changes_requested**。有 2 項會影響實作規範的問題，且已傳入承接任務的產出檔。全程未修改檔案。

依 repo 排除任務狀態的算法核對，審查前後內容雜湊均符合指定值：
`aca7210ef3729592630ea9f23361c55a4819c9c6caf7c635bd1f48d278473e8f`

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 圖片與留言；保留作者聲明 `partial`。本次圖片數填 `0`、留言數填 `-1`，不代表作者未讀。

2. **事實查核：2 項 Blocking**

   **F1：濾除直接需求，不等於鎖住 PyTorch。**

   Notebook 確實先用 `grep` 排除三個套件，再執行一般的 `uv pip install`；但沒有鎖定其版本。ComfyUI 的需求仍包含 `torchsde`，而它會間接要求 `torch`：

   ```text
   濾除直接 torch 需求
     -> 保留 torchsde
     -> 間接解析 torch
     -> 仍可能因依賴衝突更換版本
   ```

   因此，只能說降低直接重裝機會，不能當成保證沿用原版的防護。這不表示本次已觀察到 PyTorch 被更換。

   出處：[Notebook 安裝流程](https://raw.githubusercontent.com/ChadChenYu/ComfyUI-ZIT-V7-Colab/main/ComfyUI_ZIT_V7_Colab.ipynb)、[ComfyUI v0.46.4 需求](https://raw.githubusercontent.com/Comfy-Org/ComfyUI/v0.46.4/requirements.txt)、[torchsde 間接需求](https://raw.githubusercontent.com/google-research/torchsde/master/setup.py)、[uv 相依與版本限制說明](https://docs.astral.sh/uv/pip/compile/#adding-constraints)。

   建議：改寫防護效果；正式規範另加預載版本限制、衝突即停，以及安裝前後版本與 CUDA 檢查。

   **F2：推薦的視窗代理 API 已棄用。**

   Google 官方原始碼明載 `serve_kernel_port_as_window` 已因瀏覽器安全更新失效，建議改用 `serve_kernel_port_as_iframe`。筆記仍把前者列為優先替代方式，會導向不可可靠使用的操作路徑。[官方原始碼](https://github.com/googlecolab/colabtools/blob/main/google/colab/output/_util.py)

   建議：移除視窗 API 的優先推薦，改列官方建議的 iframe 路徑；ComfyUI 的登入、WebSocket 與實際操作相容性須另行驗證。本次未實測。

   其餘核心查核：SSD／Drive 分層、版本預設值、五個節點、下載遮蔽、大小檢查、未鎖定節點與隧道程式，均有 [Notebook 實碼](https://raw.githubusercontent.com/ChadChenYu/ComfyUI-ZIT-V7-Colab/main/ComfyUI_ZIT_V7_Colab.ipynb)依據。未加驗證的 Quick Tunnel 讓持有網址者存取服務，符合 [Cloudflare 文件](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)；掛載 Drive 會讓 Notebook 程式存取 Drive 檔案，符合 [Colab FAQ](https://research.google.com/colaboratory/faq.html)。這支持風險判斷，但不是已重現任意 Drive 檔案讀取漏洞。

3. **證據分級**

   - **一手確認**：上述實碼結構、安全設定，以及 Google AI Pro 每月 200 Colab 單元權益。[Google 官方方案頁](https://one.google.com/about/google-ai-plans/)
   - **二手轉述**：GPU 排隊與出圖耗時，筆記已有標為作者／留言者實測；本次未重現。
   - **推算或未查證**：每單元約 160 張已註明理想推算；SSD 快數倍、HTTP/2 解決卡圖等因果效果，未見受控測試，建議降為預期效果，列 Minor。
   - **Minor**：`--system` 指安裝到系統 Python 環境，不是提升作業系統權限。[uv 官方說明](https://docs.astral.sh/uv/pip/environments/#using-arbitrary-python-environments)

   歷史星數、附圖細節及社群計數未獨立重建，不據此提出更正。

4. **任務與產出影響**

   - `T-20261206-01`：已關閉並併入 `T-20261205-07`，沒有獨立完成產出。
   - `T-20261205-07`：已標完成，已讀取 `docs/google-colab-cli-gpu-workflow.md`。
     - 第 109–112 行沿用濾除套件即可避免覆寫的前提，受 F1 影響。
     - 第 128 行仍優先推薦視窗代理 API，受 F2 影響。
     - 文件明示未實測；承接任務原 DoD 要求 GPU 實測，仍有驗收缺口，交由整合者核對完成狀態。

下一步由整合者修正筆記及上述產出，再只複審改動處。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2 節與任務具體做法把 grep 濾除 PyTorch 家族視為保護預載 PyTorch、直接沿用原版的措施。",
      "problem": "濾除僅移除直接需求；一般 uv pip install 仍解析間接依賴。保留的 torchsde 會要求 torch，未鎖版時不能保證預載版本不變。本次未觀察到實際改版，但規範的保護保證不成立。",
      "evidence": "https://raw.githubusercontent.com/Comfy-Org/ComfyUI/v0.46.4/requirements.txt ; https://raw.githubusercontent.com/google-research/torchsde/master/setup.py ; https://docs.astral.sh/uv/pip/compile/#adding-constraints",
      "fix": "改為降低直接重裝機會；正式規範加入預載套件版本限制、依賴衝突即停，以及安裝前後版本與 CUDA 檢查。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節正確替代方案優先推薦 google.colab.output.serve_kernel_port_as_window。",
      "problem": "Google 官方原始碼已標示此 API 因瀏覽器安全更新失效並棄用，建議使用 serve_kernel_port_as_iframe；目前推薦會誤導承接任務的操作方式。",
      "evidence": "https://github.com/googlecolab/colabtools/blob/main/google/colab/output/_util.py",
      "fix": "移除視窗 API 的優先推薦，改列官方建議的 iframe 路徑，並標明 ComfyUI 登入、WebSocket 與操作相容性尚待實測。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261205-07",
      "file": "docs/google-colab-cli-gpu-workflow.md",
      "issue": "第 109–112 行把濾除直接需求當成避免覆寫預載 PyTorch 的防護，受 F1 影響。"
    },
    {
      "task": "T-20261205-07",
      "file": "docs/google-colab-cli-gpu-workflow.md",
      "issue": "第 128 行仍優先推薦已棄用的 serve_kernel_port_as_window，受 F2 影響。"
    },
    {
      "task": "T-20261205-07",
      "file": "docs/google-colab-cli-gpu-workflow.md",
      "issue": "文件開頭明示未實測，承接任務卻已標完成；原 DoD 要求 GPU 實測指令與驗證輸出，需整合者核對驗收狀態。"
    }
  ]
}
```
