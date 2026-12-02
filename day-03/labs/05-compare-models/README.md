# 랩 05 · 저장된 결과의 조건 확인하기

[배우는 단원](../../05-compare-models/README.md) · [랩 목록](../README.md)

[review_results.py](review_results.py)를 ▶로 실행합니다. Day 02의 두 API 비교 파일과 Day 03의 로컬 결과 파일을 읽습니다. 추가 API 요청은 보내지 않습니다.

## 첫 실행에서 보기

제공사·모델·상태·경과 시간과 `같은 입력: True/False`를 확인합니다. False라면 저장된 질문 또는 지시가 다르다는 뜻입니다. 실제 답변에 쓰인 단어가 다르다는 뜻이 아닙니다. 상태 error인 결과는 품질 점수와 구분합니다.

## 한 줄 바꾸기

```python
SHOW_ANSWERS = False
```

True를 False로 바꿔 다시 실행합니다. 긴 답변을 숨기고 실행 조건과 상태부터 볼 수 있습니다. 다시 True로 되돌리면 답변을 읽습니다.

결과 파일이 없거나 잘못된 형식이면 준비 안내가 나옵니다. 실행을 마치지 못한 학생은 [설명용 예제](../../05-compare-models/read_example.py)를 ▶로 실행하고 선생님 시연 결과와 구분해 기록합니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 SHOW_ANSWERS를 False로 바꿉니다. ▶로 실행합니다. 데이터의 입력 조건과 상태가 그대로이고 긴 답변 표시만 사라지는지 확인합니다.

</details>

오늘 사용한 모델명과 입력 조건, 답변에서 확인한 내용 하나를 적고 국내 모델 실습까지 끝났다면 Desktop의 **Containers → ktai-ollama → Stop**으로 중지합니다. PC 터미널 대안은 `docker stop ktai-ollama`입니다. 더 해 보고 싶으면 [선택 워크숍](../../workshops/README.md)을 엽니다.
