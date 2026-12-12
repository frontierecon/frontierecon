"""Validate all task packages without model calls. Python 3.11 or newer."""

import argparse
import csv
import re
import json
from pathlib import Path
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.task_catalog import TASKS
from tools.prepare_data import verify, records


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matches_assets(tests, assets):
    validator = (assets / "validate_submission.py").read_text()
    validator = re.sub(
        r"root\s*/\s*['\"]blank_tree.json['\"]",
        "ROOT / 'blank_tree.json'",
        validator,
    )
    return (tests / "validate_submission.py").read_text() == validator and (
        tests / "blank_tree.json"
    ).read_bytes() == (assets / "blank_tree.json").read_bytes()


def check_task(name, verify_data=False, with_harbor=False):
    task = ROOT / "tasks" / name
    config = tomllib.loads((task / "task.toml").read_text())
    assets = task / "environment/assets"
    tree = read_json(assets / "blank_tree.json")
    template = read_json(assets / "answer_template.json")
    ids = {node["id"] for node in tree["nodes"]}
    require(len(ids) == len(tree["nodes"]), f"Duplicate node ID: {name}")
    require(
        all(set(node) == {"id", "type"} for node in tree["nodes"]),
        f"Non-blind scaffold: {name}",
    )
    require(
        all(a in ids and b in ids for a, b in tree["edges"]), f"Invalid edge: {name}"
    )
    require(
        [{"id": n["id"], "type": n["type"]} for n in template["nodes"]]
        == tree["nodes"],
        f"Template node mismatch: {name}",
    )
    require(template["edges"] == tree["edges"], f"Template edge mismatch: {name}")
    require(
        all(not n.get("content") and not n.get("title") for n in template["nodes"]),
        f"Filled template: {name}",
    )
    require(config["task"]["name"] == f"frontierecon/{name}", f"Task identity: {name}")
    require(
        config["verifier"]["environment_mode"] == "separate",
        f"Verifier isolation: {name}",
    )
    require(
        config["agent"]["network_mode"] == "allowlist", f"Agent network policy: {name}"
    )
    tests = task / "tests"
    expected = {"Dockerfile", "test.sh", "blank_tree.json", "validate_submission.py"}
    require(
        {f.name for f in tests.iterdir() if f.name != "__pycache__"} == expected,
        f"Unexpected verifier files: {name}",
    )
    require(matches_assets(tests, assets), f"Format verifier mismatch: {name}")
    require(
        config["metadata"]["evaluation_status"] == "format-only"
        and config["verifier"]["network_mode"] == "no-network"
        and not config["verifier"].get("env"),
        f"Unexpected verifier configuration: {name}",
    )
    inventory = read_json(assets / "data_inventory.json")
    entries = {item["path"]: item for item in inventory["files"]}
    require(
        len(entries) == len(inventory["files"]), f"Duplicate inventory path: {name}"
    )
    records(inventory)
    if verify_data:
        verify(task / "environment/inputs", inventory)
    if with_harbor:
        from harbor.models.task.task import Task

        parsed = Task(task)
        require(
            parsed.name == f"frontierecon/{name}" and not parsed.has_steps,
            f"Harbor task schema: {name}",
        )
    with (ROOT / "docs/tasks.csv").open() as stream:
        entry = next(r for r in csv.DictReader(stream) if r["task"] == name)
    require(len(ids) == int(entry["nodes"]), f"Catalog mismatch: {name}")
    return {
        "task": name,
        "nodes": len(ids),
        "primary_checkpoints": int(entry["primary_checkpoints"]),
        "data_files": len(entries),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--task", choices=TASKS, help="Check one task; defaults to all 30"
    )
    parser.add_argument(
        "--verify-data", action="store_true", help="Check locally staged inputs"
    )
    parser.add_argument(
        "--with-harbor", action="store_true", help="Also validate with pinned Harbor"
    )
    args = parser.parse_args()
    job = read_json(ROOT / "configs/ungraded.json")
    require(
        job["verifier"]["disable"] is True
        and job["n_attempts"] == 1
        and job["retry"]["max_retries"] == 0,
        "Default job must be one-shot and ungraded",
    )
    if args.with_harbor:
        from harbor.models.job.config import JobConfig

        JobConfig.model_validate(job)
    rows = []
    for name in [args.task] if args.task else TASKS:
        row = check_task(name, args.verify_data, args.with_harbor)
        rows.append(row)
        print(json.dumps(row), flush=True)
    print(
        json.dumps(
            {
                "ok": True,
                "tasks": len(rows),
                "nodes": sum(r["nodes"] for r in rows),
                "primary_checkpoints": sum(r["primary_checkpoints"] for r in rows),
                "data_hashes_checked": args.verify_data,
                "harbor_schema_checked": args.with_harbor,
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
