# 선택 워크숍 01 · 다른 고객 질문에 답하기

[워크숍 목록](../README.md)

첫 OpenAI 호출과 답변 조건 변경을 마쳤다면 진행합니다. 수업 중 [랩 03](../../labs/03-change-instruction/README.md)의 파일을 사용합니다.

1. question을 `주문을 취소했는데 아직 환불이 안 됐어요.`로 바꿉니다.
2. instruction을 `확인 질문 두 가지를 한국어로 작성하세요.`로 바꿉니다.
3. 랩 03의 명령으로 `.env`를 저장한 뒤 01의 가상환경에서 한 번 실행합니다.
4. 질문 두 가지가 나왔는지와 환불 지연 이유를 자료 없이 단정했는지 확인합니다.

실제 요청 한 건이 발생합니다. 반복 호출 전에 결과를 먼저 읽어 봅니다. 실행이 안 되면 [문자열 조립 워크숍](../03-prompt-practice/README.md)에서 같은 문장을 조립하는 연습을 할 수 있습니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 환불 문의와 질문 두 가지 조건을 사용합니다. Windows는 `.\.venv\Scripts\python.exe day-01/workshops/01-customer-questions/solution.py`, macOS는 `.venv/bin/python day-01/workshops/01-customer-questions/solution.py`로 `.env`를 저장한 뒤 01의 가상환경에서 실행합니다. 실제 요청 한 건이 발생합니다.

</details>

모델을 비교하는 활동지는 [compare-models.md](compare-models.md)에 있습니다. 실제 두 제공사 연결을 배우는 Day 02 이후에 선택해 사용합니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
