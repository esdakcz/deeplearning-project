import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).parent; out=root/'figures'; out.mkdir(exist_ok=True)
counts={r[0]:int(r[1]) for r in list(csv.reader((root/'02_preprocess'/'counts.csv').open(encoding='utf-8')))[1:] if len(r)>1 and r[1].isdigit()}
labels=['Input','Ro5 pass','Scaffold reps','ADMET top','GNINA success']; vals=[sum(counts.values()),counts.get('pass',0),9,3,3]
fig,ax=plt.subplots(figsize=(7,4)); ax.bar(labels,vals,color=['#4267AC','#6E9BCB','#86B875','#D7A84B','#B85C5C']); ax.set_yscale('log'); ax.set_ylabel('Molecules (log scale)'); ax.set_title('Virtual screening funnel'); ax.tick_params(axis='x',rotation=20); fig.tight_layout(); fig.savefig(out/'screening_funnel.png',dpi=220); plt.close(fig)
adm=list(csv.DictReader((root/'05_selection'/'admet_top_candidates.csv').open(encoding='utf-8'))); fig,ax=plt.subplots(figsize=(6,3.5)); ax.bar([r['row_id'] for r in adm],[float(r['admet_priority_score']) for r in adm],color='#6E9BCB'); ax.set_xlabel('Candidate ID'); ax.set_ylabel('ADMET priority score'); ax.set_title('ADMET prioritization'); fig.tight_layout(); fig.savefig(out/'admet_priority.png',dpi=220); plt.close(fig)
gn=list(csv.DictReader((root/'03_activity'/'gnina_results.csv').open(encoding='utf-8'))); ids=[r['candidate_id'] for r in gn]; aff=[float(r['affinity_kcal_mol']) for r in gn]; pose=[float(r['cnn_pose_score']) for r in gn]
fig,ax1=plt.subplots(figsize=(6,3.5)); ax1.bar(ids,aff,color='#B85C5C'); ax1.set_xlabel('Candidate ID'); ax1.set_ylabel('Affinity (kcal/mol); lower is better'); ax2=ax1.twinx(); ax2.plot(ids,pose,'o-',color='#2F7F6F'); ax2.set_ylabel('CNN pose score; higher is better'); ax1.set_title('GNINA docking'); fig.tight_layout(); fig.savefig(out/'gnina_scores.png',dpi=220); plt.close(fig)
print('saved 3 figures')
