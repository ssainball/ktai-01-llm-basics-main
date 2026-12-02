# 선택 워크숍 01 · 입력과 오류 복습

[워크숍 목록](../README.md)

| 복습 | 안내 | 답안 |
|---|---|---|
| 키를 출력하지 않고 설정 확인 | [설정 확인](check-config.md) | [check_config_solution.py](check_config_solution.py) |
| 지시·문의 조립 | [문자열 조립](build-request.md) | [build_request_solution.py](build_request_solution.py) |
| 터미널 옵션으로 호출 | [API 옵션](call-openai.md) | [call_openai_solution.py](call_openai_solution.py) |
| 오류 코드 읽기 | [상태 코드](read-errors.md) | [read_errors_solution.py](read_errors_solution.py) |

설정·문자열·모의 오류 예제는 ▶로 실행할 수 있습니다. API 옵션의 --live 실행은 실제 요청입니다. 먼저 다른 예제로 입력을 확인한 뒤 선택합니다. [짧은 요구사항](mini-practice.md)으로 오류별 안내를 직접 만들어 볼 수도 있습니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
