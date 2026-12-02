# 실습 후 비교하는 답안입니다. 기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.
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


# 비밀값의 내용 대신 설정 여부만 보여 줍니다.
for name in ("OPENAI_API_KEY", "OPENAI_MODEL"):
    configured = bool(os.environ.get(name, "").strip())
    print(f"{name}: {'설정됨' if configured else '비어 있음'}")
