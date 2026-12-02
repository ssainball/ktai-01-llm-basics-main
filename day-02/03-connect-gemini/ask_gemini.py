# 준비된 Gemini 연결 함수의 위치를 찾습니다. Python 기본 기능입니다.
# 같은 폴더의 준비된 Gemini 연결 함수를 가져옵니다.
# 같은 폴더의 gemini_api.py에서 Gemini 연결 함수를 가져옵니다.
from gemini_api import call_gemini

# 학생은 이 두 문자열부터 바꿉니다. 실제 요청 한 건이 발생합니다.
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
INSTRUCTION = "고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요."
if not QUESTION.strip():
    raise SystemExit("QUESTION에 가상 고객 문의를 적어 주세요.")
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"
print("실행 모드: Gemini API")
print("보낸 입력:", prompt)
print("답변:", call_gemini(prompt))
