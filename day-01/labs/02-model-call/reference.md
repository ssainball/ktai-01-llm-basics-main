# 랩 02 · 내 코드에서 OpenAI 첫 응답 받기

[Day 01](../../README.md) · [이전 환경 준비](../01-environment/README.md)

이번 랩의 중심 파일은 [first_openai.py](first_openai.py)입니다. 준비된 연결 코드를 사용하고 학생은 `question`과 `instruction` 두 줄을 수정합니다. 실행할 때마다 OpenAI에 요청 한 건이 발생합니다.

![고객 문의가 LLM 답변으로 이어지는 흐름](../../../assets/images/llm-request-flow.png)

실제 요청 전에 [질문 처리 흐름과 입력·출력 토큰](../../04-tokens-and-cost/details.md)을 짧게 살펴봅니다. 보낸 질문도 사용량에 포함되고, 생성된 답변도 사용량에 포함됩니다.

## 1. 첫 실제 요청

[SETUP](../../../SETUP.md#실시간-모델-호출)의 가상환경·SDK·키 설정을 먼저 마칩니다. `.env`를 저장한 뒤 01의 가상환경에서 아래 한 줄을 실행합니다. 터미널은 01 저장소 위치여야 합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-01/labs/02-model-call/first_openai.py
```

macOS

```bash
.venv/bin/python day-01/labs/02-model-call/first_openai.py
```

`실행 모드: API`, `보낸 입력:`, `답변:`이 보이면 성공입니다. 답변은 실제 생성 결과이므로 같은 문구를 정답으로 맞추지 않습니다. 청구서에서 달라진 항목을 확인하라는 안내처럼, 입력에 맞는 행동 한 가지인지 살펴봅니다.

## 2. 한 줄씩 직접 바꾸기

1. `question`을 `"배송 예정일이 지났어요."`로 바꿉니다.
2. 같은 명령으로 실행하고 배송과 관련된 안내인지 확인합니다.
3. 문의는 그대로 두고 `instruction`의 조건을 `"고객에게 확인 질문 두 가지를 한국어로 작성하세요."`로 바꿉니다.
4. 다시 실행하고 질문 개수와 문의와의 관련성을 확인합니다.

| 실행 | 바꾸는 것 | 확인 기준 |
|---|---|---|
| 첫 요청 | 기본 문의와 지시 | 실제 답변이 왔는가? |
| 두 번째 | 문의만 변경 | 배송 문의에 맞는가? |
| 세 번째 | 지시만 변경 | 확인 질문이 두 개인가? |

`from api import call_model`은 같은 폴더의 함수를 가져오는 줄입니다. HTTP 요청과 오류 처리는 [api.py](api.py)에 준비되어 있습니다. 먼저 두 문자열을 바꿔 보고, 연결 구조는 Day 02에서 다시 읽습니다.

## 3. 연결이 막혔을 때

[demo.py](demo.py)를 열어 ▶로 실행하면 저장된 답변으로 입력 구조를 연습할 수 있습니다. 이 파일은 실제 모델에 연결하지 않습니다. 기록에 데모라고 적고 [설정 안내](../../../SETUP.md#어디서-막혔는지-확인)에서 연결 문제를 확인합니다.

`api.py`의 옵션 방식은 복습용입니다. `--live`가 없으면 데모입니다. 실제 비교에서는 위 `first_openai.py`를 사용합니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 확인 질문 두 가지를 요청하는 예시입니다. 위 터미널 명령에서 파일명을 solution.py로 바꿔 실행합니다. 실제 요청이 발생합니다. 질문 개수와 근거 없는 단정 여부를 비교합니다.

</details>

[OpenAI 공식 시작 문서](https://developers.openai.com/api/docs/quickstart)

## 실제 요청의 토큰 사용량 확인

[쉬운 흐름과 토큰 비용 교안](../../04-tokens-and-cost/details.md)을 먼저 읽습니다. 입력 토큰은 질문·지시 등 보낸 내용이고, 출력 토큰은 이번 요청에서 모델이 생성한 사용량입니다. 이 활동은 첫 호출이 성공한 뒤 선택해 진행합니다.

[show_token_usage.py](show_token_usage.py)는 실제 요청 **한 건**을 추가로 보냅니다. `.env`를 저장한 뒤 01의 가상환경에서 실행합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-01/labs/02-model-call/show_token_usage.py
```

macOS

```bash
.venv/bin/python day-01/labs/02-model-call/show_token_usage.py
```

답변과 함께 입력 토큰·출력 토큰·전체 토큰이 표시됩니다. 숫자는 실제 실행 결과로 기록하고, 교안의 가상 비용 예시 숫자와 같을 필요는 없습니다. 상세 항목인 캐시 토큰은 입력에, 추론 토큰은 출력에 포함되어 있으므로 합계에 다시 더하지 않습니다.

1. 기본 지시로 한 번 실행하고 사용량을 적습니다.
2. INSTRUCTION에 “한국어 한 문장으로”를 넣고 한 번 더 실행합니다.
3. 같은 모델·문의인지 확인하고 출력 사용량과 답변 길이를 관찰합니다. 한 번의 결과가 반드시 줄어든다고 단정하지 않습니다. 추가 요청에도 비용·사용량이 적용됩니다.

`max_output_tokens=512`는 생성 사용량 상한 설정이며 항상 512토큰을 쓴다는 뜻이 아닙니다. 화면에 보이지 않는 생성 토큰도 포함될 수 있습니다. [공식 사용량 안내](https://developers.openai.com/api/docs/guides/token-counting)

<details>
<summary>토큰 사용량 실습 솔루션 보기</summary>

[usage_solution.py](usage_solution.py)는 한국어 한 문장 조건을 넣은 예시입니다. 위 명령의 파일명만 바꿔 실행합니다. 실제 요청 한 건이 발생합니다. 정답은 특정 숫자가 아니라 같은 조건에서 입력·출력 사용량을 나누어 읽는 것입니다.

</details>
