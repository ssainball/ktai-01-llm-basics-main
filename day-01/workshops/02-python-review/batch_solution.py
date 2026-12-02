# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path


# 현재 터미널 위치와 관계없이 이 코드 옆의 예제 데이터를 찾습니다.
data_path = Path(__file__).with_name("questions.json")
with data_path.open(encoding="utf-8") as file:
    questions = json.load(file)

instruction = "고객이 바로 확인할 단계 한 가지를 한국어로 안내하세요."
prepared_count = 0

for question in questions:
    # JSON 배열의 각 항목은 번호와 문의 본문을 가진 딕셔너리입니다.
    message = question["message"].strip()
    if not message:
        print(f'{question["id"]}: 빈 문의를 건너뜁니다.')
        continue

    # 모델에 보낼 문자열을 만들기만 합니다. 화면 출력으로 입력을 검토합니다.
    prompt = f"지시: {instruction}\n문의: {message}"
    print(f'\n[{question["id"]}]\n{prompt}')
    prepared_count += 1

print(f"\n준비한 프롬프트: {prepared_count}건")
