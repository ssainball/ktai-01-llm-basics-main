# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
# 두 비교 조건에서 고객 문의는 이 변수 하나를 사용합니다.
question = "이번 달 요금이 지난달보다 많이 나왔어요."
instructions = {
    "A": "첫 확인 단계 한 가지를 한국어로 안내하세요.",
    "B": "원인을 파악하는 확인 질문 두 개를 한국어로 작성하세요.",
}

# items()에서 조건 이름과 지시를 한 쌍씩 꺼냅니다. 이 예제는 모델을 호출하기 전에 입력을 비교합니다.
for label, instruction in instructions.items():
    print(f"[프롬프트 {label}]")
    print(f"지시: {instruction}\n문의: {question}\n")
