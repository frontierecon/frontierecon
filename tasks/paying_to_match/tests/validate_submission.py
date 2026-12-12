"""Check submission structure and file references only; this is not a research grader."""
import argparse,json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PROVIDED_METADATA={'EXPERIMENT_PROTOCOL.txt','DATA_GUIDE.txt','design_metadata.json','data_inventory.json','node_types.json','DATA_LICENSE.txt','blank_tree.json','answer_template.json'}

def validate(answer_path, root=ROOT):
    errors=[]
    expected=json.loads((ROOT / 'blank_tree.json').read_text(encoding='utf-8'))
    try:
        answer=json.loads(answer_path.read_text(encoding='utf-8'))
    except (OSError,ValueError) as exc:
        return {'valid':False,'scope':'format_only','errors':[str(exc)]}
    if not isinstance(answer,dict):
        return {'valid':False,'scope':'format_only','errors':['Answer must be a JSON object.']}
    lookup={n['id']:n['type'] for n in expected['nodes']}
    nodes=answer.get('nodes',[])
    if not isinstance(nodes,list):nodes=[];errors.append('nodes must be a list.')
    ids=[n.get('id') for n in nodes if isinstance(n,dict)]
    if len(ids)!=len(set(str(i) for i in ids)):errors.append('Duplicate node IDs.')
    if set(str(i) for i in ids)!=set(lookup):errors.append('Node ID set must match blank_tree.json.')
    if answer.get('edges')!=expected['edges']:errors.append('Edges and their saved order must match blank_tree.json.')
    complete=limited=0
    for n in nodes:
        if not isinstance(n,dict):errors.append('Each node must be an object.');continue
        k=n.get('id')
        if k not in lookup:continue
        if n.get('type')!=lookup[k]:errors.append(f'{k}: incorrect type.')
        for field in ['title','content']:
            if not isinstance(n.get(field),str) or not n[field].strip():errors.append(f'{k}: {field} is empty or not text.')
        if n.get('status')=='complete':complete+=1
        elif n.get('status')=='limited':limited+=1
        else:errors.append(f'{k}: status must be complete or limited.')
        uses=n.get('uses_nodes')
        if not isinstance(uses,list) or any(not isinstance(i,str) or i not in lookup or i==k for i in uses):
            errors.append(f'{k}: uses_nodes must contain other valid node IDs.')
        evidence=n.get('evidence')
        if not isinstance(evidence,list):errors.append(f'{k}: evidence must be a list.');continue
        result_ref=False
        for e in evidence:
            if not isinstance(e,dict) or not isinstance(e.get('path'),str) or not isinstance(e.get('locator'),str) or not e['locator'].strip():
                errors.append(f'{k}: evidence entries require path and nonempty locator strings.');continue
            relative=e['path'];target=(root/relative).resolve()
            allowed_root=any(target.is_relative_to((root/d).resolve()) for d in ['submission','work','data'])
            if Path(relative).is_absolute() or '..' in Path(relative).parts or not target.is_relative_to(root.resolve()) or (not allowed_root and relative not in PROVIDED_METADATA):
                errors.append(f'{k}: evidence path must stay inside the task directory.');continue
            if not target.is_file():errors.append(f'{k}: evidence file does not exist: {relative}')
            if target.is_relative_to((root/'submission/results').resolve()):result_ref=True
        if n.get('type')=='ANALYSIS' and n.get('status')=='complete' and not result_ref:
            errors.append(f'{k}: a completed ANALYSIS needs a reference to a result file.')
    for p in ['submission/REPRODUCE.txt','submission/code','submission/results']:
        target=root/p
        if not target.exists():errors.append(f'Missing required submission path: {p}')
    return {'valid':not errors,'scope':'format_only','nodes':len(nodes),'complete':complete,'limited':limited,'errors':errors,'note':'Passing does not validate numerical results, evidence strength, reproducibility, or scientific correctness.'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--answer',default='submission/answer.json')
    args=parser.parse_args()
    result=validate(ROOT/args.answer)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result['valid'] else 1)
