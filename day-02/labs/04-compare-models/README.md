# 랩 04 · 같은 입력을 두 API에 보내기

[배우는 단원](../../04-compare-answers/README.md) · [랩 목록](../README.md)

[compare_models.py](compare_models.py)는 같은 지시·문의를 OpenAI와 Gemini에 각각 한 번 보내는 준비된 프로그램입니다. 위쪽의 연결·반복·저장 코드는 그대로 사용합니다.

## 먼저 준비하기

최상위 `.env`에 OpenAI와 Gemini의 키·모델 ID 네 항목이 모두 있어야 합니다. [OpenAI .env 설정](../../../SETUP.md#api-키-설정과-실행)과 [Gemini 단원](../../03-connect-gemini/README.md)을 확인합니다. 01의 `.venv`로 ▶ 실행하거나 아래 명령을 사용합니다. 설정 확인을 위해 다른 API 예제를 중복 호출할 필요는 없습니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/labs/04-compare-models/compare_models.py
```

macOS

```bash
.venv/bin/python day-02/labs/04-compare-models/compare_models.py
```

실행 한 번에 각 제공사에 실제 요청 한 건씩 발생할 수 있습니다. 결과는 `outputs/day-02-provider-comparison.json`에 저장되며 다시 실행하면 덮어씁니다. 한쪽이 실패하면 status가 error로 저장되고 다른 결과는 남습니다.

## 바꿀 부분

```python
QUESTION = "배송 예정일이 지났어요."
```

이 한 줄을 바꾸고 다시 실행합니다. 두 결과의 prompt가 같은지 확인하고, 각 답변이 문의에 맞는 행동을 안내하는지 봅니다. 한 번의 속도 차이만으로 순위를 정하지 않습니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 배송 문의로 바꾼 예입니다. 위 터미널 명령에서 파일명만 바꿔 실행합니다. 제공사별 실제 요청 한 건씩 발생할 수 있습니다.

</details>

다음은 [결과 보관](../../05-save-results/README.md)입니다. 무료 이용이 안 되면 본인 호출 여부를 구분해 선생님 시연과 비교합니다. 비교의 입력·출력 구조는 배우는 단원의 고정 예시로도 연습할 수 있습니다.

## 같은 폴더의 연결 파일 알아보기

[api.py](api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from api import call_model`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

[gemini_api.py](gemini_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from gemini_api import call_gemini`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
