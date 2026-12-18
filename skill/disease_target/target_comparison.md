# T2DM 후보 타겟 비교 및 최종 추천

## 비교표

| 기준 | DPP4 | PPARG |
|---|---|---|
| 질병 연관성 | Open Targets에 T2DM 연관 질환이 직접 표시됨. incretin 분해와 DPP-4 억제의 약리 연결도 NCI에서 확인 | UniProt이 glucose homeostasis를 명시하고, NCI가 pioglitazone의 PPAR-gamma 활성화와 insulin-responsive gene 조절을 설명 |
| 작용기전 | DPP4 억제 → GLP-1/GIP 분해 감소 → incretin 신호 유지; 방향이 명확 | PPARG 활성화 → 전사 조절·지질/포도당 대사 조절; 방향은 명확하지만 부작용·조직 맥락 고려 필요 |
| ChEMBL 표시에 따른 데이터 | CHEMBL284, associated compounds 5,752. 그러나 target page의 Associated Bioactivities/Assays는 No data available로 표시되어 정량 활성 데이터 수는 확인되지 않음 | CHEMBL235, single protein; 관련 항목 8,342가 표시되고 bioactivity/assay 탐색 기반이 확인됨. 단, 집계값은 potency 품질·endpoint 동질성을 보장하지 않음 |
| 저분자 탐색 적합성 | 구조화된 효소 결합 포켓과 다수의 inhibitor-bound PDB가 강점. ChEMBL exact target activity 표시는 재검증 필요 | ligand-binding domain과 agonist/inverse-agonist 구조가 있고, ChEMBL 저분자 활성 데이터가 풍부하게 표시됨 |
| 3D 구조 | 1J2E, 3D4L, 2I03 등 확인 | 2ZK6, 8B92 등 확인 |
| 최종 판단 | T2DM 치료 기전의 직접성은 가장 높음 | 저분자 데이터·구조·활성화 방향을 함께 활용한 탐색에는 더 안정적인 출발점 |

## 최종 추천

이번 프로젝트의 다음 단계가 **저분자 가상 스크리닝**이라면 최종 추천 타겟은 **PPARG (P37231; ChEMBL CHEMBL235)**로 제안한다. 이유는 (1) 인간 reviewed protein의 기능이 glucose homeostasis와 직접 연결되고, (2) T2DM 치료 맥락에서 agonist 방향이 명확하며, (3) ligand-binding domain 구조와 ligand/inverse-agonist 복합체 구조가 있고, (4) ChEMBL에서 관련 저분자 및 bioactivity 탐색 기반이 확인되기 때문이다.

다만 **임상적으로 더 직접적인 T2DM 작용기전**을 우선하면 DPP4가 강력한 대안이다. DPP4는 NCI가 DPP-4 억제와 GLP-1/GIP 보존을 명시하고 Open Targets에서도 T2DM 연관성이 직접 표시되며, inhibitor-bound 구조도 충분하다. 따라서 최종 보고서에서 “질병 기전 직접성”을 최우선으로 두면 DPP4, “재현 가능한 저분자 활성 데이터와 구조 기반 탐색”을 최우선으로 두면 PPARG라는 조건부 결론이 타당하다.

## 조사 재현 절차

1. Open Targets에서 `ENSG00000197635`와 `ENSG00000132170`의 `/associations` 페이지를 열고 T2DM 행과 현재 score/evidence를 기록한다.
2. UniProt에서 P27487과 P37231의 reviewed human entry와 Function 주석을 확인한다.
3. NCI에서 gemigliptin과 pioglitazone 페이지의 mechanism 문장을 확인한다.
4. RCSB에서 위 PDB ID를 열어 UniProt cross-reference와 ligand/구조 유형을 확인한다.
5. ChEMBL에서 CHEMBL284와 CHEMBL235를 열고 target type, organism, associated compounds, activity types, assays를 별도로 기록한다.
6. ChEMBL 집계값을 potency 데이터 수로 해석하지 말고, 실제 후속 분석에서는 activity endpoint를 명시적으로 필터링한다.

## 범위 제외

이번 단계에서는 가상 스크리닝, 딥러닝 모델 실행, 최종 화합물 선별, docking을 수행하지 않았다.
