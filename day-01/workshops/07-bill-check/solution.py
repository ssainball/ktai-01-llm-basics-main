# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path


# 랩 05와 같은 가상 청구서를 읽어 표의 숫자를 확인합니다.
bill_path = Path(__file__).resolve().parents[2] / "labs" / "05-check-answers" / "sample_bill.json"
with bill_path.open(encoding="utf-8") as file:
    bill = json.load(file)

previous = bill["previous_total_krw"]
current = bill["current_total_krw"]
difference = current - previous

# 기록에 적힌 합계가 항목을 직접 더한 값과 일치하는지 확인합니다.
item_total = 0
for item in bill["current_items"]:
    item_total += item["amount_krw"]
    print(f'{item["name"]}: {item["amount_krw"]:,}원')

print(f"지난달 대비 차액: {difference:,}원")
print(f"이번 달 항목 합계: {item_total:,}원")
print(f"기록한 합계와 일치: {item_total == current}")
