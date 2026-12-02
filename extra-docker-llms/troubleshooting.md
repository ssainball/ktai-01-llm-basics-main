# Docker 설치와 실행 문제 해결

[← Docker 실습](README.md)

설치, 엔진 시작, 이미지 다운로드, Ollama 연결 순서로 확인합니다. 앞 단계가 통과해야 다음 단계의 결과를 판단할 수 있습니다.

## 먼저 어느 단계에서 멈췄는지 찾기

Docker Desktop 화면을 먼저 확인하고, 원인을 좁힐 때 아래 PC 터미널 명령을 사용합니다. WSL은 Windows에서 Linux 실행 환경을 제공하는 기능입니다. macOS에서는 WSL 명령을 사용하지 않습니다.

```mermaid
flowchart TD
 A["Docker Desktop이 열리나요?"] -->|아니요| B["설치 파일·운영체제·권한 확인"]
 A -->|예| C["엔진이 실행 중인가요?"]
 C -->|아니요| D["Windows WSL·가상화 / Mac 재시작·진단"]
 C -->|예| E["hello-world 실행·Logs 확인"]
 E --> F["Ollama 이미지 → 컨테이너 → 모델 → Python"]
```

| 화면·오류 문구 | 먼저 확인할 곳 |
|---|---|
| 설치 프로그램이 안 열림·호환되지 않는 CPU | 1번: 설치 파일과 OS·칩 확인 |
| WSL update / WSL not installed / virtualization | 2번: Windows WSL·가상화 |
| Starting / Engine stopped / Cannot connect | 3번: 엔진 재시작·진단 |
| Access Denied / 관리자 권한 | 아래 Windows 권한 확인 |
| Docker.app is damaged / Incompatible CPU | 아래 macOS 확인 |
| Pull failed / timeout / 인증서·로그인 안내 | 4번: 다운로드·네트워크 |
| hello-world는 되지만 Python만 실패 | 5번: 컨테이너·포트·모델 |

**설치 성공 기준은 앱 아이콘이 생기는 것만이 아닙니다.** Desktop에서 hello-world를 Run하고 Logs에 `Hello from Docker!`가 나오는지 확인합니다. 이 테스트의 Exited는 정상 종료입니다. Ollama는 실습 중 Running이어야 합니다.

## 1. Docker 명령이 없거나 설치가 중단됩니다

Windows는 [공식 설치 안내](https://docs.docker.com/desktop/setup/install/windows-install/)에서 Windows 버전, CPU 종류, WSL 조건을 확인합니다. macOS는 **이 Mac에 관하여**에서 칩을 확인하고 Apple Silicon 또는 Intel 설치 파일을 받습니다. 설치 후 Docker Desktop을 열고 VS Code 터미널도 새로 열어 `docker version`을 실행합니다. 기관 PC에서 설치가 차단되면 오류 문구를 기록해 담당자에게 전달합니다. [macOS 공식 설치 안내](https://docs.docker.com/desktop/setup/install/mac-install/)

### macOS에서 자주 막히는 경우

- `zsh: command not found: docker`가 나오면 응용 프로그램에서 Docker를 열고 초기 설정을 마친 뒤 터미널을 새로 엽니다. 같은 오류가 나면 Docker Desktop의 CLI 설치 위치와 터미널의 PATH를 확인합니다. [macOS 권한과 CLI 설정](https://docs.docker.com/desktop/setup/install/mac-permission-requirements/)
- `Client`만 나오면 Docker Desktop이 실행 중인지 메뉴 막대에서 확인합니다. 시작이 끝난 뒤에도 같으면 Docker Desktop을 재시작하고 `docker version`을 다시 실행합니다.
- `Docker.app is damaged`가 나오면 표시된 문구를 확인하고 Docker 공식 설치 페이지의 해당 오류 해결 링크를 따릅니다. [Docker Desktop 공식 설치 안내](https://docs.docker.com/desktop/setup/install/mac-install/)

### macOS 설치·첫 실행 증상별 확인

| 증상 | 화면에서 할 일 | 터미널로 확인할 때 |
|---|---|---|
| Incompatible CPU / 실행 파일을 열 수 없음 | Apple 메뉴의 칩·프로세서와 설치 파일의 Apple silicon/Intel 구분 확인 | 우선 설치 파일을 맞추며 WSL 명령은 사용하지 않음 |
| DMG는 열었지만 앱이 없음 | Docker 아이콘을 Applications로 복사한 뒤 그 폴더에서 실행 | 앱 시작 후 새 터미널에서 docker version |
| 권한 또는 helper 설치 안내 | 표시된 설정과 관리자 권한 필요 여부를 확인하고 관리 PC면 담당자에게 전달 | 권한 오류 문구를 그대로 보관 |
| Docker.app is damaged | 공식 Mac 설치·문제 해결 안내로 이동하여 버전에 맞게 복구 | 보안 설정을 끄는 명령을 임의로 복사하지 않음 |
| 앱은 열리는데 Engine이 시작되지 않음 | 아래 3번의 Restart·진단 순서 | docker version에서 Server 확인 |
| 화면에서는 되는데 docker 명령만 없음 | 초기 설정 완료 후 터미널을 새로 열고 CLI 도구 위치 확인 | 아래 전체 경로로 명령 프로그램 존재 확인 |

Docker가 기본 경로에 설치되어 있다면 다음 조회로 앱 내부 명령 프로그램을 확인할 수 있습니다.

```bash
/Applications/Docker.app/Contents/Resources/bin/docker --version
```

이 명령만 되고 `docker --version`은 안 된다면 엔진 재설치보다 CLI 경로 설정을 확인합니다. 도구 위치는 버전에 따라 Docker Desktop의 **Settings → Advanced** 등에서 확인합니다. [Mac 권한·CLI 설정](https://docs.docker.com/desktop/setup/install/mac-permission-requirements/) · [Mac 설치](https://docs.docker.com/desktop/setup/install/mac-install/) · [공식 증상별 해결](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/)

## 2. Windows에서 WSL 또는 가상화 오류가 납니다

### 화면에서 먼저 확인

1. 작업 표시줄을 오른쪽 클릭해 **Task Manager(작업 관리자) → Performance(성능) → CPU**를 엽니다. **Virtualization(가상화)**가 사용인지 확인합니다.
2. Docker Desktop의 **Settings → General**에서 WSL 2 기반 엔진 설정을 확인합니다. 설정이 표시되는 구성에서 `Use the WSL 2 based engine`을 사용합니다. macOS에는 이 설정이 없습니다.
3. Windows 컨테이너 모드로 되어 있다면 Docker 고래 아이콘 메뉴에서 **Switch to Linux containers**가 보이는지 확인하고 Linux 모드로 바꿉니다. 메뉴가 **Switch to Windows containers**라고 보이면 이미 Linux 모드입니다.

가상화가 사용 안 함이면 설치를 반복하기보다 PC 제조사 안내에 따라 BIOS/UEFI 설정을 확인합니다. 기관 PC나 가상 데스크톱에서는 담당자에게 해당 화면과 오류를 전달합니다.

### PC 터미널에서 WSL 상태 확인

시작 메뉴에서 **PowerShell**을 검색해 엽니다. 아래 조회 명령은 우선 일반 PowerShell에서 실행합니다.

```powershell
wsl --status
wsl --version
```

| 결과 | 다음 행동 |
|---|---|
| 버전이 표시됨 | 현재 Docker의 WSL 요구 조건과 비교 |
| WSL이 설치되지 않았다는 안내 | 아래 최초 설치 진행 |
| --version 옵션 자체를 인식하지 못함 | 오래된 WSL·Windows 상태일 수 있으므로 업데이트 안내 확인 |
| 기본 버전 2라고 나옴 | WSL 기능 버전 번호와 다른 항목이므로 --version도 함께 확인 |

확인일 2026-11-20 기준 Docker는 WSL **2.1.5 이상**을 요구하고 최신 버전을 권장합니다. 수업 전 [현재 요구 조건](https://docs.docker.com/desktop/features/wsl/)을 다시 확인합니다.

### WSL이 없을 때만 최초 설치

시작 메뉴의 PowerShell을 오른쪽 클릭해 **Run as administrator(관리자 권한으로 실행)**를 선택합니다. 권한 요청을 확인한 뒤 실행합니다.

```powershell
wsl --install
```

설치가 끝나면 작업을 저장하고 **Windows를 재시작**합니다. 이 명령은 기본 Linux 배포판도 설치할 수 있습니다. 배포판 초기 사용자 설정 화면이 나오면 Microsoft 안내를 따릅니다. 이미 WSL이 있는 PC에서는 설치 명령을 반복하지 않습니다. [Microsoft 설치 안내](https://learn.microsoft.com/ko-kr/windows/wsl/install)

### WSL 업데이트가 필요할 때

Docker Desktop을 종료하고 필요한 경우 관리자 PowerShell에서 실행합니다.

```powershell
wsl --update
```

완료 뒤 재시작 요청이 있으면 PC를 재시작하고 Docker Desktop을 다시 엽니다. 업데이트가 네트워크나 기관 정책 때문에 막히면 오류를 기록합니다. 파일을 받지 못하는 문제와 가상화 오류를 같은 문제로 취급하지 않습니다.

### 0x80370102 또는 필수 기능이 없다는 오류

Windows 검색에서 **Turn Windows features on or off(Windows 기능 켜기/끄기)**를 엽니다. **Virtual Machine Platform(가상 머신 플랫폼)**과 WSL 관련 기능을 Microsoft 안내에 따라 확인하고 변경했다면 재시작합니다. BIOS 가상화도 필요합니다. 가상 PC 안에서 수강한다면 호스트의 중첩 가상화 지원 여부도 담당자가 확인해야 합니다. [Microsoft 오류 해결](https://learn.microsoft.com/ko-kr/windows/wsl/troubleshooting)

### Access Denied가 나오는 경우

설치 관리자 계정과 실제 수업 계정이 다르면 권한 구성이 원인일 수 있습니다. 설치 방식에 따라 `docker-users` 그룹 확인과 로그아웃·로그인이 필요할 수 있으므로 오류 문구와 수업 계정을 담당자에게 알려 줍니다. 모든 PC에 무조건 적용하는 단계는 아닙니다. [Docker 권한 오류 안내](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/)

## 3. Client만 나오거나 Linux 엔진에 연결되지 않습니다

### 화면에서 복구하는 기본 순서

1. Docker Desktop이 Starting 상태라면 시작이 완료되는지 확인합니다. 로그나 오류가 바뀌는지 보고, 계속 같은 상태면 오류 문구를 기록합니다.
2. 고래 아이콘 또는 앱의 **Troubleshoot → Restart Docker Desktop**으로 재시작합니다. 버전에 따라 도움말·물음표 아이콘에서 Troubleshoot로 들어갑니다.
3. Windows는 앞의 WSL 상태를 확인합니다. macOS는 Applications의 Docker를 실행했는지, 설치한 OS·칩이 지원되는지 확인합니다.
4. 계속 실패하면 **Troubleshoot → Get support**에서 진단을 수집합니다. 업로드는 별도 동작이며 선생님에게는 오류 단계와 진단 ID가 있을 때 그 ID를 전달합니다.

### PC 터미널에서 같은 엔진 확인

```text
docker version
docker context ls
```

Client는 명령 프로그램, Server는 실행 엔진입니다. Client만 나오면 앱 설치와 엔진 연결을 구분합니다. 별도 원격 엔진이 선택되어 있다면 로컬 Docker Desktop용 컨텍스트를 선생님과 확인합니다. 원인을 모른 채 컨텍스트를 여러 번 바꾸지 않습니다.

### Windows에서 WSL 자체가 멈춘 경우

진행 중인 **모든 WSL 작업을 저장**하고 Docker Desktop을 종료한 뒤 PowerShell에서 실행합니다. 실행 중인 다른 WSL 환경도 함께 종료됩니다.

```powershell
wsl --shutdown
```

Docker Desktop을 다시 열고 Running 상태와 hello-world를 확인합니다. 이 명령을 macOS에서 실행하지 않습니다.

### 초기화보다 먼저 할 것

Restart와 진단을 먼저 사용합니다. **Clean up data / Reset to factory defaults / 재설치**는 데이터·설정에 영향을 줄 수 있으므로 일반적인 첫 해결 순서로 사용하지 않습니다. 필요한 모델·컨테이너·저장 폴더를 확인한 뒤 선생님과 결정합니다. [공식 재시작·진단 설명](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/)

## 4. 엔진은 켜졌지만 이미지나 모델을 못 받습니다

- `docker pull ollama/ollama`가 실패하면 Docker Desktop의 네트워크와 프록시 설정을 확인합니다. 기관 네트워크라면 Docker Hub 접속 정책을 담당자에게 확인합니다. [Docker Desktop 프록시 설정](https://docs.docker.com/desktop/settings-and-maintenance/settings/#proxies)
- Docker 이미지 다운로드는 성공했지만 `ollama pull`에서 실패하면, 선택한 모델 ID와 태그가 교안과 같은지 확인하고 모델 배포 페이지가 열리는지 살펴봅니다. 이 단계에는 컨테이너에서 모델 배포처로 접속할 수 있어야 합니다.
- 저장 공간 오류가 나면 `docker system df`로 Docker 사용량을 확인합니다. 모델 파일은 여러 GB를 쓸 수 있으니 우선 Day 03의 작은 모델 qwen2.5:0.5b 하나로 확인합니다.

## 5. 컨테이너는 켜졌지만 Python이 접속하지 못합니다

먼저 Desktop의 **Containers → ktai-ollama**에서 Running, **Logs**에서 오류, **Inspect**에서 포트·저장 위치를 봅니다. **Exec**의 `ollama list`에서 모델 태그를 확인합니다.

### 같은 상태를 PC 터미널에서 확인

```text
docker ps -a --filter name=ktai-ollama
docker logs --tail 30 ktai-ollama
docker port ktai-ollama
docker exec ktai-ollama ollama list
```

| 확인 결과 | 다음 행동 |
|---|---|
| 컨테이너가 종료됨 | 로그의 마지막 오류를 읽고, 원인을 해결한 뒤 `docker start ktai-ollama`를 실행합니다. |
| `11434/tcp`에 대한 포트 연결이 없음 | Docker 교안 4단계의 기존 컨테이너 재생성 절차를 따릅니다. 모델 저장 위치를 그대로 사용합니다. 화면 방식이면 기존 Host path, 명령 방식이면 기존 볼륨 이름을 유지합니다. |
| 11434 포트가 이미 사용 중 | 다른 Ollama 인스턴스나 컨테이너가 사용 중인지 확인합니다. 기존 서비스를 유지하려면 시작 명령의 `-p` 값을 `127.0.0.1:11435:11434`로 바꾸고 국내 모델 예제의 `ask_ollama.py`와 Day 03에서 현재 실행 중인 예제와 같은 폴더의 `local_api.py`에서 로컬 요청 주소의 포트도 11435로 맞춥니다. 기존 컨테이너는 교안의 재생성 절차를 따릅니다. |
| 실행하려는 모델이 목록에 없음 | Docker 교안 3단계에서 해당 모델만 내려받습니다. |
| 모델 로딩 중 메모리 오류 또는 응답 지연 | Day 03의 작은 모델부터 실행해 확인합니다. 선생님에게는 실행한 명령과 마지막 오류 줄을 전달합니다. |

수업 중 설치를 마치기 어렵다면 선생님의 Docker 시연에서 모델 이름과 요청·응답을 확인하고, [Day 03 비교 설명 예제](../day-03/05-compare-models/read_example.py)를 ▶로 실행해 비교 항목을 익힙니다. 이 파일은 실제 모델 응답이 아닌 설명용 예시입니다.

## Docker Desktop 화면에서 먼저 확인하기

- Images에 ollama/ollama가 없으면 Docker Hub 검색 결과에서 Pull을 마쳤는지 확인합니다. 로컬 검색은 이미 받은 이미지에만 적용될 수 있습니다.
- Containers에 ktai-ollama가 있고 멈춰 있으면 Start를 누릅니다. Images의 Run을 다시 누르면 같은 이름 충돌이 생길 수 있습니다.
- 모델 명령은 Logs가 아니라 Exec에 입력합니다. Exec에서는 `ollama list`, PC 터미널에서는 `docker exec ktai-ollama ollama list`입니다.
- Python 연결만 안 된다면 Inspect의 포트 연결을 확인합니다. 모델이 다시 다운로드된다면 기존 Host path 또는 볼륨을 재연결했는지 확인합니다.
- hello-world의 Exited는 로그에 Hello from Docker!가 있으면 정상입니다. Ollama가 곧바로 Exited가 되는 경우에는 Logs의 오류를 확인합니다.

## 도움을 요청할 때 보낼 내용

운영체제·칩, Docker Desktop 버전, 실패한 단계(설치/엔진/hello-world/모델/Python), 마지막 오류 문구와 시도한 조치를 적습니다. Windows는 가능하면 wsl --version 결과도 함께 확인합니다. API 키나 .env 화면은 보내지 않습니다.

설치를 마치지 못했다면 [설명용 비교 예제](../day-03/05-compare-models/read_example.py)로 수업을 이어가고 자신의 PC 실행과 선생님 시연을 구분합니다. 다음 시간 전까지 필요한 PC 설정 문제를 해결합니다.
