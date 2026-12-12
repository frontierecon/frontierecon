"""Run isolated agent trials and check submission format. No model calls in smoke mode."""
import argparse
import csv
import datetime
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.setup import setup, SOURCES, CATALOG, REVIEW
from tools.task_catalog import TASKS

AUTOMATIC = tuple(
    t
    for t in TASKS
    if t in SOURCES
    and CATALOG[t]["id"] in {"002", "004", "005", "010", "011", "021", "023"}
)


def run(script, *args):
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / script), *map(str, args)],
        cwd=ROOT,
        check=True,
    )


def trial(args, row, dest):
    task = row["task"]
    if task in REVIEW and not args.include_reviewed:
        row["status"] = "requires_permission"
        return
    folder = dest / task
    folder.mkdir()
    inputs = ROOT / "tasks" / task / "environment/inputs"
    if not inputs.exists() and (task not in SOURCES or args.offline):
        row.update(status="needs_source", source=CATALOG[task]["candidate_data_doi"])
        return
    missing = setup(task)
    row["missing_supplements"] = ", ".join(missing)
    if missing and not (args.allow_reduced or args.smoke):
        row["status"] = "needs_supplements"
        return
    opts = ["--smoke"] if args.smoke else ["--model", args.model, "--agent", args.agent]
    if args.timeout:
        opts.extend(["--timeout", args.timeout])
    jobfile = folder / "job.txt"
    if args.include_reviewed:
        opts.append("--include-reviewed")
    run("run_harbor.py", "--task", task, "--job-file", jobfile, "--yes", *opts)
    job = Path(jobfile.read_text())
    results = list(job.glob("*/result.json"))
    if len(results) != 1:
        raise ValueError("Expected one Harbor trial result")
    trial_result = json.loads(results[0].read_text())
    if trial_result.get("exception_info"):
        raise ValueError("Trial exception. Inspect the Harbor job.")
    if args.smoke:
        row["status"] = "smoke_ok"
        return
    row["job"] = str(job)
    reward = json.loads((results[0].parent / "verifier/reward.json").read_text())
    if set(reward) != {"format_valid"} or reward["format_valid"] not in (0, 1):
        raise ValueError("Unexpected format verification result")
    row["format_valid"] = reward["format_valid"]
    row["status"] = "valid" if row["format_valid"] else "invalid"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    choice = p.add_mutually_exclusive_group(required=True)
    choice.add_argument("--task", choices=TASKS)
    choice.add_argument("--all", action="store_true")
    choice.add_argument(
        "--automatic",
        action="store_true",
        help="Seven studies with reproducible upstream files and supplements.",
    )
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--agent", default="terminus-2")
    p.add_argument("--model")
    p.add_argument("--timeout", type=int)
    p.add_argument(
        "--offline", action="store_true", help="Disable study downloads only"
    )
    p.add_argument(
        "--include-reviewed",
        action="store_true",
        help="Only for separately authorized use of manual-review studies.",
    )
    p.add_argument(
        "--allow-reduced",
        action="store_true",
        help="Run even when supplements are missing.",
    )
    args = p.parse_args()
    if args.smoke == bool(args.model):
        p.error("Provide exactly one of --smoke or --model.")
    dest = (
        ROOT
        / "outputs"
        / datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    )
    dest.mkdir(parents=True)
    print("Results:", dest, flush=True)
    rows = []
    selected = TASKS if args.all else AUTOMATIC if args.automatic else [args.task]
    for task in selected:
        row = {"task": task, "status": "error"}
        rows.append(row)
        try:
            trial(args, row, dest)
        except Exception as exc:
            row["error"] = type(exc).__name__
            print(task, exc, file=sys.stderr)
        print(task, row["status"], flush=True)
        summary = dict(
            selected=len(selected),
            format_valid=sum(r.get("format_valid", 0) for r in rows)
            if not args.smoke
            else None,
            model=args.model,
            mode="smoke" if args.smoke else "format_only",
            rows=rows,
        )
        (dest / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        with (dest / "tasks.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(
                stream, fieldnames=list(dict.fromkeys(k for r in rows for k in r))
            )
            writer.writeheader()
            writer.writerows(rows)
    ok = {"valid", "smoke_ok"}
    return int(any(r["status"] not in ok for r in rows))


if __name__ == "__main__":
    raise SystemExit(main())
