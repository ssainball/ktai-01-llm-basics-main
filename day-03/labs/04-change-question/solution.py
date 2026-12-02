# 같은 폴더의 local_api.py에서 로컬 모델 연결 기능을 가져옵니다.
from local_api import print_and_save

MODEL = "qwen2.5:0.5b"
QUESTION = "배송 예정일이 지났어요."
INSTRUCTION = "확인 질문 두 가지를 한국어로 작성하세요."
# 이번 실행이 최신 로컬 비교 결과로 저장됩니다.
print_and_save(MODEL, QUESTION, INSTRUCTION)
