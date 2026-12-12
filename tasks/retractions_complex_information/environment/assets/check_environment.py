"""Check input integrity/readability; never estimate research results."""
import hashlib
import importlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(root=ROOT):
    import pandas as pd
    report = {'kind': 'environment_check', 'scientific_score': None, 'files': [], 'libraries': {}}
    for name in ['numpy', 'pandas', 'scipy', 'statsmodels', 'matplotlib', 'openpyxl', 'sklearn']:
        report['libraries'][name] = getattr(importlib.import_module(name), '__version__', 'unknown')
    tree = json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes']) == 49 and len(tree['edges']) == 48
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path = root/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], str(path)
        frame = pd.read_excel(path) if path.suffix == '.xlsx' else pd.read_csv(path, low_memory=False)
        assert frame.shape == (entry['rows'], entry['columns']), str(path)
        report['files'].append({'path': entry['path'], 'rows': len(frame), 'columns': len(frame.columns), 'sha256_ok': True})
    report['ok'] = True
    return report


if __name__ == '__main__':
    print(json.dumps(check(), ensure_ascii=False, indent=2))
