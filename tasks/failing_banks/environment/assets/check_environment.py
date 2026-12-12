"""Input integrity and readability only; no scientific grade or research estimation."""
import hashlib
import importlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def check(root=ROOT):
    import pandas as pd
    report=dict(kind='environment_check',scientific_score=None,files=[],libraries={})
    for name in ['numpy','pandas','scipy','statsmodels','sklearn','openpyxl','xlrd']:
        report['libraries'][name]=getattr(importlib.import_module(name),'__version__','unknown')
    tree=json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes'])==46 and len(tree['edges'])==45
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path=root/entry['path'];item=dict(path=entry['path'])
        assert hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256'], str(path)
        item['sha256_ok']=True
        if path.suffix=='.dta':
            with pd.io.stata.StataReader(path,convert_categoricals=False) as reader:
                labels=reader.variable_labels()
                count=reader.nobs if hasattr(reader,'nobs') else reader._nobs
                assert (count,len(labels))==(entry['rows'],entry['columns'])
                assert 'simplified_cause_of_failure' not in labels
                reader.read(nrows=1)
                item.update(rows=count,columns=len(labels))
        elif path.suffix.lower() in {'.xls','.xlsx'}:
            with pd.ExcelFile(path) as workbook:
                item['sheets']=workbook.sheet_names
                assert item['sheets']
                workbook.parse(item['sheets'][0],nrows=2)
        elif path.suffix=='.csv':
            # Upstream CSV files may include descriptive rows above the actual data.
            assert path.read_bytes().strip()
            item['header_preview']=path.read_text(encoding='utf-8-sig',errors='replace').splitlines()[0][:200]
        report['files'].append(item)
    report['ok']=True
    return report


if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
