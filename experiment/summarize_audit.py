import csv
from collections import Counter, defaultdict
from pathlib import Path
p=Path(__file__).parent/'02_preprocess'/'audit.csv'
counts=Counter(); groups=Counter(); examples=defaultdict(list)
with p.open(encoding='utf-8', newline='') as f:
    for r in csv.DictReader(f):
        counts[r['status']]+=1
        if r['status']=='pass':
            s=r['scaffold_smiles']; groups[s]+=1
            if len(examples[s])<3: examples[s].append(r['chembl_id'])
with (p.parent/'counts.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['status','count']); w.writerows(sorted(counts.items()))
with (p.parent/'scaffold_summary.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['scaffold_smiles','count','example_chembl_ids'])
    for s,n in sorted(groups.items(),key=lambda x:(-x[1],x[0])): w.writerow([s,n,';'.join(examples[s])])
print(dict(counts), 'scaffolds',len(groups))
