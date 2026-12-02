# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
instruction = "문의에 대해 먼저 확인할 항목 한 가지를 한국어로 답하세요."
question = "상품이 아직 도착하지 않았어요."

# 빈 줄을 넣어 모델이 읽을 지시와 문의 본문을 구분합니다.
request = f"{instruction}\n\n문의: {question}"
print(request)
