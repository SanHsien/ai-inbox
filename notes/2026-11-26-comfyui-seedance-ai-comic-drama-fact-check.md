---
id: "2026-11-26-comfyui-seedance-ai-comic-drama-fact-check"
title: "YouTube「ComfyUI+Seedance2.5 全流程自動化製作 AI 漫劇（51 分鐘）」畫面查證與節點架構拆解"
source_url: "https://youtu.be/MIf8wDBlXog"
source_platform: "YouTube"
author: "AI漫剧制作教程 (@Justin-w7m2f / 畫面浮水印：上语AI SHANGYU AI)"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-11-29"
source_review: full
source_images: 0
source_replies: 276
source_reviewed_at: "2026-11-26"
status: archived
cluster: 4
cluster_role: "ComfyUI漫劇拆解"
short_title: "ComfyUI漫劇工作流查證"
tags:
  - ai-video
  - ai-drama
  - comfyui
  - fact-check
  - monetization
  - youtube
---

# YouTube「ComfyUI+Seedance2.5 全流程自動化製作 AI 漫劇（51 分鐘）」畫面查證與節點架構拆解

- **來源影片**：[【2026九月最新ComfyUI漫劇工作流】AI漫劇變天了！ComfyUI+Seedance2.5，手把手教你從0到1全流程自動化製作AI漫劇！穩定出片！](https://www.youtube.com/watch?v=MIf8wDBlXog)（`2026-09-02` 發布，片長 `51:05`，56,915 次觀看、880 讚、276 則留言）
- **同頻道前案**：[YouTube「小說改編 AI 真人短劇全流程」導流話術查證](2026-11-15-ai-comic-drama-novel-adaptation-fact-check.md)

---

## 核心結論

這是同頻道（`AI漫剧制作教程`）的課程導流教學片：標題宣稱「ComfyUI+Seedance2.5 全流程自動化」，但影片說明欄**無任何 GitHub Repo、工作流 JSON 或工具連結**，僅附一組導向微信公眾號的純文字引流碼（`mp.weixin.qq.com/s/KDqODXQMFTh7bik0oztV7w`），且畫面浮水印為培訓機構 `上语AI / SHANGYU AI`。在本次檢視的五個取樣時間點中可見多工具人工操作（RunningHub 雲端 ComfyUI 生圖、資產規劃表、即夢 AI 封面、剪映手動剪輯），未見一鍵串接證據（惟未逐秒檢視全片 51 分鐘影音與全部節點，其他時段是否含局部自動化步驟列為【未查證】）。歸檔作為引流話術辨識與 ComfyUI 節點組合參考，不另開實作任務。

---

## 一、取樣畫面拆解：可見節點與工具鏈

影片未提供字幕與逐字稿（`captionTracks` 為空），透過取樣五個關鍵影格（`0:12`、`10:13`、`20:27`、`33:11`、`44:56`；非全片完整盤點）觀察到以下操作片段：

1. **雲端 ComfyUI 靜態資產生成（RunningHub，`10:13`）**：
   - 在 **RunningHub**（`高可用云端C...`）執行 ComfyUI，**影片畫面觀察到**的節點與參數為：
     - UNET：`z_image_turbo_bf16.safetensors`
     - CLIP：`qwen_3_4b.safetensors`（類型 `qwen_image`）
     - VAE：`z_image_turbo-vae.safetensors`（註：[ComfyUI 官方 Z-Image-Turbo 教學](https://docs.comfy.org/tutorials/image/z-image/z-image-turbo) 確認相同擴散模型與 Qwen 文字編碼器搭配，官方記載之 VAE 檔名為 `ae.safetensors`，影片可能使用改名檔，不因檔名差異判錯）
     - 搭配多組 `LoRA加载器(仅模型)`、`K采样器`（影片畫面為 10 steps、CFG 1.0、`euler`、`simple`）與 `空Latent`（`1080×1920` 豎屏）。
   - **官方來源與重現入口**：架構與模型見 [Tongyi-MAI/Z-Image](https://github.com/Tongyi-MAI/Z-Image)；模型下載、放置路徑與工作流重現入口見 [ComfyUI 官方 Z-Image-Turbo 教學](https://docs.comfy.org/tutorials/image/z-image/z-image-turbo)。
2. **資產分表設計（`20:27`）**：
   - 將漫劇素材拆為四大類先生成後組裝：**人物**（依狀態分檔，如 `带伤男主`、`干净男主`、`银发正装男主`、`混混配角`、`特战 NPC`）、**現代場景**（`老式出租屋`）、**古代場景**（`云雾峡谷`、`古城墙城门`、`古风集市`）、**關鍵道具**（`黄金御轿`、`古旧卷轴`）。
3. **後製剪輯與封面分離（`33:11`、`44:56`）**：
   - **剪映（JianyingPro）**：手動載入片段進時間軸進行配樂與音效疊加（`第6节-画面配乐与音效`）。
   - **即夢 AI（圖片 5.0 Lite，9:16 2K）**：單獨生成豎屏海報與標題文字（強調「圖片和文字分開生成的狀態」）。

---

## 二、留言區關鍵實務訊號

276 則留言多為「666」「求資料包」等互動（無置頂留言），唯一具備技術含金量的對話來自：
- `@color1580`：`我覺得ComfyUI最麻煩的點 就是每一次更新都有可能導致現有工作流崩壞`
- `@twowinydmnfex2`：`現在可以免費串上Claude讓他自己去搞~`

以上兩則均屬**個別留言者的個人使用感受與建議**（分別抱怨 ComfyUI 更新可能破壞既有工作流、以及建議讓 Claude 協助處理），無比較數據或社群抽樣支撐，不推論為整體工具脆弱度或社群趨勢定論。

---

## 三、評估與歸檔結論

- **可取之處**：影片畫面顯示的 `Z-Image-Turbo` + `Qwen-3-4B` 低步數（10 steps / CFG 1.0）`1080×1920` 豎屏生圖參數（模型搭配見 [Tongyi-MAI/Z-Image](https://github.com/Tongyi-MAI/Z-Image) 與 [ComfyUI 官方教學](https://docs.comfy.org/tutorials/image/z-image/z-image-turbo)），以及「角色依受傷／服裝狀態拆分資產」的製片思路，可用於一般分鏡一致性的資產準備參考。
- **保留態度與歸檔決定**：公開說明欄未提供可驗證「Seedance 2.5 全流程自動化」之開源工作流，且取樣片段呈現多平台手動切換與微信私域引流（全片其餘時段未逐一查核），狀態設為 `archived`。
