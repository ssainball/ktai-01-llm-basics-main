# pathlib는 Python 기본 기능으로 현재 파일 옆의 안내 문서를 찾습니다.
from pathlib import Path

# False는 문의만, True는 준비된 안내 문서를 함께 표시합니다.
INCLUDE_GUIDE = False
print("지시: 제공된 정보로 먼저 확인할 항목을 알려 주세요.")
print("문의: 이번 달 요금이 지난달보다 많이 나왔어요.")
if INCLUDE_GUIDE:
    guide = Path(__file__).with_name("billing_guide.txt").read_text(encoding="utf-8")
    print("참고 문서:", guide)
print("이 파일은 입력을 보여 주며 API 요청이나 학습은 하지 않습니다.")
