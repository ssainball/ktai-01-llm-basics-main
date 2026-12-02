# 선택 복습 · 데모와 실제 API 호출

[Day 02 목차](../../README.md) · 수업 후 원하는 학생이 진행하는 복습입니다.

## 먼저 데모로 코드 읽기

[call_openai.py](call_openai.py)를 열고 ▶ **Run Python File in Terminal**로 실행합니다. 키 없이 고정된 배송 안내를 출력합니다. 이 결과는 모델이 만든 답변이 아닙니다.

`--question`은 문의 내용을 전달하고, `--live`는 실제 OpenAI 요청으로 전환하는 옵션입니다. 옵션을 붙일 때는 터미널을 사용합니다. 두 옵션을 생략하면 데모로 실행됩니다.

## 빈 문의 검사 추가하기

파일 아래쪽의 `prompt = ...` 줄 위에 있는 주석을 찾습니다. Day 02에서 배운 `strip()`과 `if`로 공백만 있는 문의를 걸러 보세요. 연결에 필요한 import와 함수는 준비되어 있으므로 수정하지 않아도 됩니다.

먼저 데모에서 정상 문의와 공백 문의를 비교합니다. VS Code에서 **Terminal → New Terminal**을 열고 저장소 최상위 폴더에서 실행합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/workshops/01-input-and-errors/call_openai.py --question "   "
```

macOS

```bash
.venv/bin/python day-02/workshops/01-input-and-errors/call_openai.py --question "   "
```

수정 전에는 공백 문의에도 데모 안내가 나옵니다. 수정 후에는 문의를 입력하라는 안내로 실행을 마치도록 합니다. 정상 문의에는 계속 답변이 나와야 합니다.

## 선택 · 실제 API로 한 건 보내기

[키와 모델 ID 설정](../../../SETUP.md#api-키-설정과-실행)을 마친 01의 가상환경에서 실행합니다. 실제 사용량이 발생하므로 정상 문의 한 건으로 확인합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/workshops/01-input-and-errors/call_openai.py --live --question "배송 예정일이 지났어요."
```

macOS

```bash
.venv/bin/python day-02/workshops/01-input-and-errors/call_openai.py --live --question "배송 예정일이 지났어요."
```

`모드: API` 아래 답변을 읽습니다. 배송 상태를 확인할 정보가 없는 상황에서 도착 날짜를 단정하지 않는지 살펴봅니다. 데모와 문장이 달라지는 것과 실제 정보가 확인되는 것은 별개입니다.

## 실습 후 솔루션 비교

<details>
<summary>솔루션 보기 · 직접 시도한 뒤 펼치세요</summary>

[call_openai_solution.py](call_openai_solution.py)는 문의의 앞뒤 공백을 정리하고 빈 문의를 요청 전에 차단합니다. 위 명령의 파일 이름만 바꾸어 같은 입력으로 비교하세요. 기본 ▶ 실행은 데모입니다.

</details>
