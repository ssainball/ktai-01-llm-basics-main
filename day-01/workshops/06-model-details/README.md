# 선택 워크숍 06 · 모델의 문맥 처리

[워크숍 목록](../README.md) · [질문 처리 단원](../../03-how-llm-works/README.md)

모델이 어느 위치를 참고할 수 있는지 작은 목록으로 확인합니다. 실제 BERT·GPT 모델이나 Attention 점수를 계산하는 예제는 아닙니다.

[attention_visibility.py](attention_visibility.py)를 열어 ▶로 실행합니다. 기본 POSITION은 1로 두 번째 항목입니다. BERT 목록에는 네 항목, GPT 목록에는 앞의 두 항목이 표시됩니다. POSITION만 2로 바꿔 다시 실행하면 GPT 목록이 세 항목으로 늘고 BERT 목록은 같습니다.

<details>
<summary>문맥 범위 솔루션 보기</summary>

[attention_solution.py](attention_solution.py)는 POSITION 2를 사용합니다. ▶로 실행합니다.

</details>

[prediction_positions.py](prediction_positions.py)는 가린 자리와 이어 쓰기 입력을 출력합니다. [solution.py](solution.py)는 배송 상황으로 바꾼 예입니다. 실제 모델을 호출하지 않습니다.

더 읽고 싶다면 [문맥과 다음 토큰](language-practice.md), [개념 연결 복습](concept-review.md)을 선택합니다. 모델 내부를 직접 구현하는 과제가 아니라 사용하는 LLM의 처리 방식을 이해하기 위한 활동입니다.
