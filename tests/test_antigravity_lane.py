"""tools/antigravity_lane.py：Antigravity 道的身分只取自 relay 工單、投遞收據、回信與 App 記錄的模型。"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import antigravity_lane as ag  # noqa: E402
import review_ledger as rl  # noqa: E402

SLUG = "2026-12-01-sample-note"
SHA = "a" * 64
TASK = "20261215T100000000Z-abc123"
CONV = "3b4b57f4-c3ff-4d57-9f75-3e9b22400316"
REPORT = "# 報告\n\n逐項結果……\n\n```json\n{}\n```"


def no_verify(env, allowed):
    return None


class LaneBase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.root = base / "repo"
        self.root.mkdir()
        self.home = base / "relay"
        self.ag_home = base / "relay-ag"
        for box in ("antigravity", "commander"):
            for st in ag.MAILBOX_STATES:
                (self.home / "store" / "mailboxes" / box / st).mkdir(parents=True)
        (self.ag_home / "app-delivery").mkdir(parents=True)
        self.task = {"id": TASK, "from": "commander", "to": "antigravity", "kind": "task",
                     "project": str(self.root), "refs": ["antigravity-session:new"],
                     "body": f"intro\n{ag.order_mark(SLUG, SHA)}\n指示"}
        self.receipt = {"id": TASK, "conversation_id": CONV, "mode": "new-conversation", "status": "notified",
                        "model": "gemini-4-neon-high", "model_applied": True}
        self.reply = {"id": "20261215T110000000Z-def456", "from": "antigravity", "to": "commander", "kind": "result",
                      "reply_to": TASK, "body": f"{ag.review_mark(SLUG)}\n{REPORT}\n"}

    def write(self):
        (self.home / "store/mailboxes/antigravity/done" / f"{TASK}.json").write_text(json.dumps(self.task), encoding="utf-8")
        (self.ag_home / "app-delivery" / f"{TASK}.json").write_text(json.dumps(self.receipt), encoding="utf-8")
        (self.home / "store/mailboxes/commander/new" / f"{self.reply['id']}.json").write_text(
            json.dumps(self.reply), encoding="utf-8")

    def collect(self, model="gemini-4-neon-high", **kw):
        self.write()
        return ag.collect(TASK, SLUG, SHA, self.root, home=self.home, ag_home=self.ag_home,
                          verify=kw.pop("verify", no_verify), model_of=kw.pop("model_of", lambda c: model), **kw)


class CollectTest(LaneBase):
    def test_identity_comes_from_receipt_and_app(self):
        ev = self.collect()
        self.assertEqual(f"antigravity/gemini-4-neon-high@{CONV}", ev.reviewer)
        self.assertEqual(REPORT, ev.report)
        ident = rl.parse_identity(ev.reviewer)
        self.assertIsNotNone(ident)
        self.assertIn(ident.runtime, rl.REVIEWER_RUNTIMES)
        self.assertTrue(ident.strong)

    def test_task_must_carry_order_mark_with_current_hash(self):
        self.task["body"] = f"{ag.order_mark(SLUG, 'b' * 64)}"
        with self.assertRaisesRegex(ag.LaneError, "派工標記"):
            self.collect()

    def test_task_must_be_from_commander_and_open_new_conversation(self):
        self.task["from"] = "antigravity"
        with self.assertRaisesRegex(ag.LaneError, "commander"):
            self.collect()
        self.task["from"] = "commander"
        self.task["refs"] = []
        with self.assertRaisesRegex(ag.LaneError, "新對話"):
            self.collect()

    def test_task_must_target_this_repo(self):
        self.task["project"] = str(self.root.parent / "other")
        with self.assertRaisesRegex(ag.LaneError, "不是這個 repo"):
            self.collect()

    def test_main_clone_project_is_accepted(self):
        self.task["project"] = str(self.root.parent / "main-clone")
        ev = self.collect(main_root=self.root.parent / "main-clone")
        self.assertEqual(CONV, ev.conversation)

    def test_interrupted_or_followup_receipt_rejected(self):
        for change in ({"status": "interrupted"}, {"mode": "follow-up"}, {"reaped_at": "2026-12-15T10:30:00Z"},
                       {"conversation_id": CONV[:8]}):
            with self.subTest(change=change):
                self.receipt = {"id": TASK, "conversation_id": CONV, "mode": "new-conversation",
                                "status": "notified", "model": "gemini-4-neon-high", "model_applied": True, **change}
                with self.assertRaises(ag.LaneError):
                    self.collect()

    def test_reply_must_contain_exactly_one_section(self):
        self.reply["body"] = "沒有標記的報告"
        with self.assertRaisesRegex(ag.LaneError, "恰好一封"):
            self.collect()
        self.reply["body"] = f"{ag.review_mark(SLUG)}\nA\n{ag.review_mark(SLUG)}\nB"
        with self.assertRaisesRegex(ag.LaneError, "恰好一個"):
            self.collect()

    def test_sections_split_per_slug(self):
        other = "2026-12-02-other-note"
        self.reply["body"] = f"{ag.review_mark(other)}\n別篇\n{ag.review_mark(SLUG)}\n{REPORT}\n"
        self.assertEqual(REPORT, self.collect().report)

    def test_sidecar_interrupt_notice_rejected(self):
        self.reply["result"] = "{'status': 'interrupted'}"
        with self.assertRaisesRegex(ag.LaneError, "中斷"):
            self.collect()

    def test_reply_from_other_agent_ignored(self):
        self.reply["from"] = "claude-code"
        with self.assertRaisesRegex(ag.LaneError, "恰好一封"):
            self.collect()

    def test_bad_signature_rejected(self):
        def bad(env, allowed):
            raise ag.LaneError("簽章不合格")
        with self.assertRaisesRegex(ag.LaneError, "簽章"):
            self.collect(verify=bad)

    def test_model_fallback_rejected(self):
        def fallback(conv):
            raise ag.LaneError("不在 App 的模型清單裡")
        with self.assertRaisesRegex(ag.LaneError, "模型清單"):
            self.collect(model_of=fallback)

    def test_receipt_model_must_match_app(self):
        with self.assertRaisesRegex(ag.LaneError, "不一致"):
            self.collect(model="gemini-4-carbon-high")

    def test_receipt_without_applied_model_rejected(self):
        for change in ({"model": None}, {"model_applied": False}):
            with self.subTest(change=change):
                self.receipt.update({"model": "gemini-4-neon-high", "model_applied": True, **change})
                with self.assertRaisesRegex(ag.LaneError, "--model"):
                    self.collect()


class ModelLabelTest(unittest.TestCase):
    def test_labels(self):
        self.assertEqual("gemini-4-neon-high", ag.model_from_label("Gemini 4 Neon (High)"))
        self.assertEqual("gemini-4-carbon-medium", ag.model_from_label("Gemini 4 Carbon (Medium)"))
        self.assertEqual("gemini-4-neon-xhigh", ag.model_from_label("Gemini 4 Neon (XHigh)"))
        for label in ("Gemini 4 Hydrogen (High)", "Claude Opus 5.5 (High)", "Orchestrator (Neon)", ""):
            self.assertIsNone(ag.model_from_label(label), label)

    def test_strong_models(self):
        for model, strong in (("gemini-4-neon-high", True), ("gemini-4-carbon-xhigh", True),
                              ("gemini-4-carbon-medium", False), ("gemini-4-neon-low", False)):
            ident = rl.parse_identity(f"antigravity/{model}@{CONV}")
            self.assertEqual(strong, ident.strong, model)


if __name__ == "__main__":
    unittest.main()


class MainCloneTest(unittest.TestCase):
    def test_main_clone_of_this_checkout(self):
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
        import review_pipeline as rp
        repo = Path(__file__).resolve().parent.parent
        main = rp._main_clone(repo)
        self.assertIsNotNone(main)
        self.assertTrue((main / ".git").exists(), main)


class ModelCacheTest(unittest.TestCase):
    def test_cache_keeps_ids_seen_while_listed(self):
        with tempfile.TemporaryDirectory() as d:
            cache = Path(d) / "m.json"
            listed = [{"label": "Gemini 4 Carbon (High)", "modelOrAlias": {"model": "MODEL_PLACEHOLDER_M427"}},
                      {"label": "Gemini 4 Hydrogen (High)", "modelOrAlias": {"model": "MODEL_PLACEHOLDER_M525"}}]
            self.assertEqual({"MODEL_PLACEHOLDER_M427": "gemini-4-carbon-high"}, ag._remember_models(listed, cache))
            exhausted = [{"label": "Gemini 4 Carbon", "modelOrAlias": {"model": "MODEL_PLACEHOLDER_M670"}}]
            known = ag._remember_models(exhausted, cache)
            self.assertEqual("gemini-4-carbon-high", known["MODEL_PLACEHOLDER_M427"])
            self.assertNotIn("MODEL_PLACEHOLDER_M670", known)  # 沒有強度的標籤不算可識別的模型

    def test_corrupt_cache_is_ignored(self):
        with tempfile.TemporaryDirectory() as d:
            cache = Path(d) / "m.json"
            cache.write_text("not json", encoding="utf-8")
            self.assertEqual({}, ag._remember_models([], cache))


class ModelAvailableTest(unittest.TestCase):
    PAID = [{"label": "Gemini 4 Carbon (High)", "modelOrAlias": {"model": "MODEL_PLACEHOLDER_M427"},
             "quotaInfo": {"remainingFraction": 1}}]

    def test_listed_model_passes(self):
        ag.check_model_available("gemini-4-carbon-high", self.PAID)

    def test_free_plan_collapsed_entry_refused(self):
        free = [{"label": "Gemini 4 Carbon", "modelOrAlias": {"model": "MODEL_PLACEHOLDER_M670"}, "disabled": True,
                 "tagDescription": "Not included with your current plan."}]
        with self.assertRaisesRegex(ag.LaneError, "沒有 gemini-4-carbon-high"):
            ag.check_model_available("gemini-4-carbon-high", free)

    def test_disabled_or_exhausted_refused(self):
        disabled = [{**self.PAID[0], "disabled": True}]
        with self.assertRaisesRegex(ag.LaneError, "停用"):
            ag.check_model_available("gemini-4-carbon-high", disabled)
        empty = [{**self.PAID[0], "quotaInfo": {"remainingFraction": 0, "resetTime": "2026-12-16T00:00:00Z"}}]
        with self.assertRaisesRegex(ag.LaneError, "額度用完"):
            ag.check_model_available("gemini-4-carbon-high", empty)
