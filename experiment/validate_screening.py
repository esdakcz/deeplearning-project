import csv
from pathlib import Path
root=Path(__file__).parent
audit=root/'02_preprocess'/'audit.csv'; counts=root/'02_preprocess'/'counts.csv'
rep_file=root/'05_selection'/'scaffold_representatives.csv'
status={}; rep=[]
with audit.open(encoding='utf-8',newline='') as f:
    for r in csv.DictReader(f):
        status[r.get('status','')]=status.get(r.get('status',''),0)+1
        if r.get('status')=='representative': rep.append(r.get('chembl_id'))
count_rows=list(csv.reader(counts.open(encoding='utf-8')))[1:]
count_map={r[0]:int(r[1]) for r in count_rows if len(r)>=2 and r[1].isdigit()}
selected=list(csv.DictReader(rep_file.open(encoding='utf-8')))
print({'representative_count':len(selected),'representative_first3':[r['chembl_id'] for r in selected[:3]],'status_counts':status,'counts_csv':count_map,'audit_status_matches_counts':all(status.get(k,0)==v for k,v in count_map.items())})
