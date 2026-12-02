# 실습 후 비교하는 답안입니다. 저장한 결과의 상태별 개수를 추가로 세는 예시입니다. 기본은 데모입니다.
# Python 기본 모듈입니다. --live 같은 실행 옵션을 읽는 준비 코드입니다. 기본 실습에서는 옵션을 생략할 수 있습니다.
import argparse
# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
# Python 기본 제공 os 모듈로 현재 실행 환경의 모델 ID와 키를 읽습니다. 키 자체는 출력하지 않습니다.
import os

# 준비 코드: 실행 위치와 관계없이 01 교과 최상위의 .env를 읽습니다.
# python-dotenv는 requirements.txt로 설치합니다. 기본 데모는 설치 없이도 볼 수 있습니다.
from pathlib import Path as _EnvPath
try:
    from dotenv import load_dotenv
except ImportError:
    pass
else:
    # 이전 터미널 값보다 학생이 .env에 저장한 값을 우선합니다.
    load_dotenv(_EnvPath(__file__).resolve().parents[3] / ".env", override=True, encoding="utf-8-sig")

# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path

# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
parser.add_argument("--limit", type=int, default=1, help="실제 API 요청의 최대 건수")
args = parser.parse_args()
if args.limit < 1:
    parser.error("--limit은 1 이상이어야 합니다.")

source = Path(__file__).resolve().parents[2] / "data" / "questions.json"
# 데이터를 수정하다 쉼표나 항목을 빠뜨렸을 때 API 호출 전에 안내합니다.
try:
    questions = json.loads(source.read_text(encoding="utf-8"))
except (OSError, ValueError):
    raise SystemExit("문의 JSON을 읽지 못했습니다. day-02/data/questions.json의 쉼표와 따옴표를 확인하세요.") from None
if not isinstance(questions, list) or any(
    not isinstance(row, dict) or not isinstance(row.get("id"), str) or not isinstance(row.get("message"), str)
    for row in questions
):
    raise SystemExit("각 문의에 문자열 id와 message가 필요합니다. 가상 데이터 형식을 확인하세요.")
results = []
attempts = 0
for question in questions:
    message = question["message"].strip()
    # 실제 호출 결과를 나중에 확인할 수 있도록 문의와 모델 ID도 함께 기록합니다.
    record = {
        "id": question["id"],
        "message": message,
        "mode": "api" if args.live else "demo",
        "model": os.environ.get("OPENAI_MODEL", "").strip() if args.live else None,
    }
    if not message:
        record["status"] = "blank"
    elif args.live and attempts >= args.limit:
        record["status"] = "limit"
    else:
        record["status"] = "answered"
        if args.live:
            attempts += 1
            try:
                record["answer"] = call_model("먼저 확인할 항목 한 가지를 답하세요.\n문의: " + message)
            except SystemExit as error:
                record.update(status="error", error=str(error))
        else:
            record["answer"] = "문의와 관련된 내역을 먼저 확인해 주세요."
    results.append(record)

output = Path(__file__).resolve().parents[3] / "outputs/day-02-batch.json"
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(output)

# 결과 파일에 저장한 상태를 기준으로 분류별 개수를 셉니다.
counts = {}
for row in results:
    status = row["status"]
    counts[status] = counts.get(status, 0) + 1
print("상태별 건수:", counts)
