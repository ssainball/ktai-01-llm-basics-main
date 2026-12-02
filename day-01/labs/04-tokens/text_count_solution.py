# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
# 입력한 한 줄을 그대로 보관하므로 len(text)는 공백과 문장부호도 셉니다.
text = input("비교할 문장> ")
# split()은 공백 기준으로 문자열을 나눕니다. 모델 토큰을 세려면 토크나이저가 필요합니다.
pieces = text.split()

print(f"문자 수: {len(text)}")
print(f"공백 기준 조각 수: {len(pieces)}")
print(f"공백 기준 조각: {pieces}")
