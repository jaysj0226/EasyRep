# EasyRep

EasyRep은 파충류 사육장의 온습도를 기록하고 필요한 곳에만 물을 뿌리는 시스템입니다. 사육장 세 대에 ESP32를 하나씩 달고, Raspberry Pi 5 한 대에서 세 곳의 측정값을 모았습니다.

*EasyRep monitors temperature and humidity across reptile enclosures. The local demo simulates sensor faults and device commands without any hardware.*

![EasyRep 관리 화면에서 사육장별 온습도와 센서 연결 상태를 확인하는 모습](docs/preview.png)

## 제가 맡은 부분

저는 팀장을 맡아 분무 장치를 구성하고 사육장 관리 포털을 만들었습니다. 펌프는 하나만 쓰고 각 사육장으로 가는 호스에 솔레노이드 밸브를 달았습니다. 물을 뿌릴 사육장의 밸브만 열면 됩니다. [조립 당시 사진](web/public/presentation/assembly-enclosure-20261022.jpg)과 [배선 사진](web/public/presentation/field-wiring-20261109.jpg)에 초기 구성이 남아 있습니다.

포털을 만들 때는 온도가 표시되지 않는 이유를 화면에서 바로 알 수 있게 했습니다. 센서 하나가 빠지면 어느 센서인지 표시하고, 나머지 센서의 값은 계속 보여줍니다. 사육장에서 데이터가 아예 오지 않으면 ‘측정 없음’으로 표시합니다.

## 장비 없이 포털 써보기

Python 3.11 이상에서 저장소의 최상위 폴더를 열고 실행합니다. 추가 패키지는 필요 없습니다.

```sh
python preview.py
```

터미널에 나온 계정으로 [로컬 포털](http://127.0.0.1:8766/)에 로그인하면 가상 매장 두 곳이 보입니다. 장치 명령은 모두 시뮬레이션으로 처리합니다.

- **CAGE-001**에서 ‘장치 제어’ 탭을 열어 조명(`light`)을 2초간 켜고 ‘제어 기록’에서 처리 결과를 확인할 수 있습니다.
- **CAGE-002**는 온도 센서 T2만 연결이 끊겨 있습니다. 다른 센서의 측정값은 그대로 보입니다.
- **CAGE-003**은 아직 측정값을 한 번도 받지 못한 상태입니다.

[매장 연결과 계정 설정](https://github.com/jaysj0226/EasyRep/blob/3b9a4c6247b3b6e704b30e2e75d58d335ebb7be8/PORTFOLIO_PORTAL_README.md#실제-매장-연결하기) · [포털 테스트](test_portal.py) · [게이트웨이 테스트](test_gateway.py)

## 분무 전후의 습도 변화

2026년 11월 28일 오전과 저녁, 같은 사육장에 손으로 물을 뿌린 뒤 상대습도가 어떻게 변하는지 살펴봤습니다. 두 번 모두 분무 2분 후에 이미 88%를 넘었습니다. 습도가 가장 높았던 건 오전에는 31분 뒤, 저녁에는 17분 뒤였습니다.

| 분무 시각 | 1분 전 | 2분 후 | 최고 상대습도 | 최고점까지 걸린 시간 |
| --- | ---: | ---: | ---: | ---: |
| 오전 5시 31분 | 58.92% | 88.09% | 89.90% | 31분 |
| 오후 7시 25분 | 53.12% | 88.53% | 90.01% | 17분 |

[이날의 1분 간격 측정 기록](https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science/T2_humidity)과 [온도 추정·분무 제어 모의실험](https://github.com/jaysj0226/EasyRep/tree/c6a23027ae9a72d47f74d10e0431f0fc5bc41983/report-evidence/life-science)은 보고서에서 인용한 버전으로 볼 수 있습니다.

## 팀 프로젝트 관련 자료

팀원 [BbangYi](https://github.com/BbangYi/EasyRep)는 [웹 대시보드와 Django API](web/), [영상 속 개체를 탐지하고 추적하는 프로그램](behavior-recorder/)을 개발했습니다. 사진 305장으로 탐지 결과를 비교한 과정은 [모델 평가 기록](models/RESULTS.md)에 정리돼 있습니다.

<details>
<summary>원본과 변경 기록</summary>

[팀 코드 설명](https://github.com/jaysj0226/EasyRep/blob/3b9a4c6247b3b6e704b30e2e75d58d335ebb7be8/TEAM_SOURCE_README.md) · [가져온 범위](https://github.com/jaysj0226/EasyRep/blob/3b9a4c6247b3b6e704b30e2e75d58d335ebb7be8/UPSTREAM.md) · [파일별 변경 내역](https://github.com/jaysj0226/EasyRep/blob/3b9a4c6247b3b6e704b30e2e75d58d335ebb7be8/SOURCE_IMPORT_MANIFEST.json) · [구성별 버전](https://github.com/jaysj0226/EasyRep/blob/3b9a4c6247b3b6e704b30e2e75d58d335ebb7be8/SOURCE_SNAPSHOT.json)

</details>
