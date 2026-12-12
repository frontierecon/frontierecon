"""Launch one Harbor research trial with format validation, or a no-model smoke test."""
import argparse, copy, datetime, importlib.metadata, json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.task_catalog import TASKS

VERSION = "0.26.0"
DAT_TASKS = (
    "women_managers_bangladesh",
    "ideas_have_consequences",
    "opioids_politics_hardship",
    "future_in_mind",
    "income_inequality_job_creation",
    "patents_news_business_cycles",
    "political_pressure_fed",
    "why_veil",
    "not_learning_from_others",
    "field_experiment_antitrust_compliance",
    "safety_net",
)
LONG_TASKS = {
    "equal_pay_for_similar_work",
    "measuring_markets_for_network_goods",
    "immigrant_assimilation",
    "clean_water",
    "inference_forecast_gap",
    "failing_banks",
    *DAT_TASKS,
}


def make_config(args):
    config = json.loads((ROOT / "configs/ungraded.json").read_text(encoding="utf-8"))
    task = getattr(args, "task", "secondary_education_ghana")
    config["tasks"][0]["path"] = str(ROOT / "tasks" / task)
    config["verifier"]["disable"] = args.smoke
    config["jobs_dir"] = str((ROOT / "jobs").resolve())
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    label = {
        "secondary_education_ghana": "ghana",
        "public_employee_pensions_and_municipal_insolvency": "pensions",
        "equal_pay_for_similar_work": "equal-pay",
        "measuring_markets_for_network_goods": "network",
        "immigrant_assimilation": "immigrant",
        "clean_water": "water",
        "inference_forecast_gap": "forecast",
    }.get(task, task)
    config["job_name"] = (f"smoke-{label}-" if args.smoke else label + "-") + stamp
    if args.smoke:
        config["agents"] = [
            {
                "import_path": "tools.smoke_agent:SmokeAgent",
                "override_timeout_sec": 600
                if task
                in {
                    "equal_pay_for_similar_work",
                    "measuring_markets_for_network_goods",
                    "immigrant_assimilation",
                    "clean_water",
                    "inference_forecast_gap",
                    "patents_news_business_cycles",
                    "political_pressure_fed",
                    "why_veil",
                    "not_learning_from_others",
                    "field_experiment_antitrust_compliance",
                    "safety_net",
                }
                else 120,
            }
        ]
        config["environment"].update(override_cpus=2, override_memory_mb=4096)
    else:
        agent = {
            "name": args.agent,
            "model_name": args.model,
            "override_timeout_sec": args.timeout,
            "extra_allowed_hosts": args.allow_agent_host,
        }
        if args.base_url:
            agent["base_url"] = args.base_url
        if args.api_key_env:
            agent["model_api_key_name"] = args.api_key_env
        if args.api_format:
            agent["model_api_format"] = args.api_format
        if args.agent_kwargs:
            agent["kwargs"] = json.loads(args.agent_kwargs)
            if not isinstance(agent["kwargs"], dict):
                raise ValueError("--agent-kwargs must be a JSON object")
        config["agents"] = [agent]
    return config


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task", choices=TASKS, default="secondary_education_ghana")
    p.add_argument(
        "--yes",
        action="store_true",
        help="Accept Harbor prompts for this configured run",
    )
    p.add_argument("--agent", help="Harbor agent name; required for research runs")
    p.add_argument("--model", help="Model identifier accepted by the selected agent")
    p.add_argument(
        "--timeout",
        type=float,
        help="Research seconds (default: 21600 for DAT 021/023/025/027/028/030, 14400 for other long tasks, 7200 otherwise)",
    )
    p.add_argument(
        "--allow-agent-host",
        action="append",
        default=[],
        help="Extra inference host, without https://; repeatable",
    )
    p.add_argument(
        "--base-url", help="Inference endpoint, if supported by the selected agent"
    )
    p.add_argument(
        "--api-key-env",
        help="NAME of the API key environment variable; never the key itself",
    )
    p.add_argument(
        "--api-format",
        choices=[
            "openai_chat_completions",
            "openai_responses",
            "anthropic_messages",
            "google_generate_content",
            "bedrock_converse",
        ],
        help="Inference API format, if supported",
    )
    p.add_argument(
        "--agent-kwargs",
        help="JSON object of integration-specific options (no secrets)",
    )
    p.add_argument(
        "--smoke",
        action="store_true",
        help="Run scripted checks without a model or API key",
    )
    p.add_argument(
        "--prepare-only",
        action="store_true",
        help="Write the job config without launching Harbor",
    )
    p.add_argument(
        "--job-file",
        type=Path,
        help="Write generated job directory for batch evaluation",
    )
    p.add_argument(
        "--config-dir",
        type=Path,
        default=ROOT / ".runs",
        help="Directory for generated configs (default: .runs)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Ask Harbor to validate the run without launching it",
    )
    p.add_argument(
        "--include-reviewed",
        action="store_true",
        help="Only for separately authorized studies. See docs/access.md.",
    )
    a = p.parse_args()
    from tools.setup import REVIEW

    if not a.prepare_only and a.task in REVIEW and not a.include_reviewed:
        p.error("Check access terms in docs/access.md before launching this task.")
    if a.timeout is None:
        a.timeout = (
            21600
            if a.task
            in {
                "income_inequality_job_creation",
                "patents_news_business_cycles",
                "political_pressure_fed",
                "why_veil",
                "not_learning_from_others",
                "safety_net",
            }
            else 14400
            if a.task in LONG_TASKS
            else 7200
        )
    if not a.smoke and (not a.agent or not a.model):
        p.error("Use --agent and --model, or --smoke.")
    if a.timeout <= 0:
        p.error("--timeout must be positive.")
    config = make_config(a)
    dest = a.config_dir / f'{config["job_name"]}.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Config: {dest}", flush=True)
    print(
        "Infrastructure smoke test" if a.smoke else "Format validation only", flush=True
    )
    if a.job_file:
        a.job_file.write_text(str(Path(config["jobs_dir"]) / config["job_name"]))
    if a.prepare_only:
        return 0
    if not a.dry_run:
        from tools.prepare_data import verify

        env_dir = ROOT / "tasks" / a.task / "environment"
        inventory = json.loads((env_dir / "assets/data_inventory.json").read_text())
        try:
            verify(env_dir / "inputs", inventory)
        except ValueError as exc:
            p.error(str(exc))
        missing = [
            r["path"]
            for r in inventory["local_supplements"]
            if not (env_dir / "inputs" / r["path"]).exists()
        ]
        if missing:
            print(
                "WARNING: Reduced task context. Missing supplements:",
                missing,
                flush=True,
            )
    try:
        installed = importlib.metadata.version("harbor")
    except importlib.metadata.PackageNotFoundError:
        p.error("Install requirements-harbor.txt in this Python environment first.")
    if installed != VERSION:
        p.error(f"Expected harbor=={VERSION}, found {installed}.")
    from harbor.models.job.config import JobConfig
    from harbor.models.task.task import Task

    JobConfig.model_validate(config)
    Task(ROOT / "tasks" / a.task, disable_verification=a.smoke)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    cmd = [sys.executable, "-m", "harbor.cli.main", "run", "-c", str(dest)]
    if a.yes:
        cmd.append("--yes")
    if a.dry_run:
        cmd.append("--dry-run")
    code = subprocess.call(cmd, cwd=ROOT, env=env)
    job = Path(config["jobs_dir"]) / config["job_name"]
    print(f"Outputs: {job}", flush=True)
    if code == 0 and a.smoke and not a.dry_run:
        from tools.smoke_agent import assert_smoke_artifacts

        inventory = json.loads(
            (
                ROOT / "tasks" / a.task / "environment/assets/data_inventory.json"
            ).read_text()
        )
        assert_smoke_artifacts(job, expected_files=len(inventory["files"]))
        print(
            "Smoke OK: inputs read; submission and work artifacts collected; no model or research score."
        )
    return code


if __name__ == "__main__":
    raise SystemExit(main())
