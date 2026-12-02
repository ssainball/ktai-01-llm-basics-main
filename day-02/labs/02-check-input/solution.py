# 기본 구조는 제공됩니다. TODO 한 곳씩 고칩니다.
message = input("고객 문의> ").strip()  # 양끝 공백을 제거해 빈 입력을 확인합니다.
# not message는 정리한 문자열이 비었는지 확인합니다.
if not message:
    print("문의 본문을 입력하세요.")
else:
    print(f"먼저 확인할 항목 한 가지를 답하세요.\n문의: {message}")
