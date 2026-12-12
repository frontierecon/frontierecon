"""Check public input integrity and readability; no research estimates or scores."""
import hashlib
import importlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def check(root=ROOT):
    import pandas as pd
    tree=json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes'])==46 and len(tree['edges'])==45
    report=dict(kind='environment_check',scientific_score=None,files=[],libraries={})
    for name in ['numpy','pandas','scipy','statsmodels','sklearn','matplotlib','openpyxl']:
        report['libraries'][name]=getattr(importlib.import_module(name),'__version__','unknown')
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        p=root/entry['path'];data=p.read_bytes()
        assert len(data)==entry['bytes'] and hashlib.sha256(data).hexdigest()==entry['sha256']
        frame=pd.read_stata(p,convert_categoricals=False) if p.suffix=='.dta' else pd.read_excel(p)
        assert frame.shape==(entry['rows'],entry['columns'])
        report['files'].append(dict(path=entry['path'],sha256_ok=True,rows=len(frame),columns=len(frame.columns)))
    report['ok']=True
    return report

if __name__=='__main__':print(json.dumps(check(),ensure_ascii=False,indent=2))
