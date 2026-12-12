"""Check the research runner without data, model calls or Docker."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from types import SimpleNamespace

from tools import evaluate, run_harbor


class FormatRun(unittest.TestCase):
    def test_verifier_selection(self):
        args = SimpleNamespace(
            task="watchtower",
            smoke=False,
            model="example",
            agent="terminus-2",
            allow_agent_host=[],
            timeout=7200,
            base_url=None,
            api_key_env=None,
            api_format=None,
            agent_kwargs=None,
        )
        self.assertFalse(run_harbor.make_config(args)["verifier"]["disable"])
        args.smoke = True
        self.assertTrue(run_harbor.make_config(args)["verifier"]["disable"])

    def test_format_results(self):
        for value, status in [(1, "valid"), (0, "invalid")]:
            with self.subTest(value=value), TemporaryDirectory() as tmp:
                dest = Path(tmp)
                trial = dest / "job/trial"
                (trial / "verifier").mkdir(parents=True)
                (trial / "result.json").write_text("{}")
                (trial / "verifier/reward.json").write_text(
                    json.dumps({"format_valid": value})
                )

                def launch(script, *args):
                    self.assertEqual(script, "run_harbor.py")
                    args[args.index("--job-file") + 1].write_text(str(trial.parent))

                args = SimpleNamespace(
                    smoke=False,
                    model="test",
                    agent="terminus-2",
                    timeout=None,
                    include_reviewed=False,
                    offline=False,
                    allow_reduced=False,
                )
                row = {"task": "watchtower"}
                with patch.object(evaluate, "run", launch), patch.object(
                    evaluate, "setup", return_value=[]
                ):
                    evaluate.trial(args, row, dest)
                self.assertEqual(row["status"], status)
                self.assertEqual(row["format_valid"], value)
