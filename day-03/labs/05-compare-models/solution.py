# JSON과 Path는 Python 기본 기능으로 이전 실습의 결과를 읽습니다.
import json
from pathlib import Path

SHOW_ANSWERS = False  # False로 바꾸면 답변 대신 실행 조건과 상태를 먼저 봅니다.

root = Path(__file__).resolve().parents[3]
cloud = root / "outputs/day-02-provider-comparison.json"
local = root / "outputs/day-03-local-response.json"
if not cloud.exists() or not local.exists():
    raise SystemExit("먼저 Day 02 비교와 Day 03 로컬 호출 결과를 준비하세요.")
try:
    records = json.loads(cloud.read_text(encoding="utf-8"))
    local_record = json.loads(local.read_text(encoding="utf-8"))
except (OSError, ValueError):
    raise SystemExit("결과 파일을 읽지 못했습니다. JSON을 확인하거나 해당 랩을 다시 실행하세요.") from None
if not isinstance(records, list) or not records or not isinstance(local_record, dict):
    raise SystemExit("결과 파일 형식이 다릅니다. Day 02 비교와 Day 03 로컬 호출을 다시 확인하세요.")
records.append(local_record)
required = {"provider", "model", "status", "seconds", "prompt"}
if any(not isinstance(row, dict) or not required.issubset(row) for row in records):
    raise SystemExit("결과 파일에 필요한 항목이 없습니다. 해당 랩에서 생성한 파일을 사용하세요.")
# 준비된 구조입니다. 학생은 각 결과에서 지시와 문의가 같은지 확인합니다.
first_prompt = records[0]["prompt"]
for row in records:
    print(row["provider"], row["model"], row["status"], row["seconds"], "초")
    print("같은 입력:", row["prompt"] == first_prompt)
    if SHOW_ANSWERS:
        print("답변:", row.get("answer", row.get("error", "오류 결과 · 이전 랩 확인")))
