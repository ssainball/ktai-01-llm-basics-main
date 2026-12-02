# sys는 Python 기본 모듈로 현재 실행 중인 Python의 경로를 확인합니다.
import sys
# importlib.util은 모듈을 실제로 사용하기 전에 설치 여부를 조회하는 기본 기능입니다.
from importlib.util import find_spec

print("현재 Python:", sys.executable)
print("가상환경:", "사용 중" if sys.prefix != sys.base_prefix else "기본 환경 · SETUP 확인")
print("OpenAI SDK:", "설치됨" if find_spec("openai") else "미설치 · SETUP 확인")

# 설치 이름은 python-dotenv이고 Python에서 불러올 때의 이름은 dotenv입니다.
print(".env 읽기 도구:", "설치됨" if find_spec("dotenv") else "미설치 · SETUP 확인")

# importlib.metadata는 설치된 패키지 정보를 조회하는 Python 기본 기능입니다.
# Gemini SDK를 실제로 실행하지 않고 설치 여부만 확인합니다.
from importlib.metadata import version, PackageNotFoundError
try:
    version("google-genai")
    print("Gemini SDK:", "설치됨")
except PackageNotFoundError:
    print("Gemini SDK:", "미설치 · SETUP 확인")
