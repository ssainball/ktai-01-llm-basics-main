# 랩 01 · Docker가 실행 중인지 확인하기

[배우는 단원 · 설치](../../01-install-docker/README.md) · [랩 목록](../README.md)

## Docker Desktop 화면으로 확인하기

1. Docker Desktop을 열고 엔진 시작이 끝날 때까지 기다립니다.
2. 위쪽 Docker Hub 이미지 검색에서 `hello-world`를 찾고 **Pull**로 받습니다.
3. **Images**의 로컬 목록에서 `hello-world`의 **Run**을 누릅니다. 이 테스트에는 포트나 저장 폴더 설정이 필요하지 않습니다.
4. **Containers**에서 방금 실행한 컨테이너를 열고 **Logs**에 `Hello from Docker!`가 나오는지 확인합니다.

hello-world는 메시지를 출력하고 종료하는 프로그램입니다. **Exited**로 바뀌어도 위 문구가 있으면 정상입니다. Ollama처럼 계속 실행되는 프로그램과 다릅니다. 테스트 컨테이너 이름은 자동으로 정해져도 괜찮습니다.

| 확인한 것 | 뜻 |
|---|---|
| 이미지 다운로드 완료 | 실행 프로그램을 받음 |
| Run 후 Logs에 Hello from Docker! | 엔진이 컨테이너를 실제 실행함 |
| 실행 후 Exited | 이 테스트의 정상 종료 |

이미 설치 확인을 마쳤다면 다시 설치하지 않습니다. [문제 해결](../../../extra-docker-llms/troubleshooting.md)은 실패한 단계부터 읽습니다.

## 같은 확인을 PC 터미널에서 하기

VS Code의 **Terminal → New Terminal**에서 한 줄씩 실행합니다. Windows PowerShell과 macOS 터미널에서 같습니다.

```text
docker --version
docker version
docker run --rm hello-world
```

버전, Client·Server 정보와 `Hello from Docker!`를 확인합니다. Client만 보이면 엔진이 실행 중인지 확인하고, 명령을 찾지 못하면 설치 후 새 터미널을 엽니다. 화면에서 확인을 마쳤다면 터미널 확인은 생략해도 됩니다.

<details>
<summary>솔루션 보기</summary>

위 확인 결과와 비교합니다. [solution.py](solution.py)는 ▶로 Docker 엔진 연결 성공 여부를 확인하는 보조 코드입니다. 화면으로 확인했다면 보조 코드를 추가 실행할 필요는 없습니다. 모델 준비는 다음 단원에서 진행합니다.

</details>

다음은 [작은 모델 준비](../../02-run-small-model/README.md)입니다.

hello-world까지 실행하지 못했다면 [설치·첫 실행 단계별 오류 안내](../../../extra-docker-llms/troubleshooting.md#먼저-어느-단계에서-멈췄는지-찾기)에서 현재 단계부터 확인합니다. 아직 이미지를 받지 못한 것과 엔진이 시작되지 않는 것을 구분합니다.
