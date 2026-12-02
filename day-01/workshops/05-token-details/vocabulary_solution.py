# 사전은 "토큰: 번호" 쌍으로 값을 보관하는 Python 기본 자료형입니다.
# 아래 사전과 공백 기준 분리는 설명용입니다. GPT·BERT의 실제 토크나이저가 아닙니다.
VOCAB = {"[UNK]": 0, "요금": 1, "청구서": 2, "확인": 3, "배송": 4, "환불": 5}
TEXT = "요금 환불 확인"

# split()으로 나눈 조각을 이 작은 예제에서만 토큰으로 사용합니다.
tokens = TEXT.split()
ids = []
for token in tokens:
    # .get(이름, 기본값): 사전에 없으면 0번 [UNK]로 바꿉니다.
    ids.append(VOCAB.get(token, 0))

# 번호에서 토큰을 찾을 수 있도록 반대 방향의 사전도 준비합니다.
ID_TO_TOKEN = {number: token for token, number in VOCAB.items()}
restored = [ID_TO_TOKEN[number] for number in ids]
print("입력:", TEXT)
print("토큰:", tokens)
print("ID:", ids)
print("복원:", " ".join(restored))
print("주의: ID는 이름표입니다. 번호가 크다고 뜻이 더 크거나 비슷한 것은 아닙니다.")
