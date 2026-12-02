# 선택 복습 · 프롬프트의 지시와 문의 조립하기

![답변 지시와 고객 문의가 프롬프트 한 문자열로 합쳐지는 과정](../../../assets/images/prompt-building-blocks.png)

[← Day 01](../../README.md)

`day-01/workshops/03-prompt-practice/build-prompt.py`를 열고 `instruction`, `question`, `prompt`가 각각 무엇을 담는지 찾아봅니다. `f"…{변수}…"`는 중괄호 위치에 변수 값을 넣고, `\n`은 줄을 바꿉니다.

실행할 파일은 [build-prompt.py](build-prompt.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/03-prompt-practice/build-prompt.py
```

</details>

1. 요금 문의를 입력하고 출력된 문자열을 읽습니다.
2. 다음 실행에서는 같은 문의를 넣고 `instruction`의 “첫 확인 단계 한 가지”를 “확인 질문 두 개”로 바꿉니다.
3. 처음과 두 번째 출력을 비교합니다. 문의가 같고 지시가 달라졌는지 확인합니다.

**완료 기준** — 출력에서 지시 줄과 문의 줄을 가리킬 수 있고, 모델에 전달할 전체 문자열은 `prompt`라고 말할 수 있습니다. 이 랩에서는 API 요청을 보내기 전의 입력을 확인합니다.

## 실행 결과 예

```text
지시: 첫 확인 단계 한 가지를 한국어로 안내하세요.
문의: 이번 달 요금이 많이 나왔어요.
```

출력의 첫 줄은 프로그램에서 정한 지시이고 둘째 줄은 학생이 입력한 문의입니다. `\n`을 없애면 두 내용이 한 줄에 붙습니다. 줄바꿈을 복구한 뒤 [워크숍 02](manual-practice.md)에서 지시만 바꿔 봅니다.


## 같은 문의에 답변 형식 두 가지 붙이기

실행할 파일은 [prompt_parts.py](prompt_parts.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/03-prompt-practice/prompt_parts.py
```

</details>

두 입력에서 역할, 요청, 문의가 같은지 확인합니다. 첫 형식을 “10단어 이내로 답하세요.”로 바꿔 다시 실행하세요. 어떤 줄이 바뀌었는지 확인하고, 같은 폴더의 지시 비교에 사용할 형식을 하나 고르세요.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

instruction 한 줄을 질문 두 개 요청으로 바꾼 예시입니다.

[한글 주석이 있는 solution.py](solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
