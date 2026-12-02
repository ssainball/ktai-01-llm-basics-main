# 선택 복습 · 여러 문의 처리와 결과 저장

문의별 결과와 처리 상태를 한 파일에 저장합니다. [Day 02 목차](../../README.md)

현재 교과 폴더를 VS Code에서 열어 기본 예제는 ▶로 실행합니다. 옵션을 쓰는 명령은 터미널에서 진행합니다. 실제 API를 호출하는 경우 [가상환경과 키 설정](../../../SETUP.md#실시간-모델-호출)을 먼저 마칩니다.

실행할 파일은 [run_batch.py](run_batch.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-02/workshops/02-batch/run_batch.py
```

</details>

1. 파일을 열고 어떤 값을 읽거나 만드는지 찾습니다.
2. 실행 결과를 확인합니다. 데모 결과에서 빈 문의를 찾으세요. 실제 호출은 `--live --limit 1`로 시작하고 나머지 정상 문의가 limit으로 기록되는지 확인하세요.
3. 변경 전후 결과에서 달라진 줄과 그 이유를 한 문장으로 기록합니다.

**완료 기준** — 실행한 파일, 입력과 관찰 결과를 자신의 말로 설명할 수 있습니다.

## 출력 파일과 실제 호출 범위 확인하기

데모 결과는 `outputs/day-02-batch.json`에 있습니다. 처음 실행하면 `answered`, `blank`, `answered` 순서로 표시됩니다. 실행할 때마다 이 파일을 새 결과로 쓰므로 비교할 기록은 다른 이름으로 복사합니다.

[API 키와 모델 ID 설정](../../../SETUP.md#api-키-설정과-실행)이 끝났다면 Windows는 다음 명령으로 한 건만 보냅니다.

```powershell
.\.venv\Scripts\python.exe day-02/workshops/02-batch/run_batch.py --live --limit 1
```

macOS에서는 명령 앞의 Python 경로를 `.venv/bin/python`으로 바꿉니다. 첫 요청이 성공하면 `answered`, `blank`, `limit` 순서입니다. API 오류가 나면 첫 기록이 `error`가 되고, 오류 메시지를 확인할 수 있습니다.
## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

저장한 결과의 상태별 개수를 추가로 세는 예시입니다. 기본은 데모입니다.

[한글 주석이 있는 run_batch_solution.py](run_batch_solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 run_batch_solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>

`--limit 1`은 성공 건수가 아니라 요청 시도 횟수의 상한입니다. 첫 요청이 실패해도 다음 정상 문의는 limit으로 남습니다. 입력 JSON은 모든 행에 문자열 id와 message가 있어야 하며, 형식이 잘못되면 API를 호출하기 전에 중단합니다.
