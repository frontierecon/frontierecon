"""Inspect input integrity and software availability; no effect estimation or grading."""
import hashlib,importlib,json,warnings
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def check(root=ROOT):
    import pandas as pd
    report={'kind':'environment_check','scientific_score':None,'files':[],'libraries':{}}
    for name in ['numpy','pandas','scipy','statsmodels','sklearn','matplotlib','pyreadstat','networkx']:
        module=importlib.import_module(name)
        report['libraries'][name]=getattr(module,'__version__','unknown')
    tree=json.loads((root/'blank_tree.json').read_text(encoding='utf-8'))
    assert len(tree['nodes'])==117 and len(tree['edges'])==116
    for entry in json.loads((root/'data_inventory.json').read_text(encoding='utf-8'))['files']:
        p=root/entry['path']
        assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'],str(p)
        with warnings.catch_warnings(record=True) as notes:
            with pd.io.stata.StataReader(p,convert_categoricals=False) as reader:
                labels=reader.variable_labels()
                item={'file':entry['path'],'rows':reader._nobs,'columns':len(labels),'sha256_ok':True}
        for key in ['rows','columns']:
            if key in entry:assert item[key]==entry[key],(p,key)
        item['metadata_warnings']=list({str(n.message) for n in notes})
        report['files'].append(item)
    report['ok']=True
    return report

if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
