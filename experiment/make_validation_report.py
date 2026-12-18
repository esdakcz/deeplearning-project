import csv
from pathlib import Path
root=Path(__file__).parent
pre=root/'02_preprocess'; sel=root/'05_selection'; act=root/'03_activity'
counts={r[0]:int(r[1]) for r in list(csv.reader((pre/'counts.csv').open(encoding='utf-8')))[1:] if len(r)>1 and r[1].isdigit()}
rep=list(csv.DictReader((sel/'scaffold_representatives.csv').open(encoding='utf-8')))
adm=list(csv.DictReader((sel/'admet_top_candidates.csv').open(encoding='utf-8')))
gn=list(csv.DictReader((act/'gnina_results.csv').open(encoding='utf-8')))
gf=list(csv.DictReader((act/'gnina_failures.csv').open(encoding='utf-8')))
lines=['# Screening validation report','', '| 단계 | 파일 | 수 | 상태 |','|---|---|---:|---|',f'| Ro5 pass | `02_preprocess/counts.csv` | {counts.get("pass",0):,} | recorded |',f'| Ro5 fail | `02_preprocess/counts.csv` | {counts.get("ro5_fail",0):,} | recorded |',f'| Scaffold representatives | `05_selection/scaffold_representatives.csv` | {len(rep)} | IDs present |',f'| ADMET top | `05_selection/admet_top_candidates.csv` | {len(adm)} | IDs present |',f'| GNINA success | `03_activity/gnina_results.csv` | {len(gn)} | {"PASS" if len(gn)==len(adm) else "CHECK"} |',f'| GNINA failure | `03_activity/gnina_failures.csv` | {len(gf)} | {"PASS" if len(gn)+len(gf)==len(adm) else "CHECK"} |','', '## Representative IDs','', ', '.join(r['chembl_id'] for r in rep), '', '## ADMET IDs','', ', '.join(r['row_id'] for r in adm), '', '## GNINA','', '| ID | affinity | CNN pose score | CNN affinity |','|---|---:|---:|---:|']
lines += [f"| {r['candidate_id']} | {r['affinity_kcal_mol']} | {r['cnn_pose_score']} | {r['cnn_affinity']} |" for r in gn]
(root/'validation_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(root/'validation_report.md')
