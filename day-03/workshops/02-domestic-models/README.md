# 선택 워크숍 02 · LG·KT·SK 모델로 확장

[Day 03](../../README.md) · [회사별 상세 안내](../../../extra-docker-llms/README.md)

작은 모델의 Python 호출이 성공했다면 같은 Ollama 컨테이너에서 국내 모델을 바꿔 봅니다. 각 모델은 다운로드 크기와 메모리 요구가 다릅니다. Day 03의 [세 모델 실습](../../../extra-docker-llms/README.md)을 마쳤다면 이 워크숍에서는 문의를 배송·환불 상황으로 바꿔 추가 복습합니다. 모델은 한 번에 하나씩 실행합니다.

1. [국내 모델 다운로드 안내](../../../extra-docker-llms/README.md#3-모델-받기와-요금-문의-보내기)에서 원하는 모델 파일과 배포 조건을 확인합니다.
2. 해당 `docker exec ktai-ollama ollama pull ...` 한 줄만 실행하고 완료를 기다립니다.
3. `docker exec ktai-ollama ollama list`에서 정확한 태그를 확인합니다.
4. 아래 파일 중 받은 모델의 파일을 열어 ▶로 실행합니다.

| 개발사 | 개별 실행 파일 | 직접 바꿀 부분 |
|---|---|---|
| LG | [ask_lg.py](../../../extra-docker-llms/ask_lg.py) | QUESTION |
| KT | [ask_kt.py](../../../extra-docker-llms/ask_kt.py) | QUESTION |
| SK텔레콤 | [ask_sk.py](../../../extra-docker-llms/ask_sk.py) | QUESTION |

모델 선택용 인자는 쓰지 않습니다. 각 파일에 모델명이 있으므로 자신이 받은 모델과 일치하는지 확인할 수 있습니다. 변환된 GGUF를 사용하는 경우 원래 개발사와 변환 배포자를 구분합니다. 한 모델의 사용 조건이 다른 모델에도 같다고 가정하지 않습니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 LG 모델을 받은 뒤 배송 문의를 보내는 예시입니다. ▶로 실행합니다. KT와 SK는 위 개별 파일의 QUESTION 한 줄을 같은 문의로 바꿔 비교합니다. 처음 작은 모델보다 느릴 수 있습니다.

</details>

## 같은 폴더의 연결 파일 알아보기

[local_api.py](local_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from local_api import call_local`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
