# Day 03 확장 · Docker 이미지로 국내 LLM 실행

[← Day 03](../day-03/README.md) · [Docker 설치 랩](../day-03/labs/01-docker-install/README.md)

Day 03에서 작은 모델로 Python 연결을 마친 뒤 **LG → KT → SKT 세 모델을 차례로 실행하는 실습**입니다. 이 경로는 같은 01 가상환경을 사용하며 `.env`나 API 키, 추가 Python 라이브러리는 필요하지 않습니다. 모델을 직접 실행하므로 PC 메모리·저장 공간과 다운로드 시간이 필요합니다.

Docker Hub에서 **Ollama 공식 이미지**를 받아 컨테이너를 시작합니다. 같은 컨테이너에서 LG EXAONE, KT 믿:음, SKT A.X의 모델 파일을 각각 받아 실행합니다. 이미지는 모델 실행 프로그램이고, 모델 파일은 Ollama가 읽는 가중치입니다. 첫 다운로드에는 인터넷이 필요합니다. [Ollama 공식 이미지](https://hub.docker.com/r/ollama/ollama/)

## 1. Docker Desktop 시작

Windows는 WSL 2 기반 Linux 컨테이너 환경을 사용합니다. macOS는 Apple Silicon 또는 Intel에 맞는 설치 파일을 선택합니다. Docker Desktop을 열고 터미널에서 `docker version`을 실행해 Client와 Server가 모두 표시되는지 확인합니다. [Windows 설치](https://docs.docker.com/desktop/setup/install/windows-install/) · [macOS 설치](https://docs.docker.com/desktop/setup/install/mac-install/)

### macOS에서 설치하기

#### 1. 내 Mac에 맞는 설치 파일 고르기

화면 왼쪽 위 ** Apple 메뉴 → 이 Mac에 관하여**를 엽니다. 이 화면에 표시된 **칩 또는 프로세서**와 **macOS 버전**을 확인합니다.

| 내 Mac에 표시되는 정보 | 다운로드 버튼 |
|---|---|
| 칩이 Apple M 시리즈입니다. 예를 들어 Apple M1 또는 M3입니다. | **Mac with Apple silicon** |
| 프로세서 이름에 Intel이 들어갑니다. 예를 들어 Intel Core i5입니다. | **Mac with Intel chip** |

공식 페이지에서 해당 버튼을 누릅니다. macOS 버전이 지원 조건에 맞는지도 같은 페이지에서 확인합니다. [Docker Desktop macOS 설치 페이지](https://docs.docker.com/desktop/setup/install/mac-install/)

#### 2. Docker를 응용 프로그램 폴더로 복사하기

1. Dock에서 **Finder**를 열고 왼쪽의 **다운로드**를 클릭합니다.
2. 내려받은 `Docker.dmg`를 두 번 클릭합니다. Docker 아이콘과 **Applications** 폴더가 보이는 창이 열립니다.
3. **Docker 아이콘을 Applications 폴더 위로 끌어다 놓습니다.** 복사가 끝날 때까지 기다립니다.
4. Finder 왼쪽의 **응용 프로그램**을 열고, 방금 복사된 **Docker**를 두 번 클릭합니다.

#### 3. 처음 실행할 때 나오는 화면 확인하기

사용 약관 화면이 나타나면 내용을 읽고, 동의하는 경우 **Accept**를 눌러 계속합니다. 버전에 따라 초기 설정 화면이 나올 수 있습니다. 수업에서는 기본 설정으로 시작합니다. 회사나 학교에서 관리하는 Mac에서 권한 요청으로 진행이 막히면 화면의 메시지를 담당자에게 전달합니다.

화면 오른쪽 위 메뉴 막대의 **Docker 고래 아이콘**을 클릭해 Docker가 실행 중인지 확인합니다. 시작 중이라면 실행이 완료될 때까지 기다립니다. 이후 모델 실습을 하는 동안 Docker Desktop을 실행 상태로 둡니다.

#### 4. 터미널에서 설치 확인하기

**Command(⌘) + Space**를 누르고 `터미널` 또는 `Terminal`을 검색한 뒤 Enter를 눌러 앱을 엽니다. 아래 명령을 **한 줄씩** 붙여 넣고 각 줄 끝에서 Enter를 누릅니다.

```bash
docker --version
docker version
docker run --rm hello-world
```

| 명령 | 성공했을 때 보이는 것 |
|---|---|
| `docker --version` | Docker 버전이 한 줄로 나옵니다. |
| `docker version` | 명령 프로그램 정보인 `Client`와 실행 엔진 정보인 `Server`가 모두 나옵니다. |
| `docker run --rm hello-world` | 처음에는 테스트 이미지를 내려받고, 끝에 `Hello from Docker!`가 나옵니다. |

`docker: command not found`가 나오면 Docker Desktop의 초기 설정을 마치고 **새 터미널**에서 다시 실행합니다. `Client`만 나오면 고래 아이콘에서 Docker 실행 상태를 먼저 확인합니다. `Server`까지 보이는데 테스트 이미지 다운로드가 실패하면 [이미지 다운로드 문제 해결](troubleshooting.md#4-엔진은-켜졌지만-이미지나-모델을-못-받습니다)을 확인합니다.

#### 5. VS Code에서 실습 폴더 열기

설치 확인이 끝나면 VS Code에서 **File → Open Folder**를 선택하고 이 저장소의 `ktai-01-llm-basics` 폴더를 엽니다. 이어서 **Terminal → New Terminal**을 선택합니다. 이 터미널에서 아래 **2. 이미지 받기와 컨테이너 실행**부터 따라갑니다.

설치가 막히거나 Server가 표시되지 않으면 [Docker 문제 해결](troubleshooting.md)에서 증상에 맞는 순서로 확인하세요.

## 화면으로 진행하고 있다면

Day 03의 [Docker Desktop 화면 실습](../day-03/02-run-small-model/README.md)으로 만든 `ktai-ollama`를 그대로 사용합니다. **Containers → ktai-ollama → Start → Exec** 순서로 엽니다. 이미 Running이면 Start는 생략합니다. 아래 2단계는 건너뛰고 3단계의 모델을 받습니다.

Exec 안에서는 아래처럼 **docker exec ktai-ollama 없이** 실행합니다. LG → KT → SKT 순서로 다운로드가 끝난 뒤 다음 모델로 진행합니다.

```sh
ollama pull hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M
ollama pull hf.co/mykor/Midm-2.0-Mini-Instruct-gguf:Q4_K_M
ollama pull hf.co/mykor/A.X-4.0-Light-gguf:Q4_K_M
ollama list
```

Python 파일은 컨테이너 Exec가 아닌 **VS Code에서 ▶로 실행**합니다. 수업 뒤에는 Containers의 Stop, 다음에는 Start로 다시 켭니다. 아래 docker로 시작하는 명령은 PC의 터미널에서 실행하는 대안입니다.

## 2. 이미지 받기와 컨테이너 실행

**Day 03에서 만든 ktai-ollama가 있다면 아래 pull·run을 반복하지 않습니다.** Docker Desktop을 켜고 `docker start ktai-ollama`로 기존 컨테이너를 시작한 뒤 3단계로 이동합니다. 처음 만드는 경우에만 아래 명령을 순서대로 실행합니다.


```text
docker pull ollama/ollama
docker run -d --name ktai-ollama -p 127.0.0.1:11434:11434 -v ktai-ollama-models:/root/.ollama ollama/ollama
docker ps --filter name=ktai-ollama
```

`docker pull`은 이미지를 내려받고, `docker run`은 컨테이너를 시작합니다. `-v`로 연결한 볼륨에 모델 파일이 저장됩니다. 포트 11434는 이 PC의 Python에서 Ollama에 접속할 때 사용합니다. [Ollama Docker 공식 안내](https://docs.ollama.com/docker)

## 3. 모델 받기와 요금 문의 보내기

Ollama 컨테이너 하나에서 아래 세 모델을 실행할 수 있습니다. 모델은 LG → KT → SKT 순서로 한 번에 하나씩 받아 실행합니다. SKT 모델은 더 많은 메모리와 실행 시간이 필요할 수 있습니다. [Ollama에서 GGUF 모델 받기](https://huggingface.co/docs/hub/ollama)

| 실행 파일 | 모델 | 실습용 파일 |
|---|---|---|
| [`ask_lg.py`](ask_lg.py) | LG AI연구원 EXAONE 4.0 1.2B | [LG AI연구원이 공개한 GGUF](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF/tree/main) |
| [`ask_kt.py`](ask_kt.py) | KT 믿:음 2.0 Mini Instruct | [KT 원본](https://huggingface.co/K-intelligence/Midm-2.0-Mini-Instruct) · [mykor가 변환한 GGUF](https://huggingface.co/mykor/Midm-2.0-Mini-Instruct-gguf/tree/main) |
| [`ask_sk.py`](ask_sk.py) | SKT A.X 4.0 Light | [SKT 원본](https://huggingface.co/skt/A.X-4.0-Light) · [mykor가 변환한 GGUF](https://huggingface.co/mykor/A.X-4.0-Light-gguf/tree/main) |

`Q4_K_M`은 다운로드할 GGUF 파일의 양자화 유형입니다. 모델별 사용 조건은 표의 배포 페이지에서 확인할 수 있습니다. 아래 다운로드 명령을 LG → KT → SKT 순서로 실행합니다. 다운로드가 끝날 때까지 기다린 뒤 다음 모델로 넘어갑니다.

```text
docker exec ktai-ollama ollama pull hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M
docker exec ktai-ollama ollama pull hf.co/mykor/Midm-2.0-Mini-Instruct-gguf:Q4_K_M
docker exec ktai-ollama ollama pull hf.co/mykor/A.X-4.0-Light-gguf:Q4_K_M
docker exec ktai-ollama ollama list
```

파이썬 연동 전에 터미널에서 먼저 확인하려면 다음 명령 중 하나를 실행하세요. 세 모델에 같은 요금 문의를 보내면 어떤 항목을 먼저 확인하라고 안내하는지 비교할 수 있습니다.

```text
docker exec ktai-ollama ollama run hf.co/LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF:Q4_K_M "이번 달 요금이 지난달보다 많이 나왔어요. 먼저 확인할 항목 한 가지를 한국어로 알려 주세요."
docker exec ktai-ollama ollama run hf.co/mykor/Midm-2.0-Mini-Instruct-gguf:Q4_K_M "이번 달 요금이 지난달보다 많이 나왔어요. 먼저 확인할 항목 한 가지를 한국어로 알려 주세요."
docker exec ktai-ollama ollama run hf.co/mykor/A.X-4.0-Light-gguf:Q4_K_M "이번 달 요금이 지난달보다 많이 나왔어요. 먼저 확인할 항목 한 가지를 한국어로 알려 주세요."
```


## 4. 파이썬으로 Ollama API 호출하기

이 예제는 PC에서 실행하는 Python이 컨테이너 안의 Ollama로 요청을 보내는 방식입니다. 별도 패키지나 OpenAI API 키가 필요하지 않습니다. 위의 컨테이너 시작 명령은 Ollama 포트를 `127.0.0.1`에 연결하므로 이 PC에서 접속할 수 있습니다.

이전 교안으로 이미 컨테이너를 만들었다면 `docker port ktai-ollama`로 먼저 확인합니다. 포트 연결이 표시되지 않으면 기존 저장 위치를 먼저 확인합니다. Desktop 화면으로 만든 경우 Host path의 ollama-models 폴더, 아래 명령으로 만든 경우 이름 있는 볼륨을 사용합니다. 재생성할 때 같은 저장 위치를 연결해야 모델을 재사용할 수 있습니다. 아래 예제는 명령으로 만든 이름 있는 볼륨 방식에만 해당합니다. 화면 방식은 [Run 설정](../day-03/02-run-small-model/README.md#2-run-화면에서-컨테이너-만들기)에 따라 같은 Host path를 연결합니다.

```text
docker stop ktai-ollama
docker rm ktai-ollama
docker run -d --name ktai-ollama -p 127.0.0.1:11434:11434 -v ktai-ollama-models:/root/.ollama ollama/ollama
```

실행하려는 모델의 Python 파일을 열고 01의 `.venv`가 선택된 상태에서 ▶로 실행합니다. 각 파일에 모델 ID와 문의가 들어 있습니다. 터미널로 실행하고 싶다면 아래 명령의 python을 Windows는 `.\.venv\Scripts\python.exe`, macOS는 `.venv/bin/python`으로 바꿉니다.

```text
python extra-docker-llms/ask_lg.py
python extra-docker-llms/ask_kt.py
python extra-docker-llms/ask_sk.py
```

코드는 모델 이름과 문의를 JSON으로 만들어 `POST /api/generate`에 보냅니다. `stream=False`로 전체 답변을 한 번에 받고, 응답의 `response` 값을 출력합니다. 첫 실행은 모델을 메모리에 올리느라 시간이 걸릴 수 있습니다. [Ollama 생성 API](https://docs.ollama.com/api/generate)

- 정상 실행되면 `모델:`, `문의:`, `답변:`이 표시됩니다. 같은 문의의 모델별 답변을 비교해 보세요. 문의를 바꾸려면 실행 파일 위쪽의 `QUESTION` 문장을 수정합니다.
- 연결 오류가 나오면 `docker ps --filter name=ktai-ollama`와 `docker port ktai-ollama`를 확인합니다.
- 모델을 찾지 못한다면 `docker exec ktai-ollama ollama list`에서 모델 이름을 확인하고 3단계의 다운로드 명령을 실행합니다.

## 5. 종료와 재실행

```text
docker stop ktai-ollama
docker start ktai-ollama
```

위 두 명령을 연속으로 실행하는 것이 아닙니다. 오늘 끝낼 때 stop, 다음 실습을 시작할 때 start를 사용합니다. 다음 실습에서는 `docker start`부터 실행합니다. 컨테이너 이름이 이미 사용 중이라는 메시지가 나오면 `docker ps -a --filter name=ktai-ollama`로 확인하세요. 모델이 보이지 않으면 `docker exec ktai-ollama ollama list`를 실행해 다운로드가 끝났는지 확인합니다.

## 직접 바꿔 보고 확인하기

1. LG → KT → SKT 순서로 각 Python 파일을 실행합니다. 시작 모델의 답변과 국내 모델의 답변이 같은 문장일 필요는 없습니다.
2. 실행 파일의 `QUESTION`만 배송 문의로 바꿉니다. 예: `"배송 예정일이 지났어요."`
3. 같은 파일을 다시 실행해 답변이 배송 문의에 맞게 바뀌었는지 확인합니다. 실제 조회 없이 도착 날짜를 단정하지 않는지도 봅니다.
4. 세 모델의 문의를 같게 맞추고 답변을 비교합니다. 세 모델을 동시에 실행할 필요는 없습니다.

각 회사의 실행 파일은 같은 폴더의 [ask_ollama.py](ask_ollama.py)를 사용합니다. `from ask_ollama import print_answer`는 같은 폴더에 준비된 요청·출력 기능을 가져오는 줄입니다. 학생은 우선 `QUESTION` 한 줄부터 수정합니다. 이 예제는 답변을 화면에만 출력하며 Day 03의 종합 비교 JSON은 갱신하지 않습니다. 비교 기록은 별도로 작성합니다.

`ask_ollama.py`는 빈 문의를 전송하지 않으며, 답변을 최대 256개의 생성 토큰으로 제한합니다. JSON 형식 오류와 빈 텍스트는 안내 후 중단합니다. 답변이 잘리면 연결 파일의 `num_predict`가 출력 길이에 관계한다는 것을 선생님과 확인합니다.

<details>
<summary>수정 예시 보기</summary>

```python
QUESTION = "배송 예정일이 지났어요."
```

다른 줄은 유지합니다. 정답은 고정 문장이 아니라 배송 내역처럼 확인할 수 있는 행동을 안내하고 확인되지 않은 사실을 단정하지 않는 답변입니다.

</details>

## 세 모델 비교 기록

| 모델 | 첫 확인 항목 | 한국어 지시 준수 | 확인하지 않은 사실의 단정 | 실행 상태·체감 속도 |
|---|---|---|---|---|
| LG EXAONE | | | | |
| KT 믿:음 | | | | |
| SKT A.X | | | | |

각 답변에서 판단 근거가 된 문장 하나를 적습니다. 실행이 안 된 경우 답변을 추측해서 채우지 않고 오류 단계 또는 선생님 시연이라고 표시합니다. 한 번의 실행만으로 모델 전체의 우열을 결론 내리지 않습니다.
