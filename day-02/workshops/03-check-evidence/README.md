# 선택 워크숍 03 · 금액과 근거 확인

가상 청구서의 합계와 답변 주장을 비교합니다. [Day 02 목차](../../README.md)

현재 교과 폴더를 VS Code에서 열어 기본 예제는 ▶로 실행합니다. 옵션을 쓰는 명령은 터미널에서 진행합니다. 실제 API를 호출하는 경우 [가상환경과 키 설정](../../../SETUP.md#실시간-모델-호출)을 먼저 마칩니다.

실행할 파일은 [check_evidence.py](check_evidence.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-02/workshops/03-check-evidence/check_evidence.py
```

</details>

1. 파일을 열고 어떤 값을 읽거나 만드는지 찾습니다.
2. 실행 결과를 확인합니다. 차액이 맞는 답변과 증가 원인을 단정한 답변에 각각 어떤 피드백을 줄지 써 보세요.
3. 변경 전후 결과에서 달라진 줄과 그 이유를 한 문장으로 기록합니다.

**완료 기준** — 실행한 파일, 입력과 관찰 결과를 자신의 말로 설명할 수 있습니다.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.

[한글 주석이 있는 solution.py](solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
