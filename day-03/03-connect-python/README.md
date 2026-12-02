# 03 · Python에서 내 컴퓨터의 모델에 질문하기

[Day 03 목차](../README.md) · [이전 모델 준비](../02-run-small-model/README.md) · [다음 조건 변경](../04-change-question/README.md)

Docker Desktop의 Exec에서 모델이 답했다면 이제 Python으로 같은 흐름을 실행합니다. Day 01에서 한 것처럼 질문과 지시를 문자열로 준비합니다.

![Python의 요청이 로컬 모델로 전달되고 답변이 돌아오는 흐름](../../assets/images/local-model-flow.png)

## 실행 전에

Docker Desktop과 ktai-ollama가 켜져 있고 모델 목록에 qwen2.5:0.5b가 있는지 확인합니다. VS Code의 Python은 01의 .venv를 사용합니다. 로컬 HTTP 연결에 쓰는 urllib·json은 Python 기본 기능이므로 새 라이브러리는 설치하지 않습니다.

### Desktop에서 준비 상태 확인

1. **Containers → ktai-ollama**가 Running인지 확인합니다. 멈춰 있으면 Start를 누릅니다.
2. **Exec**에서 `ollama list`를 실행해 qwen2.5:0.5b가 있는지 확인합니다.
3. VS Code로 돌아와 아래 Python 파일을 실행합니다. Python 코드를 Exec에 붙여 넣지 않습니다.

### 같은 확인을 PC 터미널에서 하기

```text
docker ps --filter name=ktai-ollama
docker exec ktai-ollama ollama list
```

멈춘 컨테이너는 `docker start ktai-ollama`로 켤 수 있습니다. 화면에서 이미 켰다면 다시 할 필요는 없습니다.

## 함께 실행

[ask_local.py](ask_local.py)를 열어 ▶로 실행합니다. API 키 설정 없이 내 컴퓨터의 127.0.0.1:11434로 요청합니다. 모델과 답변이 표시됩니다. 첫 답변은 모델 로딩 때문에 더 오래 걸릴 수 있습니다.

| 코드의 이름 | 의미 |
|---|---|
| MODEL | 다운로드한 정확한 모델 태그 |
| QUESTION | 고객 문의 |
| INSTRUCTION | 원하는 답변 방식 |

연결 코드는 제공된 함수입니다. 먼저 세 문자열의 의미를 확인하고 질문만 바꿔 봅니다. 프로그램을 실행할 때 로컬 모델 요청 한 건이 발생합니다. 클라우드 토큰 API 요금을 내는 요청은 아니지만 PC의 계산 자원을 사용합니다.

## 결과를 어떻게 읽을까요?

응답이 왔는지와 내용이 적절한지는 따로 봅니다. 작은 모델은 한국어를 틀리거나 질문 조건을 지키지 못할 수 있습니다. 실패한 예시도 다음 비교의 자료로 남길 수 있습니다.

[랩 03](../labs/03-local-python/README.md)에서는 문의 한 줄을 바꾸고 결과를 저장합니다. 연결이 안 되면 [문제 해결](../../extra-docker-llms/troubleshooting.md)에서 컨테이너·포트·모델 목록 순서로 확인합니다.

## 같은 폴더의 연결 파일 알아보기

[local_api.py](local_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from local_api import call_local`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
