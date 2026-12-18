import csv
from pathlib import Path
p=Path(__file__).parent/'04_property_admet'/'admet_predictions.csv'; out=Path(__file__).parent/'05_selection'/'admet_top_candidates.csv'
rows=list(csv.DictReader(p.open(encoding='utf-8')))
def f(r,k):
    try:return float(r[k])
    except:return 0.0
# Transparent screening score: higher predicted aqueous solubility, HIA and bioavailability;
# penalize AMES, ClinTox, DILI and hERG probabilities. This is prioritization, not efficacy.
for r in rows:
    r['admet_priority_score']=round((f(r,'Solubility_AqSolDB')+f(r,'HIA_Hou')+f(r,'Bioavailability_Ma'))/3-(f(r,'AMES')+f(r,'ClinTox')+f(r,'DILI')+f(r,'hERG'))/4,6)
rows.sort(key=lambda r:-f(r,'admet_priority_score'))
fields=['row_id','original_smiles','canonical_smiles','molecular_weight','logP','Solubility_AqSolDB','HIA_Hou','Bioavailability_Ma','AMES','ClinTox','DILI','hERG','admet_priority_score']
with out.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:r.get(k,'') for k in fields} for r in rows[:3])
print('selected',len(rows[:3]))
