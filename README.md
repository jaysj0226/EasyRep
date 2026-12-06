# EasyRep

파충류 사육환경을 기록하고 확인하기 위한 프로젝트다. 이 저장소에는 팀 원본에서 가져온 웹·서버·영상 처리 코드, 별도로 만든 개인 포털, 일반 생명과학 보고서의 근거 자료가 함께 있다.

## 코드의 출처

팀 원본은 [BbangYi/EasyRep](https://github.com/BbangYi/EasyRep/tree/f44b63246046a270b9059e29cf5d891a7a8e0680)의 `f44b63246046a270b9059e29cf5d891a7a8e0680` 버전이다. 원본 README에 명시된 대로 이 공개 스냅샷은 해당 팀원이 작성한 부분이며, 선재 측 작업 전체를 포함하는 저장소는 아니다. 이관한 코드를 개인 단독 구현물로 표시하지 않는다.

| 경로 | 내용 | 출처 |
| --- | --- | --- |
| `web/` | 웹 화면과 서버 API | 팀 원본 |
| `behavior-recorder/` | 영상·외형·행동 기록과 분석 코드 | 팀 원본 |
| `models/` | 모델 구성과 공개 평가 요약 | 팀 원본 |
| `docs/EasyRep_민우파트_설계초안.drawio` | 원본 설계 자료 | 팀 원본 |
| `server.py`, `gateway.py`, `preview.py`, `static/` | 별도로 작성한 개인 포털 | 기존 개인 저장소 |
| `report-evidence/life-science/` | 보고서에서 사용한 측정·모의시험 자료와 검산 코드 | 보고서용 공개 자료 |

팀 원본 설명은 [TEAM_SOURCE_README.md](TEAM_SOURCE_README.md), 기존 개인 포털 설명은 [PORTFOLIO_PORTAL_README.md](PORTFOLIO_PORTAL_README.md)에 보존했다. 이관 과정에서 바뀐 파일과 제외한 파일은 [UPSTREAM.md](UPSTREAM.md)와 [SOURCE_IMPORT_MANIFEST.json](SOURCE_IMPORT_MANIFEST.json)에서 확인할 수 있다.

## 보고서 수치 확인

보고서가 인용한 자료는 [이 고정 버전](https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science)이다. 저장소의 `main`이 바뀌어도 이 주소의 내용은 같게 확인할 수 있다.

| 보고서 근거 | 공개 자료 |
| --- | --- |
| T1 온도 추정 비교 | [T1_temperature](https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science/T1_temperature) |
| T2 분무 전후 온습도 기록 | [T2_humidity](https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science/T2_humidity) |
| T3 분무 제어 모의시험 | [T3_misting](https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science/T3_misting) |
| T4 사진 탐지 평가 | [팀 원본 평가 요약](https://github.com/BbangYi/EasyRep/tree/f44b63246046a270b9059e29cf5d891a7a8e0680/models) |

T1·T3의 저장된 집계는 [verify_report_values.py](https://github.com/jaysj0226/EasyRep/blob/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science/verify_report_values.py), T2의 원기록·파생값은 [verify.py](https://github.com/jaysj0226/EasyRep/blob/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science/T2_humidity/verify.py)로 확인한다. 이는 공개된 자료의 수치를 재계산하는 절차다. 전체 모델을 재학습하거나 실제 사육 시험을 반복한 결과를 뜻하지 않는다.

## 실행과 공개 범위

팀 코드의 실행 방법은 각 하위 폴더 README를 따른다. 개인 포털의 실행 방법은 보존한 개인 포털 README에 있다. 개인 PC 경로·장치 이름은 외부 설정으로 바꾸고, 계정 표시명이 보이는 사진 한 장은 제외했다. 환경 파일, 실제 접속 토큰, 비밀번호는 포함하지 않는다.

원본에 프로젝트 전체의 LICENSE 파일이 없어 새로운 라이선스를 부여하지 않았다. 포함된 제3자 코드와 사진의 기존 출처·라이선스 표시는 유지한다.
