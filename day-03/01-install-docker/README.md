# 01 · Docker Desktop 설치하기

[Day 03 목차](../README.md) · [다음 작은 모델 준비](../02-run-small-model/README.md)

Docker는 프로그램을 준비된 실행 환경으로 사용하는 도구입니다. 오늘은 Ollama라는 모델 실행 프로그램을 Docker 컨테이너 안에서 켭니다. 먼저 Docker Desktop 설치와 실행부터 진행합니다.

## 가상환경과 무엇이 다른가요?

| 도구 | 이번 수업에서 하는 일 |
|---|---|
| 01의 .venv | Python 라이브러리 준비 |
| Docker Desktop | 컨테이너 실행 환경 제공 |
| Ollama 컨테이너 | 받은 모델 파일로 답변 생성 |

Python 프로그램까지 컨테이너 안에 새로 넣는 수업은 아닙니다. VS Code에서 실행한 Python이 컨테이너의 모델에 접속합니다.

## 설치 전에 먼저 확인하기

| 확인할 것 | Windows | macOS |
|---|---|---|
| 운영체제·설치 파일 | Windows 버전·CPU에 맞는 설치 파일 | Apple silicon / Intel과 macOS 지원 여부 |
| 실행 환경 | WSL 2와 하드웨어 가상화 | WSL은 설치하지 않음 |
| 설치 권한 | 관리자 요청을 처리할 수 있는지 | 초기 설정·업데이트 권한 요청을 처리할 수 있는지 |
| 설치 후 | 재시작 요청을 완료한 뒤 Docker Desktop 실행 | Applications에 복사한 Docker 실행 |

Windows에서 WSL 안내나 가상화 오류가 나오면 설치를 반복하지 말고 [WSL 설치·업데이트·가상화 확인](../../extra-docker-llms/troubleshooting.md#2-windows에서-wsl-또는-가상화-오류가-납니다)부터 진행합니다. 이 항목은 문제가 있는 PC를 위한 단계이며 이미 정상 작동하는 PC는 다시 설정하지 않습니다.

## Windows에서 설치하기

1. [Docker Desktop 공식 설치 페이지](https://docs.docker.com/desktop/setup/install/windows-install/)에서 Windows·CPU·WSL 지원 조건을 확인합니다.
2. 내 PC에 맞는 설치 파일을 받아 실행합니다.
3. 설치 안내에 따라 WSL 2 기반 설정으로 진행합니다. 재시작을 요청하면 재시작합니다.
4. 시작 메뉴에서 Docker Desktop을 엽니다. 약관을 읽고 동의하는 경우 초기 설정을 진행합니다.
5. 엔진 시작이 완료될 때까지 기다립니다. 앱을 설치한 것과 엔진이 실행 중인 것은 다릅니다.
6. Docker Desktop의 **Containers**, **Images** 화면이 열리는지 확인합니다.

WSL·가상화·권한 오류가 나오면 [문제 해결](../../extra-docker-llms/troubleshooting.md#2-windows에서-wsl-또는-가상화-오류가-납니다)의 현재 단계부터 확인합니다. 기관 PC 설정이 막히면 오류 문구와 단계를 남깁니다.

## macOS에서 설치하기

1. Apple 메뉴 → 이 Mac에 관하여에서 칩 또는 프로세서를 확인합니다.
2. [공식 설치 페이지](https://docs.docker.com/desktop/setup/install/mac-install/)에서 Apple M 시리즈는 Apple silicon, Intel 프로세서는 Intel 설치 파일을 받습니다. macOS 지원 조건도 확인합니다.
3. 받은 .dmg를 열고 Docker 아이콘을 Applications 폴더로 드래그합니다.
4. Finder의 응용 프로그램에서 Docker를 엽니다. 다운로드만 했다고 설치·시작까지 끝난 것은 아닙니다.
5. 처음 실행 안내를 마치고 메뉴 막대의 고래 아이콘에서 실행 상태를 확인합니다.
6. Docker Desktop 창에서 **Containers**, **Images** 화면을 확인합니다.

화면별 설명은 [Mac 설치 상세 안내](../../extra-docker-llms/README.md#macos에서-설치하기)에 있습니다. CPU를 사용하는 작은 모델로 먼저 확인하며 GPU 설정은 기본 수업에서 요구하지 않습니다.

## 설치 후 화면에서 확인하기

| 화면 | 확인할 것 |
|---|---|
| Docker Desktop의 엔진 상태 | 시작 중 표시가 끝나고 실행 상태인지 확인 |
| Images | 받은 실행 프로그램 이미지 목록. 처음에는 비어 있어도 정상 |
| Containers | 실행하거나 중지한 컨테이너 목록. 처음에는 비어 있어도 정상 |
| 컨테이너 상세 · Logs | 실행 기록을 읽는 곳 |
| 컨테이너 상세 · Exec | 컨테이너 안에 명령을 입력하는 곳 |

설치 직후 목록이 비었다고 다시 설치하지 않습니다. 다음 단계에서 이미지를 받아 컨테이너를 만듭니다. [랩 01](../labs/01-docker-install/README.md)에서는 화면으로 hello-world를 확인하고, [작은 모델 준비](../02-run-small-model/README.md)에서는 Images → Run → Containers → Exec 순서로 진행합니다.

## 같은 상태를 PC 터미널에서 확인하기

VS Code의 **Terminal → New Terminal**을 열어 실행합니다. Windows PowerShell과 macOS 터미널에서 같은 명령을 사용합니다.

```text
docker --version
docker version
```

첫 명령은 설치된 명령 프로그램 버전, 두 번째 명령은 Client와 Server를 확인합니다. 실제 컨테이너 실행 테스트는 랩 01의 hello-world에서 진행합니다. 화면으로 진행하거나 이 명령으로 확인할 수 있습니다.

 오류가 나면 [증상별 상세 안내](setup-details.md)를 참고합니다.

[Docker Desktop 화면 안내](https://docs.docker.com/desktop/use-desktop/container/)

## 설치했는데 실행이 안 될 때

| 지금 보이는 현상 | 볼 안내 |
|---|---|
| 설치 파일·칩·권한 문제 | [설치 중단과 macOS 증상표](../../extra-docker-llms/troubleshooting.md#1-docker-명령이-없거나-설치가-중단됩니다) |
| Windows WSL·가상화·0x80370102 | [Windows 단계별 해결](../../extra-docker-llms/troubleshooting.md#2-windows에서-wsl-또는-가상화-오류가-납니다) |
| Starting에서 진행 안 됨·Client만 보임 | [엔진 재시작과 진단](../../extra-docker-llms/troubleshooting.md#3-client만-나오거나-linux-엔진에-연결되지-않습니다) |
| 엔진은 되지만 Pull 실패 | [다운로드·네트워크 확인](../../extra-docker-llms/troubleshooting.md#4-엔진은-켜졌지만-이미지나-모델을-못-받습니다) |

hello-world가 정상 실행되면 설치 확인을 마친 것입니다. 다음은 모델 준비이며, 모델을 받지 못한 상황을 설치 실패와 구분합니다.
