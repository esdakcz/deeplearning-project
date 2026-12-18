import csv
from pathlib import Path
root=Path(__file__).parent/'02_preprocess'
top=[]
with (root/'scaffold_summary.csv').open(encoding='utf-8',newline='') as f:
    for i,r in enumerate(csv.DictReader(f)):
        if r['scaffold_smiles']=='[NO_SCAFFOLD]': continue
        if len(top)>=9: break
        top.extend((r['scaffold_smiles'],x) for x in r['example_chembl_ids'].split(';') if x)
ids={x[1] for x in top}; found={}
with (root/'audit.csv').open(encoding='utf-8',newline='') as f:
    for r in csv.DictReader(f):
        if r.get('chembl_id') in ids and r.get('status')=='pass': found[r['chembl_id']]=r
out=Path(__file__).parent/'05_selection'/'scaffold_representatives.csv'; out.parent.mkdir(exist_ok=True)
fields=['chembl_id','smiles','scaffold_smiles','mw','logp','hbd','hba','ro5_violations','selection_rule','exclusion_reason']
with out.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
    for scaffold,cid in top:
        r=found.get(cid)
        if r: w.writerow({k:r.get(k,'') for k in fields if k not in ('selection_rule','exclusion_reason')} | {'selection_rule':'top 3 scaffold groups; first representative IDs','exclusion_reason':''})
print('selected',len(found),'from_scaffolds',len(set(s for s,_ in top)))
