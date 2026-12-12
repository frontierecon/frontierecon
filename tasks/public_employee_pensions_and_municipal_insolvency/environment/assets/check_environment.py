"""Verify input bytes and file readability; no research estimation or score."""
import hashlib
import importlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(root=ROOT):
    import openpyxl
    import xlrd
    from pypdf import PdfReader

    report = {'kind': 'environment_check', 'scientific_score': None, 'files': [], 'libraries': {}}
    for name in ['numpy', 'pandas', 'scipy', 'statsmodels', 'openpyxl', 'xlrd', 'numba', 'pypdf']:
        report['libraries'][name] = getattr(importlib.import_module(name), '__version__', 'unknown')
    tree = json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes']) == 52 and len(tree['edges']) == 51
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path = root/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], str(path)
        item = {'file': entry['path'], 'sha256_ok': True}
        if path.suffix.lower() == '.xlsx':
            workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
            sheets = [{'name': sheet.title, 'rows_including_header': sheet.max_row,
                       'columns': sheet.max_column} for sheet in workbook]
            assert sheets == entry['sheets'], str(path)
            for sheet in workbook:
                next(sheet.iter_rows(min_row=1, max_row=1, values_only=True), None)
            workbook.close()
            item['sheets'] = sheets
        elif path.suffix.lower() == '.xls':
            workbook = xlrd.open_workbook(path, on_demand=True)
            item['sheets'] = workbook.sheet_names()
            workbook.release_resources()
        elif path.suffix.lower() == '.pdf':
            item['pages'] = len(PdfReader(path).pages)
            assert item['pages'] > 0
        else:
            with path.open('rb') as stream:
                assert stream.read(1), str(path)
        report['files'].append(item)
    report['ok'] = True
    return report


if __name__ == '__main__':
    print(json.dumps(check(), ensure_ascii=False, indent=2))
