"""Check input hashes and readable metadata; no scientific estimates or scoring."""
import hashlib
import importlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(root=ROOT):
    import pandas as pd
    import openpyxl
    report = {'kind':'environment_check','scientific_score':None,'files':[],'libraries':{}}
    for name in ['numpy','pandas','scipy','statsmodels','sklearn','openpyxl']:
        report['libraries'][name] = getattr(importlib.import_module(name),'__version__','unknown')
    tree = json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes']) == 45 and len(tree['edges']) == 44
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path = root/entry['path']
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for block in iter(lambda:stream.read(1024*1024), b''): digest.update(block)
        assert digest.hexdigest() == entry['sha256'], str(path)
        row = {'path':entry['path'],'sha256_ok':True}
        if path.suffix == '.dta':
            with pd.io.stata.StataReader(path,convert_categoricals=False) as reader:
                labels = reader.variable_labels()
                row.update(rows=reader._nobs, columns=len(labels))
            assert (row['rows'],row['columns']) == (entry['rows'],entry['columns'])
            sample = pd.read_stata(path,columns=[entry['key']],convert_categoricals=False)
            assert len(sample) == entry['rows'] and sample[entry['key']].nunique() == entry['unique_nonmissing_keys']
        elif path.suffix == '.xlsx':
            wb = openpyxl.load_workbook(path,read_only=True,data_only=True)
            assert wb.sheetnames == entry['sheets']; wb.close()
            row['sheets'] = len(entry['sheets'])
        elif path.suffix == '.csv':
            frame = pd.read_csv(path)
            assert len(frame) == entry['rows'] and list(frame.columns) == entry['columns']
            assert frame.hhid.is_unique
            row['rows'] = len(frame)
        report['files'].append(row)
    report['ok'] = True
    return report


if __name__ == '__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
