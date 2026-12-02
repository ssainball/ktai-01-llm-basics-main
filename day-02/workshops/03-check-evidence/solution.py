# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
previous = 32000
items = {"기본료": 32000, "부가서비스": 3000}

# 답변 속 금액을 그대로 믿지 않고 항목의 합으로 다시 계산합니다.
total = sum(items.values())
difference = total - previous
for claimed in (3000, 5000):
    print(f"답변 주장 {claimed:,}원 / 실제 차액 {difference:,}원 / 일치: {claimed == difference}")
print("청구 자료에는 데이터 초과 사용 기록이 없습니다.")
