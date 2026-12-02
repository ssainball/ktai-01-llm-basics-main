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
