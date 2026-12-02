# Python 기본 모듈입니다. --live 같은 실행 옵션을 읽는 준비 코드입니다. 기본 실습에서는 옵션을 생략할 수 있습니다.
import argparse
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



DEFAULT_INSTRUCTION = "당신은 고객 상담 담당자입니다. 첫 확인 단계 한 가지를 한국어로 안내하세요."
DEFAULT_QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
DEMO_ANSWER = "먼저 청구서에서 지난달과 달라진 항목을 확인해 주세요."


def call_model(prompt, show_usage=False):
    # 키와 모델 ID는 .env에서 불러온 환경 변수에서 읽고 화면에는 출력하지 않습니다.
    model = os.environ.get("OPENAI_MODEL", "").strip()
    if not model or not os.environ.get("OPENAI_API_KEY", "").strip():
        raise SystemExit("최상위 .env에 OPENAI_MODEL과 OPENAI_API_KEY를 입력하고 저장하세요. SETUP.md를 참고하세요.")

    # 데모에서는 이 함수가 실행되지 않아 openai 패키지 없이도 예제를 볼 수 있습니다.
    try:
        # 설치한 OpenAI SDK에서 연결 함수와 오류 종류를 가져옵니다. 실제 API 모드에서만 필요합니다.
        from openai import APIConnectionError, APIStatusError, OpenAI
    except ImportError:
        raise SystemExit("OpenAI 패키지를 설치하세요. SETUP.md를 참고하세요.") from None

    # 입력 문자열을 모델에 한 번 보내고 응답의 텍스트를 꺼냅니다.
    try:
        client = OpenAI(timeout=30, max_retries=0)
        response = client.responses.create(
            model=model,
            input=prompt,
            max_output_tokens=512,
            store=False,
        )
    except APIStatusError as error:
        raise SystemExit(f"API 요청 실패 (HTTP {error.status_code}). 계정과 모델 설정을 확인하세요.") from None
    except APIConnectionError:
        raise SystemExit("API에 연결하지 못했습니다. 인터넷 연결을 확인하세요.") from None

    # 선택 실습에서만 사용량을 보여 줍니다. 기본 호출의 답변 반환 방식은 같습니다.
    # usage는 이번 요청에서 처리한 개수이며 모델별 단가나 최종 청구액이 아닙니다.
    if show_usage:
        usage = getattr(response, "usage", None)
        if usage is None:
            print("토큰 사용량: 이 응답에 usage가 제공되지 않았습니다.")
        else:
            print("입력 토큰:", usage.input_tokens)
            print("출력 토큰:", usage.output_tokens)
            print("전체 토큰:", usage.total_tokens)
            input_details = getattr(usage, "input_tokens_details", None)
            output_details = getattr(usage, "output_tokens_details", None)
            # 상세 수치는 입력·출력에 포함된 부분입니다. 합계에 다시 더하지 않습니다.
            cached = getattr(input_details, "cached_tokens", None)
            reasoning = getattr(output_details, "reasoning_tokens", None)
            if cached is not None:
                print("입력 중 캐시 토큰:", cached)
            if reasoning is not None:
                print("출력 중 추론 토큰:", reasoning)

    if not response.output_text or not response.output_text.strip():
        raise SystemExit("텍스트 답변이 없습니다. 요청과 모델 설정을 확인하세요.")
    return response.output_text


def main():
    parser = argparse.ArgumentParser(description="고객 상담 문의에 대한 첫 LLM 호출")
    parser.add_argument("--live", action="store_true", help="실제 모델 API를 호출합니다.")
    parser.add_argument("--instruction", default=DEFAULT_INSTRUCTION, help="기본 답변 지시를 바꿉니다.")
    parser.add_argument("--question", default=DEFAULT_QUESTION, help="기본 고객 문의를 바꿉니다.")
    args = parser.parse_args()

    # A·B 비교에서는 --instruction만 바꿔 같은 문의를 두 번 실행합니다.
    prompt = f"{args.instruction}\n\n문의: {args.question}"
    if args.live:
        mode = "API"
        answer = call_model(prompt)
    else:
        mode = "데모"
        # 이 문장은 미리 적어 둔 데모이며 모델에서 생성된 답변이 아닙니다.
        answer = DEMO_ANSWER

    print(f"실행 모드: {mode}\n프롬프트:\n{prompt}")
    print(f"\n답변:\n{answer}")


if __name__ == "__main__":
    main()
