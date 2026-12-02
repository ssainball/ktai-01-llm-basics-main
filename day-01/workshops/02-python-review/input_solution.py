question = input("고객 문의를 입력하세요> ").strip()

if not question:
    print("문의를 입력해 주세요.")
else:
    print("첫 확인 단계 한 가지를 한국어로 안내하세요.")
    print(f"문의: {question}")
