# Gemini 준비 상세 참고

[Day 02](../README.md) · [다음 두 모델 비교](../labs/04-compare-models/README.md)

OpenAI에서 익힌 **키 → 모델 ID → 입력 → 답변** 구조를 Gemini에도 적용합니다. 프로그램 전체를 새로 설계하지 않고 제공사에 따라 바뀌는 연결 부분을 살펴봅니다. 이 문서는 선택 상세 참고입니다. 기본 설치·.env 작성은 [Gemini 단원](README.md)을 먼저 따릅니다. 아래 Python 예제는 실제 Gemini API를 호출합니다.

```mermaid
flowchart LR
 A["AI Studio 로그인"] --> B["프로젝트·무료 등급 확인"] --> C["키 발급"]
 C --> D["첫날 준비한 .venv 재사용"] --> E["키·모델을 .env에 저장"] --> F["문의 한 건 실행"]
```

## 1. 계정과 무료 이용 가능 여부 확인

1. [Google AI Studio](https://aistudio.google.com/)에 자신의 Google 계정으로 로그인합니다. 처음 사용하면 약관과 이용 조건을 확인합니다.
2. [키 관리 페이지](https://aistudio.google.com/apikey)에서 프로젝트를 확인합니다. 기본 프로젝트·키가 준비되어 있을 수 있습니다. 없다면 **Create API key**로 프로젝트를 선택하거나 새 프로젝트와 키를 만듭니다. 화면 이름은 업데이트에 따라 조금 달라질 수 있습니다.
3. 선택한 프로젝트의 이용 등급과 [현재 한도](https://aistudio.google.com/rate-limit)를 확인합니다. 추가 인증이나 프로젝트 확인이 필요하면 안내를 완료합니다.
4. [요금표](https://ai.google.dev/gemini-api/docs/pricing)에서 **텍스트 입력·출력의 Free Tier가 제공되는 모델**을 선생님과 확인합니다. 표시 이름과 실제 API 모델 ID를 구분합니다. 모델 ID는 다음 단계에서 직접 입력하므로 코드에 오래된 모델명을 고정하지 않습니다.

무료 등급은 일부 모델에 한해 제공됩니다. 분당 요청 수·토큰 수·일일 요청 수 등 여러 제한이 있으며 실제 값은 모델과 프로젝트에 따라 다릅니다. 키를 여러 개 만들어도 같은 프로젝트의 한도가 늘어나는 것은 아닙니다. [공식 키 안내](https://ai.google.dev/gemini-api/docs/api-key) · [제한 설명](https://ai.google.dev/gemini-api/docs/rate-limits)

무료 이용이 안 되는 계정에서는 결제 계정을 반드시 연결하도록 강요하지 않습니다. OpenAI 실습을 이어가거나 선생님 결과와 비교하고, 본인 실행 여부를 기록합니다. 유료 전환을 선택했다면 그 프로젝트의 과금 조건을 확인합니다. 무료 등급의 입력·출력은 제품 개선에 쓰일 수 있으므로 가상 문의만 보냅니다. [공식 이용 등급](https://ai.google.dev/gemini-api/docs/billing)

## 2. 처음 준비한 같은 가상환경 사용

01 교과를 시작할 때 최상위 `requirements.txt`로 OpenAI·Gemini SDK와 python-dotenv를 모두 설치합니다. Day 02에는 설치 명령을 반복하지 않고 같은 `.venv`를 계속 사용합니다. `google-genai`는 설치 이름, `from google import genai`는 코드에서 기능을 가져오는 줄입니다.

설치가 누락되었다는 안내가 나올 때만 [SETUP의 처음 설치 단계](../../SETUP.md#가상환경과-라이브러리-확인)를 확인합니다. 아래 단계에서는 Gemini 키와 모델 ID를 저장하고 실행합니다.

## 3. 모델 ID와 키 저장 후 실행

[Gemini 단원의 .env 작성 방법](README.md#3-같은-env에-gemini-값-추가)에 따라 01 최상위 `.env`에 GEMINI_API_KEY와 GEMINI_MODEL을 입력하고 저장합니다. OpenAI 값은 유지합니다. 프로그램은 이 파일을 자동으로 읽습니다.

[first_gemini.py](../labs/03-gemini/first_gemini.py)를 01의 `.venv`에서 ▶로 실행합니다. 실제 요청 한 건이 발생합니다. 터미널로 실행하려면 아래 명령 중 하나를 사용합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/labs/03-gemini/first_gemini.py
```

macOS

```bash
.venv/bin/python day-02/labs/03-gemini/first_gemini.py
```

`실행 모드: Gemini API`, 보낸 입력과 답변이 표시되면 연결을 확인한 것입니다. 답변 문장은 매번 달라질 수 있습니다.

## 4. 스스로 한 줄 수정

[first_gemini.py](../labs/03-gemini/first_gemini.py) 하단의 `question`을 `"배송 예정일이 지났어요."`로 바꾸고 같은 명령으로 실행합니다. 그다음 문의는 유지하고 `instruction`을 확인 질문 두 가지로 바꿉니다. 한 번에 한 조건만 바꾸어 답변 변화를 관찰합니다.

| 문제 | 확인할 부분 |
|---|---|
| SDK를 찾을 수 없음 | `.venv`의 Python으로 설치와 실행을 했는가? |
| 키·모델 안내 | 최상위 .env 파일명·저장 여부와 Gemini 값 확인 |
| 400·404 | 정확한 모델 ID와 해당 API 지원 여부 |
| 401·403 | 키·프로젝트 권한·프로젝트 확인·이용 가능 상태 |
| 429 | 해당 프로젝트의 현재 한도와 대기 시간. 반복 실행을 멈추고 확인 |
| 텍스트 응답 없음 | 모델의 지원 형식, 안전 설정, 질문과 출력 길이 확인 |

<details>
<summary>솔루션 보기</summary>

[sdk_solution.py](../labs/03-gemini/sdk_solution.py)는 확인 질문 두 가지를 요청합니다. 위 실행 명령의 파일명을 sdk_solution.py로 바꿉니다. 실제 요청이 발생합니다.

</details>

[Google 공식 Python SDK](https://github.com/googleapis/python-genai) · [Gemini 시작하기](https://ai.google.dev/gemini-api/docs/quickstart)
