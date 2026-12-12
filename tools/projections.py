"""Deterministic input projections from the study builders. Never execute study code."""
import bisect
import csv
import datetime
import io
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import openpyxl
from openpyxl import load_workbook
import pandas as pd

STAMP = datetime.datetime(2026, 10, 1)


def omit_sheets(source, target, names):
    """Omit saved-answer worksheets, retaining original formulas and cached values."""
    main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    rel_ns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    with zipfile.ZipFile(source) as archive:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        relationships = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        content_types = ET.fromstring(archive.read("[Content_Types].xml"))
        sheets = workbook.find("{" + main + "}sheets")
        removed_ids = {
            s.get("{" + rel_ns + "}id") for s in sheets if s.get("name") in names
        }
        found = {s.get("name") for s in sheets if s.get("name") in names}
        if found != set(names):
            raise ValueError("Requested worksheet absent " + str(names))
        removed_parts = set()
        for relationship in list(relationships):
            if relationship.get("Id") in removed_ids or relationship.get(
                "Type", ""
            ).endswith("/calcChain"):
                target_part = relationship.get("Target").lstrip("/")
                removed_parts.add(
                    target_part
                    if target_part.startswith("xl/")
                    else "xl/" + target_part
                )
                relationships.remove(relationship)
        for sheet in list(sheets):
            if sheet.get("name") in names:
                sheets.remove(sheet)
        for entry in list(content_types):
            if entry.get("PartName", "").lstrip("/") in removed_parts:
                content_types.remove(entry)
        for view in workbook.findall(".//{" + main + "}workbookView"):
            view.set("activeTab", "0")
        # Retained worksheets are byte-identical. Shared strings are retained as data
        # dictionary labels. Saved numerical instruments reside in omitted sheet XML.
        edits = {
            "xl/workbook.xml": workbook,
            "xl/_rels/workbook.xml.rels": relationships,
            "[Content_Types].xml": content_types,
        }
        with zipfile.ZipFile(target, "w") as output:
            for info in archive.infolist():
                if info.filename in removed_parts:
                    continue
                payload = (
                    ET.tostring(
                        edits[info.filename], encoding="utf-8", xml_declaration=True
                    )
                    if info.filename in edits
                    else archive.read(info.filename)
                )
                output.writestr(info, payload)
    return {
        "omitted_sheets": names,
        "format_preserved": True,
        "retained_worksheet_xml_preserved": True,
        "formula_cached_values_preserved": True,
    }


SHEET_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def backend_column(name):
    short = str(name or "").lower().split(".")[-1]
    return (
        bool(
            re.fullmatch(
                r"(?:correct_infer|correct_extrapol|correct_comp|correct_direction|belief_revision|biasedreact|underreact|overreact|implied_correct)(?:_?\d+)?",
                short,
            )
        )
        or short == "payoff"
    )


def column_number(reference):
    letters = re.match(r"([A-Z]+)", reference).group(1)
    result = 0
    for letter in letters:
        result = result * 26 + ord(letter) - ord("A") + 1
    return result


def column_letters(number):
    result = ""
    while number:
        number, digit = divmod(number - 1, 26)
        result = chr(ord("A") + digit) + result
    return result


def sanitize_xlsx(source, target):
    """Remove backend columns while preserving retained cell values and XLSX format."""
    with zipfile.ZipFile(source) as original:
        shared_path = "xl/sharedStrings.xml"
        shared = (
            ET.fromstring(original.read(shared_path))
            if shared_path in original.namelist()
            else None
        )
        strings = (
            ["".join(item.itertext()) for item in shared] if shared is not None else []
        )
        sheets = {}
        removed_names = []
        rows_count = 0
        columns_count = 0
        for name in original.namelist():
            if not name.startswith("xl/worksheets/sheet") or not name.endswith(".xml"):
                continue
            root = ET.fromstring(original.read(name))
            if root.find(".//{*}f") is not None:
                raise ValueError(
                    "Experimental workbook contains formulas requiring separate review"
                )
            data = root.find("{*}sheetData")
            header = data.find("{*}row")
            labels = {}
            for cell in header:
                value = cell.find("{*}v")
                text = (
                    strings[int(value.text)]
                    if cell.get("t") == "s"
                    else "".join(cell.itertext())
                )
                labels[column_number(cell.get("r"))] = text
            removed = sorted(
                index for index, label in labels.items() if backend_column(label)
            )
            removed_names.extend(labels[index] for index in removed)
            columns_count += len(labels) - len(removed)
            dimension = root.find("{*}dimension")
            rows_count += int(re.search(r"(\d+)$", dimension.get("ref")).group(1)) - 1
            for row in data:
                for cell in list(row):
                    reference = cell.get("r")
                    number = column_number(reference)
                    if number in removed:
                        row.remove(cell)
                    else:
                        shifted = number - bisect.bisect_left(removed, number)
                        cell.set(
                            "r",
                            column_letters(shifted)
                            + re.search(r"\d+$", reference).group(),
                        )
                if row.get("spans"):
                    row.set("spans", "1:" + str(len(labels) - len(removed)))
            end_row = re.search(r"\d+$", dimension.get("ref")).group()
            dimension.set(
                "ref", "A1:" + column_letters(len(labels) - len(removed)) + end_row
            )
            sheets[name] = root
        if shared is not None:
            cells = [
                cell
                for root in sheets.values()
                for cell in root.findall(".//{*}c")
                if cell.get("t") == "s"
            ]
            used = sorted({int(cell.find("{*}v").text) for cell in cells})
            remapping = {old: new for new, old in enumerate(used)}
            items = list(shared)
            for item in list(shared):
                shared.remove(item)
            for index in used:
                shared.append(items[index])
            shared.set("count", str(len(cells)))
            shared.set("uniqueCount", str(len(used)))
            for cell in cells:
                value = cell.find("{*}v")
                value.text = str(remapping[int(value.text)])
        with zipfile.ZipFile(target, "w") as output:
            for info in original.infolist():
                content = original.read(info.filename)
                if info.filename in sheets:
                    content = ET.tostring(
                        sheets[info.filename], encoding="utf-8", xml_declaration=True
                    )
                elif info.filename == shared_path:
                    content = ET.tostring(
                        shared, encoding="utf-8", xml_declaration=True
                    )
                output.writestr(info, content)
    return dict(
        removed_columns=removed_names,
        rows=rows_count,
        columns=columns_count,
        row_count_preserved=True,
        format_preserved=True,
        retained_cell_values_preserved=True,
        method="Worksheet column removal and unused shared-string removal; retained value XML preserved",
    )


def transform_experiment(source, target, metadata):
    """Remove declared backend columns in the original workbook or CSV format."""
    if source.suffix.lower() == ".xlsx":
        # Restore the prefix mapping before rebuilding other studies in this process.
        saved = ET._namespace_map.copy()
        try:
            ET.register_namespace("", SHEET_NS)
            report = sanitize_xlsx(source, target)
        finally:
            ET._namespace_map.clear()
            ET._namespace_map.update(saved)
        if any(
            report[key] != metadata[key]
            for key in ["removed_columns", "rows", "columns"]
        ):
            raise ValueError("Workbook transformation differs from the frozen contract")
        return
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        retained = [i for i, name in enumerate(header) if not backend_column(name)]
        removed = [name for name in header if backend_column(name)]
        if removed != metadata["removed_columns"]:
            raise ValueError("Removed columns differ from the frozen transformation")
        count = 0
        with target.open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output, lineterminator="\n")
            writer.writerow([header[i] for i in retained])
            for row in reader:
                if len(row) != len(header):
                    raise ValueError("Experimental source row width mismatch")
                writer.writerow([row[i] for i in retained])
                count += 1
        if count != metadata["rows"] or len(retained) != metadata["columns"]:
            raise ValueError("Experimental row or column count mismatch")


def redact_stata_metadata(payload):
    """Equal-length masking only within Stata characteristics; offsets and observations stay intact."""
    start = payload.find(b"<characteristics>")
    end = payload.find(b"</characteristics>")
    if start < 0 or end < start:
        raise ValueError("Expected XML-format Stata characteristics section.")
    patterns = {
        "researcher_names": rb"Peter Andre|Ingar Haaland|Christopher Roth|Mirko Wiederholt|Johannes Wohlfart",
        "contact_addresses": rb"[\w.+-]+@[\w.-]+\.[a-z]{2,}",
        "administrative_institutions": rb"briq(?: - Behavior and Inequality Research Institute GmbH| institute)?|Behavior and Inequality Research Institute|University of Bergen|University of Cologne",
        "administrative_street": rb"Schaumburg-Lippe-Str\. 5-9",
        "external_links": rb"https?://[^\s\x00<>]+",
    }
    original = payload[start:end]
    section = original
    counts = {}
    for key, pattern in patterns.items():
        section, count = re.subn(
            pattern, lambda m: b"X" * len(m.group()), section, flags=re.I
        )
        if count:
            counts[key] = count
    masked = payload[:start] + section + payload[end:]
    assert (
        len(masked) == len(payload)
        and masked[:start] == payload[:start]
        and masked[end:] == payload[end:]
    )
    return masked, counts


TERMINAL = [
    "participant.id_in_session",
    "participant.code",
    "player.id_in_group",
    "player.matched_to",
    "player.match_surplus",
    "player.split_self",
    "player.split_other",
    "player.potential_payoff",
    "player.payoff",
    "group.id_in_subsession",
    "subsession.round_number",
    *[f"subsession.a{i}{j}" for i in range(3) for j in range(3)],
    "session.code",
]

COMMON = (
    "rid id nm_project nm_branch nm_firm ad_firm region no_license year_bid mo_bid day_bid "
    "year_con mo_con day_con fy_con aucform prcat scor_tend FLAG nb n_bd_rd1 n_sc_rd1 sc_tech "
    "winbid note n_pr_nego"
).split()
COLUMNS = {
    "historical_bids": COMMON + "reserve lowlimit second_round winner".split(),
    "market_bids": COMMON
    + "pr_reserve n_pr_low n_bd_rd2 n_bd_rd3 n_bd_rd4 n_bd_rd5 ty_project ty_auction ty_score".split(),
    "historical_identity": [
        "rid",
        "firmID",
        "no_license_new",
        "ad_firm_new",
        "pref",
        "city",
    ],
    "license_registry": ["authority", "license_text", "nm_firm", "office", "ad_firm"],
    "dispatch_roster": "nm_firm no_license firm_treatment g28_plus sales engineers age profit".split(),
    "matched_pairs": ["g28_plus", "pair_id"],
}
FILES = {
    "historical_bids": "biddata020119.dta",
    "market_bids": "mlitbid_090122a.dta",
    "historical_identity": "rid_address_license_firmID_020119.dta",
    "license_registry": "address_license_121818.csv",
    "dispatch_roster": "sales_firm_license.xlsx",
}
STEP3 = "03_Code/Data_Preparation/src/Step3_treatment_assignment.do"


def project(source, paths, key, target):
    """Retain input observations and administrative group keys; never run author code."""
    names = COLUMNS[key]
    count = 0
    with target.open("w", encoding="utf8", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(names)
        if key in ("historical_bids", "market_bids", "historical_identity"):
            raw_names = ["city　" if name == "city" else name for name in names]
            with pd.read_stata(
                paths[key],
                iterator=True,
                chunksize=20000,
                columns=raw_names,
                convert_categoricals=False,
                convert_dates=False,
            ) as reader:
                for frame in reader:
                    # itertuples exposes the stored floating-point value, including
                    # Stata float precision. Empty numeric values become empty CSV cells.
                    w.writerows(
                        frame.astype(object)
                        .where(frame.notna(), None)
                        .itertuples(index=False, name=None)
                    )
                    count += len(frame)
        elif key == "license_registry":
            with paths[key].open(encoding="utf-8-sig", newline="") as f:
                for row in csv.reader(f):
                    if row and row[0].strip().isdecimal() and len(row) >= 7:
                        w.writerow([row[i].strip() for i in (1, 2, 3, 5, 6)])
                        count += 1
        elif key == "dispatch_roster":
            book = load_workbook(paths[key], read_only=True, data_only=True)
            rows = iter(book.active.values)
            header = next(rows)
            positions = [header.index(n) for n in names]
            for row in rows:
                if row[positions[0]]:
                    w.writerow([row[i] for i in positions])
                    count += 1
            book.close()
        else:
            code = paths["matched_pairs"].read_text(encoding="utf8")
            pattern = r"^\s*(?:gen|replace) pair28 = (\d+) if g28_plus == (\d+) \| g28_plus == (\d+)"
            matches = re.findall(pattern, code, re.M)
            pairs = {int(g): int(p) for p, a, b in matches for g in (a, b)}
            if len(pairs) != 26 or sorted(int(p) for p, _, _ in matches) != list(
                range(1, 14)
            ):
                raise ValueError("Unexpected pair design.")
            w.writerows(sorted(pairs.items()))
            count = len(pairs)
    return count


def member(z, name, value):
    info = zipfile.ZipInfo(name, STAMP.timetuple()[:6])
    info.external_attr = 0o100644 << 16
    info.create_system = 3
    z.writestr(info, value, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


PROJECT = {
    "governors_terms": ("governor periods", 6),
    "expansion_classification": ("Sheet1", 6),
    "governors_biographies": ("Sheet1", 10),
    "cb_existence": ("Coverage", 18),
    "dincer_eichengreen_martinez_2024": ("Sheet1", 6),
}


def workbook_view(path, sheet, ncols):
    original = openpyxl.load_workbook(path, read_only=True, data_only=True)
    book = openpyxl.Workbook()
    book.active.title = sheet
    for row in original[sheet].iter_rows(max_col=ncols, values_only=True):
        book.active.append(row)
    original.close()
    book.properties.created = book.properties.modified = STAMP
    buf = io.BytesIO()
    book.save(buf)
    out = io.BytesIO()
    with zipfile.ZipFile(buf) as src, zipfile.ZipFile(out, "w") as target:
        for key in sorted(src.namelist()):
            value = src.read(key)
            if key == "docProps/app.xml":
                # Reproduce the archived openpyxl 3.0 workbook header.
                value = value.replace(b" Compatible / Openpyxl 3.1.5", b"").replace(
                    b"<AppVersion>3.1</AppVersion>", b"<AppVersion>3.0</AppVersion>"
                )
            if key == "docProps/core.xml":
                value = re.sub(
                    rb"(<dcterms:modified[^>]*>)[^<]+",
                    rb"\g<1>2026-10-01T00:00:00Z",
                    value,
                )
            member(target, key, value)
    return out.getvalue()


def release(path):
    name = path.stem
    if name in PROJECT:
        sheet, ncols = PROJECT[name]
        return (
            workbook_view(path, sheet, ncols),
            f"Cached observations: {sheet}, columns 1–{ncols}. Rebuilt without ancillary tabs/document metadata.",
        )
    if name in {"equity_returns", "country_year_historical"}:
        cols = (
            ["country", "year", "Rtot_real", "ReinhartRogoffCrisis"]
            if name == "equity_returns"
            else None
        )
        with pd.io.stata.StataReader(path) as reader:
            labels = reader.variable_labels()
        frame = pd.read_stata(path, columns=cols, convert_categoricals=False)
        buf = io.BytesIO()
        frame.to_stata(
            buf,
            write_index=False,
            version=118,
            time_stamp=STAMP,
            variable_labels={c: labels[c] for c in frame},
        )
        pd.testing.assert_frame_equal(
            frame, pd.read_stata(io.BytesIO(buf.getvalue()), convert_categoricals=False)
        )
        return buf.getvalue(), "Stata observations and column labels re-serialized without document characteristics. Columns: " + ", ".join(
            frame.columns
        )
    return path.read_bytes(), "Byte-preserved source."


ADMIN_COLUMNS = [
    "hhid",
    "vlgid",
    "bq7",
    "strata",
    "cluster",
    "com_sel",
    "spill",
    "seas",
    "treat",
    "treat_maize",
    "treat_soya",
    "treat_intercrop",
]
BASELINE_COLUMNS = [
    "hhid",
    "pH",
    "EC",
    "Ca",
    "Mg",
    "K",
    "Na",
    "ExchAcidity",
    "Zn",
    "Cu",
    "Mn",
    "Fe",
    "OrgC",
    "TotalN",
    "CN",
    "BrayP",
    "Mehlich3P",
    "TotalP",
    "MehlichP",
    "ExchangeableAcicdity",
    "OlsenP",
    "CEC",
    "CHW_wealth",
    "CHW_cog",
    "CHW_noncog",
    "CHW_tech",
]


def agriculture(panel_path, baseline_path, out):
    source = panel_path
    panel = pd.read_stata(source, columns=ADMIN_COLUMNS, convert_categoricals=False)
    assert not panel.duplicated(["hhid", "seas"]).any() and len(panel) == 8628
    invariant = ["vlgid", "bq7", "strata", "cluster", "com_sel", "spill"]
    assert panel.groupby("hhid")[invariant].nunique().max().max() == 1
    admin = panel.sort_values(["hhid", "seas"]).groupby("hhid")[invariant].first()
    main = panel[panel.spill == 0]
    village = main.groupby("vlgid").treat.max().rename("assigned_village")
    first = main[main.treat == 1].groupby("vlgid").seas.min().rename("start_seas")
    admin = admin.join(village, on="vlgid").join(first, on="vlgid")
    # Twenty main households lack stored sublocation; all villages have one nonmissing value.
    assert panel.groupby("vlgid").bq7.nunique().eq(1).all()
    locations = panel.groupby("vlgid").bq7.first()
    admin["bq7"] = admin["bq7"].fillna(admin["vlgid"].map(locations))
    # Stored treat is zero at main baseline and is time-varying; never use first-row treat.
    crop = main.groupby("hhid")[["treat_maize", "treat_soya", "treat_intercrop"]].max()
    admin = admin.join(crop).reset_index()
    assert len(admin) == 1438 and admin.hhid.is_unique
    main_admin = admin[admin.spill == 0]
    assert len(main_admin) == 960 and main_admin.vlgid.nunique() == 96
    villages = main_admin.drop_duplicates("vlgid")
    assert villages.assigned_village.sum() == 48
    assert villages.start_seas.value_counts().to_dict() == {1.0: 24, 2.0: 24}
    assert main_admin.loc[
        main_admin.assigned_village == 1, crop.columns
    ].sum().to_dict() == {
        "treat_maize": 192.0,
        "treat_soya": 144.0,
        "treat_intercrop": 144.0,
    }

    admin.to_csv(
        out / "assignment.csv", index=False, lineterminator="\n", float_format="%.9g"
    )
    baseline = pd.read_stata(
        baseline_path, columns=BASELINE_COLUMNS, convert_categoricals=False
    )
    baseline.to_csv(
        out / "baseline_measurements.csv",
        index=False,
        lineterminator="\n",
        float_format="%.9g",
    )


def stata(source, target, columns=None, identity=None, drop=()):
    with pd.io.stata.StataReader(
        source, convert_categoricals=False, convert_dates=False
    ) as reader:
        labels = reader.variable_labels()
        values = reader.value_labels()
        bindings = dict(zip(labels, reader._lbllist))
        frame = reader.read(columns=columns)
    if identity:
        keys = pd.MultiIndex.from_frame(frame[["fact_code", identity]])
        frame[identity] = (pd.factorize(keys, sort=False)[0] + 1).astype("int32")
        labels[identity] = "Pseudonymous worker code, only linked within factory"
        bindings[identity] = None
    if drop:
        frame = frame.drop(columns=drop)
    frame.to_stata(
        target,
        write_index=False,
        version=118,
        time_stamp=datetime.datetime(2026, 11, 27)
        if drop
        else datetime.datetime(2020, 1, 1),
        variable_labels={
            c: labels[c] for c in frame if drop or labels[c] and len(labels[c]) <= 80
        },
        value_labels={
            c: values[bindings[c]]
            for c in frame
            if bindings[c] in values and (drop or frame[c].dtype.kind in "iuf")
        },
    )


def rebuild(task, inventory, paths, out, plan):
    """Apply the relevant projections to files indexed by original basename."""
    if task == "field_experiment_antitrust_compliance":
        files = {k: paths[v] for k, v in FILES.items()}
        files["matched_pairs"] = paths[Path(STEP3).name]
        for key in COLUMNS:
            project(None, files, key, out / (key + ".csv"))
    elif task == "learning_in_agriculture":
        agriculture(
            paths["Kenya_data_together_panel.dta"], paths["Trial_full.dta"], out
        )
    elif task == "paying_to_match":
        with pd.ExcelFile(paths["alldata.xlsx"]) as book:
            for index, sheet in enumerate(book.sheet_names):
                frame = book.parse(sheet)[TERMINAL].copy()
                frame.insert(0, "source_sheet", sheet)
                frame.to_csv(out / f"{index}.csv", index=False, lineterminator="\n")
    elif task == "gendered_learning_fertility":
        for name, drop in [
            ("endline_wife.dta", ["w_fpcard_number"]),
            ("wife_children_roster.dta", ["cld_deliverydriver", "cld_deliverwhopaid"]),
        ]:
            stata(paths[name], out / name, drop=drop)
    elif task == "failing_banks":
        for name in ["receiverships_all.dta", "receiverships_panel.dta"]:
            source = paths[name]
            with pd.io.stata.StataReader(source) as reader:
                labels = reader.variable_labels()
            frame = pd.read_stata(source, convert_categoricals=False).drop(
                columns=["simplified_cause_of_failure"]
            )
            frame.to_stata(
                out / name,
                write_index=False,
                version=118,
                time_stamp=datetime.datetime(2026, 11, 27),
                variable_labels={c: labels[c] for c in frame},
            )
    elif task == "safety_net":
        for name in plan:
            (out / name).write_bytes(release(paths[name])[0])
    elif plan:
        for item in plan:
            stata(
                paths[item["digest"]],
                out / item["name"],
                item["columns"],
                item["identity"],
            )
    elif task == "narratives_macroeconomy":
        for entry in inventory["files"]:
            name = Path(entry["path"]).name
            if name.endswith(".dta"):
                (out / name).write_bytes(
                    redact_stata_metadata(paths[name].read_bytes())[0]
                )
            else:
                frame = pd.read_csv(paths[name], sep=";")
                frame[
                    [c for c in ["NID", "link", "correct_link"] if c in frame]
                ].to_csv(out / name, index=False)
    else:
        for index, entry in enumerate(inventory["files"]):
            spec = entry.get("transformation")
            if not isinstance(spec, dict):
                continue
            source = paths[entry["source_sha256"]]
            target = out / str(index)
            if "omitted_sheets" in spec:
                omit_sheets(source, target, spec["omitted_sheets"])
            else:
                transform_experiment(source, target, spec)
