"""Check public input integrity and dimensions without estimating research results."""
import csv
import hashlib
import importlib
import io
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def check(root=ROOT):
    tree=json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes'])==70 and len(tree['edges'])==69
    report=dict(kind='environment_check',scientific_score=None,files=[],libraries={})
    for name in ['numpy','pandas','scipy','statsmodels','sklearn','matplotlib']:
        report['libraries'][name]=getattr(importlib.import_module(name),'__version__','unknown')
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path=root/entry['path'];data=path.read_bytes()
        assert len(data)==entry['bytes'] and hashlib.sha256(data).hexdigest()==entry['sha256']
        if path.suffix=='.dta':
            frame=importlib.import_module('pandas').read_stata(path,convert_categoricals=False)
            rows,columns=frame.shape
        else:
            table=list(csv.reader(io.StringIO(data.decode(entry['encoding'])),delimiter='\t' if path.suffix=='.tsv' else ','))
            rows,columns=len(table)-1,len(table[0]);assert all(len(r)==columns for r in table)
        assert (rows,columns)==(entry['rows'],entry['columns'])
        report['files'].append(dict(path=entry['path'],sha256_ok=True,rows=rows,columns=columns))
    report['ok']=True
    return report

if __name__=='__main__': print(json.dumps(check(),ensure_ascii=False,indent=2))
