# subprocess는 Python 기본 기능으로 설치된 docker 명령을 실행합니다.
import subprocess

try:
    result = subprocess.run(["docker", "version"], capture_output=True, text=True, timeout=20)
except FileNotFoundError:
    raise SystemExit("Docker 명령이 없습니다. Docker Desktop 설치 후 새 터미널에서 확인하세요.") from None
except subprocess.TimeoutExpired:
    raise SystemExit("Docker 응답을 기다리다 중단했습니다. Desktop의 엔진 상태를 확인하세요.") from None
print("Docker 엔진 연결:", "성공" if result.returncode == 0 else "실패 · Docker Desktop 실행 상태 확인")
