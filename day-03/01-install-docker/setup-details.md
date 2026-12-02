# 랩 01 · Docker Desktop 설치와 첫 확인

기본 수업은 [Docker Desktop 설치 화면](README.md)과 [이미지·컨테이너 화면 실습](../02-run-small-model/README.md)으로 진행합니다. 아래 터미널 명령은 설치 문제 확인과 대안 실행용입니다.

[Day 03](../README.md) · [다음 Ollama 실행](../labs/02-ollama-model/README.md)

오늘 처음 Docker를 설치합니다. Python 가상환경과 Docker는 역할이 다릅니다. `.venv`는 Python 라이브러리를 나누고, Docker 컨테이너는 모델 서버를 실행할 환경을 제공합니다. VS Code의 Python은 계속 01의 `.venv`를 사용합니다.

## Windows에서 설치

1. [Docker Desktop 공식 설치 페이지](https://docs.docker.com/desktop/setup/install/windows-install/)에서 운영체제와 CPU, WSL 2 지원 조건을 확인하고 설치 파일을 받습니다.
2. 설치 프로그램을 실행하고 안내에 따라 WSL 2 기반 설정으로 진행합니다. 재시작을 요청하면 재시작합니다.
3. 시작 메뉴에서 **Docker Desktop**을 실행합니다. 약관을 읽고 동의하는 경우 진행합니다. 초기 설정과 엔진 시작이 완료될 때까지 기다립니다.
4. Desktop의 **Images**, **Containers** 화면을 확인합니다.
5. [설치 확인 랩](../labs/01-docker-install/README.md)의 화면 순서로 hello-world를 Run하고 Logs를 확인합니다.

WSL 설치나 가상화 오류가 나오면 [Windows WSL 문제 해결](../../extra-docker-llms/troubleshooting.md#2-windows에서-wsl-또는-가상화-오류가-납니다)을 따릅니다. 기관 PC의 BIOS·권한 설정을 임의로 바꾸기보다 메시지를 확인하고 선생님과 해결합니다.

## macOS에서 설치

[Mac 설치 상세 안내](../../extra-docker-llms/README.md#macos에서-설치하기)를 엽니다. **이 Mac에 관하여 → 칩 확인 → 맞는 DMG 다운로드 → Docker를 Applications로 드래그 → 응용 프로그램에서 Docker 실행** 순서입니다. 브라우저에서 DMG를 받는 것만으로는 설치가 끝나지 않습니다. 메뉴 막대의 고래 아이콘에서 실행 상태를 확인한 뒤 [설치 확인 랩](../labs/01-docker-install/README.md)을 화면으로 진행합니다.

## 두 운영체제의 공통 화면 확인

**Images에서 hello-world → Run → Containers에서 해당 컨테이너 → Logs** 순서로 확인합니다. 로그에 Hello from Docker!가 있으면 성공입니다. 이 프로그램은 실행 후 Exited가 되는 것이 정상입니다.

### 같은 확인을 PC 터미널에서 하기

VS Code의 Terminal → New Terminal에서 아래 명령을 입력합니다. 설치 전에 열어 둔 터미널은 새 명령 경로를 모를 수 있으므로 새로 엽니다.

```text
docker --version
docker version
docker run --rm hello-world
```

첫 명령은 버전, 두 번째는 **Client와 Server**, 세 번째는 `Hello from Docker!`를 확인합니다. `hello-world`는 실행 확인용 작은 이미지입니다. 아래 단계를 위해 Docker Desktop을 켜 둡니다.

| 상황 | 다음 행동 |
|---|---|
| docker 명령을 찾지 못함 | Docker Desktop 초기 설정을 마친 뒤 새 터미널 |
| Client만 보임 | 엔진 시작 상태 확인 후 다시 docker version |
| 다운로드 실패 | 인터넷·프록시·기관 네트워크 확인 |
| 설치 권한 없음 | 오류 문구를 남기고 선생님 시연으로 다음 단계 구조 확인 |

[전체 문제 해결](../../extra-docker-llms/troubleshooting.md)

<details>
<summary>솔루션 보기 · Python으로 엔진 상태 확인</summary>

[solution.py](../labs/01-docker-install/solution.py)를 ▶로 실행하면 docker version의 종료 코드를 확인합니다. 엔진과 연결됐다는 결과는 모델까지 설치됐다는 뜻은 아닙니다. hello-world는 위 명령으로 따로 확인합니다.

</details>

## 설치·첫 실행 오류를 자세히 찾기

설치 파일 선택부터 막히면 [오류 단계 찾기](../../extra-docker-llms/troubleshooting.md#먼저-어느-단계에서-멈췄는지-찾기)를 먼저 엽니다.

- Windows: 작업 관리자의 가상화 상태 → WSL 조회 → 필요한 경우 관리자 PowerShell에서 최초 설치 또는 업데이트 → 재시작 → Docker Desktop 엔진 확인 순서입니다.
- macOS: 칩에 맞는 DMG → Applications로 복사 → 초기 권한 설정 → 엔진 확인 순서입니다. WSL은 사용하지 않습니다.
- 앱이 열려도 Starting 상태에 머물면 [Restart와 진단](../../extra-docker-llms/troubleshooting.md#3-client만-나오거나-linux-엔진에-연결되지-않습니다)부터 진행합니다.

전체 설치를 반복하거나 데이터를 초기화하기 전에 실패한 단계를 먼저 확인합니다. 화면에서 오류를 확인한 뒤 필요한 터미널 명령을 사용합니다.
