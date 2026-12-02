# 입력을 먼저 확인하는 예제입니다. API 요청은 발생하지 않습니다.
raw_message = input("고객 문의> ")
# strip()은 앞뒤 공백을 제거합니다. 가운데 공백은 그대로 둡니다.
message = raw_message.strip()
# not message는 내용이 없는 문자열인지 확인하는 조건입니다.
if not message:
    print("문의 본문을 입력하세요.")
else:
    print("보낼 문의:", message)
