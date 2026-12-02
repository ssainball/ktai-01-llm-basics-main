# 이 코드는 학습 방법을 구분하는 표입니다. 실제 학습이나 API 호출은 하지 않습니다.
# 사전에서 방법 이름을 선택하면 가중치 변경 여부와 준비할 자료를 확인합니다.
METHOD = "finetune"
METHODS = {
    "prompt": {"name": "프롬프트 수정", "updates_weights": False, "material": "요청할 지시와 문의"},
    "rag": {"name": "RAG", "updates_weights": False, "material": "검색할 안내 문서"},
    "finetune": {"name": "파인튜닝", "updates_weights": True, "material": "학습용 입력·정답 예제"},
}
if METHOD not in METHODS:
    raise SystemExit("METHOD는 prompt, rag, finetune 중 하나로 적어 주세요.")
choice = METHODS[METHOD]
print("방법:", choice["name"])
print("가중치 변경:", choice["updates_weights"])
print("준비할 자료:", choice["material"])
