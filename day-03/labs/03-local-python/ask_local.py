# 같은 폴더의 local_api.py에서 로컬 모델 연결 기능을 가져옵니다.
from local_api import print_and_save

# 학생은 이 세 문자열 중 안내된 한 줄만 바꿉니다.
MODEL = "qwen2.5:0.5b"
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."
INSTRUCTION = "고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요."
# 로컬 모델에 실제 요청 한 건을 보내고 이번 결과를 저장합니다.
print_and_save(MODEL, QUESTION, INSTRUCTION)
