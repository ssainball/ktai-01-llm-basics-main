# 선택 더 해보기 · 새 응답을 JSON에 추가하기

[랩 05로 돌아가기](README.md) · 수업 중 랩 05는 이미 받은 비교 결과를 읽으므로 추가 API 요청이 없습니다. 이 자료는 새 답변을 받아 기록하는 선택 확장입니다.

## 먼저 데모 저장 확인

[save_response.py](save_response.py)를 열고 ▶ **Run Python File in Terminal**로 실행합니다. 고정된 데모 답변 한 건을 `outputs/day-02-responses.json`에 추가합니다. 파일이 없으면 새로 만듭니다.

왼쪽 Explorer에서 `outputs` 폴더의 파일을 엽니다. `question`은 문의, `answer`는 답변이며 `mode: "demo"`는 데모 기록이라는 표시입니다. 다시 실행하면 기존 기록을 유지하고 한 건을 더 붙입니다. 수업 랩의 메모 파일이나 제공사 비교 파일은 바꾸지 않습니다.

## 선택 · 실제 답변 한 건 추가

[API 키와 모델 ID](../../../SETUP.md#api-키-설정과-실행)를 `.env`에 저장한 뒤 01의 가상환경에서, 저장소 최상위 폴더를 기준으로 실행합니다. 실행마다 실제 요청 한 건이 발생합니다.

Windows PowerShell

```powershell
.\.venv\Scripts\python.exe day-02/labs/05-save-response/save_response.py --live --question "이번 달 요금이 지난달보다 많이 나왔어요."
```

macOS

```bash
.venv/bin/python day-02/labs/05-save-response/save_response.py --live --question "이번 달 요금이 지난달보다 많이 나왔어요."
```

저장 파일의 마지막 기록에서 `mode: "api"`, 모델 ID, 문의, 답변을 확인합니다. 데모 기록과 실제 기록이 한 목록에 들어갈 수 있으므로 `mode`를 함께 읽습니다.

## 저장 파일 안내가 나타난다면

기존 파일의 JSON 문법이나 목록 형식이 잘못되면 **API 요청 전에 중단**하며 원본을 덮어쓰지 않습니다. 파일 내용을 확인하거나 다른 이름으로 복사해 보관한 뒤 복구합니다. 빈 문의도 요청하지 않습니다. API 요청 자체가 실패하면 새 응답은 추가되지 않습니다.

이 예제는 한 프로그램에서 순서대로 저장하는 연습입니다. 동시에 여러 창에서 실행하지 않습니다. JSON은 데이터 파일의 한 형식이며, 저장·읽기 준비 코드를 지금 모두 외울 필요는 없습니다.

<details>
<summary>실습 후 솔루션 보기</summary>

[api_solution.py](api_solution.py)는 같은 저장 동작을 확인하는 완성 예제입니다. ▶는 데모이며 같은 JSON 파일에 한 건을 추가합니다. 실제 요청은 위 명령의 파일 이름을 바꾸어 실행합니다.

</details>
