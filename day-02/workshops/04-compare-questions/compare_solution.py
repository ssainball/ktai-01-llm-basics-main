# json은 Python 기본 기능입니다. 비교 결과를 JSON 파일로 저장합니다.
import json
# os는 환경 변수에 설정한 모델 ID를 읽습니다. 키는 저장하지 않습니다.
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

from pathlib import Path
# perf_counter는 요청 전후의 경과 시간을 초 단위로 잽니다.
from time import perf_counter

ROOT = Path(__file__).resolve().parents[3]
# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model
# 같은 폴더의 gemini_api.py에서 Gemini 연결 함수를 가져옵니다.
from gemini_api import call_gemini

QUESTION = "주문을 취소했는데 아직 환불이 안 됐어요."
INSTRUCTION = "현재 확인된 사실과 추가로 물어볼 질문 한 가지를 구분해 한국어로 작성하세요."
# 두 제공사에 같은 문자열을 보냅니다. 실행 한 번에 각 API를 한 번씩 요청합니다.
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"
if not QUESTION.strip():
    raise SystemExit("문의가 비어 있습니다.")
results = []
for provider, variable, call in [("OpenAI", "OPENAI_MODEL", call_model), ("Gemini", "GEMINI_MODEL", call_gemini)]:
    start = perf_counter()
    row = {"provider": provider, "model": os.environ.get(variable, ""), "prompt": prompt}
    try:
        row.update(status="answered", answer=call(prompt))
    except SystemExit as error:
        # 한쪽이 실패해도 다른 쪽 결과를 남깁니다. 키는 기록하지 않습니다.
        row.update(status="error", error=str(error))
    row["seconds"] = round(perf_counter() - start, 3)
    results.append(row)
    print(provider, row["status"], row.get("answer", row.get("error")))
path = ROOT / "outputs/day-02-provider-comparison.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("저장 위치:", path)
