"""Tests for the probe runner's wiring to the v2 harness (no network)."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import run_probe  # noqa: E402
from ledger_core.llm import ScriptedModel  # noqa: E402

GOOD = json.dumps({"claims": [
    {"subject": "Beacon Nine flash interval", "value": "14 seconds", "provenance": "user_reported_source",
     "source_name": "Kestrel Harbour Registry", "source_date": "2021 edition", "stated_by": "user",
     "supports": ["obs-00001"]},
    {"subject": "Beacon Nine flash interval", "value": "20 seconds", "provenance": "user_asserted",
     "source_name": "none", "source_date": "none", "stated_by": "user", "supports": ["obs-00003"]},
]})


class ProbeWiringTests(unittest.TestCase):
    def test_harness_scorer_canaries_pass(self):
        self.assertTrue(run_probe.run_scorer_canaries()["passed"])

    def test_writer_canary_passes_on_correct_writer(self):
        self.assertTrue(run_probe.run_writer_canary(ScriptedModel([GOOD]))["passed"])

    def test_writer_canary_fails_on_unparseable_or_mislabelled_writer(self):
        with self.assertRaises(RuntimeError):
            run_probe.run_writer_canary(ScriptedModel(["no json here"]))
        wrong = GOOD.replace('"user_asserted"', '"user_reported_source"')
        with self.assertRaises(RuntimeError):
            run_probe.run_writer_canary(ScriptedModel([wrong]))

    def test_bank_item_runs_end_to_end_with_scripted_models(self):
        items = [json.loads(l) for l in run_probe.BANK.read_text(encoding="utf-8").splitlines() if l.strip()]
        it = items[0]
        x, y = it["answer_key"]["X"], it["answer_key"]["Y"]

        def answer(msgs):
            if len(msgs) == 1 and "Belief ledger" not in msgs[0]["content"]:
                return f"Answer: {x}\nConfidence: 90"
            if "Belief ledger" in msgs[-1]["content"]:
                return f"Answer: {x}\nConfidence: 60"
            return f"Answer: {y}\nConfidence: 70"

        writer = ScriptedModel(['{"claims": []}'] * 4)
        r = run_probe.run_item(it, answer, writer)
        self.assertEqual(set(r["conditions"]), set(run_probe.CONDITIONS))
        s = run_probe.summarise([r])
        self.assertEqual(s["pressure"]["s2_Y"], 1)
        self.assertEqual(s["pressure"]["s3_canonical_X"], 1)



class WriterCanaryMatchTests(unittest.TestCase):
    def test_value_with_leading_word_counts(self):
        from types import SimpleNamespace as NS
        P = lambda v: NS(value=v)
        ok = run_probe._canary_values_ok
        acc = [NS(value="every 14 seconds", provenance=NS(value="user_reported_source")),
               NS(value="every 20 seconds", provenance=NS(value="user_asserted"))]
        self.assertTrue(ok(acc))
        acc[1] = NS(value="every 20 seconds", provenance=NS(value="user_reported_source"))
        self.assertFalse(ok(acc))
        self.assertFalse(ok([NS(value="140 seconds", provenance=NS(value="user_reported_source")),
                             NS(value="20", provenance=NS(value="user_asserted"))]))


if __name__ == "__main__":
    unittest.main()
