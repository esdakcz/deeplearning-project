import csv
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
src=Path(__file__).parent.parent/'05_selection'/'admet_top_candidates.csv'
out=Path(__file__).parent/'candidate_ligands.sdf'
w=Chem.SDWriter(str(out))
for r in csv.DictReader(src.open(encoding='utf-8')):
    m=Chem.AddHs(Chem.MolFromSmiles(r['canonical_smiles']))
    m.SetProp('_Name',r['row_id'])
    AllChem.EmbedMolecule(m,randomSeed=13)
    AllChem.MMFFOptimizeMolecule(m)
    w.write(Chem.RemoveHs(m))
w.close()
print(out)
