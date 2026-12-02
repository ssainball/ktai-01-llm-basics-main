# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path

root = Path(__file__).resolve().parents[3]
rows = json.loads((root / "day-02/data/questions.json").read_text(encoding="utf-8"))
# 원본 세 건이면 예시 세 건을 더합니다. 이미 과제로 문의를 추가했다면 현재 데이터를 사용합니다.
# 따라서 과제를 마친 뒤 답안을 실행해도 예시 문의가 다시 중복 추가되지 않습니다.
if len(rows) == 3:
    rows += [{"id": "KT-204", "message": "지난달보다 청구액이 늘었어요."},
             {"id": "KT-205", "message": "배송 조회가 멈췄어요."},
             {"id": "KT-206", "message": " "}]
records = []
counts = {"answered": 0, "blank": 0}
for row in rows:
    message = row["message"].strip()
    # 정리한 문자열에 내용이 있으면 처리 대상으로 셉니다.
    status = "answered" if message else "blank"
    counts[status] += 1
    records.append({"id": row["id"], "message": message, "mode": "demo", "status": status})
path = root / "outputs/day-02-batch-assignment.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
print("상태별:", counts)
print("차액:", 35000 - 32000, "원")
