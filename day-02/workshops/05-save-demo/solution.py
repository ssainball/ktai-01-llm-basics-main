# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path

# 고정한 두 문의를 한 건씩 기록합니다. 실제 API 요청은 랩 05에서 진행합니다.
messages = ["요금이 지난달보다 많이 나왔어요.", "상품이 아직 도착하지 않았어요."]
records = []
for message in messages:
    records.append({"mode": "demo", "model": None, "question": message,
                    "answer": "문의에 관련된 내역을 확인해 주세요."})
# 답안은 별도 결과 파일을 사용합니다.
path = Path(__file__).resolve().parents[3] / "outputs/day-02-demo-practice.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
print("저장:", path, "/ 문의:", len(records), "건")
