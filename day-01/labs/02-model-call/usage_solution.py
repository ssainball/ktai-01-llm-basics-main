# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model

# 실행할 때마다 실제 요청 한 건이 발생합니다. 먼저 첫 OpenAI 호출까지 마치세요.
# 학생은 QUESTION 한 줄을 바꾸고 사용량이 달라지는지 관찰합니다.
QUESTION = "이번 달 요금이 왜 늘었나요?"
INSTRUCTION = "고객이 먼저 확인할 항목 한 가지를 한국어 한 문장으로 안내하세요."
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"
if not QUESTION.strip():
    raise SystemExit("QUESTION에 가상 고객 문의를 적어 주세요.")
print("실행 모드: OpenAI API · 사용량 확인")
print("보낸 입력:", prompt)
# True는 함수에게 usage도 출력해 달라는 선택입니다. 키 자체는 출력하지 않습니다.
answer = call_model(prompt, show_usage=True)
print("답변:", answer)
print("참고: 사용량은 개수입니다. 최종 비용은 모델 요금표와 계정 Usage/Billing에서 확인하세요.")
