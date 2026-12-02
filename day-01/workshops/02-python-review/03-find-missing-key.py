question = {"id": "KT-101", "message": "요금이 지난달보다 많이 나왔어요."}

# 딕셔너리에 저장된 키 이름만 먼저 확인합니다.
print("사용할 수 있는 키:", list(question))

# text가 목록에 없으므로 KeyError가 발생합니다. 실행 후 text를 message로 바꿔 보세요.
print(question["text"])
