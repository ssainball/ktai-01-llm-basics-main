# 선택 워크숍 03 · 같은 입력의 종합 비교

[Day 03](../../README.md)

1. 작은 모델 또는 실행 가능한 국내 모델 하나를 고릅니다. 사용한 정확한 태그를 기록합니다.
2. [로컬 Python 랩](../../labs/03-local-python/README.md)의 MODEL과 QUESTION, INSTRUCTION을 자신의 조건으로 바꿉니다. 예: 환불 문의에 확인 질문 두 가지.
3. Docker Desktop과 컨테이너를 켠 뒤 실행하고 실제 답변을 보관합니다.
4. Day 02의 OpenAI·Gemini 비교에서도 같은 문의와 지시를 사용합니다. 재호출 전 비용·한도를 확인합니다.
5. [비교 랩](../../labs/05-compare-models/README.md)으로 입력이 같은지 확인하고 지시 준수·근거·실행 조건을 비교합니다.
6. 실습을 마치면 Docker Desktop의 **Containers → ktai-ollama → Stop**으로 중지합니다. 다음 실습에는 Start로 켭니다. PC 터미널 대안은 중지 `docker stop ktai-ollama`, 시작 `docker start ktai-ollama`입니다.

보관할 결과는 수정한 Python, 가상 문의에 대한 실제 응답, 정확한 모델명과 비교표입니다. 한 번의 측정으로 모델의 전체 우열을 결론 내리지 않습니다. Docker 설치가 막힌 경우 오류 단계와 시도한 조치를 적고 시연 결과와 구분합니다. 키·.venv·모델 파일을 GitHub에 올리지 않습니다.

<details>
<summary>예시 답안 보기</summary>

[solution.py](solution.py)는 환불 문의로 로컬 응답을 받아 outputs/day-03-assignment.json에 저장합니다. 이 파일은 수업 비교 랩이 읽는 day-03-local-response.json과 별개이므로, 답안 결과는 직접 열어 비교표에 옮깁니다. 수업 비교 프로그램으로 확인하려면 위 2~5번처럼 수업 랩에서 다시 실행해야 합니다. ▶로 실행합니다. 실제 답변은 정해져 있지 않으므로 질문 수와 근거 없는 단정 여부를 검토합니다. 비교표에는 실제 응답의 문장을 근거로 씁니다.

</details>

## 같은 폴더의 연결 파일 알아보기

[local_api.py](local_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from local_api import call_local`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
