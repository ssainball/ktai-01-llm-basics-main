# Path는 Python 기본 기능으로 파일 위치를 다룹니다.
from pathlib import Path

NOTE = "고객에게 먼저 확인할 항목을 안내한 답변을 보관합니다."
# 실행 위치와 관계없이 이 교과의 outputs 폴더에 저장합니다.
root = Path(__file__).resolve().parents[2]
path = root / "outputs/day-02-example-note.txt"
path.parent.mkdir(exist_ok=True)
path.write_text(NOTE, encoding="utf-8")
print("저장 위치:", path)
print("저장한 내용:", path.read_text(encoding="utf-8"))
