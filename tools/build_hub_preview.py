"""Build a separate Harbor Hub preview from tracked agent files. Never publish in place."""
import argparse
import csv
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from harbor.models.dataset.manifest import DatasetManifest
from harbor.models.task.task import Task
from harbor.publisher.packager import Packager

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.evaluate import AUTOMATIC
from tools.setup import SOURCES, PLANS, CATALOG

NAME = "duanyi516/frontierecon-preview"
CHECK = """#!/bin/sh
set -eu
cd /tests
python -I - <<'END'
import json, sys
from pathlib import Path
sys.path.insert(0, '/tests')
from validate_submission import validate
root = Path('/app')
try:
    result = validate(root/'submission/answer.json',root)
except Exception as exc:
    result = {'valid': False, 'scope': 'format_only', 'errors': [type(exc).__name__]}
out = Path('/logs/verifier')
out.mkdir(parents=True,exist_ok=True)
(out/'format.json').write_text(json.dumps(result))
(out/'reward.json').write_text(json.dumps({'format_valid': int(result['valid'])}))
END
"""
PREPARE = """from pathlib import Path
import shutil
from tools.setup import setup
task = {task!r}
dest = Path('tasks')/task/'environment/inputs'
if Path('local/data').is_dir():
    shutil.copytree('local', dest, ignore=shutil.ignore_patterns('NOTICE.md'))
elif not {automatic}:
    raise SystemExit('Local study inputs required. See the task README before building.')
missing = setup(task)
if missing:
    raise SystemExit('Missing study supplements: ' + ', '.join(missing))
dest.rename('/verified')
"""
INTRO = """# FrontierEcon | Research task preview

[Paper](https://arxiv.org/abs/2612.12909) · Harbor 0.26.0 · 30 studies

This preview collects research submissions. **The only reward is format_valid.**
It measures submission structure, never scientific quality. Preserve submission/
and work/ artifacts for separate research grading. No study records, paper text,
reference answers, judge credentials or research rubrics are included.

Select an automatic task for a first run. Running the whole collection without
local preparation will fail for 23 tasks.

```bash
harbor run -d duanyi516/frontierecon-preview -i '*fe-preview-002' -a terminus-2 -m PROVIDER/MODEL
```

Review the upstream terms for your use, storage and model provider before running.
Automatic tasks fetch a pinned archive from Zenodo during local Docker build.
For local tasks, download the task first, stage authorized benchmark files under
environment/local/data/ and matching supplements in environment/local/ alongside
NOTICE.md. See environment/assets/data_inventory.json for filenames and hashes.
Run the prepared task by local path. Never republish a directory containing inputs.

| Task | Study | Preparation |
| --- | --- | --- |
"""


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def build(dest):
    dest.mkdir(parents=True, exist_ok=False)
    tracked = set(
        subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    )
    manifest = {
        "dataset": dict(
            name=NAME,
            version="0.1.0",
            description="FrontierEcon research preview. 30 tasks, 7 with automatic inputs. Format validation only.",
            authors=[dict(name="FrontierEcon contributors")],
            keywords=["economics", "research", "frontierecon"],
        ),
        "tasks": [],
    }
    intro = INTRO
    for task, row in CATALOG.items():
        slug = "fe-preview-" + row["id"]
        package = "duanyi516/" + slug
        source = ROOT / "tasks" / task
        out = dest / slug
        env = out / "environment"
        auto = task in AUTOMATIC
        mode = "Automatic" if auto else "Local inputs required"
        if row["input_route"] == "manual_review":
            mode = "Separate authorization required"
        intro += f"| {slug} | {task} | {mode} |\n"
        write(
            out / "README.md",
            f"# {task}\n\n**{mode}.** Format validation only.\n\nSource record {row['candidate_data_doi']}\n\n{row['file_review']}\n\n"
            + INTRO.split("| Task |")[0].split("Select an automatic")[0]
            + INTRO.split("```")[-1].split("| Task |")[0],
        )
        shutil.copyfile(source / "instruction.md", out / "instruction.md")
        cfg = (
            (source / "task.toml").read_text().replace("frontierecon/" + task, package)
        )
        cfg = re.sub(
            r"^description = .*$",
            f'description = "FrontierEcon {task}. {mode}. Format validation only."',
            cfg,
            flags=re.M,
        )
        cfg = re.sub(
            r"^evaluation_status = .*$",
            'evaluation_status = "format-only"',
            cfg,
            flags=re.M,
        )
        cfg = (
            cfg.split("[verifier]")[0]
            + """[verifier]
timeout_sec = 180
environment_mode = "separate"
network_mode = "no-network"

[verifier.environment]
build_timeout_sec = 600
cpus = 1
memory_mb = 1024
storage_mb = 4096
gpus = 0

[environment]
"""
            + cfg.split("[environment]\n")[1]
        )
        write(out / "task.toml", cfg)
        for p in sorted((source / "environment/assets").iterdir()):
            if str(p.relative_to(ROOT)) in tracked:
                if (
                    p.suffix not in (".py", ".json", ".mmd", ".txt", ".md")
                    or p.is_symlink()
                ):
                    raise ValueError(p)
                (env / "assets").mkdir(exist_ok=True, parents=True)
                shutil.copyfile(p, env / "assets" / p.name)
        shutil.copyfile(
            source / "environment/requirements.txt", env / "requirements.txt"
        )
        write(
            env / "local/NOTICE.md",
            "Only add authorized study inputs to a local working copy. Do not upload them.\n",
        )
        write(env / ".dockerignore", "**/__pycache__\n**/*.pyc\n")
        prep = env / "prep"
        write(prep / "prepare.py", PREPARE.format(task=task, automatic=auto))
        for file in [
            "tools/__init__.py",
            "tools/prepare_data.py",
            "tools/setup.py",
            "tools/task_catalog.py",
            "tools/supplements.py",
            "LICENSE",
            "requirements-inputs.txt",
        ] + (["tools/projections.py"] if auto else []):
            write(prep / file, (ROOT / file).read_text())
        for key, data in [("sources", SOURCES), ("projections", PLANS)]:
            write(
                prep / "configs" / f"{key}.json",
                json.dumps({task: data[task]} if auto and task in data else {}),
            )
        write(
            prep / "docs/data_sources.csv",
            "task,candidate_data_doi\n" + task + "," + row["candidate_data_doi"] + "\n",
        )
        docker = (source / "environment/Dockerfile").read_text()
        first = (
            """FROM python:3.12.8-slim-bookworm AS study
WORKDIR /build
COPY prep/ ./
RUN python -m pip install --no-cache-dir -r requirements-inputs.txt
COPY local/ local/
COPY assets/data_inventory.json tasks/"""
            + task
            + """/environment/assets/data_inventory.json
RUN python prepare.py

"""
        )
        assert "COPY inputs/ /app/" in docker
        write(
            env / "Dockerfile",
            first
            + docker.replace(
                "COPY inputs/ /app/", "COPY --from=study /verified/ /app/"
            ),
        )
        tests = out / "tests"
        write(
            tests / "Dockerfile",
            'FROM python:3.12.8-slim-bookworm\nWORKDIR /app\nCOPY . /tests/\nCMD ["sleep", "infinity"]\n',
        )
        write(tests / "test.sh", CHECK)
        (tests / "test.sh").chmod(0o755)
        shutil.copyfile(env / "assets/blank_tree.json", tests / "blank_tree.json")
        validator = (env / "assets/validate_submission.py").read_text()
        validator = re.sub(
            r"root\s*/\s*['\"]blank_tree.json['\"]",
            "ROOT / 'blank_tree.json'",
            validator,
        )
        write(tests / "validate_submission.py", validator)
        assert Task(out).name == package
        digest, files = Packager.compute_content_hash(out)
        for path in files:
            rel = path.relative_to(out)
            if (
                path.is_symlink()
                or "private" in rel.parts
                or "inputs" in rel.parts
                or path.name in ("rubric.json", "references.json", "study_notes.json")
                or path.suffix.lower() in (".zip", ".pdf", ".dta", ".xlsx", ".csv")
                and path.name != "data_sources.csv"
            ):
                raise ValueError(rel)
            if re.search(
                r"(/home/|sk-harbor-|ghp_[A-Za-z0-9]{20}|-----BEGIN .*PRIVATE KEY)",
                path.read_text(),
            ):
                raise ValueError(rel)
        manifest["tasks"].append(dict(name=package, digest="sha256:" + digest))
    assert len(manifest["tasks"]) == 30
    write(dest / "dataset.toml", DatasetManifest.model_validate(manifest).to_toml())
    write(dest / "README.md", intro)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    build(parser.parse_args().destination.resolve())
