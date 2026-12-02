# 선택 워크숍 04 · 새로운 질문으로 두 API 비교

[Day 02](../../README.md)

오늘은 새 프로그램 전체를 만들기보다, 완성한 코드에 자신의 조건을 적용합니다.

1. [비교 랩](../../labs/04-compare-models/README.md)의 QUESTION에 요금·배송·환불 중 가상 문의 하나를 적습니다.
2. INSTRUCTION에 답변 언어와 확인 질문 개수를 적습니다.
3. 최상위 `.env`에 두 제공사의 키와 모델 ID를 저장하고 비교 프로그램을 실행합니다.
4. 두 결과의 prompt가 같은지, status가 answered인지 확인합니다. 실패했다면 오류 종류와 시도한 조치를 적습니다.
5. 질문 개수·근거 없는 단정·고객이 할 행동을 기준으로 짧은 비교표를 만듭니다.

보관할 결과는 수정한 코드, 가상 문의와 응답 기록, 비교표입니다. 키·.venv·실제 고객 정보를 올리지 않습니다. Gemini 무료 이용이 불가능했다면 OpenAI 실행 기록과 제공된 Gemini 결과의 검토를 제출하고 본인이 호출하지 않았음을 적습니다.

복습을 더 하고 싶다면 [배치 과제](../02-batch/assignment.md)를 진행합니다. 여러 문의 처리는 핵심 두 제공사 연결을 마친 다음 선택합니다.

<details>
<summary>예시 답안 보기</summary>

[solution.py](solution.py)는 환불 문의와 확인 질문 한 가지를 두 API로 비교하는 예시입니다. 최상위 `.env`에 두 제공사의 키와 모델 ID를 저장한 뒤 01의 가상환경에서 Windows는 `.\.venv\Scripts\python.exe day-02/workshops/04-compare-questions/solution.py`, macOS는 `.venv/bin/python day-02/workshops/04-compare-questions/solution.py`로 실행합니다. 각 제공사에 실제 요청 한 건이 발생하며 결과는 `outputs/day-02-assignment.json`에 저장합니다. 수업 중 랩 04의 비교 파일은 덮어쓰지 않습니다.

[데모 저장 복습 답안](../05-save-demo/solution.py)은 API를 호출하지 않고 가상 문의 두 건을 `outputs/day-02-demo-practice.json`에 저장합니다. ▶로 실행할 수 있습니다. 비교표는 실제 모델이 쓴 문장을 근거로 작성합니다.

</details>

워크숍의 day-02-assignment.json은 수업 비교 프로그램이 자동으로 읽지 않습니다. 워크숍 결과는 파일을 직접 열어 비교합니다. Day 03 수업 비교는 수업 랩에서 만든 day-02-provider-comparison.json을 사용합니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

[gemini_api.py](gemini_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from gemini_api import call_gemini`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
