# 랩 03 · 답변 조건 바꾸기

[배우는 단원 · 질문에서 답변까지](../../03-how-llm-works/README.md) · [랩 목록](../README.md)

이번에는 고객 문의를 그대로 두고 원하는 답변 방식만 바꿉니다. [practice.py](practice.py)를 엽니다. 위쪽 준비 코드는 그대로 두고 instruction 줄을 찾습니다.

## 먼저 실행하기

`.env`를 저장한 뒤 01의 가상환경에서 실행합니다. Windows는 아래 명령을 사용합니다.

```powershell
.\.venv\Scripts\python.exe day-01/labs/03-change-instruction/practice.py
```

macOS는 다음 명령입니다.

```bash
.venv/bin/python day-01/labs/03-change-instruction/practice.py
```

문의가 배송 예정일이고 지시가 한국어 한 문장인지 보낸 입력에서 확인합니다. 실제 응답은 달라질 수 있습니다.

## 바꿀 줄은 여기입니다

```python
instruction = "확인 질문 두 가지를 한국어로 작성하세요."
```

이 한 줄만 바꾸고 다시 실행합니다. question은 바꾸지 않습니다. 확인 질문이 두 개인지와 배송 문의에 관계있는지 봅니다. 실행할 때마다 실제 요청 한 건이 발생합니다.

## 한 번 더 해보기

`확인 질문 한 가지를 한국어로 작성하세요.`로 바꾸어 질문 개수 조건만 비교합니다. 모델이 조건을 지키지 않았다면 그 결과도 기록합니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 질문 두 가지를 요청합니다. 위 터미널 명령에서 파일명만 solution.py로 바꿉니다. 보낸 입력의 문의는 그대로이고 지시만 바뀌었는지 확인합니다.

</details>

실제 연결이 안 되면 [make_prompt.py](../../03-how-llm-works/make_prompt.py)의 지시 한 줄을 바꾸고 ▶로 실행해 입력 조립을 연습합니다. 이 파일은 모델에 요청하지 않습니다.

다음은 [토큰과 비용](../../04-tokens-and-cost/README.md)입니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.

`INSTRUCTION`은 이 실습에서 **답변 지시**입니다. 사용자 질문과 문자열로 합쳐 보내며 별도 시스템 메시지로 전달하지 않습니다. [질문·지시·입력의 차이](../../02-first-question/README.md#사용자-질문과-답변-지시는-어떻게-다른가요)를 다시 볼 수 있습니다.
