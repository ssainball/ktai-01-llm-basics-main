# 실습 후 비교하는 답안입니다. 문의별 처리 여부 뒤에 전체 정상·제외 건수를 추가한 예시입니다.
# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path

path = Path(__file__).resolve().parents[2] / "data" / "questions.json"
questions = json.loads(path.read_text(encoding="utf-8"))
for question in questions:
    # strip은 앞뒤 공백을 제거합니다. 공백만 있으면 빈 문자열이 됩니다.
    message = question["message"].strip()
    print(question["id"], "처리" if message else "제외")

# 유효한 문의를 다시 세어 전체 출력과 비교합니다.
valid_count = sum(bool(row["message"].strip()) for row in questions)
print("정상:", valid_count, "/ 제외:", len(questions) - valid_count)
