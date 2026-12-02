# 선택 복습 · 유효한 문의 고르기

정상 문의와 건너뛴 문의를 분류합니다. [Day 02 목차](../../README.md)

현재 교과 폴더를 VS Code에서 열어 기본 예제는 ▶로 실행합니다. 옵션을 쓰는 명령은 터미널에서 진행합니다. 실제 API를 호출하는 경우 [가상환경과 키 설정](../../../SETUP.md#실시간-모델-호출)을 먼저 마칩니다.

실행할 파일은 [filter_questions.py](filter_questions.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-02/workshops/02-batch/filter_questions.py
```

</details>

1. 파일을 열고 어떤 값을 읽거나 만드는지 찾습니다.
2. 실행 결과를 확인합니다. 빈 문자열과 앞뒤에 공백이 붙은 정상 문의를 각각 추가해 비교하세요.
3. 변경 전후 결과에서 달라진 줄과 그 이유를 한 문장으로 기록합니다.

**완료 기준** — 실행한 파일, 입력과 관찰 결과를 자신의 말로 설명할 수 있습니다.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

문의별 처리 여부 뒤에 전체 정상·제외 건수를 추가한 예시입니다.

[한글 주석이 있는 filter_questions_solution.py](filter_questions_solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 filter_questions_solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
