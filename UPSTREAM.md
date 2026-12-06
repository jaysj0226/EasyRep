# 팀 원본 이관 기록

## 기준

- 원본 저장소: https://github.com/BbangYi/EasyRep
- 원본 커밋: `f44b63246046a270b9059e29cf5d891a7a8e0680`
- 원본 고정 주소: https://github.com/BbangYi/EasyRep/tree/f44b63246046a270b9059e29cf5d891a7a8e0680
- 개인 저장소: https://github.com/jaysj0226/EasyRep
- 보고서 근거 고정 커밋: `c6a23027ae9a72d47f74d10e0431f0fc5bc41983`
- 보고서 근거 고정 주소: https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science

원본 스냅샷은 원본 작성자의 웹·서버 API·카메라 분석 부분이다. 선재 측 작업 전체가 포함되어 있다는 뜻은 아니다. 개인 포털은 기존 파일을 유지하고 팀 원본의 폴더를 추가했다.

## 보존과 수정

원본 README는 `TEAM_SOURCE_README.md`, 이관 전 개인 README는 `PORTFOLIO_PORTAL_README.md`로 보존했다. 두 저장소의 ignore 규칙을 합쳤다. 원본 코드의 작성자·기여 주장을 변경하지 않았다.

이미 게시한 관찰 코드의 개인정보 정리 결과는 그대로 보존했다. 개인 운영 경로와 고유 장치 이름을 일반 경로 또는 환경변수로 바꾼 부분이며, 새 기능을 추가하기 위한 수정이 아니다.

`web/public/presentation/er029-production-history-20261106.jpg`는 개인 계정 표시명이 포함되어 이관 대상에서 제외했다. 해당 사진을 불러오던 화면 영역과 설명만 최소한으로 정리했다. 대체 운영 사진이나 측정 결과를 만들어 넣지 않았다. 원본 저장소는 수정하지 않았다.

각 파일의 원본 Git blob SHA, 이관본 Git blob SHA, 상태(`identical`, `modified`, `omitted`)는 `SOURCE_IMPORT_MANIFEST.json`에 기록했다. 원본의 제3자 저작권·사진 출처 표시는 유지했다.

## 보고서 자료와의 관계

T1~T3은 코드 원본과 별도로 게시한 보고서 근거 자료 27개다. 보고서에서는 위 고정 커밋을 인용한다. T4는 팀 원본의 고정된 `models/RESULTS.md`와 `models/evaluation-summary.json`을 인용한다. 개인 저장소로 복사한 시점이 평가나 측정을 새로 수행한 시점이라는 뜻은 아니다.

검산 코드는 저장된 집계와 파생값의 일관성을 확인한다. 전체 모델 재학습, 외부 시험 집단 평가, 동물의 건강 효과 검증까지 재현하는 자료는 아니다.
