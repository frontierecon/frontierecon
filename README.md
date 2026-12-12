<h1 align="center">FrontierEcon</h1>

<p align="center"><strong>Can AI Agents Meet the Standards of Economics' Top Five Journals?</strong></p>

<p align="center">
  <a href="https://arxiv.org/abs/2612.12909"><img src="https://img.shields.io/badge/arXiv-2612.12909-B31B1B?logo=arxiv&amp;logoColor=white" alt="arXiv 2612.12909"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Code%20License-MIT-238636" alt="Code license MIT"></a>
  <a href="https://frontierecon.github.io/"><img src="https://img.shields.io/badge/Website-FrontierEcon-2563EB?logo=githubpages&amp;logoColor=white" alt="FrontierEcon website"></a>
  <a href="https://hub.harborframework.com/datasets/duanyi516/frontierecon-preview"><img src="https://img.shields.io/badge/Harbor-30%20tasks%20%C2%B7%20preview-087E8B" alt="Harbor preview with 30 tasks"></a>
</p>

FrontierEcon evaluates end-to-end empirical economics research across 30 tasks. Each agent receives a research brief, study data, and a typed Epistemic Research Tree (ERT) containing node types and dependency links. It submits a completed tree, analysis code, machine-readable results, figures, and reproduction instructions. The paper reports research scores from a separate, private evaluation.

The full benchmark contains **1,671 nodes, 1,603 primary checkpoints, and 5,013 criteria**. The remaining 68 nodes support supplemental audits or conditional designs. See the [complete task catalog](docs/tasks.csv).

[Data sources](docs/data_sources.csv) · [Evaluation](docs/evaluation.md) · [Validation](docs/validation.md) · [Citation](#citation)

## Quick start

This repository and the [Harbor preview](https://hub.harborframework.com/datasets/duanyi516/frontierecon-preview)
include all 30 research tasks. Both let you run an agent, collect its work and
**check submission format only**. The paper-specific rubrics and research grader
remain private, so you cannot independently reproduce the paper’s scientific
scores with this release.

**Seven studies can rebuild all listed study files and supplements from pinned
public archives.** Another five have automated data recipes with missing
supplements. For other tasks see [access by study](docs/access.md).
No study archives or paper PDFs are distributed here.

Use Linux, Python 3.12, Docker Engine and Compose v2. Start in the repository root.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tools/check_package.py --with-harbor
python tools/check_verifiers.py --task watchtower
```

The last command exercises the verifier on synthetic submissions without data or
credentials. To test an actual container, review the [source terms](docs/access.md)
and run the following command. It downloads the pinned Watchtower archive,
checks 19 input files, runs the agent environment and collects smoke artifacts.
No model is called.

```bash
python tools/evaluate.py --task watchtower --smoke
```

## Run a model

Configure the API credentials required by your agent and replace
`PROVIDER/MODEL` with its model identifier. Runs may incur charges and send
study content to providers. Confirm that your data permissions cover this use.

```bash
# One study
python tools/evaluate.py --task watchtower --model PROVIDER/MODEL

# Seven studies, about 858 MB of archives plus Docker dependencies
python tools/evaluate.py --automatic --model PROVIDER/MODEL

# All eligible studies after staging additional authorized material
python tools/evaluate.py --all --offline --model PROVIDER/MODEL
```

The default agent is `terminus-2`. Override it with `--agent`. Each trial runs
once. The isolated verifier checks the answer tree and evidence paths.
`--offline` disables study downloads only. Model requests still use the network.
See [data preparation](docs/data.md) for local ZIPs, supplements and checksums.

Look in `outputs/<run>/tasks.csv` for per-task status and `summary.json` for
the count of submissions that passed format checks. Keep the matching
`jobs/<job>/<trial>/artifacts/app/` directories for separate research review.
See [evaluation](docs/evaluation.md) for the submission contract and metrics.

## Validation

```bash
python -m unittest discover -s tests -v
python tools/check_verifiers.py
```

The [validation guide](docs/validation.md) describes what these checks cover.

## Licensing

The [MIT license](LICENSE) covers original software and its documentation.
See [license scope and third-party notices](DATA_LICENSE.md) for benchmark
content and research data.

## Citation

Please cite [FrontierEcon](CITATION.cff) and the
original papers and datasets used in your experiment.

```bibtex
@misc{duan2026frontiereconaiagentsmeet,
  title         = {{FrontierEcon}: Can AI Agents Meet the Standards of Economics' Top Five Journals?},
  author        = {Yi Duan and Haoran Zhang and Jingwen Wang and Fulin Guo and Bing Su},
  year          = {2026},
  eprint        = {2612.12909},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  url           = {https://arxiv.org/abs/2612.12909}
}
```
