# 01 · OpenAI 다시 사용하기

[Day 02 목차](../README.md) · [다음 빈 문의 확인](../02-check-input/README.md)

어제 실행한 프로그램을 다시 사용할 수 있는지 확인합니다. 새로 만드는 것은 문의 한 줄뿐입니다.

## 준비 상태 확인

1. VS Code에서 01 교과 폴더 전체를 엽니다.
2. 01의 .venv를 다시 사용합니다. 오늘은 가상환경을 새로 만들지 않습니다.
3. [OpenAI .env 설정](../../SETUP.md#api-키-설정과-실행)을 확인합니다. 어제 저장한 키와 모델 ID를 계속 사용하므로 새 터미널에서도 다시 입력하지 않습니다.

키는 최상위 `.env`에 저장되어 있으므로 터미널을 닫았다 열어도 다시 입력하지 않습니다. `.env`를 변경했다면 저장하고 프로그램을 다시 실행합니다.

## 함께 실행

[ask_again.py](ask_again.py)를 엽니다. QUESTION과 INSTRUCTION을 찾고 기본값으로 한 번 실행합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/01-use-openai-again/ask_again.py
```

macOS

```bash
.venv/bin/python day-02/01-use-openai-again/ask_again.py
```

실제 요청 한 건이 발생합니다. 보낸 입력과 답변이 보이면 연결을 확인한 것입니다. 답변 내용은 실행마다 달라질 수 있습니다.

## 어디를 읽으면 될까요?

QUESTION은 고객의 말이고 INSTRUCTION은 원하는 답변 방식입니다. 위쪽의 import는 같은 폴더의 api.py에서 연결 기능을 가져오는 줄입니다. 오늘은 두 문자열의 내용부터 읽습니다.

연결이 안 되면 [Day 01 데모](../../day-01/labs/02-model-call/demo.py)를 ▶로 실행해 입력 구조를 복습하고, [설정 문제 해결](../../SETUP.md#어디서-막혔는지-확인)을 확인합니다. 데모는 실제 응답이 아닙니다.

이제 [랩 01](../labs/01-openai-review/README.md)에서 질문 한 줄을 바꿉니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
