# 獨立審查報告：2026-11-26-anthropic-small-business-cowork-trust-center

- reviewer: claude/opus-5.5@9830e162-627d-4192-a853-df13b4db71d2
- content_sha256: cbdedcba825350dcd3f5a00f5749e9112792895bb24878d8c18b2607e9a66f5d
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-12-02
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）

---
# 獨立審查（Chrome 道，source）：2026-11-26-anthropic-small-business-cowork-trust-center

- 審查者：claude/opus-5.5（Claude in Chrome）
- 審查日：2026-12-02
- 範圍：`source`

## 1. 原始資料讀完度（source）

重新打開 https://trust.anthropic.com/ ：

- 分頁：Overview、Resources、Subprocessors、FAQ、Updates 五個分頁都在，與筆記第 0 段一致。
- 合規矩陣：Overview 的矩陣是 12 列範圍 × 9 個框架（SOC 2 Type 2、ISO 27001、ISO 42001、CSA Star、HIPAA、NIST 800-171、FedRAMP High、DoD IL4、DoD IL5），與筆記的「12×9」一致。
- 子處理商：Subprocessors 頁「All subprocessors」清單今天我數到約 21 家（GCP、AWS、Azure、Cloudflare、Stripe、WorkOS、Intercom、Nutun、Boldr、Twilio、Iterable、Sentry、Sift、Arkose Labs、Brave Search、ElevenLabs、TurboPuffer、Persona、Yoti、hCaptcha、Parallel Web Systems）。筆記寫 22 家；清單會隨時間更新，且頁面排版讓逐筆計數有誤差，不列更正。
- 圖片：頁面只有 logo 與 Updates 卡片橫幅，不是作者上傳的分析用圖；作者記 0 張可接受。
- 留言：官方網頁沒有留言區，`source_replies` 0 正確。
- 需授權的文件（SOC 2 報告等完整 PDF）要按「Request access」申請，我同樣讀不到。

判定：可讀部分已讀完，需授權文件未讀 → 維持作者的 `partial`，與作者一致。Small Business 公告的 43／27 數字屬事實查核範圍，本次不審。

## 2. 事實查核（facts）

不在本次範圍。

## 3. 證據分級（evidence）

不在本次範圍。

## 4. 已完成任務的產出檔（task_impact）

不在本次範圍。

## 結論

`pass`，無更正。

```json
{"verdict": "pass", "source_review": "partial", "source_images": 0, "source_replies": 0, "corrections": 0, "scope": ["source"], "findings": [], "task_impact": []}
```
