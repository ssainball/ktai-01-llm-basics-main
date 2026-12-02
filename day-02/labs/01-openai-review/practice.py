# Day 01에서 사용한 연결 함수를 가져옵니다. 이 부분은 그대로 사용합니다.
# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model

# 학생은 아래 따옴표 안의 문의부터 바꿉니다.
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
INSTRUCTION = "고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요."
if not QUESTION.strip():
    raise SystemExit("QUESTION에 가상 고객 문의를 적어 주세요.")
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"
print("실행 모드: OpenAI API")
print("보낸 입력:", prompt)
print("답변:", call_model(prompt))
