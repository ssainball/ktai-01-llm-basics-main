# 문자열 두 개를 합쳐 모델에 보낼 입력을 보는 예제입니다. API 요청은 없습니다.
question = "배송 예정일이 지났어요."
instruction = "한국어 한 문장으로 안내하세요."
# f 문자열은 중괄호 안의 값을 넣고, \n은 줄을 바꿉니다.
prompt = f"{instruction}\n문의: {question}"
print(prompt)
