# 선택 복습 · 문의 목록으로 입력 검사하기

![요금 문의, 공백이 붙은 문의, 공백뿐인 문의를 검사할 때 건수가 바뀌는 과정](../../../assets/images/question-validation-trace.png)

[← Day 01](../../README.md)

첫 호출 코드는 문의 한 건만 다뤘습니다. 이번에는 리스트의 여러 입력을 `for`로 꺼내고 `strip()`과 `if`로 처리 결과를 살펴봅니다.

실행할 파일은 [check-questions.py](check-questions.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/02-python-review/check-questions.py
```

</details>

1. 원래 코드에서 유효한 문의가 두 건, 빈 문의가 한 건으로 처리되는지 확인합니다.
2. `questions` 끝에 `"상품이 아직 도착하지 않았어요."`를 추가한 뒤 개수가 어떻게 변할지 먼저 예상합니다.
3. 이번에는 `""`를 추가합니다. 공백 세 칸과 빈 문자열이 같은 분기로 가는 이유를 설명합니다.
4. `repr(raw_question)`이 출력한 따옴표 안에서 입력의 공백을 찾아보세요. `strip()`은 양쪽 공백을 제거하고 문장 안 띄어쓰기는 유지합니다.

**완료 기준** — `strip()`을 먼저 적용해야 공백만 있는 문자열을 빈 문의로 처리할 수 있다는 점을 코드와 출력으로 보여 줍니다.

## 기본 데이터에서 기대할 결과

첫 문의와 두 번째 문의는 유효하고 세 번째는 빈 문의라서 **유효한 문의 2건**이 표시됩니다. `!r`로 표시되는 원본 문자열을 보고 양끝에 공백이 있는 두 번째 문의와 공백만 있는 세 번째 문의를 구분합니다.

`valid_count = 0`은 반복 전에 한 번 실행됩니다. 이 줄을 반복문 안으로 옮기면 각 입력을 검사할 때 개수가 초기화됩니다. 이 차이가 왜 생기는지 코드를 따라가 보세요.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

정상 문의 한 건과 빈 문자열 한 건을 추가했습니다. 유효한 문의는 3건입니다.

[한글 주석이 있는 validation_solution.py](validation_solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 validation_solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
