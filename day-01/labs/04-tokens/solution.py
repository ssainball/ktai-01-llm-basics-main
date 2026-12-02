# decimal은 Python 기본 모듈입니다. 금액을 소수 문자열로 계산할 때 사용합니다.
# Decimal은 설치할 외부 라이브러리가 아니며 실제 API를 호출하지 않습니다.
from decimal import Decimal

# 아래 개수와 단가는 계산 연습을 위한 가정입니다. 실제 모델 가격이 아닙니다.
INPUT_TOKENS = 1000
OUTPUT_TOKENS = 400  # 출력만 두 배로 바꾼 답안입니다. 입력 비용은 그대로입니다.
INPUT_PRICE_PER_MILLION = Decimal("1")  # 입력 100만 토큰당 가상 1달러
OUTPUT_PRICE_PER_MILLION = Decimal("4")  # 출력 100만 토큰당 가상 4달러
REQUESTS = 30  # 똑같은 사용량의 요청을 30번 했다고 가정합니다.

if INPUT_TOKENS < 0 or OUTPUT_TOKENS < 0 or REQUESTS < 1:
    raise SystemExit("토큰 수는 0 이상, 요청 횟수는 1 이상으로 적어 주세요.")
MILLION = Decimal("1000000")
# 입력과 출력은 서로 다른 단가로 계산한 뒤 합칩니다.
input_cost = INPUT_TOKENS / MILLION * INPUT_PRICE_PER_MILLION
output_cost = OUTPUT_TOKENS / MILLION * OUTPUT_PRICE_PER_MILLION
request_cost = input_cost + output_cost
print("실행: 가상 단가 계산 · API 요청이나 결제 없음")
print(f"입력 비용: {input_cost:.4f} 달러")
print(f"출력 비용: {output_cost:.4f} 달러")
print(f"한 번 합계: {request_cost:.4f} 달러")
print(f"{REQUESTS}번 합계: {request_cost * REQUESTS:.4f} 달러")
