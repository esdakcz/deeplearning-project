import csv
from pathlib import Path
from rdkit import Chem
root=Path(__file__).parent; inp=root.parent/'05_selection'/'admet_top_candidates.csv'; sdf=root/'gnina_output.sdf'
expected={r['row_id'] for r in csv.DictReader(inp.open(encoding='utf-8'))}; rows=[]
for m in Chem.SDMolSupplier(str(sdf),removeHs=False):
    if not m: continue
    rows.append({'candidate_id':m.GetProp('_Name'),'affinity_kcal_mol':m.GetProp('minimizedAffinity'),'cnn_pose_score':m.GetProp('CNNscore'),'cnn_affinity':m.GetProp('CNNaffinity'),'pose_rule':'one top pose per candidate; affinity lower is better; CNN pose score higher is better'})
seen={r['candidate_id'] for r in rows}
with (root/'gnina_results.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (root/'gnina_failures.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['candidate_id','failure_reason']);w.writerows((x,'no GNINA pose in output') for x in sorted(expected-seen))
print('input',len(expected),'success',len(seen),'failed',len(expected-seen))
