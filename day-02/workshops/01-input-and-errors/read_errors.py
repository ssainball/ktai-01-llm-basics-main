# 실제 API 호출 없이 같은 오류 상황을 연습할 수 있습니다.
actions = {
    401: "키가 유효하고 올바른 프로젝트에 속하는지 확인합니다.",
    404: "모델 ID와 프로젝트 접근 권한을 확인합니다.",
    429: "오류 메시지에서 호출 한도와 사용량 한도를 구분합니다.",
}
for status, action in actions.items():
    print(status, action)
