# 같은 문장 시작 부분으로 두 가지 입력 형식을 비교합니다.
prefix = "요금을 확인하려면"
suffix = "가 필요합니다."

# BERT 예시에는 빈칸 양쪽이 주어지고, GPT 예시에는 이어 쓸 앞부분만 주어집니다.
# 여기서는 두 형식을 출력하며 모델을 실행하지 않습니다.
print(f"BERT 입력 형식: {prefix} [MASK]{suffix}")
print(f"GPT 입력 형식: {prefix} …")
