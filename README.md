# 생성형 AI 개요와 LLM · 직접 연결해 보는 첫 교과

정규교과 · 첫 번째 교과 · 22시간(8시간 + 8시간 + 6시간)

이 교과에서는 Python 프로그램에서 실제 LLM의 답변을 받아 봅니다. **가상환경 → OpenAI 키 발급 → OpenAI 호출 → Gemini 연결 → Docker → 로컬 LLM → Python 연동** 순서로 진행합니다. 같은 가상의 고객 문의를 사용하므로 연결 대상을 바꿀 때 무엇이 달라지는지 비교할 수 있습니다.

![LLM 요청과 답변의 기본 구조](assets/images/llm-request-flow.png)

```mermaid
flowchart TD
 A["Day 01 · 01 전용 가상환경과 OpenAI SDK"] --> B["OpenAI 키 발급 · 모델 선택 · 첫 실제 응답"]
 B --> C["문의와 지시 변경 · 프롬프트와 근거 이해"]
 C --> D["Day 02 · 입력 확인 · Gemini 연결 · 비교·저장"]
 D --> E["Gemini 키와 무료 등급 확인 · 같은 문의 호출"]
 E --> F["OpenAI와 Gemini 비교"]
 F --> G["Day 03 · Docker Desktop 설치"]
 F -.-> K["수업 후 선택 · 여러 문의 처리와 검산"]
 G --> H["Ollama 이미지 → 컨테이너 → 작은 모델"]
 H --> I["Python 로컬 연동 · 클라우드와 비교"]
 I --> J["확장 · LG EXAONE / KT 믿:음 / SKT A.X"]
```

## 먼저 열 자료

| 순서 | 교안 | 직접 만들고 확인할 것 |
|---|---|---|
| 준비 | [SETUP](SETUP.md) | ZIP 자료, 01 가상환경, SDK, OpenAI 계정·키 준비 |
| Day 01 · 8시간 | [OpenAI 첫 호출과 LLM 이해](day-01/README.md) | 문의·지시를 바꾸어 실제 답변 받기 |
| Day 02 · 8시간 | [OpenAI 응용과 Gemini 연결](day-02/README.md) | 입력 검사, 응답 저장, 두 API 비교 |
| Day 03 · 6시간 | [Docker와 로컬 LLM](day-03/README.md) | 이미지를 받아 모델을 실행하고 Python으로 연결 |
| Day 03 연계 실습 | [LG·KT·SK Docker 연동](extra-docker-llms/README.md) | LG → KT → SKT 개별 파일로 같은 질문 비교 |

시간은 운영 기준입니다. 핵심 실습과 복습·확장을 구분하되, 문서는 수업 뒤에도 다시 따라 할 수 있도록 제공합니다. 짧은 단원 → 함께 예제 실행 → 연결된 랩에서 한두 줄 수정 → 다음 단원으로 이어갑니다. 수업 후에는 선택 워크숍으로 복습합니다. **01~03은 직접 코딩**, 04부터 Copilot, 07부터 Codex 앱을 사용합니다.

## 실행 방식과 준비 시점

00에서는 기본 Python으로 기초를 배웠습니다. 01에서는 **외부 라이브러리를 설치하기 전에 이 저장소의 `.venv`를 먼저 만듭니다.** OpenAI와 Gemini는 같은 01 가상환경을 사용합니다. OpenAI·Gemini SDK와 .env 읽기 도구를 처음에 함께 설치합니다. Day 02에는 Gemini 키와 모델만 설정합니다. Docker Desktop은 Day 03에 설치합니다.

문자열·반복·검산 등 기본 예제는 파일을 열어 ▶ **Run Python File in Terminal**로 실행합니다. API 키는 최상위 `.env`에 저장합니다. 모델 예시는 OpenAI `gpt-4.1-nano`, Gemini 무료 등급 `gemini-2.5-flash-lite`이며, [선택 이유와 비용](SETUP.md#수업용-모델-선택-예시)을 먼저 확인합니다. 기본 요청 파일은 01의 `.venv`로 ▶ 실행할 수 있고, 옵션을 붙일 때는 교안의 터미널 명령을 사용합니다. 실제 호출 파일은 실행할 때마다 요청이 발생합니다. API 비용과 무료 한도는 각 서비스의 계정에서 확인합니다.

기본 수업은 실제 연결을 중심으로 진행합니다. `demo.py`나 `--live` 없는 기존 데모는 설치·결제·접속 문제가 생겼을 때 입력 구조를 연습하는 보조 경로입니다. 데모의 고정 답변을 실제 모델 결과로 기록하지 않습니다.

## 실습 자료와 답안

- [Day 01 랩 목록](day-01/labs/README.md)
- [Day 02 랩 목록](day-02/labs/README.md)
- [Day 03 랩 목록](day-03/labs/README.md)

Day 01~03은 각각 배우는 단원 5개와 수업 중 랩 5개를 구분하고, 수업 후 활동은 선택 워크숍으로 제공합니다. 랩마다 목적, 실행 방법, 직접 바꿀 부분, 확인 기준과 솔루션을 제공합니다. 답안은 접힌 링크에서 열 수 있습니다. 먼저 시도한 뒤 한글 주석과 비교하세요. 실제 모델 답변은 달라질 수 있으므로 문구가 완전히 같은지보다 지시 준수와 근거를 확인합니다.

## 개념은 실제 호출과 연결해서 읽습니다

[LLM 역사](day-01/03-how-llm-works/history.md), [질문 처리 흐름과 토큰 비용](day-01/04-tokens-and-cost/details.md), [기본 동작](day-01/03-how-llm-works/details.md), [업체별 현황](day-01/03-how-llm-works/providers.md)은 첫 호출 뒤 입력·토큰·모델 차이를 설명할 때 사용합니다. 모델 이름, 채팅 앱, API, 다운로드하는 모델 파일을 구분해 봅니다.

[OpenAI 시작하기](https://developers.openai.com/api/docs/quickstart) · [Gemini 시작하기](https://ai.google.dev/gemini-api/docs/quickstart) · [Ollama Docker](https://docs.ollama.com/docker)

## 첫 교과의 개념 학습

실제 연결과 함께 [기본 동작 교안](day-01/03-how-llm-works/details.md)에서 모델 구조·어휘사전·임베딩·전이학습을 확인합니다. 설명용 작은 예제와 실제 모델의 응답은 구분합니다. Day 01의 다섯 단원과 다섯 랩에서 기본을 익히고, 사전·벡터·문맥 범위의 추가 코딩은 수업 후 선택 워크숍으로 이어갑니다. 입력·예상 결과·한글 주석과 답안을 함께 제공합니다.
