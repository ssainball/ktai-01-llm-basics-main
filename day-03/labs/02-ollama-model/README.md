# 랩 02 · 모델에 보낼 질문 문장 바꾸기

[배우는 단원 · 모델 준비](../../02-run-small-model/README.md) · [랩 목록](../README.md)

Ollama 컨테이너와 qwen2.5:0.5b 다운로드를 마쳤다면 진행합니다. Docker Desktop의 **Containers → ktai-ollama → Exec**에서 아래 명령을 실행합니다. Logs 화면에 입력하지 않습니다.

```text
ollama run qwen2.5:0.5b "한국어로 인사 한 문장을 작성하세요."
```

답변이 오면 명령 끝의 따옴표 안 문장만 배송 문의로 바꿉니다. 모델 태그는 그대로 둡니다.

```text
ollama run qwen2.5:0.5b "배송 예정일이 지났어요. 먼저 확인할 항목 하나를 한국어로 안내하세요."
```

실제 로컬 모델 요청이 발생합니다. 연결 성공과 답변 품질을 구분합니다. 모델이 조건을 지키지 않아도 결과를 그대로 읽습니다.

<details>
<summary>솔루션 보기</summary>

위 두 번째 명령이 배송 문의 예시입니다. 설치한 모델이 맞는지 확인하려면 [solution.py](solution.py)를 ▶로 실행해 목록을 봅니다. 목록 조회는 답변을 생성하지 않습니다.

</details>

Docker Desktop을 켜 둔 채 [Python 연결](../../03-connect-python/README.md)로 이동합니다. 컨테이너 중지는 오늘 실습을 모두 마친 뒤 진행합니다.

VS Code·PowerShell·macOS 터미널에서 실행하고 싶다면 위 명령 앞에 `docker exec ktai-ollama`를 붙입니다. 컨테이너 Exec 안에서는 이 접두어를 쓰지 않습니다.

## 같은 질문을 PC 터미널에서 보내기

```text
docker exec ktai-ollama ollama run qwen2.5:0.5b "한국어로 인사 한 문장을 작성하세요."
docker exec ktai-ollama ollama run qwen2.5:0.5b "배송 예정일이 지났어요. 먼저 확인할 항목 하나를 한국어로 안내하세요."
```

두 질문을 차례로 비교하는 예시입니다. 위 Exec 화면에서 이미 실행했다면 같은 질문을 다시 실행할 필요는 없습니다.
