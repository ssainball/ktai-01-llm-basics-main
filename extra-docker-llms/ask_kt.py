# 같은 폴더의 ask_ollama.py에서 요청·출력 함수를 가져옵니다.
from ask_ollama import print_answer


# KT 믿:음에 보낼 문의를 바꾸려면 아래 QUESTION의 문장을 수정하세요.
MODEL = "hf.co/mykor/Midm-2.0-Mini-Instruct-gguf:Q4_K_M"
QUESTION = "이번 달 요금이 지난달보다 많이 나왔어요."


if __name__ == "__main__":
    print_answer(MODEL, QUESTION)
