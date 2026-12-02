# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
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
parser.add_argument("--question", default="배송 예정일이 지났어요.")
args = parser.parse_args()
message = args.question.strip()
if not message:
    parser.error("문의 본문을 입력하세요.")

# 유료 요청 전에 기존 저장 파일을 먼저 확인합니다. 잘못된 파일은 덮어쓰지 않습니다.
path = Path(__file__).resolve().parents[3] / "outputs/day-02-responses.json"
try:
    records = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
except (OSError, ValueError):
    raise SystemExit("기존 응답 파일을 읽지 못했습니다. outputs/day-02-responses.json을 확인하거나 별도 이름으로 보관하세요.") from None
if not isinstance(records, list) or any(not isinstance(row, dict) for row in records):
    raise SystemExit("기존 응답 파일은 JSON 객체를 담은 목록이어야 합니다. 원본을 보관한 뒤 확인하세요.")
path.parent.mkdir(exist_ok=True)

# 화면에 출력하는 데서 한 단계 더 나아가, 문의와 답변을 JSON에 함께 남깁니다.
prompt = "먼저 확인할 항목 한 가지를 한국어로 답하세요.\n문의: " + message
record = {
    "mode": "api" if args.live else "demo",
    "model": os.environ.get("OPENAI_MODEL", "").strip() if args.live else None,
    "question": message,
    "answer": call_model(prompt) if args.live else "문의에 관련된 내역을 확인해 주세요.",
}
records.append(record)
path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{path} · 기록 {len(records)}건")
