# 실습 후 비교하는 답안입니다. ▶ 실행만으로 안내 문서를 포함해 보여 주는 예시입니다. 프롬프트를 출력합니다.
# Python 기본 모듈입니다. --live 같은 실행 옵션을 읽는 준비 코드입니다. 기본 실습에서는 옵션을 생략할 수 있습니다.
import argparse
# from 모듈 import 이름은 필요한 기능을 골라 불러옵니다. 기본 제공 pathlib의 Path는 파일·폴더 위치를 다룹니다.
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="고객 문의에 안내 문서를 붙이기 전후의 입력을 비교합니다.")
    parser.add_argument("--with-guide", action="store_true", help="가상 요금 안내 문서도 입력에 넣습니다.")
    parser.set_defaults(with_guide=True)
    args = parser.parse_args()

    instruction = "제공된 정보만 사용해 고객이 확인할 단계 한 가지를 안내하세요."
    question = "이번 달 요금이 지난달보다 많이 나왔어요."

    # 지시와 문의는 두 실행에서 같고, 안내 문서의 포함 여부만 바뀝니다.
    sections = [f"지시: {instruction}", f"문의: {question}"]
    if args.with_guide:
        guide_path = Path(__file__).with_name("billing_guide.txt")
        guide = guide_path.read_text(encoding="utf-8").strip()
        sections.append(f"참고 문서:\n{guide}")

    # 빈 줄을 사이에 넣어 학생이 각 입력의 출처를 구분할 수 있게 표시합니다.
    print("\n\n".join(sections))


if __name__ == "__main__":
    main()
