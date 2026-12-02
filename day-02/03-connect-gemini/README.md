# 03 · Gemini 연결하기

[Day 02 목차](../README.md) · [이전 빈 문의 확인](../02-check-input/README.md) · [다음 답변 비교](../04-compare-answers/README.md)

OpenAI에서 익힌 “키·모델·질문·답변” 흐름을 다른 제공사에도 적용합니다. 먼저 자기 프로젝트에서 무료 등급을 사용할 수 있는지 확인합니다.

## 1. 계정과 무료 이용 확인

[Google AI Studio](https://aistudio.google.com/)에 자신의 Google 계정으로 로그인합니다. [API 키 관리](https://aistudio.google.com/apikey)에서 프로젝트와 키를 확인하거나 Create API key로 준비합니다. 프로젝트 확인이나 인증 안내가 나오면 해당 절차를 완료합니다.

[공식 요금표](https://ai.google.dev/gemini-api/docs/pricing)에서 텍스트 입력·출력에 무료 등급이 있는 모델을 선생님과 확인하고 정확한 API 모델 ID를 기록합니다. 수업용 예시는 `gemini-2.5-flash-lite`입니다. 일부 모델만 무료 등급을 제공하므로 모델 ID는 코드 대신 `.env`에서 바꿉니다. [현재 한도](https://aistudio.google.com/rate-limit)는 프로젝트에서 확인합니다.

한도는 분당 요청 수·토큰 수·일일 요청 수 등으로 나뉘며 같은 프로젝트의 키를 여러 개 만들어도 한도가 늘어나는 것은 아닙니다. 무료 이용이 불가능하거나 한도에 도달했다면 멈추고 선생님 시연과 비교합니다. 유료 전환은 선택이며 이번 실습의 필수 단계가 아닙니다. [공식 한도 설명](https://ai.google.dev/gemini-api/docs/rate-limits)

무료 등급에서는 입력·출력이 제품 개선에 사용될 수 있으므로 가상 문의만 사용합니다. 실제 고객 정보는 넣지 않습니다. [공식 이용 등급](https://ai.google.dev/gemini-api/docs/billing)

## 2. 처음 만든 가상환경 그대로 사용하기

Day 01에서 최상위 `requirements.txt`로 **OpenAI·Gemini SDK와 .env 읽기 도구를 함께 설치**했습니다. 오늘은 `.venv`를 새로 만들거나 라이브러리를 추가 설치하지 않습니다. 다음 단계에서 Gemini 키와 모델 ID를 `.env`에 넣으면 됩니다.

`google-genai`는 설치 목록의 Gemini 연결 도구 이름이고, 코드에서는 `from google import genai`로 사용합니다. 이 준비 코드는 제공되어 있습니다. 새 터미널에서 명령을 실행하려면 기존 가상환경을 활성화하고, ▶ 실행은 01의 `.venv`를 사용합니다.

패키지를 찾지 못할 때만 [처음 설치 안내](../../SETUP.md#가상환경과-라이브러리-확인)로 돌아가 최상위 `requirements.txt`를 설치했는지 확인합니다.

## 3. 같은 .env에 Gemini 값 추가

01 교과 최상위의 `.env`를 엽니다. OpenAI 값은 유지하고 아래 두 줄에 Gemini 키와 무료 등급 이용을 확인한 정확한 모델 ID를 입력합니다. 파일을 저장합니다.

```dotenv
GEMINI_API_KEY=여기에_발급받은_Gemini_API_키
GEMINI_MODEL=gemini-2.5-flash-lite
```

키 자리의 한국어 부분을 발급받은 Gemini 키로 바꿉니다. `gemini-2.5-flash-lite`는 무료 실습용 모델 예시이며, 현재 프로젝트에서 Free Tier 이용이 가능한지 먼저 확인합니다. OpenAI 키와 Gemini 키는 서로 다릅니다. `.env`를 새로 만들거나 다른 폴더로 복사하지 않습니다. 파일 생성 방법은 [공통 .env 안내](../../SETUP.md#api-키-설정과-실행)를 참고합니다. 키가 보이는 화면은 공유하지 않습니다.

## 4. 첫 질문 실행

[ask_gemini.py](ask_gemini.py)를 열고 QUESTION과 INSTRUCTION을 확인합니다. `.env`를 저장하고 01의 `.venv`로 ▶ 실행할 수 있습니다. 아래 터미널 명령은 같은 파일을 실행하는 대안입니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/03-connect-gemini/ask_gemini.py
```

macOS

```bash
.venv/bin/python day-02/03-connect-gemini/ask_gemini.py
```

실제 요청 한 건이 발생합니다. Gemini API 표시와 답변이 나오면 연결을 확인한 것입니다. 실패했다면 반복 실행하기보다 [상세 준비·오류 안내](setup-details.md)의 해당 증상을 확인합니다.

이제 [랩 03](../labs/03-gemini/README.md)에서 질문 한 줄을 바꿉니다.

## 같은 폴더의 연결 파일 알아보기

[gemini_api.py](gemini_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from gemini_api import call_gemini`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.

`INSTRUCTION`은 이 실습에서 **답변 지시**입니다. 사용자 질문과 문자열로 합쳐 보내며 별도 시스템 메시지로 전달하지 않습니다. [질문·지시·입력의 차이](../../day-01/02-first-question/README.md#사용자-질문과-답변-지시는-어떻게-다른가요)를 다시 볼 수 있습니다.
