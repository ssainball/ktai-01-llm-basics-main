# 선택 워크숍 05 · 토큰 ID와 벡터

[워크숍 목록](../README.md) · [토큰 단원](../../04-tokens-and-cost/README.md)

숫자를 더 관찰하고 싶을 때 고르는 추가 활동입니다. 아래 사전과 벡터는 사람이 만든 작은 설명용 값이며 실제 모델의 토큰 ID·임베딩·과금 개수와 다릅니다. 별도 설치 없이 ▶로 실행합니다.

## 사전에 없는 단어 넣기

[vocabulary_ids.py](vocabulary_ids.py)를 실행합니다. TEXT를 `요금 환불 확인`으로 바꾸면 환불이 사전에 없어 ID가 `[1, 0, 3]`입니다. VOCAB에 `"환불": 5`를 추가하면 `[1, 5, 3]`으로 복원됩니다. 사전 항목 사이의 쉼표도 확인합니다.

<details>
<summary>사전 솔루션 보기</summary>

[vocabulary_solution.py](vocabulary_solution.py)는 환불을 추가한 예입니다. ▶로 실행합니다.

</details>

## 숫자 묶음 비교

[embedding_lookup.py](embedding_lookup.py)를 실행합니다. 기본값은 요금과 청구서이며 설명용 제곱 거리는 0.02입니다. COMPARE만 배송으로 바꾸면 2.0, 요금으로 바꾸면 0.0입니다. 반복 계산 부분은 제공된 코드를 사용합니다. 실제 모델의 벡터 의미와 차원이 이 예제와 같다고 해석하지 않습니다.

<details>
<summary>벡터 솔루션 보기</summary>

[embedding_solution.py](embedding_solution.py)는 배송과 비교합니다. ▶로 실행해 2.0을 확인합니다.

</details>

공백·문장부호도 관찰하려면 [문장 변형 연습](variations.md)을 선택합니다. 실제 토큰 수는 같은 모델의 토크나이저로 별도 확인합니다.
