"""Verify the mounted input bytes and row/column counts in the agent image."""

import hashlib
import json
from pathlib import Path


def check(root=Path(__file__).resolve().parent):
    import pandas as pd

    inventory = json.loads((root / "data_inventory.json").read_text(encoding="utf-8"))
    files = []
    for entry in inventory["files"]:
        path = root / entry["path"]
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != entry["sha256"] or path.stat().st_size != entry["bytes"]:
            raise ValueError(f"input hash or size mismatch: {path.name}")
        if path.suffix != ".dta":
            raise ValueError(f"unsupported public input type: {path.name}")
        with pd.io.stata.StataReader(path, convert_categoricals=False, convert_dates=False) as reader:
            columns = len(reader.variable_labels())
            shape = reader._nobs, columns
            reader.read(1)
        if shape != (entry["rows"], entry["columns"]):
            raise ValueError(f"input shape mismatch: {path.name}")
        files.append({"path": entry["path"], "rows": shape[0], "columns": shape[1], "sha256_ok": True})
    return {"kind": "environment_check", "scientific_score": None, "ok": bool(files), "files": files}


if __name__ == "__main__":
    print(json.dumps(check(), ensure_ascii=False, indent=2))
