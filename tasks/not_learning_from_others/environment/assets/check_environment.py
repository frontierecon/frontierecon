"""Verify actual member bytes, table dimensions and column names against the release."""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd


def check(root, full_hash=True):
    inventory = json.loads((root / "data_inventory.json").read_text())
    dictionary = json.loads((root / "data_dictionary.json").read_text())["files"]
    expected = {f["path"] for f in inventory["files"]}
    actual = {p.relative_to(root).as_posix() for p in (root / "data").rglob("*") if p.is_file()}
    if actual != expected:
        raise ValueError("Input member set differs from inventory")
    for record in inventory["files"]:
        path = root / record["path"]
        if path.stat().st_size != record["bytes"]:
            raise ValueError("Input length differs: " + record["path"])
        if full_hash and hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
            raise ValueError("Input digest differs: " + record["path"])
        frame = pd.read_stata(path, convert_categoricals=False) if path.suffix == ".dta" else pd.read_csv(path)
        if frame.shape != (record["rows"], record["columns"]):
            raise ValueError("Input dimensions differ: " + record["path"])
        if list(frame) != [f["name"] for f in dictionary[record["path"]]]:
            raise ValueError("Field names differ: " + record["path"])
    return dict(ok=True, files=len(expected), hashes=full_hash, dimensions_verified=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--fast", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check(args.root, not args.fast)))
