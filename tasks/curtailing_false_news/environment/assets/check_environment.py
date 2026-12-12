"""Check only integrity and parsing; does not estimate economics results."""
import csv
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def check(root=ROOT):
    tree = json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes']) == 25 and len(tree['edges']) == 23
    report = {'kind': 'environment_check', 'scientific_score': None, 'files': []}
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path = root/entry['path']
        assert path.stat().st_size == entry['bytes']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256']
        if path.suffix == '.csv':
            with path.open(encoding='utf-8-sig', newline='') as f:
                rows = list(csv.reader(f, delimiter=';'))
            assert len(rows)-1 == entry['rows_including_description']
            assert all(len(r) == entry['columns'] for r in rows)
        elif path.suffix == '.qsf':
            assert 'SurveyElements' in json.loads(path.read_text())
        elif path.suffix == '.pdf':
            assert path.read_bytes().startswith(b'%PDF-')
        report['files'].append({'file': entry['path'], 'sha256_ok': True})
    report['ok'] = True
    return report

if __name__ == '__main__':
    print(json.dumps(check(), ensure_ascii=False, indent=2))
