# 랩 03 · Gemini에 보낼 질문 바꾸기

[배우는 단원 · Gemini 준비](../../03-connect-gemini/README.md) · [랩 목록](../README.md)

무료 등급 이용과 단독 연결을 확인한 뒤 진행합니다. [practice.py](practice.py)를 엽니다. 연결 함수는 다른 파일에 준비되어 있으므로 학생은 QUESTION 한 줄을 바꿉니다.

```python
QUESTION = "배송 예정일이 지났어요."
```

최상위 `.env`에 Gemini 키와 모델 ID를 저장한 뒤 01의 가상환경에서 실행합니다. 실제 요청 한 건이 발생합니다.

아래 실행 파일을 열어 ▶ **Run Python File in Terminal**로 실행해도 됩니다. VS Code가 01의 `.venv`를 사용하는지 확인합니다. 아래 명령은 터미널로 실행하는 대안이며 두 방법을 연속으로 실행할 필요는 없습니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/labs/03-gemini/practice.py
```

macOS

```bash
.venv/bin/python day-02/labs/03-gemini/practice.py
```

보낸 입력이 배송 문의인지, 답변이 해당 문의에 관계있는지 봅니다. 앞서 빈 문의를 확인한 것처럼 이 파일도 QUESTION이 비어 있으면 호출 전에 멈추도록 준비되어 있습니다.

한 번 더 해보고 싶다면 문의는 고정하고 INSTRUCTION을 확인 질문 한 가지로 바꿉니다. 무료 한도가 부족하면 멈추고 이전 결과를 읽습니다.

<details>
<summary>솔루션 보기</summary>

[solution.py](solution.py)는 배송 문의로 바꾼 예입니다. 위 터미널 명령에서 파일명만 solution.py로 바꿉니다. 실제 요청 한 건이 발생합니다. SDK 연결 코드는 같은 폴더의 [gemini_api.py](gemini_api.py)에 있으며 이번 랩에서 직접 구현하지 않습니다.

</details>

다음은 [같은 입력으로 비교](../../04-compare-answers/README.md)입니다.

## 같은 폴더의 연결 파일 알아보기

[gemini_api.py](gemini_api.py)는 모델에 요청하고 답변을 받는 준비된 파일입니다. `from gemini_api import call_gemini`은 **같은 폴더의 파일에서 그 기능을 가져온다**는 뜻입니다. 라이브러리를 설치하는 명령은 아닙니다.

여러 실습에서 같은 모양을 반복해서 사용합니다. 먼저 질문과 지시를 바꿔 실행하고, 익숙해지면 연결 파일을 열어 요청과 답변 부분을 읽어 봅니다. 연결 파일도 이 폴더에 함께 두세요. OpenAI·Gemini의 키는 01 최상위 `.env` 하나에서 읽고, 로컬 모델에는 키가 필요하지 않습니다.
