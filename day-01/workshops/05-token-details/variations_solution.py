# 실습 후 비교하는 답안입니다. 물음표를 붙인 입력 한 건을 추가했습니다.
# 한 번에 한 특징만 바꿔서 문자 수와 공백 조각 수의 변화를 비교합니다.
variants = {
    "질문 추가": "요금 계산 오류?",
    "기본": "요금 계산 오류",
    "느낌표 추가": "요금 계산 오류!",
    "공백 하나 추가": "요금  계산 오류",
    "공백 제거": "요금계산오류",
}

for label, sentence in variants.items():
    # !r 표시는 공백 위치를 볼 수 있게 원문을 따옴표로 감쌉니다.
    print(f"{label}: {sentence!r}")
    print(f"  문자 수 {len(sentence)} / 공백 조각 수 {len(sentence.split())}")
