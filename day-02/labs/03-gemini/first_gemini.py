# os는 Python 기본 모듈입니다. 키를 코드에 적지 않고 현재 터미널에서 읽습니다.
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



def call_gemini(prompt):
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    model = os.environ.get("GEMINI_MODEL", "").strip()
    if not key or not model:
        raise SystemExit("최상위 .env에 GEMINI_API_KEY와 GEMINI_MODEL을 입력하고 저장하세요. Gemini 준비 단원을 참고하세요.")
    try:
        # google-genai로 설치한 SDK입니다. google.generativeai라는 예전 패키지와 구분합니다.
        from google import genai
        # errors는 API 오류를, types는 요청 설정을 만드는 기능을 제공합니다.
        from google.genai import errors, types
    except ImportError:
        raise SystemExit("01 가상환경에 최상위 requirements.txt를 설치하세요. SETUP.md를 참고하세요.") from None

    try:
        # with 블록을 벗어나면 연결을 정리합니다. timeout은 밀리초 단위입니다.
        with genai.Client(api_key=key, http_options=types.HttpOptions(timeout=30000)) as client:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(max_output_tokens=512),
            )
    except errors.APIError as error:
        # 전체 오류 메시지에는 요청 정보가 있을 수 있어 상태 코드만 출력합니다.
        raise SystemExit(f"Gemini 요청 실패 (HTTP {error.code}). 키·모델·무료 한도를 확인하세요.") from None
    except Exception:
        # 네트워크 오류도 키나 요청 전체를 화면에 출력하지 않고 중단합니다.
        raise SystemExit("Gemini 연결에 실패했습니다. 인터넷 연결과 SDK 설치를 확인하세요.") from None
    if not response.text or not response.text.strip():
        raise SystemExit("Gemini 텍스트 응답이 없습니다. 질문이나 모델 설정을 확인하세요.")
    return response.text


if __name__ == "__main__":
    question = "이번 달 요금이 지난달보다 많이 나왔어요."
    instruction = "고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요."
    # 빈 문의를 보내기 전에 멈춥니다. 학생은 위 두 문자열부터 바꿔 봅니다.
    if not question.strip():
        raise SystemExit("문의가 비어 있습니다.")
    prompt = f"{instruction}\n문의: {question}"
    print("보낸 입력:", prompt)
    print("실행 모드: Gemini API")
    print("답변:", call_gemini(prompt))
