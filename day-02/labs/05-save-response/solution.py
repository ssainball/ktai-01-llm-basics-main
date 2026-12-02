# JSON과 Path는 Python에 포함된 기능입니다. 외부 라이브러리 설치는 없습니다.
import json
from pathlib import Path

# 학생은 이 메모 한 줄을 자신의 관찰로 바꿉니다. API 요청은 발생하지 않습니다.
MEMO = "자료 없이 배송 지연 원인을 단정한 문장이 있는지 확인했습니다."
ROOT = Path(__file__).resolve().parents[3]
source = ROOT / "outputs/day-02-provider-comparison.json"
if not source.exists():
    raise SystemExit("먼저 랩 04의 비교 결과를 준비하세요. 연결이 어렵다면 배우는 단원의 저장 예제로 연습합니다.")
try:
    records = json.loads(source.read_text(encoding="utf-8"))
except (OSError, ValueError):
    raise SystemExit("비교 결과를 읽지 못했습니다. 랩 04에서 만든 JSON 파일을 확인하세요.") from None
if not isinstance(records, list) or not records or any(not isinstance(row, dict) for row in records):
    raise SystemExit("비교 결과는 항목이 있는 JSON 목록이어야 합니다. 랩 04 결과를 확인하세요.")
# 파일 읽기·반복·저장은 준비된 부분입니다. 학생은 MEMO부터 바꿉니다.
lines = ["나의 비교 메모", MEMO, ""]
for row in records:
    lines.extend([str(row.get("provider", "제공사 없음")),
                  str(row.get("answer", row.get("error", "결과 없음"))), ""])
path = ROOT / "outputs/day-02-my-notes-solution.txt"
path.write_text("\n".join(lines), encoding="utf-8")
print("저장 위치:", path)
print("내 메모:", MEMO)
