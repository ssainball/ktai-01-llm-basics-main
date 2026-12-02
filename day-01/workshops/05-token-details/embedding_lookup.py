# 벡터는 숫자 여러 개를 순서대로 담은 값입니다. 여기서는 Python 리스트로 표현합니다.
# 아래 숫자는 사람이 만든 2차원 설명용 값입니다. 실제 모델이 학습한 임베딩이 아닙니다.
VOCAB = {"요금": 1, "청구서": 2, "배송": 3}
EMBEDDINGS = {1: [1.0, 0.0], 2: [0.9, 0.1], 3: [0.0, 1.0]}
WORD = "요금"
COMPARE = "청구서"

# 토큰 → ID → 벡터 순서입니다. 모르는 토큰이면 안내하고 멈춥니다.
if WORD not in VOCAB or COMPARE not in VOCAB:
    raise SystemExit("WORD와 COMPARE는 요금, 청구서, 배송 중 하나로 적어 주세요.")
word_id = VOCAB[WORD]
other_id = VOCAB[COMPARE]
vector = EMBEDDINGS[word_id]
other = EMBEDDINGS[other_id]

# 두 벡터 사이의 제곱 거리입니다. 값이 작을수록 이 예제에서 가까운 위치입니다.
# 반복·계산 부분은 준비 코드입니다. 학생은 위 두 단어부터 바꿔 봅니다.
distance = sum((left - right) ** 2 for left, right in zip(vector, other))
print("선택:", WORD, "→ ID", word_id, "→ 벡터", vector)
print("비교:", COMPARE, "→ ID", other_id, "→ 벡터", other)
print("제곱 거리:", round(distance, 2))
print("주의: 실제 모델의 벡터 차원과 학습 결과는 이 예제와 다릅니다.")
