# Day 02 · 같은 질문을 다른 LLM에도 보내 봅시다

[교과 목차](../README.md) · [이전 Day 01](../day-01/README.md) · [수업 중 랩](labs/README.md) · [선택 워크숍](workshops/README.md) · [다음 Day 03](../day-03/README.md)

Day 01에서 질문 한 줄과 답변 조건을 바꿨습니다. 오늘은 빈 문의를 확인하고, Gemini에도 같은 질문을 보내고, 결과를 비교해 보관합니다. Python 가상환경은 어제 만든 01의 .venv를 계속 사용합니다.

## 배우는 단원과 수업 중 랩

짧게 읽고 함께 실행한 뒤 연결된 랩에서 한두 줄만 바꿉니다. 8시간 운영 기준이며 연결 확인과 반복 연습에 충분히 시간을 사용합니다.

| 순서 | 함께 배울 내용 | 직접 해 볼 랩 |
|---|---|---|
| 1 | [OpenAI 다시 사용하기](01-use-openai-again/README.md) | [랩 01 · 문의 바꾸기](labs/01-openai-review/README.md) |
| 2 | [빈 문의 확인하기](02-check-input/README.md) | [랩 02 · 공백과 빈 문자열](labs/02-check-input/README.md) |
| 3 | [Gemini 연결하기](03-connect-gemini/README.md) | [랩 03 · Gemini 질문 변경](labs/03-gemini/README.md) |
| 4 | [같은 입력으로 답변 비교](04-compare-answers/README.md) | [랩 04 · 두 API 비교](labs/04-compare-models/README.md) |
| 5 | [결과 보관하기](05-save-results/README.md) | [랩 05 · 메모 저장](labs/05-save-response/README.md) |

![같은 질문과 지시를 두 제공사에 전달해 결과를 비교하는 흐름](../assets/images/provider-comparison.png)

## 실행 방법

실제 API 파일은 `.env`를 저장한 뒤 01의 가상환경으로 ▶ 실행하거나 교안의 명령으로 실행합니다. 기본 문자열·입력 확인·저장 예제는 ▶로 실행합니다. 각 페이지에 실제 요청이 발생하는지 표시했습니다. 두 제공사를 비교하는 파일은 실행 한 번에 제공사별 요청 한 건씩 발생할 수 있습니다.

Gemini는 무료 등급이 제공되는 모델과 프로젝트 상태를 먼저 확인합니다. 한도에 도달하면 연속 재시도하지 않습니다. 무료 이용이 안 되는 학생에게 유료 전환을 요구하지 않으며 OpenAI 기록과 선생님 시연을 구분해 검토할 수 있습니다.

## 수업 후에는

여러 문의 일괄 처리, 상태 집계와 상세 오류 분석은 [선택 워크숍](workshops/README.md)에 있습니다. 오늘 고친 두 줄과 실제 응답, 비교 메모를 보관하면 됩니다. 별도 assignment 폴더는 사용하지 않습니다. 키와 .venv는 GitHub 업로드에서 제외합니다.
