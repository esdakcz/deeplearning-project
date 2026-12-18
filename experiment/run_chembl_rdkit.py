"""Stream ChEMBL SMILES and create reproducible Ro5/scaffold audit tables."""
import csv, io, json, sys, zipfile
from collections import Counter, defaultdict
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, Lipinski
from rdkit.Chem.Scaffolds import MurckoScaffold

ROOT = Path(__file__).resolve().parent
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parents[2] / "chembl_37_id_smiles.zip"
OUT = ROOT / "02_preprocess"
OUT.mkdir(exist_ok=True)
audit_path = OUT / "audit.csv"
counts_path = OUT / "counts.csv"
scaffold_path = OUT / "scaffold_summary.csv"

def ro5(mol):
    values = {
        "mw": Descriptors.MolWt(mol), "logp": Crippen.MolLogP(mol),
        "hbd": Lipinski.NumHDonors(mol), "hba": Lipinski.NumHAcceptors(mol),
    }
    violations = sum([values["mw"] > 500, values["logp"] > 5, values["hbd"] > 5, values["hba"] > 10])
    return values, violations

counts = Counter(); scaffolds = defaultdict(lambda: {"count": 0, "examples": []})
with zipfile.ZipFile(SOURCE) as zf, zf.open("chembl_37_id_smiles.txt") as raw, audit_path.open("w", newline="", encoding="utf-8") as out:
    reader = csv.reader(io.TextIOWrapper(raw, encoding="utf-8"), delimiter="\t")
    writer = csv.DictWriter(out, fieldnames=["chembl_id", "smiles", "status", "ro5_violations", "mw", "logp", "hbd", "hba", "scaffold_smiles", "reason"])
    writer.writeheader()
    header = next(reader, None)
    for row in reader:
        if len(row) < 2: continue
        chembl_id, smiles = row[0].strip(), row[1].strip()
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            counts["invalid_smiles"] += 1
            writer.writerow({"chembl_id": chembl_id, "smiles": smiles, "status": "invalid_smiles", "reason": "RDKit parse failed"})
            continue
        vals, violations = ro5(mol)
        scaffold = "[RO5_FAIL_NOT_GROUPED]"
        if violations == 0:
            scaffold = MurckoScaffold.MurckoScaffoldSmiles(mol=mol)
        reason = "pass" if violations == 0 else f"{violations}_ro5_violation(s)"
        status = "pass" if violations == 0 else "ro5_fail"
        counts[status] += 1
        if not scaffold: scaffold = "[NO_SCAFFOLD]"
        scaffolds[scaffold]["count"] += 1
        if len(scaffolds[scaffold]["examples"]) < 3: scaffolds[scaffold]["examples"].append(chembl_id)
        writer.writerow({"chembl_id": chembl_id, "smiles": smiles, "status": status, "ro5_violations": violations, **{k: round(v, 6) for k,v in vals.items()}, "scaffold_smiles": scaffold, "reason": reason})

with counts_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["status", "count"]); w.writerows(sorted(counts.items()))
with scaffold_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["scaffold_smiles", "count", "example_chembl_ids"])
    for scaffold, d in sorted(scaffolds.items(), key=lambda x: (-x[1]["count"], x[0])):
        w.writerow([scaffold, d["count"], ";".join(d["examples"])])
meta = {"source": str(SOURCE), "header": header, "counts": counts, "ro5": {"mw": ">500", "logp": ">5", "hbd": ">5", "hba": ">10"}}
(OUT / "run_metadata.json").write_text(json.dumps(meta, indent=2, default=int), encoding="utf-8")
print(json.dumps({"source": str(SOURCE), "counts": counts, "scaffolds": len(scaffolds)}, default=int))
