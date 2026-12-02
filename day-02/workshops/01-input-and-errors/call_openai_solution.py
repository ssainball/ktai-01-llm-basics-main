# 실습 후 비교하는 답안입니다. 문의 앞뒤 공백을 정리하고 빈 입력은 API 호출 전에 검사하는 답안입니다. 기본은 데모입니다.
# Python 기본 모듈입니다. --live 같은 실행 옵션을 읽는 준비 코드입니다. 기본 실습에서는 옵션을 생략할 수 있습니다.
import argparse
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.

# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
parser.add_argument("--question", default="상품이 아직 도착하지 않았어요.")
args = parser.parse_args()

# 직접 코딩 워크숍에서 이 줄 위에 빈 문의 검사를 추가합니다.
message = args.question.strip()
if not message:
    parser.error("문의 본문을 입력하세요.")
prompt = f"먼저 확인할 항목 한 가지를 답하세요.\n\n문의: {message}"
print("모드:", "API" if args.live else "데모")
print(call_model(prompt) if args.live else "배송 조회 화면에서 최근 이동 기록을 확인해 주세요.")
