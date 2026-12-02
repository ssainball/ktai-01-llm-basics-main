# 02 · Ollama 이미지와 작은 모델 받기

[Day 03](../README.md) · [다음 Python 연결](../03-connect-python/README.md)

먼저 작은 모델 하나로 다운로드와 연결을 확인합니다. 이 수업의 시작 모델은 `qwen2.5:0.5b`입니다. 다운로드 크기는 약 398MB인 배포 사례이며 실행 메모리는 파일 크기보다 더 필요합니다. 최신·최고 성능 모델을 고르는 활동은 뒤의 비교에서 다룹니다. [모델 배포 페이지](https://ollama.com/library/qwen2.5:0.5b)

## 1. Docker Desktop 화면으로 이미지 받기

Windows와 macOS에서 같은 흐름입니다. Docker Desktop을 켜고 엔진 시작이 끝날 때까지 기다립니다. 화면 이름은 버전에 따라 조금 다를 수 있습니다.

```mermaid
flowchart LR
 A["이미지 검색 · ollama/ollama"] --> B["Pull · 다운로드"]
 B --> C["Images → Run"] --> D["이름·포트·저장 폴더 설정"]
 D --> E["Containers → ktai-ollama"] --> F["Exec에서 모델 받기·질문"]
```

1. 먼저 **Containers**에서 `ktai-ollama`가 이미 있는지 확인합니다. 있다면 **Start(▶)**로 켜고 3단계로 이동합니다. 같은 컨테이너를 새로 만들지 않습니다.
2. 처음이라면 Docker Desktop 위쪽 검색에서 `ollama/ollama`를 검색합니다. 로컬 Images 검색은 이미 받은 이미지 목록만 걸러낼 수 있으므로 Docker Hub 이미지 검색 결과인지 확인합니다.
3. 저장소 이름이 정확히 **ollama/ollama**인지 확인하고 **Pull**로 받습니다. 태그 선택이 있으면 `latest`를 사용합니다. 검색·다운로드 화면에서 로그인을 요구하면 화면 안내를 따르거나 아래 터미널 대안을 사용합니다.
4. 다운로드가 끝나면 왼쪽 **Images**의 로컬 목록에서 `ollama/ollama`를 찾습니다.

### 같은 작업을 PC 터미널에서 하기 · 이미지 받기

```text
docker pull ollama/ollama
```

## 2. Run 화면에서 컨테이너 만들기

모델을 보관할 폴더를 먼저 만듭니다. Windows는 파일 탐색기에서 `C:\ktai\ollama-models`, macOS는 Finder에서 사용자 홈 아래 `ktai/ollama-models` 폴더를 만듭니다. 수업 저장소 밖의 데이터 폴더이므로 GitHub에 올리지 않습니다.

Images에서 `ollama/ollama`의 **Run(▶)**을 누르고 **Optional settings**를 펼칩니다.

| 입력 항목 | 넣을 값 | 뜻 |
|---|---|---|
| Container name | `ktai-ollama` | 다음 실습에서도 사용할 이름 |
| Ports · Host port | `11434` | 내 컴퓨터의 Python이 연결할 번호 |
| Container port | `11434/tcp` | 이미지에 표시된 Ollama 포트 |
| Volumes · Host path | 방금 만든 ollama-models 폴더의 실제 경로 | 모델 파일을 보관할 내 컴퓨터 폴더 |
| Volumes · Container path | `/root/.ollama` | 컨테이너 안에서 모델을 읽는 위치 |

Host path는 폴더 선택 버튼이 있으면 그 버튼으로 선택합니다. macOS에서는 `~` 대신 `/Users/내사용자이름/ktai/ollama-models`처럼 실제 전체 경로를 사용합니다. Host path와 Container path를 거꾸로 넣지 않습니다. 환경 변수는 추가하지 않습니다.

**Run**을 누른 뒤 **Containers**에서 `ktai-ollama`가 Running인지 확인합니다. 상세 화면의 **Inspect**에서 포트 연결과 마운트를 확인할 수 있습니다. 이 화면 방식은 내 폴더를 직접 연결하는 **bind mount**이므로 Volumes 목록의 이름 있는 볼륨과 다릅니다. 아래 PC 터미널 명령은 이름 있는 볼륨을 사용합니다. 두 방식 중 하나만 선택하고 기존 저장 위치를 유지합니다.

Host port만 입력한 화면 설정은 PC의 여러 네트워크 주소에 포트를 공개할 수 있습니다. 이 PC의 localhost로만 포트를 묶으려면 아래 PC 터미널 명령의 `127.0.0.1:11434:11434` 설정을 사용합니다. 어느 방식이든 수업 Python의 요청 주소는 `http://127.0.0.1:11434`입니다.

### 같은 작업을 PC 터미널에서 하기 · 컨테이너 시작

처음 만드는 경우에만 실행합니다. 화면에서 이미 만들었다면 이 명령을 다시 실행하지 않습니다. 명령 방식은 이름 있는 볼륨에 모델을 보관합니다.

```text
docker run -d --name ktai-ollama -p 127.0.0.1:11434:11434 -v ktai-ollama-models:/root/.ollama ollama/ollama
docker ps --filter name=ktai-ollama
```

이미 만들어 둔 컨테이너가 멈춰 있다면 새로 만들지 않고 다음 명령으로 켭니다.

```text
docker start ktai-ollama
```

## 3. Desktop의 Exec에서 모델 파일 받기

**Containers → ktai-ollama 이름 클릭 → Exec**을 엽니다. Debug 화면이 대신 보이면 Debug 모드를 끄고 Exec를 사용합니다. 이 창은 이미 컨테이너 안이므로 **docker exec를 앞에 붙이지 않습니다.** Logs는 출력 기록을 읽는 화면이고 명령 입력은 Exec에서 합니다.

```sh
ollama pull qwen2.5:0.5b
ollama list
```

첫 줄은 모델 파일을 받고, 두 번째 줄은 받은 모델을 확인합니다. Docker 이미지 다운로드와 별도 과정입니다. 목록에 정확한 태그가 보일 때까지 기다립니다.

### 같은 작업을 PC 터미널에서 하기 · 모델 받기

Exec에서 이미 다운로드했다면 다시 받을 필요는 없습니다.

```text
docker exec ktai-ollama ollama pull qwen2.5:0.5b
docker exec ktai-ollama ollama list
```

## 4. 같은 Exec 화면에서 한 번 질문

```sh
ollama run qwen2.5:0.5b "한국어로 인사 한 문장을 작성하세요."
```

답변이 나오면 모델 실행을 확인한 것입니다. 첫 응답은 모델을 메모리에 올리느라 오래 걸릴 수 있습니다. 작은 모델은 한국어 지시를 잘 지키지 못할 수 있으므로 연결 성공과 답변 품질은 구분합니다.

| 명령을 넣는 곳 | 모델 목록 확인 |
|---|---|
| Docker Desktop의 컨테이너 Exec | `ollama list` |
| VS Code 터미널·PowerShell·macOS 터미널 | `docker exec ktai-ollama ollama list` |



### 같은 질문을 PC 터미널에서 보내기

```text
docker exec ktai-ollama ollama run qwen2.5:0.5b "한국어로 인사 한 문장을 작성하세요."
```

실제 질문은 Exec와 PC 터미널 중 한 곳에서 실행하면 됩니다. 두 방식으로 실행하면 모델에도 두 번 질문합니다. 별도 Ollama 앱과 포트가 겹치면 [문제 해결](../../extra-docker-llms/troubleshooting.md)을 확인합니다.

## 오늘 실습이 모두 끝난 뒤 · 화면에서 중지와 재시작

Python 연결과 LG·KT·SKT 실습 동안 컨테이너를 켜 둡니다. 모두 마쳤을 때 **Containers → ktai-ollama → Stop(■)**을 누릅니다. 다음 실습에는 같은 항목의 **Start(▶)**를 누릅니다. Delete로 지우거나 모델 보관 폴더를 삭제할 필요는 없습니다.

### PC 터미널에서 중지하기

```text
docker stop ktai-ollama
```

### 다음 실습 때 PC 터미널에서 다시 켜기

```text
docker start ktai-ollama
```

중지와 재시작 명령을 연속으로 실행하지 않습니다.

<details>
<summary>솔루션 보기 · 모델 목록 확인</summary>

[solution.py](../labs/02-ollama-model/solution.py)를 ▶로 실행하면 로컬 서버의 모델 목록을 조회합니다. `qwen2.5:0.5b`가 있는지 확인합니다. 이 조회는 모델 답변을 생성하지 않습니다.

</details>

[Docker Desktop Images](https://docs.docker.com/desktop/use-desktop/images/) · [Containers와 Exec](https://docs.docker.com/desktop/use-desktop/container/) · [Ollama Docker 공식 안내](https://docs.ollama.com/docker) · [모델 목록 API](https://docs.ollama.com/api/tags)

선생님과 모델의 첫 응답을 확인했다면 [랩 02](../labs/02-ollama-model/README.md)에서 질문 문장만 바꿔 봅니다.
