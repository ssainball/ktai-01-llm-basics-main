# Day 03 · 내 컴퓨터에서 LLM을 실행해 봅시다

[교과 목차](../README.md) · [이전 Day 02](../day-02/README.md) · [수업 중 랩](labs/README.md) · [선택 워크숍](workshops/README.md)

OpenAI와 Gemini에서는 제공사의 서버에 요청했습니다. 오늘은 Docker Desktop을 준비하고 작은 모델로 연결을 확인한 뒤 LG·KT·SKT 세 국내 모델을 차례로 실행하고 Python으로 질문합니다. Python은 같은 01 가상환경을 사용하고 모델 서버는 컨테이너 안에서 실행합니다.

## 배우는 단원과 수업 중 랩

| 순서 | 함께 배울 내용 | 직접 해 볼 랩 |
|---|---|---|
| 1 | [Docker 설치하기](01-install-docker/README.md) | [랩 01 · 실행 상태 확인](labs/01-docker-install/README.md) |
| 2 | [작은 모델 준비하기](02-run-small-model/README.md) | [랩 02 · Exec에서 질문 변경](labs/02-ollama-model/README.md) |
| 3 | [Python에서 연결하기](03-connect-python/README.md) | [랩 03 · 문의 한 줄 변경](labs/03-local-python/README.md) |
| 4 | [답변 조건 바꾸기](04-change-question/README.md) | [랩 04 · 조건 한 줄 변경](labs/04-change-question/README.md) |
| 5 | [앞선 모델과 비교하기](05-compare-models/README.md) | [랩 05 · 저장 결과 읽기](labs/05-compare-models/README.md) |

6시간 운영 기준이며 설치·다운로드와 반복 실행에 맞춰 진행합니다. 작은 모델 하나의 연결을 우선 완성합니다. 이어서 [국내 모델 3종 Docker 실습](../extra-docker-llms/README.md)을 LG → KT → SKT 순서로 진행합니다. 각 회사의 실행 파일에서 같은 문의를 보내고 답변을 비교합니다. 모델 다운로드는 수업 전에 준비하면 좋습니다.

![Python과 컨테이너의 로컬 모델 사이 요청·응답](../assets/images/local-model-flow.png)

## 오늘 사용하는 도구를 구분해 봅시다

Docker 이미지는 실행 프로그램의 묶음, 컨테이너는 그것을 실행한 환경, 모델 파일은 답변을 만드는 학습 결과입니다. 모델 파일을 받는 단계는 Docker 이미지 다운로드와 별도입니다. Dockerfile을 작성하지 않고 공개된 Ollama 이미지를 받습니다.

## 실행할 때

Docker Desktop과 ktai-ollama 컨테이너가 켜져 있어야 합니다. 모델 태그가 목록에 있는지 확인한 뒤 Python 예제를 ▶로 실행합니다. 이 로컬 주소에는 OpenAI·Gemini 키가 필요하지 않습니다. 추가 Python 패키지도 설치하지 않습니다.

연결 성공과 답변 품질은 따로 확인합니다. 작은 모델이 한국어 조건을 잘 지키지 못할 수도 있습니다. 설치가 막힌 학생은 선생님 시연과 설명용 비교 예제로 구조를 익히고 자신의 PC에서 실행한 것과 구분합니다.

국내 모델 3종까지 마치면 **Docker Desktop → Containers → ktai-ollama → Stop**으로 중지하고, 다음 실습에는 **Start**로 켭니다. 모델 보관 폴더나 볼륨은 지우지 않습니다.

같은 작업의 PC 터미널 명령은 종료 시 `docker stop ktai-ollama`, 다음 시작 시 `docker start ktai-ollama`입니다. 두 명령을 연속 실행하지 않습니다.

## 국내 모델 3종 실행 순서

| 순서 | 모델 | 열어서 실행할 파일 |
|---|---|---|
| 1 | LG EXAONE 4.0 1.2B | [ask_lg.py](../extra-docker-llms/ask_lg.py) |
| 2 | KT 믿:음 2.0 Mini Instruct | [ask_kt.py](../extra-docker-llms/ask_kt.py) |
| 3 | SKT A.X 4.0 Light | [ask_sk.py](../extra-docker-llms/ask_sk.py) |

Docker·가상환경을 새로 만들지 않습니다. [모델 받기 안내](../extra-docker-llms/README.md#3-모델-받기와-요금-문의-보내기)에 따라 세 모델을 순서대로 준비합니다. 먼저 같은 요금 문의로 각각 실행하고, 다음에는 세 파일의 QUESTION을 같은 배송 문의로 바꿉니다. 답변의 관련성·지시 준수·근거 없는 단정을 비교합니다. PC에서 실행이 어려운 모델은 선생님 시연 결과와 자신의 실행 결과를 구분해 기록합니다.

## Docker 작업은 화면부터 익힙니다

| 작업 | 기본 · Docker Desktop | 같은 작업의 PC 터미널 명령 |
|---|---|---|
| 이미지 받기 | Docker Hub 검색 → ollama/ollama → Pull | `docker pull ollama/ollama` |
| 컨테이너 만들기 | Images → Run → 이름·포트·저장 위치 설정 | [설정값을 포함한 docker run](02-run-small-model/README.md#같은-작업을-pc-터미널에서-하기--컨테이너-시작) |
| 시작 | Containers → ktai-ollama → Start | `docker start ktai-ollama` |
| 실행 상태 | Containers에서 Running 확인 | `docker ps --filter name=ktai-ollama` |
| 모델 목록 | ktai-ollama → Exec → `ollama list` | `docker exec ktai-ollama ollama list` |
| 로그 | ktai-ollama → Logs | `docker logs --tail 30 ktai-ollama` |
| 중지 | ktai-ollama → Stop | `docker stop ktai-ollama` |

기본 설명은 화면 순서로 읽고, 바로 아래의 터미널 명령은 같은 작업의 다른 방법으로 참고합니다. Exec는 컨테이너 안, PC 터미널은 컨테이너 밖입니다. Python 파일은 VS Code에서 실행합니다.
