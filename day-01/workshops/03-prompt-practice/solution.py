# 실습 후 비교하는 답안입니다. instruction 한 줄을 질문 두 개 요청으로 바꾼 예시입니다.
# 지시는 답변에 바라는 동작이고, 문의는 고객이 입력한 데이터입니다.
instruction = "원인을 파악하는 확인 질문 두 개를 한국어로 작성하세요."
question = input("고객 문의를 입력하세요> ")
# f-string의 중괄호에 각각 값을 넣고 줄바꿈으로 지시와 문의를 나눕니다.
prompt = f"지시: {instruction}\n문의: {question}"

print(prompt)
