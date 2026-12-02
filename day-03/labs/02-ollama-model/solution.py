# json과 urllib는 Python 기본 기능입니다. 로컬 서버의 JSON 응답을 읽습니다.
import json
from urllib.request import urlopen
from urllib.error import URLError

try:
    with urlopen("http://127.0.0.1:11434/api/tags", timeout=10) as response:
        models = json.load(response)["models"]
except (URLError, TimeoutError, OSError):
    raise SystemExit("로컬 서버에 연결하지 못했습니다. Docker Desktop과 ktai-ollama를 켜 주세요.") from None
print("설치된 모델:")
for model in models:
    print(model["name"])
print("시작 모델 준비:", any(model["name"] == "qwen2.5:0.5b" for model in models))
