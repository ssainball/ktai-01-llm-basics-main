# 01 실습 준비 · 가상환경부터 OpenAI 연결까지

[교과 목차](README.md)

처음에는 **폴더 열기 → 가상환경 생성 → 활성화 → 라이브러리 설치 → OpenAI 키 발급 → .env 작성 → 첫 질문 실행** 순서로 진행합니다. Day 02에는 같은 환경을 재사용하고 `.env`에 Gemini 키를 추가하며, Day 03에는 Docker를 준비합니다.

00에서 Python 3.12와 VS Code를 준비했다면 아래 순서로 가상환경부터 준비합니다. 수업 자료는 선생님 GitHub의 **Code → Download ZIP**으로 받고 압축을 풉니다.

| 컴퓨터 | VS Code에서 열 교과 폴더 |
|---|---|
| Windows | `C:\ktai\ktai-01-llm-basics` |
| macOS | `/Users/내사용자이름/ktai/ktai-01-llm-basics` |

폴더 안에 README.md, day-01, day-02, day-03이 함께 보이는지 확인합니다. 이전 실습 폴더가 있다면 보관하고 새 자료를 별도 폴더로 준비합니다.

## 실시간 모델 호출

Day 01 첫 실습에서 준비합니다. 01에서는 외부 라이브러리를 설치하기 전에 **이 교과의 가상환경**을 만듭니다.

```mermaid
flowchart TD
 A["01 폴더 열기"] --> B["01의 .venv 생성"]
 B --> V["가상환경 활성화"]
 V --> C["OpenAI·Gemini·dotenv 함께 설치"]
 C --> D[".env에 모델 ID와 키 저장"]
 D --> E["01 가상환경으로 ask.py 실행"]
```

### 가상환경과 라이브러리 확인

**가상환경 만들기 → 활성화하기 → 라이브러리 설치하기** 순서로 진행합니다. 생성은 도구를 담을 `.venv` 폴더를 만드는 일이고, 활성화는 현재 터미널에서 그 안의 Python을 사용하도록 선택하는 일입니다. 활성화할 때 폴더 안으로 이동하는 것은 아닙니다.

VS Code에서 01 교과 폴더를 연 뒤 **Terminal → New Terminal**을 누릅니다. Windows는 PowerShell, macOS는 기본 zsh 터미널을 사용합니다. 현재 위치는 Windows `C:\ktai\ktai-01-llm-basics`, macOS `~/ktai/ktai-01-llm-basics`여야 합니다. 터미널에 표시된 폴더가 다르면 아래 선택 안내로 위치를 맞춥니다. 아래 명령은 Python 파일 안에 쓰지 않고 터미널에 한 줄씩 입력하며, 끝날 때까지 기다린 뒤 다음 줄을 실행합니다.

<details>
<summary>터미널이 다른 폴더에서 열렸다면</summary>

자료를 아래 기본 경로에 두었다면 해당 명령으로 이동합니다. 다른 곳에 두었다면 실제 교과 폴더 경로를 사용합니다. `.venv` 폴더 안으로 이동하지 않습니다.

Windows PowerShell

```powershell
cd C:\ktai\ktai-01-llm-basics
```

macOS

```bash
cd ~/ktai/ktai-01-llm-basics
```

</details>

#### 1. 가상환경 만들기 · 처음 한 번

Windows PowerShell

```powershell
py -3.12 -m venv .venv
```

macOS

```bash
python3.12 -m venv .venv
```

완료되면 현재 교과 폴더에 `.venv` 폴더가 생깁니다. 성공해도 터미널에 별다른 메시지가 없을 수 있습니다. 이 교과에 이미 만든 `.venv`가 있으면 생성 명령은 건너뜁니다. 00이나 다른 교과의 `.venv`를 복사하지 않습니다.

#### 2. 가상환경 활성화하기

Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS

```bash
source .venv/bin/activate
```

터미널 앞에 보통 `(.venv)`가 표시됩니다. 이제 이 터미널에서 `python`을 실행하면 가상환경의 Python을 사용합니다. **새 터미널을 열면 활성화만 다시 합니다. 가상환경을 다시 만들거나 라이브러리를 매번 설치하지 않습니다.**

#### 3. 같은 터미널에서 라이브러리 설치하기

Windows와 macOS 모두 활성화한 터미널에서 실행합니다.

```text
python -m pip install -r requirements.txt
```

`requirements.txt`는 OpenAI·Gemini SDK와 .env 읽기 도구 등 이 교과에 필요한 라이브러리 목록이고, `pip`는 설치 도구입니다. 설치가 끝나고 입력 커서가 돌아올 때까지 기다립니다. 오류가 없으면 [준비 확인 랩](day-01/labs/01-environment/README.md)에서 환경과 세 도구의 설치 여부를 확인합니다. 확인 뒤 아래 계정·키 발급 단계로 돌아옵니다. Gemini 연결 도구도 이번 설치에 포함하므로 Day 02에서 다시 설치하지 않습니다.

<details>
<summary>선택 · 설치 상태를 더 확인하기</summary>

활성화한 01의 가상환경에서 실행합니다. 이 확인에는 API 키가 필요하지 않습니다.

```text
python -m pip check
python -c "import openai; from dotenv import load_dotenv; print(openai.__version__)"
```

`No broken requirements found.`와 SDK 버전이 나오면 설치 상태를 확인한 것입니다. 실제 API 연결 성공 여부는 이후 첫 질문에서 확인합니다.

</details>

<details>
<summary>Windows에서 활성화가 차단되면</summary>

`Activate.ps1`의 스크립트 실행이 차단된다는 안내가 나올 수 있습니다. 이때는 활성화 대신 가상환경의 Python을 직접 지정하여 설치할 수 있습니다. `.venv` 생성은 먼저 완료되어 있어야 합니다.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

이후에도 `python` 대신 `.\.venv\Scripts\python.exe`를 사용합니다. 아래 API 실행 예제는 이 직접 지정 방식이므로 활성화 여부와 관계없이 같은 환경을 사용합니다. 기관 PC라면 오류 문구를 선생님에게 알려 주세요.

</details>

#### 수업을 마치고 다음에 다시 사용할 때

터미널을 닫으면 활성화가 끝납니다. 직접 끝내려면 `deactivate`를 입력합니다. `.venv` 폴더와 설치한 라이브러리는 그대로 남습니다. 다음 수업에는 **01 폴더 열기 → 터미널 열기 → 활성화하기**부터 진행합니다. Day 02·03도 이 교과의 같은 환경을 사용합니다.

### OpenAI 계정과 API 키 발급

1. [OpenAI API Platform](https://platform.openai.com/)에 접속해 로그인합니다. ChatGPT 화면과 API 관리 화면은 구분합니다.
2. 프로젝트를 확인하고 [API 키 페이지](https://platform.openai.com/api-keys)를 엽니다. **Create new secret key**로 수업용 키를 만듭니다. 기관에서 제공한 프로젝트를 쓰는 경우 선생님의 안내를 따릅니다.
3. 생성된 키는 다시 전체를 볼 수 없을 수 있으므로 개인 비밀번호 관리자처럼 안전한 곳에 보관합니다. 교안·Python 파일·채팅·GitHub에는 붙여 넣지 않습니다.
4. API Platform의 Billing과 Usage에서 결제 상태, 크레딧, 사용량을 확인합니다. 무료 크레딧이 제공된다고 가정하지 않습니다. ChatGPT 구독과 API 사용 요금은 구분하고 현재 계정의 적용 조건을 확인합니다.
5. [공식 모델 목록](https://developers.openai.com/api/docs/models)에서 계정이 호출할 수 있는 텍스트 모델을 선생님과 확인합니다. 수업에서는 같은 모델 ID로 한 번씩 호출한 뒤 사용량을 확인합니다.

API 키는 비밀번호처럼 취급합니다. 노출했다면 해당 키를 삭제·폐기하고 새 키를 만듭니다. 실제 고객 이름·전화번호·청구 내역을 보내지 않고 가상 문의를 사용합니다. [공식 키 관리 안내](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety)

### API 키 설정과 실행

키 발급까지 마쳤다면 **01 교과 최상위 폴더에 `.env` 파일을 만들고 저장**합니다. `.env`는 키와 모델 ID를 내 컴퓨터에 보관하는 텍스트 파일입니다. Python이 실행할 때 읽으므로 새 터미널마다 키를 입력하지 않아도 됩니다.

#### 1. 키 입력 양식 복사하기

1. VS Code 왼쪽 Explorer에서 `requirements.txt` 옆의 `.env.example`을 찾습니다.
2. 해당 파일을 복사해 같은 최상위 폴더에 붙여 넣습니다.
3. 복사한 파일 이름을 **`.env`**로 바꿉니다. `.env.txt`가 되지 않도록 이름을 확인합니다. 원래 `.env.example`에는 실제 키를 넣지 않습니다. 모델 ID 예시는 그대로 두고 배포용 양식으로 남겨 둡니다.
4. `.env`를 열고 등호 오른쪽에 값을 입력합니다. 파일을 저장합니다.

```dotenv
OPENAI_API_KEY=여기에_발급받은_OpenAI_API_키
OPENAI_MODEL=gpt-4.1-nano

GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.5-flash-lite
```

위 한국어는 입력 위치를 설명하는 문구입니다. 키 자리에는 실제 키를 넣습니다. 모델 ID는 아래 수업용 예시를 사용할 수 있습니다. Gemini 키는 Day 02까지 비워 두어도 됩니다. 키 앞에 `$env:`나 `export`를 쓰지 않습니다. **키를 입력할 때는 화면 공유를 멈추고 `.env`가 보이는 화면을 캡처하지 않습니다.**

```text
ktai-01-llm-basics/
├── .env            ← 본인의 키와 모델 ID, 업로드 제외
├── .env.example    ← 키는 비어 있고 모델 ID 예시가 있는 배포용 양식
├── requirements.txt
├── SETUP.md
├── day-01/
├── day-02/
└── day-03/
```

#### 수업용 모델 선택 예시

공식 문서 확인일: **2026-11-20**. 가격은 일반 텍스트 API 기준이며, 수업 전에 현재 가격과 계정의 이용 가능 여부를 다시 확인합니다.

| 구분 | .env에 넣을 모델 ID | 선택 이유와 비용 |
|---|---|---|
| OpenAI 기본 예시 | `gpt-4.1-nano` | 짧은 안내·분류·첫 연결을 연습하는 저비용 후보. 입력 100만 토큰당 $0.10, 출력 100만 토큰당 $0.40 |
| OpenAI 저단가 대안 | `gpt-5-nano` | 입력 100만 토큰당 $0.05, 출력 100만 토큰당 $0.40. 추론 토큰도 출력 사용량에 포함될 수 있어 입력 단가만으로 최종 비용을 비교하지 않음 |
| Gemini 무료 실습 예시 | `gemini-2.5-flash-lite` | 해당 프로젝트의 Free Tier 이용이 가능할 때 텍스트 입력·출력을 한도 안에서 무료로 연습 |

`gpt-4.1-nano`를 모든 조건에서 가장 싼 모델이라고 뜻하는 것은 아닙니다. 기존의 짧은 답변 예제에 사용할 수 있는 저비용 기본값으로 선택했습니다. `gpt-5-nano`로 바꾸어 답변이 비거나 출력 한도에 도달하면 추론·출력 사용량을 확인하고, 처음에는 기본 예시로 돌아옵니다.

예를 들어 `gpt-4.1-nano`로 입력 1,000토큰·출력 200토큰을 사용했다면 텍스트 토큰 비용은 **$0.00018**입니다. 실제 문의의 토큰 수나 최종 결제액을 보장하는 계산은 아니며 캐시·도구·세금 등은 제외한 예입니다. 무료 크레딧을 전제로 하지 않습니다.

Gemini 무료 등급은 무제한이 아닙니다. [AI Studio의 현재 한도](https://aistudio.google.com/rate-limit)에서 자신의 프로젝트와 모델을 확인합니다. 결제가 활성화된 프로젝트에서는 모델 ID만 같다고 무료가 보장되지 않습니다. 무료 이용이 안 되면 자동으로 유료 전환하지 않고 선생님 시연과 비교합니다.

[GPT-4.1 nano 공식 모델·가격](https://developers.openai.com/api/docs/models/gpt-4.1-nano) · [GPT-5 nano 공식 모델·가격](https://developers.openai.com/api/docs/models/gpt-5-nano) · [Gemini 공식 요금표](https://ai.google.dev/gemini-api/docs/pricing#gemini-2.5-flash-lite)

#### 2. 첫 질문 실행하기

[ask.py](day-01/02-first-question/ask.py)를 열어 ▶ **Run Python File in Terminal**로 실행합니다. 01의 `.venv`가 선택되어 있어야 합니다. 라이브러리가 없다는 오류가 나면 가상환경 설치와 VS Code의 Python 선택이 같은지 확인합니다. 선택이 다른 경우에만 **Python: Select Interpreter**에서 이 교과의 `.venv`를 선택합니다.

명령으로 실행하고 싶다면 01 폴더의 터미널에서 아래 중 자신의 운영체제 명령을 사용합니다. 가상환경 Python을 직접 지정하므로 활성화 여부와 관계없이 같은 환경으로 실행됩니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-01/02-first-question/ask.py
```

macOS

```bash
.venv/bin/python day-01/02-first-question/ask.py
```

`실행 모드: API`와 생성된 답변이 나오면 연결을 확인한 것입니다. 실행할 때마다 실제 요청이 발생하므로 ▶와 명령을 연속으로 실행할 필요는 없습니다. `.env`의 값을 바꿨다면 저장한 뒤 프로그램을 다시 실행합니다. 새 터미널에서도 같은 파일을 읽습니다.

#### 3. 키를 읽는 코드는 준비되어 있습니다

`requirements.txt`에 포함된 `python-dotenv`가 `.env`를 읽고, 기존 연결 코드가 그 값을 사용합니다. 학생은 키를 Python 코드에 옮겨 적지 않습니다. 연결 파일은 현재 터미널 위치 대신 **교과 최상위의 `.env` 경로**를 지정해서 읽습니다. `.env` 값이 이전 터미널 설정값보다 우선합니다. [python-dotenv 공식 설명](https://bbc2.github.io/python-dotenv/)

### ▶와 터미널 명령을 언제 쓰나요?

| 활동 | 실행 방법 |
|---|---|
| 문자열·검산·설명용 예제 | 파일을 열어 ▶ 실행 |
| OpenAI·Gemini의 기본 요청 파일 | `.env` 저장 후 01의 `.venv`로 ▶ 실행 가능 |
| --live, --question, --with-guide 등 옵션 사용 | 교안의 명령을 터미널에 입력 |
| 확실하게 01 가상환경으로 실행하고 싶을 때 | 교안의 `.venv` Python 경로로 실행 |

▶는 VS Code가 선택한 Python을 사용합니다. 터미널을 활성화했다고 ▶의 Python까지 반드시 바뀌는 것은 아닙니다. 준비 확인 랩에서 기본 환경으로 나온 경우에만 **Python: Select Interpreter**로 이 교과의 `.venv`를 선택합니다. 실제 모델 요청인지 데모인지 각 파일의 안내를 먼저 읽습니다.

## 연결이 막혔을 때 · 보조 데모

1. 왼쪽에서 [demo.py](day-01/labs/02-model-call/demo.py)를 엽니다.
2. ▶의 **Run Python File in Terminal**을 누릅니다.
3. 아래 Terminal에서 `실행 모드: 데모`, 지시와 문의, 답변을 찾습니다.
4. question 변수의 문의를 바꾸고 자동 저장 후 다시 ▶로 실행합니다.

데모는 코드에 저장된 답변을 보여 줍니다. 기본 예제와 직접 코딩 워크숍은 Python 기본 기능으로 실행됩니다. 결과에는 데모인지 실제 호출인지 함께 적습니다.

## 어디서 막혔는지 확인

| 증상 | 확인할 곳 |
|---|---|
| ▶가 보이지 않음 | .py 파일과 Microsoft Python 확장 설치 확인 |
| 파일이나 requirements.txt를 찾지 못함 | 01 교과 폴더를 열고 터미널도 그 폴더인지 확인 |
| OpenAI 또는 dotenv 패키지가 없음 | 01 가상환경을 활성화하고 python -m pip install -r requirements.txt 실행. ▶도 같은 .venv를 사용하는지 확인 |
| py 또는 python3.12 명령을 찾지 못함 | 00의 Python 3.12 설치 여부를 확인하고 VS Code를 다시 열기 |
| Activate.ps1 실행이 차단됨 | 위의 Windows 활성화 차단 안내에서 가상환경 Python 직접 지정 방식 사용 |
| DLL load failed / 애플리케이션 제어 정책에서 차단 | 설치 성공과 실행 허용은 별개입니다. 기관 PC 관리 담당자에게 오류 문구를 전달하고 Python·라이브러리 실행 정책 확인 |
| 모델·키 설정 안내가 나옴 | .env가 requirements.txt와 같은 폴더에 있는지, .env.txt가 아닌지, 저장했는지 확인. 등호 오른쪽 빈 값과 한국어 자리표시 문구도 확인 |
| 401·404·429 등 API 오류 | [오류 읽기 랩](day-02/workshops/01-input-and-errors/read-errors.md)에서 코드와 메시지 확인 |

## 실습 결과 보관과 제출

직접 고친 .py 파일과 실습 기록을 내 GitHub 저장소의 **Add file → Upload files**로 올립니다. .venv, .env, 키·비밀번호와 실제 고객 자료를 제외합니다. 실제 `.env`는 `.gitignore`에 포함하고 실제 키가 없는 `.env.example`만 배포합니다. 브라우저 업로드에서는 .gitignore가 자동으로 파일을 걸러 주지 않으므로 업로드 목록을 확인합니다.

01은 직접 코딩합니다. AI 코딩 도구는 04부터 Copilot, 07부터 Codex 앱을 사용합니다. Gemini SDK는 첫 설치에 포함하고 Gemini 키는 Day 02에 준비합니다. Docker Desktop과 로컬 모델은 Day 03에 준비합니다. [전체 순서](README.md)를 참고합니다.

[OpenAI API 공식 시작 문서](https://developers.openai.com/api/docs/quickstart) · [VS Code 환경 안내](https://code.visualstudio.com/docs/python/environments)

## 실습 파일과 연결 파일

각 실습 폴더에는 질문을 바꾸는 파일과 필요한 연결 파일을 함께 제공합니다. `api.py`는 OpenAI, `gemini_api.py`는 Gemini, `local_api.py`는 로컬 모델용입니다. 학생 코드에서는 같은 폴더의 함수를 import하여 사용합니다. 여러 번 같은 구조를 접하면서 익혀 가며, 다른 실습 폴더의 파일을 찾아오도록 경로를 설정하지 않습니다. 키를 넣는 `.env`는 교과 최상위에 하나만 둡니다.
