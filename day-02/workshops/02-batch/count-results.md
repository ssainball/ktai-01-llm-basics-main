# 직접 코딩 워크숍 · 저장한 처리 결과 세기

[← Day 02](../../README.md)

먼저 [여러 문의 처리](run-batch.md)을 데모로 실행해 outputs/day-02-batch.json을 만듭니다. 이 워크숍은 그 파일을 읽고, 처리와 제외 건수를 셉니다.

1. [count_starter.py](count_starter.py)를 ▶로 실행해 상태별 초기 건수를 봅니다. 아직 TODO를 고치지 않아 모두 0으로 나오는 것이 정상입니다.
2. TODO의 0을 “현재 값에 1을 더한 값”으로 고칩니다. 파일 읽기와 반복 구조는 제공됩니다.
3. 기본 데이터에서 answered 2건, blank 1건인지 확인합니다.
4. day-02/data/questions.json에 정상 1건과 공백 1건을 서로 다른 ID로 추가합니다.
5. run_batch.py를 다시 실행한 뒤 이 파일도 다시 실행합니다. answered 3건, blank 2건인지 확인합니다.

실제 API 실행 결과라면 error와 limit도 함께 집계됩니다. 전체 건수와 상태별 합계가 같은지 비교합니다. 수업을 마치면 원본 입력을 복구하거나 별도 복사본을 보관합니다.

<details>
<summary>실습 후 솔루션 보기</summary>

[count_solution.py](count_solution.py)의 누적 줄과 내 코드를 비교합니다.

</details>

파일이 없으면 먼저 run_batch.py를 실행합니다. JSON 문법이나 상태 이름이 잘못되었다는 안내가 나오면 저장 파일을 확인합니다. 원본을 보관한 뒤 데모를 다시 실행해 새 결과를 만들 수도 있습니다.
