"""Check input hashes, dimensions and readability; never compute research results."""
import csv
import hashlib
import importlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def check(root=ROOT):
    import pandas as pd
    report=dict(kind='environment_check',scientific_score=None,files=[],libraries={})
    for name in ['numpy','pandas','scipy','statsmodels','pyreadstat']:
        report['libraries'][name]=getattr(importlib.import_module(name),'__version__','unknown')
    tree=json.loads((root/'blank_tree.json').read_text());assert len(tree['nodes'])==59 and len(tree['edges'])==58
    for e in json.loads((root/'data_inventory.json').read_text())['files']:
        p=root/e['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==e['sha256']
        if p.suffix=='.dta':
            d=pd.read_stata(p,convert_categoricals=False);shape=d.shape
        else:
            with p.open(newline='') as f:rows=[r for r in csv.reader(f,delimiter='\t' if p.suffix=='.txt' else ',') if any(x.strip() for x in r)]
            assert all(len(r)==len(rows[0]) for r in rows);shape=(len(rows)-1,len(rows[0]))
        assert shape==(e['rows'],e['columns']),(p,shape)
        report['files'].append(dict(path=e['path'],sha256_ok=True,rows=shape[0],columns=shape[1]))
    report['ok']=True;return report

if __name__=='__main__':print(json.dumps(check(),ensure_ascii=False,indent=2))
