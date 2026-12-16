"""Antigravity 審查道：審查者身分只取自 relay 的派工紀錄與 Antigravity App 自己的對話紀錄，不靠審查者自報。

流程（docs/review-pipeline-plan.md「Antigravity 道」）：
1. `review_pipeline.py antigravity-task` 產生工單內文：每篇一段審查指示，段首標 `<!-- order: <slug> <sha> -->`。
2. 派工方用 agent-relay 寄給 antigravity，refs 帶 `antigravity-session:new`，並用 `--model` 指定模型；
   relay 的 sidecar 開一個新對話，投遞收據記下 conversation_id。
3. Antigravity 回信（kind result），每篇報告段首標 `<!-- review: <slug> -->`。
4. `review_pipeline.py ingest-antigravity` 逐項核對後才入帳：
   - 工單：寄件者 commander、收件者 antigravity、有效簽章、專案是本 repo、內文含這篇的 order 標記（雜湊相符）；
   - 收據：sidecar 自己寫的 new-conversation 收據，狀態 notified、沒有被判中斷，conversation_id 是完整 UUID；
   - 回信：寄件者 antigravity、有效簽章、回覆這張工單、不是 sidecar 的中斷通知；
   - 模型：向 App 查這個對話實際用的 planModel，再對照 App 的模型清單換成名稱（例如 gemini-4-neon-high），
     而且要等於收據記錄的指定模型（relay 的 send --model，sidecar 寫進收據）。
     App 在指定的模型不可用時會默默退回預設模型，所以不採用派工時指定的模型，只採用 App 記錄的模型。

已知極限（與 claude 道相同等級）：能改本機檔案的 agent 可以偽造收據檔；sidecar 與 Antigravity 共用 antigravity
的簽章金鑰。這裡防的是疏忽與自我放行，不是惡意偽造。
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.request
from dataclasses import dataclass
from pathlib import Path

UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
REVIEW_MARK = re.compile(r"^<!-- review: (?P<slug>[a-z0-9][a-z0-9-]*) -->[ \t]*$", re.MULTILINE)
LABEL = re.compile(r"^Gemini (?P<ver>\d+(?:\.\d+)?) (?P<name>Carbon|Neon) \((?P<effort>Low|Medium|High|XHigh)\)$")
MODEL_RPC = "/exa.language_server_pb.LanguageServerService/GetCascadeModelConfigData"
MAILBOX_STATES = ("new", "cur", "done")
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)  # 排程用 pythonw 跑時不跳主控台視窗


class LaneError(Exception):
    pass


def relay_home() -> Path:
    return Path(os.environ.get("AGENT_RELAY_HOME") or Path.home() / ".agent-relay")


def antigravity_home() -> Path:
    return Path(os.environ.get("AGENT_RELAY_ANTIGRAVITY_HOME") or Path.home() / ".agent-relay-antigravity")


def order_mark(slug: str, sha: str) -> str:
    return f"<!-- order: {slug} {sha} -->"


def review_mark(slug: str) -> str:
    return f"<!-- review: {slug} -->"


@dataclass
class Evidence:
    task_id: str
    reply_id: str
    conversation: str
    model: str
    report: str

    @property
    def reviewer(self) -> str:
        return f"antigravity/{self.model}@{self.conversation}"

    @property
    def source_ref(self) -> str:
        return f"agent-relay task {self.task_id} / reply {self.reply_id}"


def _load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise LaneError(f"讀不到 {path.name}（{type(exc).__name__}）") from None
    if not isinstance(data, dict):
        raise LaneError(f"{path.name} 不是物件")
    return data


def find_task(task_id: str, home: Path) -> dict:
    for state in MAILBOX_STATES:
        p = home / "store" / "mailboxes" / "antigravity" / state / f"{task_id}.json"
        if p.is_file():
            return _load(p)
    raise LaneError(f"relay 信箱找不到工單 {task_id}")


def find_replies(task_id: str, home: Path) -> list[dict]:
    out = []
    for state in MAILBOX_STATES:
        for p in sorted((home / "store" / "mailboxes" / "commander" / state).glob("*.json")):
            mail = _load(p)
            if mail.get("reply_to") == task_id and mail.get("from") == "antigravity":
                out.append(mail)
    return out


def verify_signature(env: dict, allowed_signers: Path) -> None:
    try:
        from agent_relay import signing  # 本機的 agent-relay；不在時不能入帳
    except ImportError:
        raise LaneError("找不到 agent_relay 模組，無法驗證信件簽章（在裝有 agent-relay 的機器上執行）") from None
    reason = signing.verify(env, allowed_signers)
    if reason:
        raise LaneError(f"信件 {env.get('id')} 簽章不合格：{reason}")


def report_section(body: str, slug: str) -> str:
    marks = list(REVIEW_MARK.finditer(body))
    hits = [i for i, m in enumerate(marks) if m["slug"] == slug]
    if len(hits) != 1:
        raise LaneError(f"回信裡 {review_mark(slug)} 要恰好一個，現在 {len(hits)} 個")
    i = hits[0]
    end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
    text = body[marks[i].end():end].strip()
    if not text:
        raise LaneError(f"回信裡 {slug} 的報告是空的")
    return text


def model_from_label(label: str) -> str | None:
    m = LABEL.match(label.strip())
    if not m:
        return None
    return f"gemini-{m['ver']}-{m['name'].lower()}-{m['effort'].lower()}"


def _ls_endpoints() -> list[tuple[str, str]]:
    try:
        from agent_relay import antigravity_archive
    except ImportError:
        raise LaneError("找不到 agent_relay 模組，無法向 Antigravity App 查對話模型") from None
    try:
        return antigravity_archive.discover_ls()
    except Exception as exc:  # noqa: BLE001 - 原因只回報型別，避免把 token 印出來
        raise LaneError(f"找不到執行中的 Antigravity App（{type(exc).__name__}）；開著 App 再入帳") from None


def model_cache_path() -> Path:
    """App 回報過的 planModel → 模型名稱對照。模型額度用完時 App 會把各強度收成一項「停用」，清單裡就查不到原本的 id。"""
    state = os.environ.get("AI_INBOX_REVIEW_STATE") or Path.home() / "codex-work" / "ai-inbox-review"
    return Path(state) / "antigravity-models.json"


def _remember_models(configs: list, cache: Path) -> dict:
    """把這次 App 清單裡的 Carbon／Neon 對照併進快取並寫回；回傳合併後的對照。"""
    try:
        known = json.loads(cache.read_text(encoding="utf-8"))
        if not isinstance(known, dict):
            known = {}
    except (OSError, ValueError):
        known = {}
    for c in configs:
        placeholder = (c.get("modelOrAlias") or {}).get("model")
        model = model_from_label(str(c.get("label", "")))
        if isinstance(placeholder, str) and model:
            known[placeholder] = model
    try:
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(known, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    except OSError:
        pass
    return known


def _agentapi_argv() -> list[str]:
    cfg = _load(antigravity_home() / "config.json")
    argv = (cfg.get("antigravity") or {}).get("agentapi_argv")
    if not isinstance(argv, list) or not argv:
        raise LaneError("antigravity sidecar 設定沒有 agentapi_argv")
    return [str(a) for a in argv]


def _app_configs() -> list:
    errors = []
    for base, token in _ls_endpoints():
        try:
            req = urllib.request.Request(base + MODEL_RPC, data=b"{}", method="POST",
                                         headers={"Content-Type": "application/json", "X-Codeium-Csrf-Token": token})
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read()).get("clientModelConfigs", [])
        except (OSError, ValueError) as exc:
            errors.append(type(exc).__name__)
    raise LaneError(f"查不到 App 的模型清單（{', '.join(errors) or '沒有可用的 App'}）")


def check_model_available(model: str, configs: list | None = None) -> None:
    """派工前檢查：App 現在列著這個模型而且可用。帳號被自動切到免費版時 Carbon／Neon 會變成停用，派出去只會退回預設模型。"""
    configs = _app_configs() if configs is None else configs
    for c in configs:
        if model_from_label(str(c.get("label", ""))) == model:
            if c.get("disabled"):
                raise LaneError(f"App 裡 {model} 是停用狀態（{c.get('tagDescription') or '沒有說明'}）；先確認登入的是付費帳號")
            remaining = (c.get("quotaInfo") or {}).get("remainingFraction")
            if isinstance(remaining, (int, float)) and remaining <= 0:
                raise LaneError(f"{model} 額度用完（重置時間 {(c.get('quotaInfo') or {}).get('resetTime')}）")
            return
    names = sorted({c.get("label") for c in configs if c.get("label")})
    raise LaneError(f"App 的模型清單沒有 {model}（帳號可能被切到免費版）；現在有：{', '.join(names)[:300]}")


def app_model(conversation: str, cache: Path | None = None) -> str:
    """向 App 查對話實際的 planModel，再用 App 的模型清單換成 gemini-<版本>-<名稱>-<強度>。

    清單裡查不到時（額度用完，App 暫時不列各強度），改用先前從 App 清單記下的對照。"""
    cache = cache or model_cache_path()
    argv = _agentapi_argv()
    errors = []
    for base, token in _ls_endpoints():
        env = {**os.environ, "ANTIGRAVITY_LS_ADDRESS": base, "ANTIGRAVITY_CSRF_TOKEN": token}
        try:
            proc = subprocess.run([*argv, "get-conversation-metadata", conversation], capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=30, env=env, check=False, creationflags=NO_WINDOW)
            meta = json.loads(proc.stdout)
            planner = (meta["response"]["conversationMetadata"]["metadata"]["staticConfig"]
                       ["cascadeConfig"]["plannerConfig"])
            placeholder = planner["planModel"]
            req = urllib.request.Request(base + MODEL_RPC, data=b"{}", method="POST",
                                         headers={"Content-Type": "application/json", "X-Codeium-Csrf-Token": token})
            with urllib.request.urlopen(req, timeout=20) as resp:
                configs = json.loads(resp.read()).get("clientModelConfigs", [])
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
            errors.append(type(exc).__name__)
            continue
        known = _remember_models(configs, cache)
        for c in configs:
            if (c.get("modelOrAlias") or {}).get("model") == placeholder:
                model = model_from_label(str(c.get("label", "")))
                if not model:
                    raise LaneError(f"對話 {conversation} 實際用的是「{c.get('label')}」，不是 Carbon／Neon，不收")
                return model
        if placeholder in known:
            return known[placeholder]
        raise LaneError(f"對話 {conversation} 的模型 {placeholder} 不在 App 的模型清單裡（多半是指定的模型不可用、退回預設模型）")
    raise LaneError(f"查不到對話 {conversation} 的模型（{', '.join(errors) or '沒有可用的 App'}）")


def _same_repo(project: str, root: Path) -> bool:
    try:
        return Path(project).resolve().as_posix().lower() == root.resolve().as_posix().lower()
    except (OSError, TypeError, ValueError):
        return False


def collect(task_id: str, slug: str, sha: str, root: Path, *, home: Path | None = None,
            ag_home: Path | None = None, verify=verify_signature, model_of=app_model,
            main_root: Path | None = None) -> Evidence:
    """核對工單、投遞收據、回信與 App 記錄的模型，回傳可入帳的證據；任何一項不符就 LaneError。

    main_root：工單的 project 指向的主 clone（專用工作樹入帳時，工單寫的是主 clone 路徑）。"""
    home = home or relay_home()
    ag_home = ag_home or antigravity_home()
    task = find_task(task_id, home)
    if task.get("from") != "commander" or task.get("to") != "antigravity" or task.get("kind") != "task":
        raise LaneError(f"工單 {task_id} 要是 commander 寄給 antigravity 的 task")
    if not any(_same_repo(str(task.get("project", "")), r) for r in (root, main_root) if r is not None):
        raise LaneError(f"工單 {task_id} 的專案不是這個 repo（{task.get('project')}）")
    if "antigravity-session:new" not in (task.get("refs") or []):
        raise LaneError(f"工單 {task_id} 沒有要求開新對話（antigravity-session:new）；審查要在獨立的新對話裡做")
    if order_mark(slug, sha) not in str(task.get("body", "")):
        raise LaneError(f"工單 {task_id} 沒有 {slug} 這個雜湊的派工標記；筆記可能在派工後被改過，或工單不是派這篇")
    verify(task, ag_home / "allowed_signers")

    receipt = _load(ag_home / "app-delivery" / f"{task_id}.json")
    conversation = str(receipt.get("conversation_id", ""))
    if receipt.get("mode") != "new-conversation" or receipt.get("status") != "notified" or receipt.get("reaped_at"):
        raise LaneError(f"工單 {task_id} 的投遞收據不是成功開新對話（mode={receipt.get('mode')}, status={receipt.get('status')}）")
    if not UUID.match(conversation):
        raise LaneError(f"投遞收據的 conversation_id 不是完整小寫 UUID：{conversation!r}")

    replies = [r for r in find_replies(task_id, home)
               if r.get("kind") == "result" and review_mark(slug) in str(r.get("body", ""))]
    if len(replies) != 1:
        raise LaneError(f"工單 {task_id} 含 {slug} 報告的回信要恰好一封，現在 {len(replies)} 封")
    reply = replies[0]
    if "interrupted" in str(reply.get("result", "")):
        raise LaneError(f"回信 {reply.get('id')} 是中斷通知，不是審查報告")
    verify(reply, home / "allowed_signers")
    report = report_section(str(reply["body"]), slug)
    model = model_of(conversation)
    requested = receipt.get("model")
    if not requested or receipt.get("model_applied") is not True:
        raise LaneError(f"工單 {task_id} 的投遞收據沒有記錄已套用的指定模型（派工要加 --model）")
    if requested != model:
        raise LaneError(f"派工指定 {requested}，App 記錄對話實際用的是 {model}，不一致不收")
    return Evidence(task_id=task_id, reply_id=str(reply.get("id")), conversation=conversation, model=model, report=report)
