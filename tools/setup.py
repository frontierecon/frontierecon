"""Rebuild study files from a pinned public archive or a locally authorized source."""
import argparse
import csv
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.prepare_data import digest, prepare, verify, records
from tools.task_catalog import TASKS
from tools.supplements import install, stata_dictionary

REVIEW = {
    "risk_preferences_field_behavior",
    "immigrant_assimilation",
    "why_veil",
    "safety_net",
}

SOURCES = json.loads((ROOT / "configs/sources.json").read_text())
PLANS = json.loads((ROOT / "configs/projections.json").read_text())
with (ROOT / "docs/data_sources.csv").open() as stream:
    CATALOG = {r["task"]: r for r in csv.DictReader(stream)}


def download(task, dest):
    item = SOURCES[task]
    if not item["url"].startswith("https://zenodo.org/api/records/"):
        raise ValueError("Unsupported archive host")
    with urllib.request.urlopen(item["url"], timeout=120) as response, dest.open(
        "xb"
    ) as output:
        while chunk := response.read(1024 * 1024):
            if output.tell() + len(chunk) > item["bytes"]:
                raise ValueError("Oversized download")
            output.write(chunk)
    if dest.stat().st_size != item["bytes"] or digest(dest) != item["sha256"]:
        raise ValueError("Upstream archive has changed. Check the pinned record.")


def collect(source, scratch, inventory, task):
    """Never extract ZIP paths, execute upstream programs or copy unlisted output."""
    import tools.projections as recipes

    plan = PLANS.get(task, [])
    sizes = {r["bytes"] for r in records(inventory).values()}
    needed = {Path(r["path"]).name for r in inventory["files"]}
    needed.update(
        {
            "alldata.xlsx",
            "Trial_full.dta",
            "Kenya_data_together_panel.dta",
            Path(recipes.STEP3).name,
            *recipes.FILES.values(),
        }
    )
    needed.update(plan if isinstance(plan, dict) else (r["source"] for r in plan))
    paths = {}
    total = 0

    def consume(name, size, opener):
        nonlocal total
        if task == "narratives_macroeconomy" and "processed" in Path(name).parts:
            return
        name = re.sub(r"__s_[a-f0-9]+(?=\.)", "", Path(name).name)
        if size not in sizes and name not in needed:
            return
        total += size
        if total > 32 * 1024**3:
            raise ValueError("Selected inputs exceed 32 GiB")
        folder = Path(tempfile.mkdtemp(dir=scratch))
        path = folder / name
        if name in ("", ".", "..") or "\\" in name:
            raise ValueError("Invalid source name")
        with opener() as stream, path.open("xb") as output:
            shutil.copyfileobj(stream, output, 1024 * 1024)
        paths[digest(path)] = path
        paths.setdefault(name, path)

    for p in [source] if source.is_file() else sorted(source.rglob("*")):
        if p.is_symlink() or not p.is_file():
            continue
        if p.suffix.lower() == ".zip":
            with zipfile.ZipFile(p) as archive:
                for m in archive.infolist():
                    if not m.is_dir() and not m.filename.startswith("__MACOSX/"):
                        consume(m.filename, m.file_size, lambda: archive.open(m))
        else:
            consume(str(p), p.stat().st_size, lambda: p.open("rb"))
    if any(r["sha256"] not in paths for r in inventory["files"]):
        out = scratch / "projected"
        out.mkdir()
        recipes.rebuild(task, inventory, paths, out, plan)

    if isinstance(plan, list) and plan:
        stata_dictionary(inventory, plan, paths, scratch / "data_dictionary.json")


def setup(task, source=None, supplements=None):
    env = ROOT / "tasks" / task / "environment"
    inventory = json.loads((env / "assets/data_inventory.json").read_text())
    dest = env / "inputs"
    if dest.exists() or dest.is_symlink():
        verify(dest, inventory)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            if source is None:
                if task not in SOURCES:
                    raise ValueError(
                        "Local source required. See "
                        + CATALOG[task]["candidate_data_doi"]
                    )
                source = tmp / "original.zip"
                download(task, source)
            if not source.exists():
                raise ValueError(f"Missing source {source}")
            scratch = tmp / "selected"
            scratch.mkdir()
            collect(source, scratch, inventory, task)
            prepare(env, scratch, inventory, quiet=True)
    return install(task, dest, inventory, supplements)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--task", choices=TASKS)
    group.add_argument("--all", action="store_true")
    parser.add_argument(
        "--source",
        type=Path,
        help="ZIP or extracted folder. For --all use a parent with <task>/ or <task>.zip.",
    )
    parser.add_argument(
        "--supplements",
        type=Path,
        help="Authorized original supplement directory (or <task>/ directories with --all)",
    )
    parser.add_argument(
        "--include-reviewed",
        action="store_true",
        help="Include manual-review studies only with separate authorization for your use.",
    )
    args = parser.parse_args()
    failed = []
    for task in TASKS if args.all else [args.task]:
        if task in REVIEW and not args.include_reviewed:
            print(task, "SKIPPED: check study restrictions in docs/access.md")
            if not args.all:
                failed.append(task)
            continue
        source = args.source
        if args.all and source:
            source = (
                source / task if (source / task).is_dir() else source / (task + ".zip")
            )
        try:
            if (
                args.all
                and not (ROOT / "tasks" / task / "environment/inputs").exists()
                and (
                    source is None
                    and task not in SOURCES
                    or source is not None
                    and not source.exists()
                )
            ):
                print(task, "SKIPPED", CATALOG[task]["candidate_data_doi"])
                continue
            extra = args.supplements
            if args.all and extra:
                extra = extra / task
            missing = setup(task, source, extra)
            print(
                task,
                "VERIFIED",
                "missing supplements: " + ", ".join(missing) if missing else "",
                flush=True,
            )
        except Exception as exc:
            print(task, "FAILED", type(exc).__name__, str(exc), file=sys.stderr)
            failed.append(task)
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
