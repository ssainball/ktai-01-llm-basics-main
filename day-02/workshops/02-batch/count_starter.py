# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path

# 이 파일 위치에서 교과 최상위를 찾아 랩이 저장한 결과를 읽습니다.
root = Path(__file__).resolve().parents[3]
path = root / "outputs/day-02-batch.json"
if not path.exists():
    raise SystemExit("같은 워크숍의 run_batch.py를 먼저 실행해 결과 파일을 만드세요.")
# 파일 읽기·형식 확인은 준비 코드입니다. 학생은 아래 누적 줄만 바꿉니다.
try:
    rows = json.loads(path.read_text(encoding="utf-8"))
except (OSError, ValueError):
    raise SystemExit("집계할 JSON을 읽지 못했습니다. run_batch.py가 만든 결과 파일을 확인하세요.") from None
allowed = {"answered", "blank", "limit", "error"}
if not isinstance(rows, list) or any(not isinstance(row, dict) or row.get("status") not in allowed for row in rows):
    raise SystemExit("집계할 상태가 올바르지 않습니다. run_batch.py로 결과를 다시 만들거나 수정한 JSON을 확인하세요.")
counts = {"answered": 0, "blank": 0, "limit": 0, "error": 0}
for row in rows:
    status = row["status"]
    # TODO: 0 대신 현재 counts[status]에 1을 더한 값을 넣으세요.
    counts[status] = 0
for status, count in counts.items():
    print(status, count)
print("전체:", len(rows))
