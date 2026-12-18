# Model selection record

이 문서는 실제 사용한 모델을 실행 후 업데이트한다. 모델명·버전·입력·출력·선정 이유·자원 제약을 빠짐없이 기록한다.

| 단계 | 모델/도구 | 입력 | 출력 | 선정 이유 및 제약 |
|---|---|---|---|---|
| 구조 표준화 | TBD | SMILES/SDF | 표준화 구조 | TBD |
| 결합/약효 | GNINA 또는 대체 모델 | 단백질·리간드 구조 | docking score | GPU/시간 제약 기록 |
| 물성 | TBD | SMILES | logP, solubility 등 | TBD |
| ADMET | TBD | SMILES | ADMET 예측값 | TBD |
| 구조 생성 | REINVENT (선택) | seed molecules | 생성 SMILES | 모델·샘플 수 기록 |
