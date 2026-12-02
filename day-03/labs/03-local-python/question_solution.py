# JSON 저장과 파일 경로 처리는 Python 기본 기능입니다.
import json
from pathlib import Path
# perf_counter는 요청 전후의 경과 시간을 확인합니다.
from time import perf_counter
# 같은 폴더의 local_api.py에 준비한 HTTP 연결 함수를 가져옵니다.
# 같은 폴더의 local_api.py에서 로컬 모델 연결 기능을 가져옵니다.
from local_api import call_local

MODEL = "qwen2.5:0.5b"
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
INSTRUCTION = "고객에게 확인 질문 두 가지를 한국어로 작성하세요."
if not QUESTION.strip():
    raise SystemExit("문의가 비어 있습니다.")
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"
start = perf_counter()
record = {"provider": "Ollama", "model": MODEL, "prompt": prompt}
try:
    record.update(status="answered", answer=call_local(MODEL, prompt))
except SystemExit as error:
    # 실패한 최신 실행도 저장하여 이전 성공 기록을 이번 결과로 오해하지 않게 합니다.
    record.update(status="error", error=str(error))
record["seconds"] = round(perf_counter() - start, 3)
root = Path(__file__).resolve().parents[3]
path = root / "outputs/day-03-local-response.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
print("모델:", MODEL)
print("보낸 입력:", prompt)
print("상태:", record["status"])
print("답변:", record.get("answer", record.get("error")))
print("저장 위치:", path)

if record["status"] == "error":
    raise SystemExit("연결 실패를 결과 파일에 기록했습니다. 안내를 확인하고 다시 실행하세요.")
