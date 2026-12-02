# Python 기본 제공 json 모듈을 불러옵니다. JSON 형식의 문의와 결과를 Python 데이터로 바꾸거나 파일에 저장할 때 사용합니다. 추가 설치는 필요 없습니다.
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


URL = "http://127.0.0.1:11434/api/generate"

def ask_ollama(model, question):
    question = question.strip()
    if not question:
        raise SystemExit("고객 문의를 입력하세요. 공백만 있는 문의는 모델에 보내지 않습니다.")
    # 모델 이름과 문의를 JSON에 담습니다. stream=False는 답변을 한 번에 받는 설정입니다.
    payload = {
        "model": model,
        "prompt": f"고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요.\n문의: {question}",
        "stream": False,
        "options": {"num_predict": 256},
    }
    request = Request(
        URL,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    # Ollama가 돌려준 JSON에서 답변 텍스트만 꺼냅니다.
    with urlopen(request, timeout=180) as response:
        data = json.load(response)
    if not isinstance(data, dict):
        raise SystemExit("Ollama 응답 형식이 다릅니다. 서버 주소와 컨테이너 상태를 확인하세요.")
    answer = data.get("response", "")
    if not isinstance(answer, str) or not answer.strip():
        raise SystemExit("모델의 텍스트 답변이 비어 있습니다. 모델 상태와 출력 길이를 확인하세요.")
    return answer


def print_answer(model, question):
    try:
        answer = ask_ollama(model, question)
    except HTTPError as error:
        raise SystemExit(f"Ollama 요청 실패 (HTTP {error.code}). ollama list의 모델 태그와 MODEL 값을 확인하세요.") from None
    except (URLError, TimeoutError, OSError) as error:
        raise SystemExit(f"Ollama에 연결하지 못했거나 응답 시간이 초과되었습니다: {error}") from None

    except (ValueError, KeyError, AttributeError):
        raise SystemExit("Ollama 응답 JSON을 읽지 못했습니다. 서버 주소와 컨테이너 상태를 확인하세요.") from None

    print(f"모델: {model}")
    print(f"문의: {question}")
    print(f"답변: {answer}")
