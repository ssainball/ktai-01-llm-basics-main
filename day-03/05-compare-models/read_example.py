# 비교표 형식을 익히는 설명용 예시입니다. 실제 측정 결과가 아닙니다.
examples = [
    {"name": "클라우드 API", "place": "제공사의 서버", "input": "같은 문의와 지시"},
    {"name": "로컬 모델", "place": "내 컴퓨터", "input": "같은 문의와 지시"},
]
for row in examples:
    print(row["name"], "/ 실행 위치:", row["place"], "/ 입력:", row["input"])
print("실제 비교는 모델명, 입력, 성공 여부와 답변을 함께 기록합니다.")
