# 짧은 실습 · Docker에서 지금 어느 단계인가요?

[Day 03](../../README.md)

## 먼저 Docker Desktop에서 확인하기

| 구분 | 화면에서 찾을 것 |
|---|---|
| 이미지 | Images → ollama/ollama |
| 컨테이너 | Containers → ktai-ollama → Running |
| 모델 | ktai-ollama → Exec → `ollama list`의 모델 태그 |

컨테이너가 멈춰 있으면 Start로 켠 뒤 모델 목록을 확인합니다. 이미지가 있다고 모델도 이미 받은 것은 아닙니다.

## 같은 확인을 PC 터미널에서 하기

```text
docker images ollama/ollama
docker ps -a --filter name=ktai-ollama
docker exec ktai-ollama ollama list
```

첫 결과는 이미지, 두 번째는 컨테이너, 세 번째는 모델 목록입니다. 컨테이너가 멈춰 있으면 `docker start ktai-ollama`로 켭니다. Exec 안에서는 `docker exec`를 붙이지 않습니다.

<details>
<summary>예시 답안</summary>

이미지: ollama/ollama, 컨테이너: ktai-ollama, 모델: qwen2.5:0.5b 또는 직접 받은 태그입니다. 이미지가 있다고 모델이 이미 준비된 것은 아닙니다.

</details>

