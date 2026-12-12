"""Verify raw input integrity/readability; never calculate research results."""
import hashlib
import importlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def check(root=ROOT):
    import pandas as pd
    report={'kind':'environment_check','scientific_score':None,'files':[],
            'libraries':{name:getattr(importlib.import_module(name),'__version__','unknown')
                         for name in ['numpy','pandas','scipy','statsmodels','sklearn','pyreadstat']}}
    tree=json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes'])==54 and len(tree['edges'])==53
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path=root/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256'],str(path)
        if path.suffix=='.dta':frame=pd.read_stata(path,convert_categoricals=False)
        else:frame=pd.read_csv(path)
        assert frame.shape==(entry['rows'],entry['columns'])
        report['files'].append(dict(file=entry['path'],rows=len(frame),columns=len(frame.columns),sha256_ok=True))
    report['metadata']=[]
    for entry in json.loads((root/'data_inventory.json').read_text()).get('metadata_files',[]):
        assert hashlib.sha256((root/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
        report['metadata'].append(entry['path'])
    report['ok']=True
    return report
if __name__=='__main__':print(json.dumps(check(),ensure_ascii=False,indent=2))
