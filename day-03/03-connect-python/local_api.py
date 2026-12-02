# JSON은 요청·응답을 주고받는 데이터 형식입니다. Python 기본 기능으로 변환합니다.
import json
# urllib는 Python 기본 HTTP 기능입니다. 별도의 ollama 패키지를 설치하지 않습니다.
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def call_local(model, prompt):
    # stream=False로 답변을 여러 조각 대신 한 번의 JSON 응답으로 받습니다.
    payload = {"model": model, "prompt": prompt, "stream": False,
               "options": {"num_predict": 256}}
    request = Request("http://127.0.0.1:11434/api/generate",
                      data=json.dumps(payload).encode("utf-8"),
                      headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=180) as response:
            answer = json.load(response).get("response", "")
    except HTTPError as error:
        raise SystemExit(f"Ollama 요청 실패 (HTTP {error.code}). 모델 태그와 ollama list를 확인하세요.") from None
    except (URLError, TimeoutError, OSError):
        raise SystemExit("Ollama 연결 실패 또는 시간 초과. Docker Desktop과 ktai-ollama 상태를 확인하세요.") from None
    except (ValueError, AttributeError):
        raise SystemExit("Ollama 응답 형식을 읽지 못했습니다. 로컬 서버 주소와 모델 상태를 확인하세요.") from None
    if not isinstance(answer, str) or not answer.strip():
        raise SystemExit("로컬 모델의 텍스트 답변이 비어 있습니다.")
    return answer



def print_and_save(model, question, instruction):
    # Path와 perf_counter는 Python 기본 기능입니다. 결과 저장과 시간 측정은 준비 코드입니다.
    from pathlib import Path
    from time import perf_counter

    if not question.strip():
        raise SystemExit("고객 문의를 적어 주세요.")
    prompt = f"{instruction}\n문의: {question}"
    start = perf_counter()
    record = {"provider": "Ollama", "model": model, "prompt": prompt}
    try:
        record.update(status="answered", answer=call_local(model, prompt))
    except SystemExit as error:
        # 이전 성공 결과가 최신 결과처럼 남지 않도록 실패도 저장합니다.
        record.update(status="error", error=str(error))
    record["seconds"] = round(perf_counter() - start, 3)
    root = Path(__file__).resolve().parents[2]
    path = root / "outputs/day-03-local-response.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print("모델:", model)
    print("보낸 입력:", prompt)
    print("상태:", record["status"])
    print("답변:", record.get("answer", record.get("error")))
    print("저장 위치:", path)
    if record["status"] == "error":
        raise SystemExit("연결 실패를 결과 파일에 기록했습니다. 안내를 확인하고 다시 실행하세요.")
