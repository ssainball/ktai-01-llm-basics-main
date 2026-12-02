# 랩 03 · Python에서 로컬 모델 문의 바꾸기

[배우는 단원](../../03-connect-python/README.md) · [랩 목록](../README.md)

[ask_local.py](ask_local.py)를 열어 ▶로 실행합니다. Docker Desktop과 ktai-ollama가 켜져 있어야 하고 MODEL의 태그가 모델 목록에 있어야 합니다. 이 로컬 요청에는 OpenAI·Gemini 키가 필요하지 않습니다.

## 한 줄 바꾸기

```python
QUESTION = "배송 예정일이 지났어요."
```

이 줄만 바꾸고 다시 ▶로 실행합니다. 모델·보낸 입력·상태·답변·저장 위치가 보입니다. 상태 answered는 응답 성공, error는 이번 요청 실패입니다.

결과는 `outputs/day-03-local-response.json`에 저장되고 다음 실행으로 덮어씁니다. 모델 요청 중 실패한 경우에도 error로 기록하므로 이전의 성공 답변을 이번 결과로 오해하지 않게 합니다. 연결·저장은 local_api.py에 준비되어 있습니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 배송 문의로 바꾼 예입니다. ▶로 실행합니다. 모델이 다른 답변을 생성할 수 있으므로 문의와의 관련성을 확인합니다.

</details>

연결 실패는 [문제 해결](../../../extra-docker-llms/troubleshooting.md)에서 컨테이너·포트·모델 순서로 확인합니다. 다음은 [답변 조건](../../04-change-question/README.md)입니다.

문의가 공백이면 모델 요청 전에 중단합니다. 이때 새 결과는 저장하지 않으므로 기존 파일을 이번 실행의 결과로 읽지 않습니다.

## 같은 폴더의 연결 파일 알아보기

[local_api.py](local_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from local_api import call_local`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
