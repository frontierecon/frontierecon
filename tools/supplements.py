"""Regenerate data dictionaries locally. Only exact original bytes may be installed."""
import csv
import hashlib
import json
from pathlib import Path
import tempfile


def dictionary(task, root, inventory):
    import openpyxl
    import pandas as pd

    result = {}
    for r in inventory["files"]:
        path = root / r["path"]
        name = path.name
        if task == "measuring_markets_for_network_goods":
            if path.suffix == ".xlsx":
                result[name] = dict(
                    format="xlsx", role="upstream_application_dictionary"
                )
                continue
            n = 2 if name.startswith("markets-") else 0
            with path.open(encoding="utf-8-sig", newline="") as f:
                reader = csv.reader(f)
                header = next(reader)
                desc = next(reader) if n else [""] * len(header)
            result[name] = dict(
                format="csv",
                separator=",",
                metadata_rows_after_header=n,
                columns=[dict(name=k, description=v) for k, v in zip(header, desc)],
            )
        elif task == "inference_forecast_gap":
            m = dict(
                format=path.suffix[1:], source_path=r["source_path"], bytes=r["bytes"]
            )
            if path.suffix == ".xlsx":
                book = openpyxl.load_workbook(path, read_only=True, data_only=True)
                m["sheets"] = [
                    dict(
                        name=s.title,
                        rows=s.max_row,
                        columns=s.max_column,
                        first_row=list(next(s.values)),
                    )
                    for s in book
                ]
                book.close()
            elif path.suffix == ".csv":
                with path.open(encoding="utf-8-sig", newline="") as f:
                    m["columns"] = next(csv.reader(f))
            elif path.suffix == ".dta":
                with pd.io.stata.StataReader(path) as reader:
                    m = dict(
                        format="dta",
                        bytes=r["bytes"],
                        source_path=r["source_path"],
                        labels=reader.variable_labels(),
                        value_labels=reader.value_labels(),
                    )
            if r.get("transformation"):
                m["transformation"] = r["transformation"]
            result[name] = m
        elif task in (
            "patents_news_business_cycles",
            "political_pressure_fed",
            "why_veil",
        ):
            m = {}
            if path.suffix == ".xlsx":
                book = openpyxl.load_workbook(path, read_only=True, data_only=True)
                m["sheets"] = [
                    dict(name=s.title, rows=s.max_row, cols=s.max_column) for s in book
                ]
                book.close()
            elif path.suffix == ".dta":
                with pd.io.stata.StataReader(path) as reader:
                    labels = reader.variable_labels()
                    m = dict(rows=reader._nobs, columns=list(labels), labels=labels)
            result[r["path"]] = m
        else:
            return None
    return result


def install(task, root, inventory, source=None):
    omissions = []
    for item in inventory.get("local_supplements", []):
        name = item["path"]
        dest = root / name
        if dest.exists():
            continue
        data = None
        if source and (source / name).is_file():
            data = (source / name).read_bytes()
        elif name == "data_dictionary.json":
            obj = dictionary(task, root, inventory)
            if obj:
                data = (
                    json.dumps(obj, ensure_ascii=False, indent=2, default=str) + "\n"
                ).encode()
        if data is None:
            omissions.append(name)
            continue
        if hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError("Supplement does not match frozen hash: " + name)
        with tempfile.NamedTemporaryFile(dir=root, delete=False) as tmp:
            tmp.write(data)
        Path(tmp.name).replace(dest)
    return omissions


def stata_dictionary(inventory, plan, paths, output):
    """Restore original display formats and labels from the authorized source tables."""
    import pandas as pd

    by_name = {x["name"]: x for x in plan}
    result = {}
    for entry in inventory["files"]:
        name = Path(entry["path"]).name
        spec = by_name.get(name, {})
        key = spec.get("digest", entry["sha256"])
        if key not in paths:
            return
        with pd.io.stata.StataReader(
            paths[key], convert_categoricals=False, convert_dates=False
        ) as reader:
            labels = reader.variable_labels()
            values = reader.value_labels()
            bindings = dict(zip(labels, reader._lbllist))
            formats = dict(zip(labels, reader._fmtlist))
        identity = spec.get("identity")
        if identity:
            labels[identity] = "Pseudonymous worker code, only linked within factory"
            formats[identity] = "%12.0g"
            bindings[identity] = None
        variables = {}
        for field in spec.get("columns", labels):
            item = dict(format=formats[field])
            if labels[field]:
                item["label"] = labels[field]
            if bindings[field] in values:
                item["values"] = {str(k): v for k, v in values[bindings[field]].items()}
            variables[field] = item
        result[name] = dict(description=entry["description"], variables=variables)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
