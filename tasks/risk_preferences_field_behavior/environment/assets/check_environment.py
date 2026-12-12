"""Check public input integrity and readability; no research estimation."""
import csv
import hashlib
import importlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(root=ROOT):
    tree = json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes']) == 71 and len(tree['edges']) == 70
    dictionary = json.loads((root/'variable_dictionary.json').read_text())
    report = {'kind': 'environment_check', 'scientific_score': None, 'files': [], 'libraries': {}}
    for name in ['numpy', 'pandas', 'scipy', 'statsmodels', 'sklearn', 'matplotlib']:
        report['libraries'][name] = getattr(importlib.import_module(name), '__version__', 'unknown')
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path = root/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256']
        with path.open(newline='') as handle:
            reader = csv.DictReader(handle)
            rows = list(reader)
            assert len(rows) == entry['rows'] and len(reader.fieldnames) == entry['columns']
            assert reader.fieldnames == [c['column'] for c in dictionary['columns']]
        report['files'].append({'path': entry['path'], 'sha256_ok': True, 'rows': len(rows), 'columns': len(reader.fieldnames)})
    report['ok'] = True
    return report


if __name__ == '__main__':
    print(json.dumps(check(), ensure_ascii=False, indent=2))
