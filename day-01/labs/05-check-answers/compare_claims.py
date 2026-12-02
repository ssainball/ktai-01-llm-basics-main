# 다음 값은 실제 고객 정보가 아니라 수업에서 제공한 가상 청구 자료입니다.
previous_total = 32000
current_total = 35000
charges = {"부가서비스": 3000}

# 금액 주장은 청구서에서 직접 계산할 수 있습니다.
claimed_difference = 3000
print("차액이 맞는가?", current_total - previous_total == claimed_difference)

# 원인 주장을 확인하려면 해당 항목의 근거가 자료에 있어야 합니다.
for claimed_reason in ("부가서비스", "데이터 초과 사용"):
    print(claimed_reason, "항목 있음" if claimed_reason in charges else "자료로 확인할 수 없음")
