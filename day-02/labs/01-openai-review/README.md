# 랩 01 · OpenAI 문의 한 줄 바꾸기

[배우는 단원](../../01-use-openai-again/README.md) · [랩 목록](../README.md)

[practice.py](practice.py)를 엽니다. 기본값으로 실행한 뒤 QUESTION을 `배송 예정일이 지났어요.`로 바꿉니다. 위쪽 import와 경로는 그대로 둡니다.

`.env`를 저장한 뒤 01의 가상환경에서 실행합니다. 실행마다 실제 요청 한 건이 발생합니다.

아래 실행 파일을 열어 ▶ **Run Python File in Terminal**로 실행해도 됩니다. VS Code가 01의 `.venv`를 사용하는지 확인합니다. 아래 명령은 터미널로 실행하는 대안이며 두 방법을 연속으로 실행할 필요는 없습니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/labs/01-openai-review/practice.py
```

macOS

```bash
.venv/bin/python day-02/labs/01-openai-review/practice.py
```

보낸 입력이 배송 문의로 바뀌고 답변이 배송 확인과 관계있는지 봅니다. 답변을 고정 문장과 똑같이 맞추지는 않습니다.

한 번 더 해보고 싶다면 문의를 환불 상황으로 바꾸고 한 번만 실행합니다. 비용·사용량이 기록되므로 결과를 읽은 뒤 다음 호출을 결정합니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 배송 문의로 바꾼 예입니다. 같은 명령에서 파일명만 solution.py로 바꿔 `.env`를 저장한 뒤 01의 가상환경에서 실행합니다. 실제 요청 한 건이 발생합니다.

</details>

다음은 [빈 문의 확인](../../02-check-input/README.md)입니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
