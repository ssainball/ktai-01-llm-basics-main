# 선택 복습 · 직접 바꾼 조건으로 실제 답변 받기

[Day 01](../../README.md) · [첫 호출 랩](../../labs/02-model-call/README.md)

먼저 [workshop-02-prompt.py](workshop-02-prompt.py)를 ▶로 실행해 지시·문의가 합쳐지는 모습을 봅니다. 이 파일은 문자열만 출력합니다.

1. instruction 끝에 “고객이 바로 따라 할 수 있는 한국어 한 문장으로 답하세요.”를 추가하고 ▶로 확인합니다.
2. 같은 조건을 [first_openai.py](../../labs/02-model-call/first_openai.py)의 instruction에 넣습니다.
3. `.env`를 저장한 뒤 01의 가상환경에서 첫 호출 랩의 명령으로 실행합니다.
4. 문의는 그대로 두고 “확인 질문 두 개를 작성하세요.”로 지시만 바꿔 다시 호출합니다.
5. 답변의 질문 개수와 근거 없는 단정을 비교합니다.

문자열만 출력하는 실행과 실제 요청을 구분합니다. 실제 호출은 한 번 실행할 때 요청 한 건이며 사용 요금이 적용될 수 있습니다.

<details>
<summary>솔루션 보기</summary>

[문자열 조립 답안](manual_solution.py)은 ▶로 확인합니다. [실제 호출 답안](../../labs/02-model-call/question_solution.py)은 01의 가상환경에서 첫 호출 명령의 파일명을 question_solution.py로 바꿔 실행합니다.

</details>
