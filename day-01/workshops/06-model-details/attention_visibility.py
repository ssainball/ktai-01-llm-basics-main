# 실제 신경망을 실행하지 않고 어느 위치를 참고할 수 있는지 표시하는 예제입니다.
# 항목 하나를 토큰 한 개라고 가정한 설명용 목록입니다.
TOKENS = ["요금을", "확인하려면", "청구서가", "필요합니다"]
POSITION = 1  # Python의 순서는 0부터 시작하므로 두 번째 토큰을 선택합니다.
if not 0 <= POSITION < len(TOKENS):
    raise SystemExit("POSITION은 0부터 3까지의 정수로 적어 주세요.")

# BERT의 양방향 Self-Attention: 현재 입력의 모든 위치를 참고할 수 있습니다.
bert_visible = TOKENS
# GPT의 Causal Self-Attention: 현재 위치와 그 앞쪽만 참고할 수 있습니다.
gpt_visible = TOKENS[: POSITION + 1]
print("선택 위치:", POSITION, TOKENS[POSITION])
print("BERT 참고 가능:", bert_visible)
print("GPT 참고 가능:", gpt_visible)
print("주의: 참고 가능 범위이며 실제 Attention 가중치나 답변을 계산한 결과는 아닙니다.")
