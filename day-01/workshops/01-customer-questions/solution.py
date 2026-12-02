# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model

# 이번 랩에서는 문의를 고정하고 instruction 한 줄만 바꿉니다.
question = "주문을 취소했는데 아직 환불이 안 됐어요."
instruction = "확인 질문 두 가지를 한국어로 작성하세요."
prompt = f"{instruction}\n문의: {question}"
# 실행마다 실제 API 요청 한 건이 발생합니다.
print("보낸 입력:", prompt)
print("답변:", call_model(prompt))
