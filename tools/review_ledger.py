#!/usr/bin/env python3
"""
tools/review_ledger.py
新筆記獨立審查紀錄（設計見 docs/review-pipeline-plan.md，審查標準見 docs/source-review-sop.md）。

- 每篇筆記的審查紀錄在 reviews/<slug>.json（只追加），報告在 reviews/reports/<slug>/。
- 內容雜湊只算「分析內容」：去掉任務狀態欄位的單行值，task_cli 認領／結案不會讓審查失效；其他改動都會。
- reviews/legacy-baseline.json：審查制度上線時既有筆記的內容雜湊。內容沒變的舊筆記免審，
  一改內容就要照新規則送審。基準檔雜湊釘在 LEGACY_BASELINE_SHA256，不能悄悄加入新筆記。
- 紀錄必須與報告一致（verdict、更正數、範圍、header 的身分與雜湊），已提交的紀錄與報告不可改動。

給 verify_inbox.py、build_index.py、task_cli.py、review_pipeline.py 共用。直接執行時列出每篇的審查狀態：
    python tools/review_ledger.py            # 列出待審與已審
    python tools/review_ledger.py --hash <筆記路徑>
"""

from __future__ import annotations

import datetime as dt
import hashlib
import io
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index as bi  # noqa: E402

# 排程用 pythonw 執行時，git 等主控台程式不要各開一個終端機分頁（agent-relay 2026-10-21 的教訓）
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

REVIEWS_DIRNAME = "reviews"
REPORTS_DIRNAME = "reports"
LEGACY_BASELINE_NAME = "legacy-baseline.json"
REMOVED_NAME = "removed.json"  # 登記移出 repo 的筆記（只追加）：有審查紀錄的筆記不能改名，要移出就登記
# 基準檔（reviews/legacy-baseline.json）位元組的 SHA-256。改這個值等於宣告「這些筆記免審」，要在 REVIEW.md 說明理由。
LEGACY_BASELINE_SHA256 = "8a4ebca7232f9dd4b8ec03251eeabb07ebaf0e3d1c90a37d79fbf631d8cb6f69"

SCOPES = ("source", "facts", "evidence", "task_impact")
REQUIRED_SCOPES = ("facts", "evidence", "task_impact")  # 預設必審範圍；source（捲社群留言）改為可選，避免雙道乒乓
ROLES = ("review", "audit")
VERDICTS = ("pass", "changes_requested")
SOURCE_REVIEW_VALUES = ("full", "partial", "unavailable")
RUNTIMES = ("claude", "codex", "antigravity", "hermes", "human", "legacy")  # written_by（作者）可用全部
REVIEWER_RUNTIMES = ("claude", "codex", "antigravity")  # antigravity 只能由 ingest-antigravity 從 relay 投遞收據取身分（2026-12-15）
# 雜湊算法版本。analysis_text 的任何改動都會讓 main 上所有審查紀錄與 legacy 基準失效，所以定版：
# 要改就必須寫遷移（重算基準、把仍對應現行內容的紀錄重新派審）並遞增這個值；tests 有 golden 測試擋住悄悄改動。
HASH_VERSION = 1
# 制度上線前就有的筆記不知道作者 session，補審或修改時 written_by 用這個佔位；只准基準裡的筆記使用
LEGACY_AUTHOR = "legacy/unknown@pre-review"
CORRECTIONS_TRIGGER = 0  # 已停用「歷史更正數觸發 audit」（2026-12-05 復盤：避免初稿正常退修永久強制第三人全審）

# 強模型：可以當 audit、且當審查者時不會自動觸發覆核。其他模型（Sonnet、Haiku、Gemini Flash…）當審查者都要覆核。
# 模型綁 runtime：claude 只有 opus，codex 只有 gpt-6 的 sol／astra；別的組合（hermes/opus-5、codex/opus-5.5）都不算。
STRONG_MODEL = {
    "claude": re.compile(r"^opus-\d+(?:\.\d+)?$", re.IGNORECASE),
    "codex": re.compile(r"^gpt-6(?:\.\d+)?-(?:sol|astra)$", re.IGNORECASE),
    # antigravity 的模型由 ingest-antigravity 向 App 查對話實際用的模型（不是派工時指定的、也不是自報），
    # 只有 Carbon／Neon 的 high、xhigh 算強模型。
    "antigravity": re.compile(r"^gemini-\d+(?:\.\d+)?-(?:carbon|neon)-(?:high|xhigh)$", re.IGNORECASE),
}

IDENTITY = re.compile(r"^(?P<runtime>[a-z][a-z0-9-]*)/(?P<model>[A-Za-z0-9._-]+)@(?P<session>[A-Za-z0-9._:-]+)$")
UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")  # 一律小寫（大寫會讓抽查雜湊與各處比對不一致）
SHORT_SESSION_MIN = 8  # antigravity、hermes 沒有 UUID 格式的 session，至少要這麼長
SHA256 = re.compile(r"^[0-9a-f]{64}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TASK_BOX = re.compile(r"^- \[[xX]\] (?=\*\*`T-)")
JSON_BLOCK = re.compile(r"```json\s*\n(.*?)\n```", re.DOTALL)
HEADER_FIELD = re.compile(r"^- (?P<key>reviewer|content_sha256|role): ?(?P<value>.*)$")


def review_state_dir():
    return Path(os.environ.get("AI_INBOX_REVIEW_STATE") or Path.home() / "codex-work" / "ai-inbox-review")


def request_review(slug, state=None):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        raise ValueError("不合法的筆記 slug")
    folder = (state or review_state_dir()) / "requested"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{slug}.json").write_text(json.dumps({"slug": slug}) + "\n", encoding="utf-8")


def requested_reviews(state=None):
    return {p.stem for p in ((state or review_state_dir()) / "requested").glob("*.json")}


def clear_review_request(slug, state=None):
    ((state or review_state_dir()) / "requested" / f"{slug}.json").unlink(missing_ok=True)


def _date(value) -> dt.date | None:
    if not isinstance(value, str) or not DATE.match(value):
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return None


@dataclass
class Identity:
    runtime: str
    model: str
    session: str

    @property
    def strong(self) -> bool:
        pattern = STRONG_MODEL.get(self.runtime)
        return bool(pattern and pattern.match(self.model))

    def __str__(self) -> str:
        return f"{self.runtime}/{self.model}@{self.session}"


def _session_ok(runtime: str, model: str, session: str) -> bool:
    """session 格式依 runtime 收緊：claude／codex 必須是完整 UUID（不接受縮寫，縮寫會讓比對形同虛設）。"""
    if runtime in ("claude", "codex"):
        return bool(UUID.match(session))
    if runtime in ("antigravity", "hermes"):
        return len(session) >= SHORT_SESSION_MIN
    if runtime == "human":
        return model == "maintainer" and _date(session) is not None
    if runtime == "legacy":
        return model == "unknown" and session == "pre-review"
    return False


def parse_identity(text: str) -> Identity | None:
    m = IDENTITY.match(text.strip())
    if (not m or m["runtime"] not in RUNTIMES or m["model"] != m["model"].lower()
            or not _session_ok(m["runtime"], m["model"], m["session"])):
        return None  # runtime、model 必須小寫；claude／codex 的 session UUID 也必須小寫
    return Identity(m["runtime"], m["model"], m["session"])


def parse_identities(text: str) -> tuple[list[Identity], list[str]]:
    """`written_by` 以 `;` 分隔多個身分；回傳 (合法身分, 不合法的片段)。"""
    good, bad = [], []
    for part in (p.strip() for p in str(text or "").split(";")):
        if not part:
            continue
        ident = parse_identity(part)
        (good if ident else bad).append(ident or part)
    return good, bad


def same_session(a: str, b: str) -> bool:
    """session 是否視為同一個：小寫後相等，或一方是另一方的前綴（防縮寫冒充別人）。"""
    a, b = a.lower(), b.lower()
    return bool(a) and bool(b) and (a == b or a.startswith(b) or b.startswith(a))


STATE_FIELD_LINE = re.compile(r"^  - \*\*(?P<key>狀態|完成日期|實作紀錄 / 證據)\*\*：(?P<value>.*)$")
CLOSED_STATUS = re.compile(r"^⚪ 不做（.+）$")


# 未勾選任務的「完成日期」「實作紀錄 / 證據」可略過的固定佔位字串（白名單，完全相等才算；其他 `*（` 開頭的任意文字算進雜湊）。
# 來源：templates/article-analysis.md 的範本兩行，加上現有筆記實際用過的固定寫法（2026-11-22 統計：
# 較短的「待完成後由執行 Agent 填寫」62 處、「不做，無實作」1 處、「待未來立項後填寫」1 處）。
PLACEHOLDER_VALUES = frozenset({
    "*（完成時填 YYYY-MM-DD）*",
    "*（待完成後由執行 Agent 填寫 Commit / PR / 驗證輸出摘要）*",
    "*（待完成後由執行 Agent 填寫）*",
    "*（不做，無實作）*",
    "*（待未來立項後填寫）*",
})


def _state_value_skippable(key: str, value: str, task_done: bool) -> bool:
    """這個欄位值是不是 task_cli 會寫（或範本本來就有）的樣子；不是就算進雜湊。"""
    v = value.strip()
    if key == "狀態":
        return v == "🟡 進行中" or bool(CLOSED_STATUS.match(v))
    if task_done:
        return _date(v) is not None if key == "完成日期" else True
    return v == "" or v in PLACEHOLDER_VALUES


def analysis_text(text: str) -> str:
    """筆記去掉任務狀態後的「分析內容」。目標：task_cli 的 claim／complete／close 不改變雜湊，其他任何手寫文字都算進去。
    不算進雜湊的只有：
    - 任務勾選框（`[x]` 視同 `[ ]`）
    - frontmatter 第一個 `status:` 行的值（值後面的註解照算）
    - 正文第一個「當前狀態」行，且值是 STATUS_BODY_LABELS 的標準標記（其他文字照算）
    - 任務區塊內、剛好兩格縮排、格式嚴格為 `  - **<鍵>**：<值>` 的欄位行，每個任務每個鍵只略過第一次出現，且：
        狀態：值完全是 `🟡 進行中`，或 `⚪ 不做（…）`（task_cli close 寫的格式）
        完成日期／實作紀錄 / 證據：任務已勾選時略過（完成日期另須是 YYYY-MM-DD）；未勾選時只有值為空，或完全等於 PLACEHOLDER_VALUES 的固定佔位字串才略過
    其餘一律照算：重複的欄位行、更深或不同縮排、鍵名前後有空白、半形冒號、續行、非標準的值。
    剩下的窗口只有：關閉理由（`⚪ 不做（…）` 括號裡）與已完成任務的單行證據、完成日期。這兩處文字不受審查保護；
    未完成任務的佔位只認固定字串，不再有可任意填字的窗口。"""
    lines = text.replace("\r\n", "\n").split("\n")
    fm_end = bi.frontmatter_end(lines)
    meta_idx = bi.find_status_meta_line(lines)
    body_idx = bi.find_status_body_line(lines)
    labels = set(bi.STATUS_BODY_LABELS.values())
    out: list[str] = []
    fence: str | None = None
    in_task = False  # 狀態欄位只在任務區塊內略過；別處同名的行照算，不能拿來藏內容
    task_done = False
    seen: set[str] = set()  # 這個任務已經出現過的欄位鍵（只有第一次出現可能被略過）
    for i, line in enumerate(lines):
        if i <= fm_end:
            if i == meta_idx:
                rest = bi.STATUS_META.match(line)["rest"].strip()
                if not rest:
                    continue  # 只有值、沒有註解：整行略過（與註解以外的內容同一個雜湊）
                line = "status: " + rest
            out.append(line.rstrip())
            continue
        opened_here = fence is None
        fence, in_fence = bi.fence_step(fence, line)
        if in_fence:
            if opened_here and not line.startswith(" "):
                in_task = False  # 頂層圍欄結束目前任務的欄位區（與 bi.parse_note 一致）
        else:
            task_match = bi.TASK_LINE.match(line)
            if task_match:
                in_task = True
                task_done = task_match["box"] in "xX"
                seen = set()
            elif line.strip() and not line.startswith(" "):
                in_task = False
            f = STATE_FIELD_LINE.match(line) if in_task else None
            if f:
                key, first = f["key"], f["key"] not in seen
                seen.add(key)
                if first and _state_value_skippable(key, f["value"], task_done):
                    continue
            if i == body_idx and line[len(bi.STATUS_BODY_PREFIX):].strip() in labels:
                continue
            if in_task:
                line = TASK_BOX.sub("- [ ] ", line)
        out.append(line.rstrip())
    return "\n".join(out).strip() + "\n"


def content_hash(text: str) -> str:
    return hashlib.sha256(analysis_text(text).encode("utf-8")).hexdigest()


def reviews_dir(root: Path | None = None) -> Path:
    return (root or bi.REPO_ROOT) / REVIEWS_DIRNAME


def load_legacy(root: Path | None = None) -> tuple[dict[str, str], list[str]]:
    path = reviews_dir(root) / LEGACY_BASELINE_NAME
    if not path.exists():
        return {}, []  # 沒有基準＝所有筆記都要審（比較嚴，不是放寬）
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != LEGACY_BASELINE_SHA256:
        return {}, [f"reviews/{LEGACY_BASELINE_NAME}: 內容與 tools/review_ledger.py 的 LEGACY_BASELINE_SHA256 不符"
                    "（基準凍結，不可增改；免審名單變更要改常數並在 REVIEW.md 說明）"]
    try:
        data = json.loads(raw.decode("utf-8"))
    except ValueError as e:
        return {}, [f"reviews/{LEGACY_BASELINE_NAME}: 不是合法 JSON：{e}"]
    if not isinstance(data, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in data.get("notes", {}).items()):
        return {}, [f"reviews/{LEGACY_BASELINE_NAME}: 格式需為 {{\"notes\": {{slug: sha256}}}}"]
    return dict(data["notes"]), []


def load_ledger(slug: str, root: Path | None = None) -> tuple[list[dict], list[str]]:
    path = reviews_dir(root) / f"{slug}.json"
    if not path.exists():
        return [], []
    name = f"reviews/{slug}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return [], [f"{name}: 不是合法 JSON：{e}"]
    if not isinstance(data, dict) or data.get("note") != slug or not isinstance(data.get("reviews"), list):
        return [], [f"{name}: 格式需為 {{\"note\": \"{slug}\", \"reviews\": [...]}}"]
    return data["reviews"], []


# ---------- 報告檔：結果區塊與 header ----------

def last_json_block(text: str) -> dict:
    """報告最後一個 ```json 區塊（review_pipeline.parse_result 與驗證器共用，兩邊讀到的是同一份）。"""
    blocks = JSON_BLOCK.findall(text)
    if not blocks:
        raise ValueError("報告最後沒有 ```json 結果區塊")
    try:
        data = json.loads(blocks[-1])
    except ValueError as e:
        raise ValueError(f"結果區塊不是合法 JSON：{e}") from None
    if not isinstance(data, dict):
        raise ValueError("結果區塊需為 JSON 物件")
    return data


def report_header(body: str) -> tuple[dict[str, str], list[str]]:
    """報告開頭（第一條 `---` 之前）逐行解析 `- reviewer:`、`- content_sha256:`、`- role:`（ingest 寫的格式）。
    只認 header 區的行，不接受「字串出現在內文任何地方」。回傳 (欄位, 錯誤)。"""
    lines = body.replace("\r\n", "\n").split("\n")
    if "---" not in lines:
        return {}, ["沒有 `---` 分隔線，找不到報告 header"]
    fields: dict[str, str] = {}
    errs: list[str] = []
    for line in lines[: lines.index("---")]:
        m = HEADER_FIELD.match(line)
        if not m:
            continue
        key, value = m["key"], m["value"].strip()
        if key == "role":
            value = re.split(r"[；;]", value)[0].strip()  # `- role: review；lane: codex；scope: …`
        if key in fields:
            errs.append(f"header 的 {key} 出現不只一次")
        fields[key] = value
    return fields, errs


def _scope_set(value) -> set[str] | None:
    if isinstance(value, list) and all(isinstance(s, str) for s in value):
        return set(value)
    return None


def _report_errors(where: str, report: str, r: dict, body: str) -> list[str]:
    """報告內容要和紀錄一致：header 的身分、雜湊、角色，結果區塊的 verdict、更正數、範圍。"""
    errs: list[str] = []
    header, herrs = report_header(body)
    errs.extend(f"{where}: 報告 {report} {e}" for e in herrs)
    for key in ("reviewer", "content_sha256", "role"):
        if header.get(key) != r.get(key):
            errs.append(f"{where}: 報告 {report} 的 header {key}（{header.get(key)!r}）與紀錄（{r.get(key)!r}）不同"
                        "（不能拿別篇或別次的報告充數）")
    try:
        res = last_json_block(body)
    except ValueError as e:
        return errs + [f"{where}: 報告 {report} {e}"]
    findings = res.get("findings")
    if res.get("verdict") != r.get("verdict"):
        errs.append(f"{where}: 報告 {report} 的 verdict（{res.get('verdict')!r}）與紀錄（{r.get('verdict')!r}）不同")
    corrections = res.get("corrections")
    if (type(corrections) is not int or corrections != r.get("corrections") or not isinstance(findings, list)
            or corrections != len(findings)):
        errs.append(f"{where}: 報告 {report} 的 corrections（{corrections!r}）、findings 筆數與紀錄的 corrections（{r.get('corrections')!r}）不一致")
    revision = r.get("revision")
    if revision:
        if (not isinstance(revision, dict) or not SHA256.fullmatch(str(revision.get("before_sha256", "")))
                or not isinstance(revision.get("diff"), str) or not revision.get("diff", "").strip()
                or not revision.get("revised_by") == r.get("reviewer")
                or revision.get("after_sha256") != r.get("content_sha256")):
            errs.append(f"{where}: 審修 revision 身分、雜湊或 diff 不合法")
        elif revision["diff"] not in body:
            errs.append(f"{where}: 報告缺少同筆審修 diff")
        if r.get("verdict") == "pass" and (not isinstance(findings, list) or any(not isinstance(f, dict) or f.get("fixed") is not True for f in findings)):
            errs.append(f"{where}: 審修 pass 的 findings 必須全部 fixed: true")
    res_scope, entry_scope = _scope_set(res.get("scope")), _scope_set(r.get("scope"))
    if res_scope is None or res_scope != entry_scope:
        errs.append(f"{where}: 報告 {report} 的 scope（{res.get('scope')!r}）與紀錄（{r.get('scope')!r}）不同")
    return errs


@dataclass
class ReviewState:
    slug: str
    content_sha256: str
    governed: bool  # False＝內容與舊筆記基準相同，免審
    reviewed: bool = False
    needs: list[str] = field(default_factory=list)  # 還缺什麼（給 queue 與錯誤訊息）
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    authors: list[Identity] = field(default_factory=list)
    overdue: bool = False  # 待審超過寬限
    overdue_error: str = ""  # 寬限逾期的錯誤訊息（已在 errors 裡）
    covered: set[str] = field(default_factory=set)  # 現行內容已有 pass 的範圍
    task_errors: list[str] = field(default_factory=list)  # 待審期間任務被結案或認領（已在 errors 裡）
    flagged: bool = False  # 免審舊筆記，但現行內容有未解決的 changes_requested（視為待審）
    since: dt.date | None = None  # 待審起算日

    @property
    def pending(self) -> bool:
        return (self.governed or self.flagged) and not self.reviewed


def _validate_entry(name: str, idx: int, r, slug: str, root: Path, today: dt.date, sha: str,
                    note_claim: str) -> tuple[Identity | None, list[str]]:
    where = f"{name} 第 {idx + 1} 筆"
    if not isinstance(r, dict):
        return None, [f"{where}: 需為物件"]
    errs = []
    ident = parse_identity(str(r.get("reviewer", "")))
    if ident and ident.runtime == "legacy":
        errs.append(f"{where}: reviewer 不能是 legacy 佔位身分")
    elif ident and ident.runtime not in REVIEWER_RUNTIMES:
        errs.append(f"{where}: reviewer 的 runtime 只接受 {'/'.join(REVIEWER_RUNTIMES)}（管線只有 codex 道與 chrome 道；"
                    f"{ident.runtime} 可以當作者，不能當審查者；維護者本人審查不走這套紀錄：直接改筆記，再由管線審）")
    elif ident and ident.runtime == "antigravity" and not UUID.match(ident.session):
        errs.append(f"{where}: antigravity 審查者的 session 要是 relay 投遞收據裡完整的 conversation UUID")
    if not ident:
        errs.append(f"{where}: reviewer 需為 <runtime>/<model>@<session>，runtime 為 {'/'.join(REVIEWER_RUNTIMES)}，session 要完整 UUID")
    if r.get("hash_version") != HASH_VERSION:
        errs.append(f"{where}: hash_version 需為 {HASH_VERSION}（現在是 {r.get('hash_version')!r}）；"
                    "雜湊算法改版要寫遷移（重算基準、把仍對應現行內容的紀錄重新派審），不能讓舊紀錄靜默失效")
    d = _date(r.get("reviewed_at"))
    if not d or d > today:
        errs.append(f"{where}: reviewed_at 需為不晚於今天的 YYYY-MM-DD")
    if r.get("role") not in ROLES:
        errs.append(f"{where}: role 需為 {'/'.join(ROLES)}")
    scope = r.get("scope")
    if not isinstance(scope, list) or not scope or any(s not in SCOPES for s in scope) or len(set(scope)) != len(scope):
        errs.append(f"{where}: scope 需為 {'/'.join(SCOPES)} 的非空子集")
    elif r.get("role") == "audit" and not set(REQUIRED_SCOPES).issubset(set(scope)):
        errs.append(f"{where}: audit 的 scope 必須涵蓋核心範圍（{'/'.join(REQUIRED_SCOPES)}）")
    if not SHA256.match(str(r.get("content_sha256", ""))):
        errs.append(f"{where}: content_sha256 需為 64 碼小寫十六進位")
    if r.get("verdict") not in VERDICTS:
        errs.append(f"{where}: verdict 需為 {'/'.join(VERDICTS)}")
    for key in ("source_review", "author_claim"):
        if r.get(key) not in SOURCE_REVIEW_VALUES:
            errs.append(f"{where}: {key} 需為 {'/'.join(SOURCE_REVIEW_VALUES)}")
    if r.get("content_sha256") == sha and r.get("author_claim") in SOURCE_REVIEW_VALUES and r.get("author_claim") != note_claim:
        errs.append(f"{where}: author_claim（{r.get('author_claim')}）與筆記現在的 source_review（{note_claim or '未填'}）不同"
                    "（author_claim 由 ingest 從筆記讀取，不能由審查者自填）")
    corrections = r.get("corrections")
    if not isinstance(corrections, int) or isinstance(corrections, bool) or corrections < 0:
        errs.append(f"{where}: corrections 需為非負整數")
    elif r.get("verdict") == "pass" and corrections > 0 and not r.get("revision"):
        errs.append(f"{where}: verdict 為 pass 卻有 {corrections} 處更正；有更正就是 changes_requested，修完再審")
    if r.get("role") == "audit" and ident and not ident.strong:
        errs.append(f"{where}: audit 要由強模型執行（{ident.model} 不在強模型清單）")
    report = str(r.get("report", ""))
    prefix = f"{REVIEWS_DIRNAME}/{REPORTS_DIRNAME}/{slug}/"
    report_path = root / report
    if not report.startswith(prefix) or ".." in Path(report).parts or not report.endswith(".md"):
        errs.append(f"{where}: report 需為 {prefix}<檔名>.md")
    elif not report_path.is_file():
        errs.append(f"{where}: 報告檔不存在 {report}")
    else:
        errs.extend(_report_errors(where, report, r, report_path.read_text(encoding="utf-8", errors="ignore")))
    return ident, errs


def _unfinished_task_errors(note: bi.Note) -> list[str]:
    """受管筆記（不在基準、或內容與基準不同）的任務欄位規則；免審舊筆記不套用（原樣凍結）。讓問題在作者提交時就被擋：
    1. 未完成任務的「完成日期」「實作紀錄 / 證據」只能是空值或範本佔位字串。其他文字會算進分析內容雜湊，
       等到有人 task_cli complete 時雜湊才變、已審筆記失效。任務已是 `⚪ 不做`（已關閉）時，不要叫人結案，
       要把證據移到關閉理由或正文。
    2. 同一任務的同一欄位（狀態、完成日期、實作紀錄 / 證據）不可重複出現：build_index 取最後一次、雜湊看第一次，兩邊會對不上。
    3. 「狀態」欄位只接受：沒有這行、`🟡 進行中`、或嚴格符合 task_cli close 寫出的 `⚪ 不做（…）`；
       縮排不對、半形冒號的狀態行也報錯。"""
    name = note.path.name
    errs = []
    for t in note.tasks:
        if t.done:
            continue
        for key in ("完成日期", "實作紀錄 / 證據"):
            v = t.fields.get(key, "").strip()
            if v and v not in PLACEHOLDER_VALUES:
                fix = ("這個任務已是 ⚪ 不做（已關閉）：把證據移到關閉理由（狀態行括號裡）或正文，這兩欄留空或放範本佔位" if t.archived
                       else "要寫實作紀錄請在結案時用 task_cli complete")
                errs.append(f"{name}: {t.id} 未完成任務的「{key}」是 {v[:40]!r}；未完成任務的這兩欄只能是空的或範本佔位字串"
                            f"（{'、'.join(sorted(PLACEHOLDER_VALUES))}）；{fix}")
    fence: str | None = None
    task_id: str | None = None
    seen: dict[str, int] = {}
    for line in note.path.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n"):
        opened_here = fence is None
        fence, in_fence = bi.fence_step(fence, line)
        if in_fence:
            if opened_here and not line.startswith(" "):
                task_id = None
            continue
        m = bi.TASK_LINE.match(line)
        if m:
            task_id, seen = m["id"], {}
            continue
        if task_id is None:
            continue
        if line.strip() and not line.startswith(" "):
            task_id = None
            continue
        f = bi.TASK_FIELD.match(line)
        key = f["key"].strip() if f else ""
        if key not in ("狀態", "完成日期", "實作紀錄 / 證據"):
            continue
        seen[key] = seen.get(key, 0) + 1
        if seen[key] == 2:
            errs.append(f"{name}: {task_id} 的「{key}」欄位重複出現；build_index 取最後一次、審查雜湊看第一次，兩邊會對不上，每個任務每個欄位只能有一行")
        if key == "狀態":
            sm = STATE_FIELD_LINE.match(line)
            v = sm["value"].strip() if sm else ""
            if not sm or not (v == "🟡 進行中" or CLOSED_STATUS.match(v)):
                errs.append(f"{name}: {task_id} 的「狀態」行不合格式（{line.strip()[:50]!r}）；只接受沒有這行、"
                            "`  - **狀態**：🟡 進行中`（兩格縮排、全形冒號），或 task_cli close 寫的 `  - **狀態**：⚪ 不做（理由）`")
    return list(dict.fromkeys(errs))


def _first_date(text: str) -> dt.date | None:
    m = re.search(r"\d{4}-\d{2}-\d{2}", str(text))
    return _date(m.group(0)) if m else None


def _task_errors(note: bi.Note, st: ReviewState, in_legacy: bool) -> list[str]:
    """待審期間任務不可手動結案或認領：任務可能建立在還沒查核的前提上（task_cli 也鎖，這裡是事後驗證）。"""
    if st.since is None:
        return []
    name = note.path.name
    errs = []
    for t in note.tasks:
        if t.done:
            d = _first_date(t.fields.get("完成日期", ""))
            if d is None and in_legacy:
                continue  # 舊筆記的完成日期格式五花八門，讀不出來就無從判斷
            if d is None or d >= st.since:
                errs.append(f"{name}: {t.id} 在審查通過前結案（完成日期 {d or '讀不出來'}，待審起算 {st.since}）；"
                            "任務要等審查通過才能完成（關閉不受限）"
                            + ("；改過內容的舊筆記要填 revised_at，完成日期早於它的任務不受影響" if in_legacy else ""))
        elif t.in_progress and not in_legacy:
            errs.append(f"{name}: {t.id} 在審查通過前被認領（進行中）；任務要等審查通過才能認領")
    return errs


def _add_task_errors(note: bi.Note, st: ReviewState, legacy: dict[str, str]) -> None:
    if st.pending:
        st.task_errors = _task_errors(note, st, note.slug in legacy)
        st.errors.extend(st.task_errors)
        st.errors = list(dict.fromkeys(st.errors))


def has_actionable_tasks(note: bi.Note) -> bool:
    """筆記是否有需要落地的任務（非空、且非全部合法關閉）。
    純閱讀（無任務）或全部已合法關閉（archived）的筆記免獨立審查；
    含未完成、進行中或已勾選完成任務的筆記仍納管，避免「未審先勾完成」繞過審查。"""
    if not note.tasks:
        return False
    return any(not t.archived or not CLOSED_STATUS.match(t.fields.get("狀態", "").strip()) for t in note.tasks)


def evaluate(note: bi.Note, legacy: dict[str, str], today: dt.date, root: Path | None = None,
             backfill: bool = False) -> ReviewState:
    """一篇筆記的審查狀態與錯誤。規則見 docs/review-pipeline-plan.md 第 2.2、2.5 節。

    backfill=True：給 review_pipeline 補審免審舊筆記用，當成受管筆記算出還缺什麼（作者用 legacy 佔位、不算寬限）。"""
    root = root or bi.REPO_ROOT
    slug = note.slug
    text = note.path.read_text(encoding="utf-8")
    sha = content_hash(text)
    # 2026-12-05 分級規則：無待辦／純閱讀／全部合法關閉的筆記不納管（仍檢查既有紀錄檔完整性與防自審）
    governed = (legacy.get(slug) != sha) and has_actionable_tasks(note)
    st = ReviewState(slug=slug, content_sha256=sha, governed=governed)
    name = note.path.name
    reviews, ledger_errs = load_ledger(slug, root)
    st.errors.extend(ledger_errs)

    authors, bad = parse_identities(note.meta.get("written_by", ""))
    if any(a.runtime == "legacy" for a in authors) and slug not in legacy:
        st.errors.append(f"{name}: written_by 的 {LEGACY_AUTHOR} 只能用在制度上線前就有的筆記（reviews/{LEGACY_BASELINE_NAME}）")
    # 2026-12-19：舊筆記目前內容正是審查紀錄裡的審＋修結果時，修改者已記在 revised_by 與該筆紀錄，
    # 審查者不進 written_by（避免變成自審），作者沿用 legacy 佔位。
    review_revised = slug in legacy and any(
        isinstance(r, dict) and r.get("revision") and r.get("content_sha256") == sha for r in reviews)
    if review_revised and not bad and all(a.runtime == "legacy" for a in authors):
        authors = [parse_identity(LEGACY_AUTHOR)]
    elif governed and authors and all(a.runtime == "legacy" for a in authors):
        st.errors.append(f"{name}: 舊筆記的內容改過了，written_by 除了 {LEGACY_AUTHOR} 還要加上改的人（; <runtime>/<model>@<session>）")
    if backfill and not governed and not authors:
        authors = [parse_identity(LEGACY_AUTHOR)]
    st.authors = authors
    author_sessions = [a.session for a in authors]
    if governed:
        if bad or not authors:
            st.errors.append(
                f"{name}: frontmatter 'written_by' 需列出寫過內容的 agent（<runtime>/<model>@<session>，多人以 ; 分隔；"
                "claude／codex 的 session 要完整 UUID，不可縮寫）"
                + (f"；不合法：{', '.join(bad)}" if bad else "")
                + ("。這篇是改過內容的舊筆記，改的人要把自己加進去並填 revised_at" if slug in legacy else "")
            )
    if governed:
        st.errors.extend(_unfinished_task_errors(note))
    analyzed = _date(note.meta.get("analyzed_at"))
    revised_raw = note.meta.get("revised_at")
    revised = _date(revised_raw) if revised_raw else None
    if analyzed and analyzed > today:
        st.errors.append(f"{name}: analyzed_at {analyzed} 晚於今天")
    if revised_raw:
        if not revised:
            st.errors.append(f"{name}: revised_at 需為 YYYY-MM-DD")
        elif revised > today or (analyzed and revised < analyzed):
            st.errors.append(f"{name}: revised_at {revised} 需介於 analyzed_at 與今天之間")
    note_sr = str(note.meta.get("source_review", "")).strip()

    # 逐筆驗證紀錄（舊雜湊的紀錄也要合法：紀錄只追加，不能有壞資料）
    idents: list[Identity | None] = []
    prev_date = None
    for idx, r in enumerate(reviews):
        ident, errs = _validate_entry(f"reviews/{slug}.json", idx, r, slug, root, today, sha, note_sr)
        st.errors.extend(errs)
        if isinstance(r, dict) and r.get("revision") and r.get("content_sha256") == sha:
            if note.meta.get("revised_by") != r.get("reviewer") or str(note.meta.get("revised_at")) != r.get("reviewed_at"):
                st.errors.append(f"reviews/{slug}.json 第 {idx + 1} 筆: 審修 revised_by／revised_at 與同筆紀錄不符")
        idents.append(ident)
        d = _date(r.get("reviewed_at")) if isinstance(r, dict) else None
        if d and prev_date and d < prev_date:
            st.errors.append(f"reviews/{slug}.json 第 {idx + 1} 筆: reviewed_at 早於前一筆（紀錄只能追加）")
        if d and analyzed and d < analyzed:
            st.errors.append(f"reviews/{slug}.json 第 {idx + 1} 筆: reviewed_at 早於筆記的 analyzed_at")
        prev_date = d or prev_date

    # 獨立性：審查者不是作者；audit 不是自上次 audit 以來的審查者
    cycle_sessions: list[str] = []
    for idx, (r, ident) in enumerate(zip(reviews, idents)):
        if not ident or not isinstance(r, dict):
            continue
        s = ident.session
        current = r.get("content_sha256") == sha
        if current and any(same_session(s, a) for a in author_sessions):
            st.errors.append(f"reviews/{slug}.json 第 {idx + 1} 筆: 審查者 {ident} 也在 written_by，不能審自己寫的內容")
        if r.get("role") == "audit":
            if any(same_session(s, c) for c in cycle_sessions):
                st.errors.append(f"reviews/{slug}.json 第 {idx + 1} 筆: audit 的 session 與同輪審查者相同，覆核要換人")
            if r.get("verdict") == "pass":
                cycle_sessions = []
        else:
            cycle_sessions.append(s)

    if not governed and not backfill:
        return _evaluate_exempt(note, st, reviews, idents, sha, today)
    start = max((d for d in (analyzed, revised) if d), default=dt.date.min)
    st.since = start
    if st.errors:
        st.needs.append("先修正上列錯誤")
        st.errors = list(dict.fromkeys(st.errors))
        _add_task_errors(note, st, legacy)
        return st

    cur = [(i, r, ident) for i, (r, ident) in enumerate(zip(reviews, idents)) if r.get("content_sha256") == sha]
    passes = [(i, r, ident) for i, r, ident in cur if r["verdict"] == "pass"]
    audit_pass_idx = [i for i, r, _ in cur if r["role"] == "audit" and r["verdict"] == "pass"]
    for i, r, _ in passes:
        if r["source_review"] != note_sr:
            st.errors.append(
                f"reviews/{slug}.json 第 {i + 1} 筆: 審查判定 source_review 為 {r['source_review']}，筆記寫 {note_sr}；筆記要照審查結論改，改完再審"
            )
    if not passes:
        st.needs.append("審查（現行內容沒有 pass 紀錄）")
    for i, r, _ in cur:
        if r["verdict"] == "changes_requested" and not any(j > i for j in audit_pass_idx):
            st.needs.append(f"修正後再審（第 {i + 1} 筆要求修改，報告 {r['report']}）")
    covered = {s for _, r, _ in passes for s in r["scope"]}
    st.covered = covered
    missing = [s for s in REQUIRED_SCOPES if s not in covered]
    if passes and missing:
        st.needs.append(f"補審範圍 {'/'.join(missing)}")

    last_audit_any = max((i for i, r in enumerate(reviews) if r["role"] == "audit" and r["verdict"] == "pass"), default=-1)
    triggers = []
    for i in range(last_audit_any + 1, len(reviews)):
        r, ident = reviews[i], idents[i]
        if r["role"] != "review":
            continue
        if ident and not ident.strong:
            triggers.append(f"第 {i + 1} 筆審查者 {ident.model} 不是強模型")
    if triggers:
        st.needs.append("強模型覆核 audit（" + "；".join(triggers) + "）")
    st.errors = list(dict.fromkeys(st.errors))
    st.reviewed = not st.needs and not st.errors
    _add_task_errors(note, st, legacy)
    return _grace(st, note, today)


def _evaluate_exempt(note: bi.Note, st: ReviewState, reviews: list, idents: list, sha: str, today: dt.date) -> ReviewState:
    """內容與舊筆記基準相同的免審筆記。下列四種補審結論不可被忽略，視為待審（flagged）；
    內容還沒被改，所以不要求 written_by：
    1. 該筆記的紀錄檔有任何錯誤（格式錯、壞資料）：不可因提早 return 變回不待審；
    2. 現行雜湊上的 pass 紀錄，source_review 與筆記現值不同（例如審查者把 full 下修）；
    3. 現行雜湊上有未被後續 audit pass 推翻的 changes_requested；
    4. （不算待審）只是「還沒審完」——缺範圍、需要 audit 但還沒做——維持免審，只在 queue --legacy 出現。
    寬限從相關那筆紀錄的 reviewed_at 起算（紀錄檔壞到讀不出日期時，用最早的可讀日期，再不行用 analyzed_at）。"""
    st.errors = list(dict.fromkeys(st.errors))
    note_sr = str(note.meta.get("source_review", "")).strip()
    since: list[dt.date] = []
    if any(e.startswith(f"{REVIEWS_DIRNAME}/") for e in st.errors):
        dates = [d for d in (_date(r.get("reviewed_at")) if isinstance(r, dict) else None for r in reviews) if d]
        since.append(min(dates) if dates else (_date(note.meta.get("analyzed_at")) or today))
        st.needs.append("先修正上列錯誤")
    else:
        cur = [(i, r) for i, r in enumerate(reviews) if r.get("content_sha256") == sha]
        audit_pass_idx = [i for i, r in cur if r["role"] == "audit" and r["verdict"] == "pass"]
        open_idx = [i for i, r in cur if r["verdict"] == "changes_requested" and not any(j > i for j in audit_pass_idx)]
        for i in open_idx:
            st.needs.append(f"修正後再審（第 {i + 1} 筆要求修改，報告 {reviews[i]['report']}）")
            since.append(_date(reviews[i]["reviewed_at"]))
        for i, r in cur:
            if r["verdict"] == "pass" and r["source_review"] != note_sr:
                st.errors.append(
                    f"reviews/{note.slug}.json 第 {i + 1} 筆: 審查判定 source_review 為 {r['source_review']}，筆記寫 {note_sr}；"
                    "筆記要照審查結論改，改完再審")
                st.needs.append(f"筆記要照第 {i + 1} 筆的審查結論改 source_review")
                since.append(_date(r["reviewed_at"]))
        # 給 review_pipeline 判斷「同一版已有 pass 卻還有退修」的衝突（要派 audit），跟受管筆記同義
        st.covered = {s for _, r in cur if r["verdict"] == "pass" for s in r.get("scope", [])}
    if not since:
        return st
    st.flagged = True
    st.since = min(since)
    _add_task_errors(note, st, {note.slug: sha})  # 免審筆記一定在基準裡
    return _grace(st, note, today)


def _grace(st: ReviewState, note: bi.Note, today: dt.date) -> ReviewState:
    """開工前才審；不因等待時間發出警告。"""
    return st


# ---------- 已提交的紀錄與報告不可改動（只追加）----------

def _git(root: Path, *args: str):
    try:
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=60, creationflags=NO_WINDOW)
    except (OSError, subprocess.SubprocessError):
        return None


def history_bases(root: Path) -> tuple[list[tuple[str, str]], list[str]]:
    """只追加檢查的比對基準 ([(標籤, commit)], 錯誤)，存在才比、重複的只留一個：
    HEAD（工作樹未提交的改動）、環境變數 AI_INBOX_REVIEW_BASE 指的 commit（CI 用：push 前的 main 或 PR 的 base），
    以及 `git merge-base HEAD origin/main`（本機分支上已提交但還沒進 main 的改動）。
    本機的 HEAD、merge-base 基準不存在就略過。AI_INBOX_REVIEW_BASE 有設、不是空白也不是全零時，
    若該 commit 抓不到或不是 HEAD 的祖先（force-push 改寫了 main），就報錯而不是默默略過：
    否則 force-push 能讓整個只追加檢查失效。全零（新分支的第一次 push）、空白、未設仍略過。"""
    errors: list[str] = []
    candidates = [("HEAD", "HEAD")]
    env = os.environ.get("AI_INBOX_REVIEW_BASE", "").strip()
    env_is_real = bool(env) and set(env) != {"0"}
    if env_is_real:
        candidates.append(("AI_INBOX_REVIEW_BASE", env))
    mb = _git(root, "merge-base", "HEAD", "origin/main")
    if mb is not None and mb.returncode == 0 and mb.stdout.strip():
        candidates.append(("merge-base origin/main", mb.stdout.strip()))
    out: list[tuple[str, str]] = []
    for label, ref in candidates:
        r = _git(root, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}")
        sha = r.stdout.strip() if r is not None and r.returncode == 0 else ""
        if label == "AI_INBOX_REVIEW_BASE" and env_is_real:
            anc = _git(root, "merge-base", "--is-ancestor", sha, "HEAD") if sha else None
            if not sha or anc is None or anc.returncode != 0:
                errors.append(f"審查紀錄只追加檢查的比對基準 AI_INBOX_REVIEW_BASE={env} 抓不到或不是 HEAD 的祖先"
                              "（可能是 force-push 改寫了 main，或 checkout 太淺）；只追加檢查無法進行")
                continue
        if sha and all(sha != s for _, s in out):
            out.append((label, sha))
    return out, errors


def _under_removed(rel: str, removed: set[str]) -> bool:
    """reviews/<slug>.json 或 reviews/reports/<slug>/… 是否屬於已登記移出（且筆記已不在）的 slug。"""
    parts = rel.split("/")
    if len(parts) == 2 and parts[1].endswith(".json"):
        return parts[1][: -len(".json")] in removed
    return len(parts) >= 4 and parts[1] == REPORTS_DIRNAME and parts[2] in removed


REMOVE_HINT = f"（筆記要移出 repo 請在 {REVIEWS_DIRNAME}/{REMOVED_NAME} 登記）"


def _batch_ledgers(root: Path, base: str, paths: list[str]) -> dict[str, str]:
    """Read a fixed commit in one Git process. Fall back to git show on any framing error."""
    if not paths or any("\n" in path or "\r" in path for path in paths):
        return {}
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "cat-file", "--batch"],
            input="".join(f"{base}:{path}\n" for path in paths).encode("utf-8"),
            capture_output=True, timeout=60, creationflags=NO_WINDOW, check=True,
        )
        stream = io.BytesIO(proc.stdout)
        result = {}
        for path in paths:
            _, kind, size = stream.readline().split()
            if kind != b"blob" or not size.isdigit():
                return {}
            payload = stream.read(int(size))
            if stream.read(1) != b"\n":
                return {}
            result[path] = payload.decode("utf-8", errors="replace")
        return result if not stream.read(1) else {}
    except (OSError, subprocess.SubprocessError, ValueError, OverflowError):
        return {}


def committed_history_errors(root: Path, removed: set[str] = frozenset()) -> list[str]:
    """git 可用且 root 就是 repo 根目錄時，對每個比對基準（history_bases）要求：
    基準上的 reviews/<slug>.json 的 reviews 陣列必須是現行陣列的前綴（不可改、刪、重排），
    reviews/removed.json 的 removed 陣列同樣只追加；
    基準上已存在的 reviews/reports/** 沒被改或刪（只看 M／D／T；新檔、已 git add 的新檔不算）。
    removed：已登記移出且 notes/<slug>.md 已不存在的 slug，它們的紀錄檔與報告被刪除不算違反。
    git 不可用或檔案不在基準上就略過。"""
    top = _git(root, "rev-parse", "--show-toplevel")
    if top is None or top.returncode != 0:
        return []
    try:
        if not os.path.samefile(top.stdout.strip(), root):
            return []
    except OSError:
        return []
    bases, errors = history_bases(root)
    for label, base in bases:
        tree = _git(root, "ls-tree", "-r", "--name-only", "-z", base, "--", REVIEWS_DIRNAME)
        if tree is None or tree.returncode != 0:
            continue
        paths = [p for p in tree.stdout.split("\0") if p.count("/") == 1 and p.endswith(".json")
                 and p != f"{REVIEWS_DIRNAME}/{LEGACY_BASELINE_NAME}"
                 and (p == f"{REVIEWS_DIRNAME}/{REMOVED_NAME}" or not _under_removed(p, removed))]
        blobs = _batch_ledgers(root, base, paths)
        for rel in paths:
            is_removed_list = rel == f"{REVIEWS_DIRNAME}/{REMOVED_NAME}"
            key = "removed" if is_removed_list else "reviews"
            raw = blobs.get(rel)
            if raw is None:
                old_raw = _git(root, "show", f"{base}:{rel}")
                if old_raw is None or old_raw.returncode != 0:
                    errors.append(f"{rel}: 無法讀取已提交的紀錄（對照 {label}）")
                    continue
                raw = old_raw.stdout
            try:
                old = json.loads(raw)[key]
            except (ValueError, KeyError, TypeError):
                continue
            path = root / rel
            if not path.is_file():
                errors.append(f"{rel}: 已提交的審查紀錄被刪除（對照 {label}；紀錄只能在尾端追加）{REMOVE_HINT}")
                continue
            try:
                cur = json.loads(path.read_text(encoding="utf-8"))[key]
            except (ValueError, KeyError, TypeError):
                continue  # 壞掉的格式由 load_ledger／load_removed 報
            if not isinstance(old, list) or not isinstance(cur, list) or cur[: len(old)] != old:
                errors.append(f"{rel}: 已提交的審查紀錄被改動、刪除或重排（對照 {label}；紀錄只能在尾端追加）")
        diff = _git(root, "diff", "--name-only", "-z", "--no-renames", "--diff-filter=MDT", base, "--",
                    f"{REVIEWS_DIRNAME}/{REPORTS_DIRNAME}")
        if diff is not None and diff.returncode == 0:
            errors.extend(f"{p}: 已提交的審查報告被改動或刪除（對照 {label}；報告只能新增）{REMOVE_HINT}"
                          for p in diff.stdout.split("\0") if p and not _under_removed(p, removed))
    return list(dict.fromkeys(errors))


def load_removed(root: Path, today: dt.date) -> tuple[set[str], list[str]]:
    """reviews/removed.json：`{"removed": [{"slug", "removed_at", "reason"}]}`（只追加；檔案不存在視為空）。
    回傳 (已登記的 slug, 錯誤)。每筆要有三個欄位，日期合法且不晚於今天。"""
    path = reviews_dir(root) / REMOVED_NAME
    if not path.is_file():
        return set(), []
    name = f"{REVIEWS_DIRNAME}/{REMOVED_NAME}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return set(), [f"{name}: 不是合法 JSON：{e}"]
    if not isinstance(data, dict) or not isinstance(data.get("removed"), list):
        return set(), [f"{name}: 格式需為 {{\"removed\": [{{\"slug\": ..., \"removed_at\": \"YYYY-MM-DD\", \"reason\": ...}}]}}"]
    slugs: set[str] = set()
    errors: list[str] = []
    for i, e in enumerate(data["removed"]):
        where = f"{name} 第 {i + 1} 筆"
        if not isinstance(e, dict) or not all(isinstance(e.get(k), str) and e.get(k).strip() for k in ("slug", "removed_at", "reason")):
            errors.append(f"{where}: 需為物件，slug、removed_at、reason 三個欄位都要有非空字串")
            continue
        d = _date(e["removed_at"])
        if not d or d > today:
            errors.append(f"{where}: removed_at 需為不晚於今天的 YYYY-MM-DD")
        slugs.add(e["slug"])
    return slugs, errors


def evaluate_all(notes: list[bi.Note], today: dt.date | None = None, root: Path | None = None) -> tuple[dict[str, ReviewState], list[str]]:
    """全部筆記的審查狀態，以及與單篇無關的錯誤（基準被改、孤兒紀錄、已提交的紀錄被改動、移出清單）。"""
    root = root or bi.REPO_ROOT
    today = today or bi.repo_today()
    legacy, errors = load_legacy(root)
    states = {n.slug: evaluate(n, legacy, today, root) for n in notes}
    removed, removed_errors = load_removed(root, today)
    errors.extend(removed_errors)
    for slug in sorted(removed & set(states)):
        errors.append(f"{REVIEWS_DIRNAME}/{REMOVED_NAME}: {slug} 已登記移出，但 notes/{slug}.md 又出現了；"
                      "同名筆記不可復活（否則刪掉紀錄再放回，舊筆記就能回到免審）")
    gone = removed - set(states)  # 已登記移出且筆記確實不在：紀錄檔與報告可以刪、留著也不算孤兒
    rdir = reviews_dir(root)
    if rdir.is_dir():
        for p in sorted(rdir.glob("*.json")):
            if p.name in (LEGACY_BASELINE_NAME, REMOVED_NAME):
                continue
            if p.stem not in states and p.stem not in gone:
                errors.append(f"reviews/{p.name}: 對應的筆記 notes/{p.stem}.md 不存在{REMOVE_HINT}")
        errors.extend(_report_reference_errors(root, gone))
        errors.extend(committed_history_errors(root, gone))
    return states, errors


def _report_reference_errors(root: Path, gone: set[str]) -> list[str]:
    """reviews/reports/<slug>/ 底下每個 .md 都必須被該篇紀錄檔裡恰好一筆的 report 引用。
    沒被引用（紀錄條目被刪掉、手動解衝突時弄丟一筆）或被兩筆以上引用都報錯，讓這種狀況持續報錯，不只紅一次 CI。
    已登記移出的 slug 不檢查。"""
    base = reviews_dir(root) / REPORTS_DIRNAME
    if not base.is_dir():
        return []
    errors = []
    for folder in sorted(p for p in base.iterdir() if p.is_dir() and p.name not in gone):
        reviews, _ = load_ledger(folder.name, root)
        refs: dict[str, int] = {}
        for r in reviews:
            if isinstance(r, dict) and isinstance(r.get("report"), str):
                refs[r["report"]] = refs.get(r["report"], 0) + 1
        for report in sorted(folder.glob("*.md")):
            rel = f"{REVIEWS_DIRNAME}/{REPORTS_DIRNAME}/{folder.name}/{report.name}"
            n = refs.get(rel, 0)
            if n != 1:
                errors.append(f"{rel}: 報告被 {n} 筆紀錄引用（需恰好 1 筆）；"
                              + ("紀錄檔 " + f"reviews/{folder.name}.json 裡找不到對應的條目（可能被刪掉或解衝突時弄丟）" if n == 0
                                 else "同一份報告不能被兩筆紀錄共用"))
    return errors


def pending_slugs(notes: list[bi.Note]) -> set[str]:
    """待審筆記（給 README 標記與 task_cli 鎖用）；紀錄有錯也算待審。"""
    states, _ = evaluate_all(notes)
    return {s for s, st in states.items() if st.pending}


def main(argv: list[str] | None = None) -> int:
    bi.ensure_utf8_stdout()
    import argparse

    ap = argparse.ArgumentParser(description="列出筆記的獨立審查狀態，或計算單篇的分析內容雜湊")
    ap.add_argument("--hash", metavar="NOTE", help="印出這篇筆記的分析內容雜湊")
    args = ap.parse_args(argv)
    if args.hash:
        print(content_hash(Path(args.hash).read_text(encoding="utf-8")))
        return 0
    states, errors = evaluate_all(bi.load_notes())
    for st in states.values():
        if st.governed or st.flagged:
            label = "已審" if st.reviewed else "待審"
            print(f"{label}  {st.slug}  {'；'.join(st.needs)}")
    for e in errors:
        print(f"[!] {e}")
    legacy_count = sum(not st.governed for st in states.values())
    print(f"[*] 免審舊筆記 {legacy_count} 篇、受管 {len(states) - legacy_count} 篇")
    return 0


if __name__ == "__main__":
    sys.exit(main())
