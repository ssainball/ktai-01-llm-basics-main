# 같은 폴더의 api.py에서 OpenAI 연결 함수를 가져옵니다.
from api import call_model

# 직접 수정할 곳 1: 고객의 가상 문의입니다.
question = "이번 달 요금이 지난달보다 많이 나왔어요."
# 직접 수정할 곳 2: 모델에게 원하는 답변 방식을 설명합니다.
instruction = "고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요."

# f 문자열은 중괄호 안의 값을 넣습니다. 두 줄을 합쳐 같은 입력으로 전송합니다.
prompt = f"{instruction}\n문의: {question}"
if not question.strip():
    raise SystemExit("문의가 비어 있습니다. question에 문의를 적어 주세요.")
# 실행할 때마다 실제 요청 한 건이 발생합니다. 키는 api.py가 환경 변수에서 읽습니다.
answer = call_model(prompt)
print("실행 모드: API")
print("보낸 입력:", prompt)
print("답변:", answer)
