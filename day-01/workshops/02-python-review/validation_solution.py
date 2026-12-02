# 실습 후 비교하는 답안입니다. 정상 문의 한 건과 빈 문자열 한 건을 추가했습니다. 유효한 문의는 3건입니다.
# 정상 문의, 양끝에 공백이 있는 문의, 공백만 있는 문의를 함께 검사합니다.
questions = [
    "배송 조회가 멈췄어요.",
    "",
    "이번 달 요금이 지난달보다 많이 나왔어요.",
    "  계정이 잠겼어요.  ",
    "   ",
]

# 반복을 시작하기 전에 건수를 한 번 초기화합니다.
valid_count = 0

for raw_question in questions:
    # 먼저 양끝 공백을 제거합니다. 공백만 있는 입력은 빈 문자열이 됩니다.
    question = raw_question.strip()
    if question:
        # !r로 원본의 공백을 표시하고, 정리 후 내용이 있는 문의만 셉니다.
        print(f"{raw_question!r} → 처리할 문의: {question}")
        valid_count += 1
    else:
        print(f"{raw_question!r} → 빈 문의")

print(f"유효한 문의: {valid_count}건")
