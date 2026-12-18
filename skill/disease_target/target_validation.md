# DPP4와 PPARG 최종 타겟 적합성 추가 검증

## 조사 메타데이터

- 조사일: 2026-11-23 (Asia/Seoul)
- 목적: 기존 T2DM 타겟 조사 결과의 후속 검증
- 대상: ChEMBL CHEMBL284 (DPP4), CHEMBL235 (PPARG)
- 범위: ChEMBL REST activity API 확인 시도, ChEMBL target 페이지 확인, RCSB 구조의 작용 방향 확인
- 이번 단계에서 수행하지 않은 것: 가상 스크리닝, 도킹, 최종 타겟 확정, 파일럿 모델 실행

## 1. ChEMBL REST API 조회 결과

### 사용한 공식 endpoint

```text
GET https://www.ebi.ac.uk/chembl/api/data/activity.json?target_chembl_id=CHEMBL284&limit=1
GET https://www.ebi.ac.uk/chembl/api/data/activity.json?target_chembl_id=CHEMBL235&limit=1
```

필요한 전체 집계에는 위 endpoint의 `page_meta.total_count`를 확인하고, `limit`/`offset`으로 모든 activity를 페이지별로 가져온 뒤 activity ID와 molecule_chembl_id 기준으로 중복을 제거해야 한다. endpoint 응답을 받지 못한 상태에서 수치를 계산하지 않았다.

### API 접근 상태

이번 실행 환경에서 두 endpoint 모두 다음 네트워크 오류로 응답을 받지 못했다.

```text
curl: (7) Failed to connect to www.ebi.ac.uk:443 over proxy 127.0.0.1
```

따라서 다음 항목은 **확인되지 않음**이다.

| 항목 | CHEMBL284 DPP4 | CHEMBL235 PPARG |
|---|---:|---:|
| 전체 activity 수 | 확인되지 않음 | 확인되지 않음 |
| IC50 수 | 확인되지 않음 | 확인되지 않음 |
| Ki 수 | 확인되지 않음 | 확인되지 않음 |
| Kd 수 | 확인되지 않음 | 확인되지 않음 |
| EC50 수 | 확인되지 않음 | 확인되지 않음 |
| 기타 endpoint 수 | 확인되지 않음 | 확인되지 않음 |
| 중복 제거 후 고유 화합물 수 | 확인되지 않음 | 확인되지 않음 |
| assay confidence 분포 | 확인되지 않음 | 확인되지 않음 |
| 실제 activity의 단일 단백질 여부 | API 레코드 미수신으로 확인되지 않음 | API 레코드 미수신으로 확인되지 않음 |

이 표의 “확인되지 않음”은 데이터가 없다는 뜻이 아니라, 현재 환경에서 API 응답을 받지 못해 검증하지 못했다는 뜻이다.

## 2. ChEMBL target 페이지에서 확인한 공통 기준

### DPP4 / CHEMBL284

공식 ChEMBL target 페이지는 다음을 표시한다.

- Preferred name: Dipeptidyl peptidase 4
- Target type: SINGLE PROTEIN
- Organism: Homo sapiens
- UniProt cross-reference: P27487
- Associated compounds: 5,752
- 페이지의 Associated Bioactivities: No data available
- 페이지의 Associated Assays: No data available

따라서 **5,752는 activity 수가 아니라 associated compounds 표시값**이며, activity 수로 사용하지 않았다. CHEMBL284 페이지의 현재 표시만으로는 endpoint별 activity 수나 assay confidence를 산출할 수 없다.

공식 페이지: [ChEMBL CHEMBL284](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL284)

### PPARG / CHEMBL235

공식 ChEMBL 자료에서 다음을 확인했다.

- Preferred name: Peroxisome proliferator-activated receptor gamma
- Target type: SINGLE PROTEIN
- Organism: Homo sapiens
- UniProt cross-reference: P37231
- ChEMBL 검색 결과의 관련 항목 표시: 8,342
- ChEMBL에 human PPARG binding-affinity assay가 존재함: CHEMBL841786

8,342 역시 전체 activity 레코드 수 또는 고유 화합물 수로 해석하지 않았다. API를 통해 `activity_id`, `molecule_chembl_id`, `standard_type`, `standard_relation`, `standard_value`, `standard_units`, `assay_chembl_id`, `confidence_score`를 실제로 받아야 정확한 집계가 가능하다.

공식 페이지: [ChEMBL CHEMBL235](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL235)

## 3. PPARG agonist/antagonist/inverse agonist 구분 가능성

ChEMBL activity 테이블의 `standard_type`만으로는 agonist, antagonist, inverse agonist를 안전하게 구분할 수 없다. `IC50`, `Ki`, `Kd`, `EC50` 같은 수치는 측정 endpoint이지 작용 방향 자체가 아니기 때문이다.

작용 방향을 구분하려면 최소한 다음을 결합해야 한다.

1. compound/assay의 원문 설명과 assay description
2. mechanism-of-action 또는 functional assay 정보
3. 문헌·ChEMBL document 연결
4. PPARG 활성화/억제 전사 readout의 방향
5. covalent/inverse agonist 여부와 target state

따라서 이번 API 미접속 상태에서는 PPARG의 ChEMBL activity를 agonist/antagonist/inverse agonist별로 정량 분할할 수 없다. 기존 조사에서 확인한 NCI와 RCSB 구조 정보는 작용 방향의 **교차 근거**이지, CHEMBL235 전체 activity의 분류 결과가 아니다.

## 4. PPARG 구조의 작용 방향과 GNINA 적합성

### Agonist-bound 구조

- [7AWC](https://www.rcsb.org/structure/7AWC): human PPARG–rosiglitazone complex
- [6ONJ](https://www.rcsb.org/structure/6ONJ): PPARG ligand-binding domain–TRAP220 peptide–rosiglitazone complex
- [4EMA](https://www.rcsb.org/structure/4EMA): human PPARG–rosiglitazone complex

이 구조들은 PPARG ligand-binding domain에 agonist가 결합한 상태를 대표한다. T2DM 목적의 agonist 탐색에서는 7AWC 또는 4EMA처럼 목표 ligand-binding pocket과 co-crystallized ligand가 있는 구조가 우선 검토 대상이다. 6ONJ는 coactivator peptide가 포함되어 있어 기능적 활성화 상태를 해석하는 데 유용하지만, 도킹 시 peptide와 receptor preparation 정책을 별도로 정해야 한다.

### Inverse agonist-bound 구조

- [8B92](https://www.rcsb.org/structure/8B92): PPARG–NCOR2 with inverse agonist SI-2, X-ray 1.66 Å
- [8AQM](https://www.rcsb.org/structure/8AQM): PPARG–NCOR2 with inverse agonist compound 6a

이 구조들은 PPARG의 repressive/inverse-agonist 상태를 대표하므로, T2DM agonist 도킹의 기본 receptor 구조로 사용하면 작용 방향이 뒤섞일 위험이 있다. inverse agonist 탐색 목적과 agonist 탐색 목적의 receptor ensemble을 분리해야 한다.

### GNINA 관점의 판단

GNINA가 ligand pose/score를 계산할 수 있다는 사실만으로 agonism을 판정할 수는 없다. PPARG agonist 선별에는 다음이 필요하다.

- agonist-bound receptor 구조에서의 pose/score
- H12 및 coactivator-facing 활성화 상태와의 구조적 일관성
- 가능하면 agonist와 inverse-agonist receptor 상태에 대한 교차 docking
- known agonist와 decoy를 포함한 retrospective validation
- activity 방향을 반영하는 외부 functional assay 또는 문헌 라벨

따라서 PPARG는 구조 기반 선별에는 적합하지만, GNINA 단일 점수만으로 “agonist”를 확정할 수는 없다.

## 5. 현재 프로젝트 방식으로 PPARG agonist를 선별할 수 있는가?

현재 확인 가능한 정보만으로는 **후보 선별용 1차 구조 기반 필터는 가능하지만, 신뢰할 수 있는 agonist 확정은 불가능**하다.

가능한 범위:

- PPARG agonist-bound PDB를 receptor template로 사용
- ligand-binding pocket 중심 docking 수행
- known agonist 재도킹으로 protocol sanity check
- docking score, pose cluster, ligand contacts로 우선순위화

현재 단계에서 불가능하거나 확인이 필요한 범위:

- CHEMBL235 전체 activity를 agonist/antagonist/inverse agonist로 재현성 있게 라벨링
- endpoint별 실제 count와 중복 제거 화합물 수 계산
- assay confidence 기반의 고품질 학습/검증 세트 구축
- GNINA score만으로 transcriptional agonism 확정

## 6. 동일 기준 비교와 잠정 결론

| 기준 | DPP4 / CHEMBL284 | PPARG / CHEMBL235 |
|---|---|---|
| Homo sapiens single protein | ChEMBL 페이지에서 확인 | ChEMBL 자료에서 확인 |
| API activity 총수 | 확인되지 않음: API 연결 실패 | 확인되지 않음: API 연결 실패 |
| endpoint별 count | 확인되지 않음 | 확인되지 않음 |
| 고유 화합물 수 | 확인되지 않음; 5,752 associated compounds와 혼동 금지 | 확인되지 않음; 8,342 관련 항목과 혼동 금지 |
| assay confidence | 확인되지 않음 | 확인되지 않음 |
| 구조 기반 도킹 | inhibitor-bound DPP4 구조가 다수 존재 | agonist/inverse-agonist 상태를 분리한 구조 전략 필요 |
| 작용 방향 판정 | 효소 억제라 비교적 직접적 | functional state 의존적이며 GNINA score만으로 불충분 |

이번 검증만으로 DPP4 또는 PPARG를 최종 확정하지 않는다. API 재접속 후 동일한 pagination·필터·중복 제거 절차를 수행해야 정량 비교가 완성된다.

## 공식 근거

- [ChEMBL CHEMBL284](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL284)
- [ChEMBL CHEMBL235](https://www.ebi.ac.uk/chembl/explore/target/CHEMBL235)
- [ChEMBL assay CHEMBL841786](https://www.ebi.ac.uk/chembl/explore/assay/CHEMBL841786)
- [RCSB 7AWC, PPARG–rosiglitazone](https://www.rcsb.org/structure/7AWC)
- [RCSB 6ONJ, PPARG–rosiglitazone–TRAP220](https://www.rcsb.org/structure/6ONJ)
- [RCSB 4EMA, PPARG–rosiglitazone](https://www.rcsb.org/structure/4EMA)
- [RCSB 8B92, PPARG inverse agonist](https://www.rcsb.org/structure/8B92)
- [RCSB 8AQM, PPARG inverse agonist](https://www.rcsb.org/structure/8AQM)
