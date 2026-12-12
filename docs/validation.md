# Release validation

Run these checks from the repository root after installing the dependencies.
They need neither research data nor model credentials.

```bash
python tools/check_package.py --with-harbor
python tools/check_verifiers.py
python -m unittest discover -s tests -v
```

The package check parses the Harbor configuration, checks blind trees against
answer templates and compares verifier assets with the agent-facing versions.
The node count comes from the trees. Primary checkpoint counts come from the
catalog because the research rubrics are private.

The verifier tests exercise all 30 tasks with a missing answer, a synthetic
submission with all nodes marked limited, and an incomplete tree. The unit tests
cover input staging, archive handling and package contents. These checks cannot
establish scientific accuracy.

For a Docker test, follow the [quick start](../README.md#quick-start).
Use `python tools/check_package.py --task watchtower --verify-data` after
preparing the study to check local file hashes.
