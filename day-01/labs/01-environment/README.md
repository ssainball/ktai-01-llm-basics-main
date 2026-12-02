# 랩 01 · 준비 상태 확인

[배우는 단원 · 실습 준비](../../01-get-ready/README.md) · [랩 목록](../README.md)

이번에는 새 코드를 작성하지 않습니다. 선생님과 준비한 Python이 어느 환경에서 실행되는지 확인합니다.

## 실행하기

1. [check_ready.py](check_ready.py)를 엽니다.
2. 위쪽 ▶의 **Run Python File in Terminal**로 실행합니다.
3. 아래 Terminal에서 현재 Python 경로, 가상환경 사용 여부, OpenAI·Gemini SDK와 .env 읽기 도구의 설치 여부를 봅니다.

| 확인 | 준비됐을 때 |
|---|---|
| 현재 Python | 01 폴더의 .venv 안에 있는 Python 경로 |
| 가상환경 | 사용 중 |
| OpenAI SDK | 설치됨 |
| Gemini SDK | 설치됨 |
| .env 읽기 도구 | 설치됨 |

기본 환경이라고 나오면 [SETUP의 환경 확인](../../../SETUP.md#가상환경과-라이브러리-확인)을 봅니다. OpenAI·Gemini SDK나 .env 읽기 도구가 없으면 같은 안내의 requirements.txt 설치 명령을 실행합니다. 이 확인은 API 키와 실제 호출 없이 진행합니다.

## 한 번 더 확인하기

파일을 닫았다 다시 열고 실행해도 같은 환경인지 봅니다. `.venv`는 매 실행마다 새로 만드는 폴더가 아닙니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 같은 준비 상태를 확인하는 완성 코드입니다. ▶로 실행합니다. 코드가 같아도 내 PC에서 어떤 Python이 선택됐는지에 따라 결과가 다를 수 있습니다.

</details>

준비를 마쳤다면 [SETUP의 계정·키 발급](../../../SETUP.md#openai-계정과-api-키-발급)과 .env 작성을 진행한 뒤 [첫 질문 단원](../../02-first-question/README.md)으로 이동합니다.
