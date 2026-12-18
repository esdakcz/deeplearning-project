# Experiment artifacts

보고서에 사용되는 계산 결과와 그림을 이 폴더에 보관한다.

권장 하위 구조:

- `01_input/`: ChEMBL 또는 추가 화합물 목록, 타깃 구조, 입력 메타데이터
- `02_preprocess/`: 중복 제거·구조 표준화·품질 필터 결과
- `03_activity/`: 약효/결합 예측 결과
- `04_property_admet/`: 물리화학적 성질과 ADMET 예측 결과
- `05_selection/`: 단계별 후보 제거 및 최종 후보 표
- `06_reinvent/`: 생성 분자와 생성 조건
- `figures/`: 보고서용 PNG/SVG 그림
- `tables/`: 보고서용 CSV/XLSX 표
- `logs/`: 실행 환경, 명령어, 모델 버전, 실행 로그

각 결과 파일에는 입력 범위, 필터 기준, 모델명, 실행일을 함께 기록한다.
