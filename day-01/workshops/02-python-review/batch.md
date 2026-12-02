# 선택 복습 · JSON 문의 여러 건을 프롬프트로 준비하기

[← 랩 목록](../../labs/README.md) · [Day 01 시간표](../../README.md)

수업 시간 **13분** 기준입니다. `ktai-01-llm-basics` 저장소 루트에서 실행합니다. macOS에서는 `python3.12`를 사용합니다.

실행할 파일은 [prepare_batch.py](prepare_batch.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/02-python-review/prepare_batch.py
```

</details>

[가상 문의 파일](questions.json)은 고객 문의 세 건을 배열로 담고 있습니다. 한 건은 공백뿐이고, 한 건은 문장 양끝에 공백이 있습니다. [빈 문의 검사 복습](empty-inputs.md)에서 배운 검사를 **파일에서 읽은 여러 문의**에 적용합니다.

| 입력 | 예상 결과 |
|---|---|
| KT-101 | 요금 문의 프롬프트 출력 |
| KT-102 | 양끝 공백을 제거한 배송 문의 프롬프트 출력 |
| KT-103 | 빈 문의를 건너뛰고 최종 준비 건수는 2건 |

1. 코드가 JSON을 읽는 줄과 목록에서 본문을 꺼내는 줄을 찾습니다.
2. `questions.json`의 끝에 문의 번호 KT-104와 가상 문의를 하나 추가합니다. JSON에서 항목 사이에 쉼표가 필요한 위치를 확인합니다.
3. 다시 실행해 준비 건수가 3건인지 확인합니다. KT-104 본문을 공백으로 바꿔 실행하면 다시 2건입니다.

**완료 기준** — 파일에서 읽은 문의 수와 실제 준비한 프롬프트 수가 왜 다를 수 있는지 설명합니다. 프롬프트는 화면에만 표시됩니다.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

기준 동작을 확인하는 완성 예제입니다. 같은 입력으로 원본과 비교합니다.

[한글 주석이 있는 batch_solution.py](batch_solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 batch_solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
