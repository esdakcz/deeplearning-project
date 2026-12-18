---
name: screening-report
description: ChEMBL virtual screening 결과를 검산하고 Solar Pro 4 보고서로 정리한다.
---

# Screening report

## 검산 규칙

`[skill]` 표시나 스킬 목록에 이름이 나타나는 것은 발견 성공일 뿐이다. 실행 성공은 아래 숫자 검산까지 통과한 경우에만 인정한다.

1. `experiment/02_preprocess/audit.csv`의 행을 직접 읽는다.
2. `status`별 행 수를 계산한다.
3. 계산한 마지막 집계값을 `experiment/02_preprocess/counts.csv`의 마지막 값과 비교한다.
4. 전체 입력 수는 유효 행·invalid 행·기타 상태의 합과 일치해야 한다.
5. 대표 상태가 있으면 대표 수와 첫 3개 ID를 출력해 `audit.csv`와 직접 대조한다.
6. 대표 후보, ADMET 후보, GNINA 결과는 각각 입력 ID 집합과 비교한다.
7. 보고서 수치·ID·그림은 실제 결과 파일에서 확인한 값만 사용한다.

검산 요청 예시는 다음과 같다: `보고서 전에 입력 파일 두 개, 대표 수, 앞 3개 ID를 말해 줘.`

진단 명령은 프로젝트 루트에서 `python experiment/validate_screening.py`를 실행한다.

PPT의 `대표 수 442`와 특정 첫 3개 ID는 예시 ZIP의 기대값이다. 현재 프로젝트의 audit에 `representative` 상태가 없으면 442로 맞추지 말고, 단계 정의 또는 원본/등록본 차이를 먼저 해결한다.

## 중단 조건

- `audit.csv`가 없거나 읽을 수 없으면 중단한다.
- `audit.csv`와 `counts.csv`의 집계값이 다르면 중단한다.
- PPT 기대값과 실제 값이 다르면 거짓 성공으로 처리하지 않는다.
- `SKILL.md.txt`, 잘못된 경계(`---`), `name`, 등록 위치, 이전 실행 파일을 점검한다.
- 입력 ID와 결과 ID가 다르거나 중복 ID가 있으면 중단한다.
- 실패 ID에 실패 사유가 없으면 중단한다.
- 필요한 예측값 또는 단위가 없으면 임의로 추정하지 말고 중단한다.

## 선택 규칙

- Ro5: MW > 500, logP > 5, HBD > 5, HBA > 10 위반 수를 계산한다.
- Ro5 통과 물질만 Bemis–Murcko scaffold를 계산한다.
- `[NO_SCAFFOLD]`는 대표 그룹으로 사용하지 않는다.
- GNINA 대표 pose는 후보별 1개를 저장한다. affinity는 낮을수록, CNN pose score는 높을수록 우선이다.

## 보고서 작성

Solar Pro 4는 `skill/`과 `experiment/`를 읽고 보고서를 작성한다. 예측값을 실험적·임상적 효능으로 과장하지 않는다. 본문은 11pt, 최대 20쪽으로 유지한다.
