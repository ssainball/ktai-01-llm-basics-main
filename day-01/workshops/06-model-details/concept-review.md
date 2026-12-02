# 선택 복습 · 입력에서 학습까지 개념 연결하기

[Day 01](../../README.md) · [기본 동작 교안](../../03-how-llm-works/details.md)

오늘 헷갈렸던 항목 하나를 골라 예상 → 실행 → 설명 순서로 다시 확인합니다. 기본 예제와 한두 줄 수정만 사용합니다. 모두 수행할 경우 세 활동을 나누어 진행할 수 있습니다.

## 활동 A · 사전과 벡터

1. [vocabulary_ids.py](../05-token-details/vocabulary_ids.py)에서 TEXT를 `요금 환불 확인`으로 바꿉니다. 환불을 사전에 넣기 전에 어떤 ID가 나올지 예상합니다.
2. 실행 후 환불을 5번으로 추가하고 복원이 달라지는지 확인합니다.
3. [embedding_lookup.py](../05-token-details/embedding_lookup.py)에서 요금과 배송을 비교합니다. ID와 벡터가 각각 무엇인지 설명합니다.

## 활동 B · 참고 가능한 문맥

[attention_visibility.py](attention_visibility.py)의 POSITION을 0과 2로 바꿔 실행합니다. BERT와 GPT 중 어느 목록의 길이가 달라지는지 확인합니다. 이것이 실제 Attention 점수인지도 구분합니다.

## 활동 C · 무엇을 바꾸려는가?

다음 세 상황에 먼저 검토할 방법을 고르고 [learning_choices.py](../04-context-and-learning/learning_choices.py)의 METHOD를 바꿔 확인합니다.

- 답변을 한국어 두 문장으로 받고 싶습니다.
- 이번 달 새 요금 안내를 검색해 근거로 쓰고 싶습니다.
- 문의와 정답 라벨로 기존 모델의 가중치를 조정하고 싶습니다.

<details>
<summary>예시 답안 보기</summary>

A: 사전 추가 전 ID는 `[1, 0, 3]`, 추가 후 `[1, 5, 3]`입니다. [사전 답안](../05-token-details/vocabulary_solution.py), [벡터 답안](../05-token-details/embedding_solution.py)에서 비교합니다. 요금·배송의 설명용 제곱 거리는 2.0입니다.

B: BERT는 입력 네 항목을 참고할 수 있습니다. GPT는 POSITION 0에서 한 항목, 2에서 세 항목입니다. [문맥 답안](attention_solution.py)은 2를 사용합니다. 실제 Attention 비중은 계산하지 않습니다.

C: prompt, rag, finetune 순서입니다. [학습 방식 답안](../04-context-and-learning/learning_solution.py)은 finetune을 고릅니다. 앞의 두 방법은 요청 문맥을 바꾸고, 세 번째는 추가 학습에서 가중치를 바꿉니다. 실제 학습은 이번 예제에서 실행하지 않습니다.

</details>

## 활동 D · 답변 길이와 비용

[token_cost.py](../../labs/04-tokens/token_cost.py)를 ▶로 실행합니다. 가상 단가를 고정하고 OUTPUT_TOKENS만 200에서 400으로 바꿉니다. 총액이 두 배인지 먼저 예상하고 결과를 비교합니다. 실제 API를 호출하지 않습니다.

<details>
<summary>비용 활동 예시 답안</summary>

입력 비용은 0.0010달러로 그대로이고 출력 비용만 0.0008에서 0.0016달러로 늘어납니다. 합계는 0.0018에서 0.0026달러가 됩니다. [token_cost_solution.py](../../labs/04-tokens/token_cost_solution.py)를 ▶로 실행해 비교합니다. 특정 서비스의 실제 견적이 아닌 계산 연습입니다.

</details>
