# 선택 복습 · Python으로 문의를 한 줄씩 읽기

![문의 딕셔너리에서 번호와 본문을 이름으로 꺼내는 그림](../../../assets/images/question-record-anatomy.svg)

[← Day 01](../../README.md)

## 문의를 한 줄 출력하고 변수에 담기

저장소 최상위 폴더에서 차례대로 실행합니다.

실행할 파일은 [01-print-message.py](01-print-message.py) → [02-message-variable.py](02-message-variable.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/02-python-review/01-print-message.py
python day-01/workshops/02-python-review/02-message-variable.py
```

</details>

첫 파일은 문의 문장만 출력합니다. 두 번째 파일은 문장을 `message`라는 변수에 담고, 화면에 안내 문구와 함께 보여 줍니다. 두 번째 파일의 문장만 배송 문의로 바꿔 변수에 저장된 값이 출력에 어떻게 나타나는지 확인하세요.

## 문의 번호와 본문을 함께 담기

VS Code에서 `day-01/workshops/02-python-review/question.py`를 열고 `question`이 어디에서 만들어지고 어디에서 사용되는지 찾습니다. `question["message"]`는 딕셔너리에서 문의 내용을 꺼내는 표현입니다.

[question.py](question.py)를 열어 ▶로 실행합니다. 예제에서 `KT-101`과 요금 문의가 출력되면 실행 위치가 맞습니다.

1. 번호를 `KT-102`로만 바꾼 뒤 어느 줄이 달라질지 예상하고 실행합니다.
2. 문의도 `상품이 아직 도착하지 않았어요.`로 바꿉니다. 키인 `message`와 그 키에 담긴 값을 구분합니다.
3. `question["message"]`의 `message`를 잠시 `text`로 바꿔 실행합니다. 오류 마지막 줄의 `KeyError`가 어느 키를 가리키는지 찾고 복구합니다.

**완료 기준** — 채팅에 자신의 문의 번호와 바꾼 문구를 올리고, 딕셔너리의 키와 값을 각각 하나씩 말할 수 있습니다.

## 키가 없을 때의 오류를 따로 실행하기

실행할 파일은 [03-find-missing-key.py](03-find-missing-key.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/02-python-review/03-find-missing-key.py
```

</details>

이 파일은 일부러 `KeyError: 'text'`를 일으킵니다. 앞에 출력된 키 목록과 오류 마지막 줄을 대조한 뒤 코드의 `text`를 `message`로 바꿔 다시 실행하세요.

## 출력에서 두 값을 찾아보기

```text
문의 번호: KT-101
문의 내용: 이번 달 요금이 지난달보다 많이 나왔어요.
```

`question["id"]`는 문의 번호를, `question["message"]`는 본문을 꺼냅니다. 본문만 바꾸면 번호는 그대로입니다. `KeyError: 'text'`가 나면 문자열의 내용보다, 대괄호에 쓴 **키 이름**이 딕셔너리에 있는지 확인합니다.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

문의 번호만 KT-102로 바꾼 예시입니다. 본문과 번호를 읽는 키는 같습니다.

[한글 주석이 있는 solution.py](solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
