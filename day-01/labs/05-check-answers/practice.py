# 같은 폴더 evidence_review.py에 준비된 가상 청구서 출력 함수를 가져옵니다.
# 이 파일은 Python 기본 기능만 사용하며 API를 호출하지 않습니다.
from evidence_review import show_bill

# False는 자료 없음, True는 준비된 가상 청구서를 함께 표시하는 선택입니다.
SHOW_BILL = False
print("문의: 이번 달 요금이 왜 늘었나요?")
if SHOW_BILL:
    show_bill()
else:
    print("제공한 청구 자료: 없음")
print("검토할 답변: 추가 요금은 데이터 초과 사용 때문입니다.")
print("확인할 점: 청구 항목과 실제 사용량은 각각 어떤 자료로 확인할까요?")
