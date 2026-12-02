# 선택 워크숍 04 · 참고 문서와 학습 구분

[워크숍 목록](../README.md)

[practice.py](practice.py)를 열어 ▶로 실행합니다. INCLUDE_GUIDE를 False에서 True로 바꾸고 다시 실행합니다. 문의는 그대로이고 안내 문서만 추가됐는지 봅니다. 이 예제는 입력만 출력하며 실제 API 요청이나 학습은 하지 않습니다.

<details>
<summary>문서 추가 솔루션 보기</summary>

[solution.py](solution.py)는 True로 바꿉니다. 참고 문서 내용이 보이는지 확인합니다.

</details>

학습 방법의 차이를 더 확인하려면 [learning_choices.py](learning_choices.py)의 METHOD를 prompt, rag, finetune으로 하나씩 바꿔 ▶로 실행합니다. 앞의 두 방법은 이번 요청의 입력을 바꾸고, 파인튜닝은 학습으로 가중치를 바꿉니다. [learning_solution.py](learning_solution.py)는 finetune을 선택합니다. 모두 개념 구분용이며 실제 학습을 실행하지 않습니다.

옵션을 사용한 예전 비교 코드는 compare_context.py와 context_solution.py에 있습니다. 같은 자료를 터미널 옵션으로 비교해 보고 싶을 때만 선택합니다.
