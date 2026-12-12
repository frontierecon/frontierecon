# Rebuilding study inputs

Start with the [access checklist](access.md) and [file register](data_sources.csv).
Run commands from the repository root in the Python 3.12 environment described
in the [README](../README.md). Check the original license and README before use.

## From a pinned archive

```bash
python tools/setup.py --task watchtower
python tools/check_package.py --task watchtower --verify-data
```

Use `python tools/setup.py --all` to prepare the twelve supported Zenodo records
and verify existing local inputs. The command reports studies needing local
sources. It downloads only missing tasks. The [lock file](../configs/sources.json)
records exact URL, byte count and SHA-256. Archives are temporary. Extracted
inputs can require substantially more disk space. Each task lists resources in
`task.toml`. Allow space for the source, transformation scratch files, staged
inputs and Docker images.

## From local materials

```bash
python tools/setup.py --task secondary_education_ghana --source /path/to/241205-V1.zip
python tools/setup.py --task virtual_contact --source /path/to/extracted-study \
  --supplements /path/to/authorized-supplements
python tools/setup.py --all --source /path/to/studies --supplements /path/to/supplements
```

The batch layout is `studies/<task>.zip` or `studies/<task>/` and
`supplements/<task>/<filename>`. With a source argument no downloads occur.
Select the original replication directory, preserving filenames. Unpack nested
archives first. The recipes never run upstream programs. In task 029, include
the original Step3 treatment assignment file for parsing the matched pairs.

Already have exact, extracted benchmark files? Use
`python tools/prepare_data.py --task watchtower --source-dir /path/to/files`.
It matches by content without reconstructing projections.

## Integrity and context

Every task inventory lists required paths, sizes and SHA-256 values under
`files`. Some inputs are projections or harmonized tables. Study guides
describe the underlying measurements. [Projection code](../tools/projections.py)
and [field selections](../configs/projections.json) reconstruct the affected
tables. Names in provenance records can refer to intermediate files.
The checkout carries no study archives. Setup writes only verified files to
ignored `tasks/<task>/environment/inputs/`. It checks existing inputs before
reuse. Move that directory away before replacing a study version.

The register's `supplements_needed` column lists outstanding filenames after
reconstruction from the tested source. Obtain these only from authorized sources.
Re-run setup with `--supplements` to add matching files. Some public dictionaries
contain only the schema required by the environment checks. Full local versions
override them in the agent image. Missing files can change the scientific task.
The batch evaluator requires all listed supplements by default for model trials.
Use `--allow-reduced` only for explicitly labeled exploratory runs.

All 509 target digests were checked against local material. Reconstruction was
tested for 484 files across 29 studies. Task 027 received read-only digest
comparison against existing files only. These results do not establish that all
candidate online records are accessible or identical to local editions.
