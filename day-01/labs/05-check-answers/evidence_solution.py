# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
# Python 기본 모듈입니다. --live 같은 실행 옵션을 읽는 준비 코드입니다. 기본 실습에서는 옵션을 생략할 수 있습니다.
import argparse
# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path


def show_bill():
    # 실행한 터미널의 위치와 관계없이 코드 옆의 가상 청구서를 읽습니다.
    bill_path = Path(__file__).with_name("sample_bill.json")
    with bill_path.open(encoding="utf-8") as file:
        bill = json.load(file)

    print("제공된 청구 자료: 가상 청구서")
    print(f'지난달 합계: {bill["previous_total_krw"]:,}원')
    print(f'이번 달 합계: {bill["current_total_krw"]:,}원')
    # 딕셔너리의 목록을 한 항목씩 읽어 청구 항목과 금액을 표시합니다.
    for item in bill["current_items"]:
        print(f'  {item["name"]}: {item["amount_krw"]:,}원')


def main():
    parser = argparse.ArgumentParser(description="같은 답변을 청구 자료 유무에 따라 비교합니다.")
    parser.add_argument("--with-bill", action="store_true", help="가상 청구서도 화면에 표시합니다.")
    args = parser.parse_args()

    # 두 실행에서 문의와 검토할 답변은 같습니다. 제공하는 자료만 바뀝니다.
    question = "이번 달 요금이 지난달보다 많이 나왔어요."
    sample_answer = "이번 달 요금이 지난달보다 늘었군요. 추가 요금은 데이터 초과 사용 때문입니다."
    print(f"문의: {question}")
    if args.with_bill:
        show_bill()
    else:
        print("제공된 청구 자료: (없음)")
    print(f"검토할 답변: {sample_answer}")


if __name__ == "__main__":
    main()
