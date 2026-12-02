# 같은 폴더의 local_api.py에서 로컬 모델 연결 기능을 가져옵니다.
from local_api import call_local

MODEL = "hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M"
QUESTION = "배송 예정일이 지났어요."
prompt = f"고객이 먼저 확인할 항목 한 가지를 한국어로 안내하세요.\n문의: {QUESTION}"
print("모델:", MODEL)
print("문의:", QUESTION)
print("답변:", call_local(MODEL, prompt))
