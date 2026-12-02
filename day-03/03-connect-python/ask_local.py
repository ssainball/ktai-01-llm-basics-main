# 로컬 연결 함수를 찾는 준비 코드입니다. Python 기본 기능입니다.
# 같은 폴더의 local_api.py에서 로컬 모델 연결 기능을 가져옵니다.
from local_api import call_local

# 이번에는 내 컴퓨터에서 실행 중인 모델로 질문합니다. API 키는 필요 없습니다.
MODEL = "qwen2.5:0.5b"
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
INSTRUCTION = "고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요."
if not QUESTION.strip():
    raise SystemExit("QUESTION에 사용자의 질문을 적어 주세요.")
prompt = f"{INSTRUCTION}\n문의: {QUESTION}"
print("모델:", MODEL)
print("답변:", call_local(MODEL, prompt))
