# 선택 복습 · 공백과 문장부호 하나씩 바꿔 세기

[← 랩 목록](../../labs/README.md) · [Day 01 시간표](../../README.md)

수업 후 스스로 더 해 보고 싶을 때 진행합니다. `ktai-01-llm-basics` 저장소 루트에서 실행합니다. macOS에서는 `python3.12`를 사용합니다.

실행할 파일은 [inspect_variants.py](inspect_variants.py)입니다. ▶의 **Run Python File in Terminal**로 실행합니다.

<details>
<summary>선택 · 터미널에서 기본 예제 실행</summary>

현재 교과 폴더에서 실행합니다. macOS는 python 대신 python3.12를 사용합니다.

```powershell
python day-01/workshops/05-token-details/inspect_variants.py
```

</details>

토큰 단원과 같은 문자열을 사용해 기본 문장에 **느낌표 하나**, **공백 하나**, **공백 제거**를 각각 적용합니다. 실행 전 각 값이 어떻게 바뀔지 예상해 보세요.

| 조건 | 문자 수 | 공백 기준 조각 수 |
|---|---:|---:|
| 기본 | 8 | 3 |
| 느낌표 추가 | 9 | 3 |
| 공백 하나 추가 | 9 | 3 |
| 공백 제거 | 6 | 1 |

1. 예측과 실행 결과가 다른 항목을 고릅니다. `len()`이 공백을 세는 방식과 `split()`이 연속된 공백을 처리하는 방식을 비교합니다.
2. `variants`에 **양끝에 공백 두 칸**인 예를 추가합니다. 기존 문자열은 수정하지 않습니다.
3. 이 프로그램의 문자 수와 공백 조각 수는 실제 토큰 수가 아닙니다. 실제 사용량은 [API 사용량 확인](../../labs/02-model-call/README.md#실제-요청의-토큰-사용량-확인)에서 별도로 관찰합니다. 추가 요청에는 사용량이 발생합니다.

**완료 기준** — 문자 수는 바뀌는데 공백 조각 수는 그대로인 사례를 찾고, Python 출력이 모델의 토큰 수를 뜻하지 않는 이유를 설명합니다.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

물음표를 붙인 입력 한 건을 추가했습니다.

[한글 주석이 있는 variations_solution.py](variations_solution.py)를 열고 ▶로 실행합니다. 옵션이나 실제 API 실행을 시험할 때는 랩의 같은 명령에서 파일 이름을 variations_solution.py로 바꿉니다. 실제 API 실행 전에는 최상위 `.env`를 저장합니다.

</details>
