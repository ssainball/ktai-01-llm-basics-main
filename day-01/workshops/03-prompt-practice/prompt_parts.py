# 역할, 요청, 문의를 변수로 따로 만들면 무엇을 바꿨는지 쉽게 확인할 수 있습니다.
role = "당신은 고객 상담 담당자입니다."
instruction = "먼저 확인할 항목 한 가지를 안내하세요."
question = "이번 달 요금이 지난달보다 많이 나왔어요."

# 같은 문의에 대해 출력 형식만 바꿔 두 입력을 나란히 살펴봅니다.
for output_format in ("한 문장으로 답하세요.", "확인 항목을 번호 목록으로 답하세요."):
    print(f"{role}\n{instruction}\n{output_format}\n문의: {question}\n")
