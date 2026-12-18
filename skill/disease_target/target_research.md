# 제2형 당뇨병(T2DM) 질병–타겟 조사

## 조사 범위와 재현 정보

- 조사일: 2026-11-23 (Asia/Seoul)
- 질병: 제2형 당뇨병(Type 2 diabetes mellitus, T2DM)
- 조사 범위: Open Targets의 target–disease 연관성, NCI 약물 작용기전, UniProtKB reviewed human entry, RCSB PDB 구조, ChEMBL target/활성·화합물 표시
- 후보: DPP4와 PPARG
- 주의: ChEMBL의 “associated compounds” 수와 “bioactivities/활성 데이터” 표시는 서로 다른 지표이므로 분리하여 기록했다.

## 최종 요약표

| 질병·하위유형 | 단백질·역할 | 조절 방향 | 근거 URL | 구조 ID |
|---|---|---|---|---|
| T2DM | DPP4 (dipeptidyl peptidase 4): GLP-1/GIP를 분해하는 세린 프로테아제·CD26 | 억제 | [Open Targets DPP4 연관성](https://platform.opentargets.org/target/ENSG00000197635/associations), [UniProt P27487](https://www.uniprot.org/uniprot/P27487), [NCI gemigliptin](https://www.cancer.gov/publications/dictionaries/cancer-drug/def/gemigliptin), [ChEMBL CHEMBL284](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL284) | [1J2E](https://www.rcsb.org/structure/1J2E), [3D4L](https://www.rcsb.org/structure/3D4L), [2I03](https://www.rcsb.org/structure/2I03) |
| T2DM | PPARG (peroxisome proliferator-activated receptor gamma): 지질대사·포도당 항상성·adipocyte differentiation을 조절하는 ligand-activated transcription factor | 활성화(당뇨 치료 맥락); 억제는 다른 질환 맥락 | [Open Targets PPARG 연관성](https://platform.opentargets.org/target/ENSG00000132170/associations), [UniProt P37231](https://www.uniprot.org/uniprot/P37231), [NCI pioglitazone](https://www.cancer.gov/publications/dictionaries/cancer-drug/def/pioglitazone-hydrochloride), [ChEMBL CHEMBL235](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL235) | [2ZK6](https://www.rcsb.org/structure/2ZK6), [8B92](https://www.rcsb.org/structure/8B92) |

## 후보 1: DPP4

### 식별자

- 단백질명: Dipeptidyl peptidase 4
- 유전자명: **DPP4** (ADCP2, CD26)
- UniProt accession: **P27487**, reviewed Swiss-Prot, Homo sapiens
- Open Targets Ensembl target: **ENSG00000197635**
- ChEMBL target: **CHEMBL284**, single protein, Homo sapiens

### 기능과 T2DM 연관성

UniProt은 DPP4를 EC 3.4.14.5의 dipeptidyl peptidase 4로 기록하고, CD26 세포표면 glycoprotein receptor 기능도 함께 주석한다. DPP4가 incretin인 GLP-1과 GIP의 불활성화에 관여한다는 약리학적 연결은 NCI의 gemigliptin 설명에서 직접 확인된다. NCI는 DPP-4 억제가 GLP-1과 GIP의 분해를 막는다고 설명한다.

Open Targets의 DPP4 association 페이지에는 `type 2 diabetes mellitus`가 연관 질환으로 표시된다. 따라서 질병 연관성, 사람 단백질 근거, 조절 방향(억제)이 모두 비교적 직접적이다.

### 구조

- **1J2E**: human DPP IV crystal structure
- **3D4L**: human DPP4/CD26–inhibitor crystal structure
- **2I03**: human DPP4–alkynyl cyanopyrrolidine inhibitor crystal structure

RCSB 페이지에서 각 구조가 UniProt P27487 및 인간 DPP4에 연결됨을 확인했다. 따라서 저분자 결합 포켓을 구조적으로 확인할 수 있다.

### ChEMBL 확인

ChEMBL CHEMBL284 페이지는 DPP4, Homo sapiens, single protein 및 UniProt P27487 연결을 표시한다. 같은 페이지에는 **associated compounds 5,752**가 표시되지만, 페이지의 **Associated Bioactivities와 Associated Assays는 “No data available”**로 표시된다. 이 둘을 합쳐 “활성 데이터 5,752건”이라고 해석하면 안 된다. 이번 조사에서는 DPP4의 정확한 CHEMBL284 타겟 페이지에서 정량 활성 데이터 건수를 확인하지 못했으므로 **활성 데이터 수: 확인되지 않음**으로 기록한다.

## 후보 2: PPARG

### 식별자

- 단백질명: Peroxisome proliferator-activated receptor gamma (PPAR-gamma)
- 유전자명: **PPARG** (NR1C3)
- UniProt accession: **P37231**, reviewed Swiss-Prot, Homo sapiens
- Open Targets Ensembl target: **ENSG00000132170**
- ChEMBL target: **CHEMBL235**, single protein, Homo sapiens

### 기능과 T2DM 연관성

UniProt은 PPARG를 retinoic acid receptor와 obligate heterodimer를 이루는 ligand-activated transcription factor로 설명하고, adipocyte differentiation, lipid metabolism, glucose homeostasis 및 fatty-acid beta-oxidation 조절 역할을 명시한다.

NCI는 pioglitazone이 PPAR-gamma를 활성화하고 insulin-responsive gene transcription을 조절하며 adipocyte differentiation을 자극한다고 설명한다. 따라서 T2DM 치료 맥락에서 기본 조절 방향은 **agonism/활성화**이다. 다만 PPARG 억제 또는 inverse agonism은 암 등 다른 맥락에서 사용될 수 있으므로, 이번 질병 목적에서는 활성화로 한정한다.

Open Targets의 PPARG association 페이지는 질병 연관성 확인의 공식 진입점으로 기록했다. 질병 점수와 개별 evidence 행은 플랫폼 버전·질의 시점에 따라 바뀔 수 있으므로, 보고서 재현 시 해당 URL에서 현재 association 행과 score를 다시 확인해야 한다.

### 구조

- **2ZK6**: human PPARG ligand-binding domain complex structure
- **8B92**: PPARG and NCOR2 with an inverse agonist

RCSB는 두 구조를 UniProt P37231/PPARG에 연결한다. 8B92는 inverse agonist 복합체이므로 ligand-dependent 조절 포켓의 구조적 근거로 유용하다.

### ChEMBL 확인

ChEMBL CHEMBL235는 `Peroxisome proliferator-activated receptor gamma`, P37231, single protein, Homo sapiens로 표시된다. ChEMBL 검색 결과에는 이 타겟과 연결된 **8,342** 항목이 표시되며, ChEMBL의 타겟별 bioactivity/assay 표에서 저분자 결합·활성 탐색이 가능한 타겟임을 확인했다. 단, 해당 수치는 ChEMBL 화면의 관련 항목 수이며, 모든 항목이 동일한 실험 endpoint나 동일한 품질의 potency 값이라는 뜻은 아니다. 최종 가상 스크리닝 전에는 activity type, relation, units, assay confidence, target confidence 및 중복을 별도로 필터링해야 한다.

## 공식 근거 목록

1. Open Targets DPP4: https://platform.opentargets.org/target/ENSG00000197635/associations
2. Open Targets PPARG: https://platform.opentargets.org/target/ENSG00000132170/associations
3. UniProt DPP4 P27487: https://www.uniprot.org/uniprot/P27487
4. UniProt PPARG P37231: https://www.uniprot.org/uniprot/P37231
5. NCI gemigliptin: https://www.cancer.gov/publications/dictionaries/cancer-drug/def/gemigliptin
6. NCI pioglitazone: https://www.cancer.gov/publications/dictionaries/cancer-drug/def/pioglitazone-hydrochloride
7. NCI PPAR-gamma pathway: https://www.cancer.gov/publications/dictionaries/cancer-terms/def/ppar-gamma-pathway
8. RCSB DPP4 1J2E: https://www.rcsb.org/structure/1J2E
9. RCSB DPP4 3D4L: https://www.rcsb.org/structure/3D4L
10. RCSB DPP4 2I03: https://www.rcsb.org/structure/2I03
11. RCSB PPARG 2ZK6: https://www.rcsb.org/structure/2ZK6
12. RCSB PPARG 8B92: https://www.rcsb.org/structure/8B92
13. ChEMBL DPP4 CHEMBL284: https://www.ebi.ac.uk/chembl/explore/target/CHEMBL284
14. ChEMBL PPARG CHEMBL235: https://www.ebi.ac.uk/chembl/explore/target/CHEMBL235

## 조사 한계

- Open Targets GraphQL API는 이번 환경에서 TLS 연결 오류가 발생하여, 공개 웹 플랫폼의 target association 페이지를 근거 URL로 사용했다. 따라서 이 문서에는 API 응답의 고정 score/증거 행을 임의로 기입하지 않았다.
- NCI는 T2DM 치료 가이드가 아니라 약물 작용기전 확인용으로 사용했다.
- ChEMBL 화면의 집계값은 릴리스와 웹 인덱스 시점에 따라 달라질 수 있다. 본 문서의 수치는 조사일에 웹 페이지에서 확인한 표시값이며, 재현 시 동일 페이지와 ChEMBL API의 `activity` endpoint에서 재확인해야 한다.
