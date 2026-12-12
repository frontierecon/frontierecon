"""Verify original inputs and software. Optional full CSV parsing is an infrastructure check."""
import argparse
import csv
import hashlib
import importlib.metadata
import json
from pathlib import Path


def check(root=Path(__file__).resolve().parent, full_hash=True, import_full=False):
    inventory = json.loads((root / "data_inventory.json").read_text())
    dictionary = json.loads((root / "data_dictionary.json").read_text())
    files = []
    for expected in inventory["files"]:
        path = root / expected["path"]
        if path.stat().st_size != expected["bytes"]:
            raise ValueError("Input size mismatch for " + expected["path"])
        if full_hash:
            digest = hashlib.sha256()
            with path.open("rb") as source:
                for chunk in iter(lambda: source.read(8 * 1024 * 1024), b""):
                    digest.update(chunk)
            if digest.hexdigest() != expected["sha256"]:
                raise ValueError("Input hash mismatch for " + expected["path"])
        with path.open(encoding="utf-8", newline="") as source:
            reader = csv.reader(source, delimiter=";")
            for _ in range(10):
                row = next(reader)
                if len(row) != expected["columns"]:
                    raise ValueError("Input column mismatch for " + expected["path"])
        item = dict(path=expected["path"], bytes=expected["bytes"], hash_verified=full_hash,
                    sample_rows_read=10, expected_rows=expected["rows"])
        if import_full:
            import duckdb
            names = [c["name"] for c in dictionary["files"][path.name]["columns"]]
            columns = {name: "VARCHAR" for name in names}
            with duckdb.connect() as connection:
                connection.execute("SET threads=4")
                connection.execute("SET memory_limit='4GB'")
                relation = connection.read_csv(str(path), header=False, delimiter=";", columns=columns,
                    quotechar="", escapechar="", nullstr="", ignore_errors=False)
                count = relation.aggregate("count(*) AS records").fetchone()[0]
            if count != expected["rows"]:
                raise ValueError("Full import count mismatch for " + expected["path"])
            item["full_csv_rows_parsed"] = count
        files.append(item)
    packages = {name: importlib.metadata.version(name) for name in [
        "numpy", "pandas", "scipy", "statsmodels", "sympy", "duckdb", "pyfixest", "pyarrow"]}
    return dict(ok=True, files=files, packages=packages, scope="input_integrity_and_infrastructure_only")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fast", action="store_true")
    parser.add_argument("--import-full", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check(full_hash=not args.fast, import_full=args.import_full), indent=2))
