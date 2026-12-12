"""Exercise the public format checks using synthetic files without calling a model."""
import argparse
import json
from pathlib import Path
import runpy
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.task_catalog import TASKS


def check(task):
    package = ROOT / "tasks" / task
    validate = runpy.run_path(str(package / "tests/validate_submission.py"))["validate"]
    answer = json.loads(
        (package / "environment/assets/answer_template.json").read_text()
    )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sub = root / "submission"
        path = sub / "answer.json"
        (sub / "code").mkdir(parents=True)
        (sub / "results").mkdir()
        (sub / "REPRODUCE.txt").write_text("Synthetic format test")
        if validate(path, root)["valid"]:
            raise ValueError(f"{task} accepted a missing answer")
        for node in answer["nodes"]:
            node.update(
                title="Test",
                content="Synthetic fixture",
                status="limited",
                uses_nodes=[],
                evidence=[],
            )
        path.write_text(json.dumps(answer))
        report = validate(path, root)
        if not report["valid"]:
            raise ValueError(
                f"{task} rejected a synthetic answer: {report['errors'][:2]}"
            )
        answer["nodes"].pop()
        path.write_text(json.dumps(answer))
        if validate(path, root)["valid"]:
            raise ValueError(f"{task} accepted an incomplete tree")
        print(f"{task} passed format checks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=TASKS)
    args = parser.parse_args()
    for name in [args.task] if args.task else TASKS:
        check(name)
