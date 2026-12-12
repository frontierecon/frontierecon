"""Input integrity and basic parsing checks, without scientific scoring."""
import argparse
import csv
import hashlib
import json
import itertools
from pathlib import Path

def check(root=Path(__file__).resolve().parent, full_hash=True):
    inventory = json.loads((root / "data_inventory.json").read_text())
    dictionary = json.loads((root / "data_dictionary.json").read_text())
    files = []
    for expected in inventory["files"]:
        path = root / expected["path"]
        if path.stat().st_size != expected["bytes"]:
            raise ValueError("Input size mismatch " + expected["path"])
        if full_hash:
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(8 * 1024 * 1024), b""):
                    digest.update(chunk)
            if digest.hexdigest() != expected["sha256"]:
                raise ValueError("Input hash mismatch " + expected["path"])
        suffix = path.suffix.lower()
        rows_read = 0
        if suffix == ".csv":
            with path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.reader(stream)
                header = next(reader)
                for row in reader:
                    if len(row) != len(header):
                        raise ValueError("CSV column mismatch " + expected["path"])
                    rows_read += 1
                    if rows_read == 10:
                        break
        elif suffix == ".dat":
            width = dictionary[path.name]["record_width"]
            with path.open("rb") as stream:
                for line in stream:
                    if len(line.rstrip(b"\r\n")) != width:
                        raise ValueError("Fixed-width record mismatch " + expected["path"])
                    rows_read += 1
                    if rows_read == 10:
                        break
        elif suffix == ".xlsx":
            from openpyxl import load_workbook
            book = load_workbook(path, read_only=True, data_only=False)
            rows_read = sum(1 for _ in itertools.islice(book.active.values, 10))
            book.close()
        elif suffix == ".xls":
            import xlrd
            book = xlrd.open_workbook(path, on_demand=True)
            rows_read = min(book.sheet_by_index(0).nrows, 10)
            book.release_resources()
        elif suffix == ".shp":
            import shapefile
            with shapefile.Reader(str(path)) as reader:
                rows_read = min(len(reader), 10)
        elif suffix == ".dta":
            import pandas as pd
            with pd.read_stata(path, convert_categoricals=False, iterator=True) as reader:
                rows_read = len(reader.get_chunk(10))
        files.append(dict(path=expected["path"], bytes=expected["bytes"],
                          hash_verified=full_hash, sample_rows_read=rows_read))
    return dict(ok=True, files=files, scope="input_integrity_and_infrastructure_only")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fast", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check(full_hash=not args.fast), indent=2))
