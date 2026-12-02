# LLM 최근 동향 · 2026년 11월

[← Day 01로 돌아가기](../README.md) · [LLM 역사 다시 보기](history.md)

**2026년 11월 12일 확인.** 고객 상담에 필요한 기능을 정한 뒤 모델을 비교해 봅니다. 아래 모델은 공개 사례이며 수업에서 전부 설치하거나 가입할 필요는 없습니다.

![OpenAI, Anthropic, Google, DeepSeek, Mistral, Qwen, Meta, NAVER Cloud의 모델 사례](../../assets/images/provider-landscape.png)

## 1. 업체별 공개 사례

| 개발사 | 모델 사례 | 수업에서 비교할 점 |
|---|---|---|
| OpenAI | GPT-6.1 Terra · 2026-10-26 | 코딩과 여러 단계 작업의 사례. Codex가 바꾼 파일과 학생이 확인한 실행 결과를 구분합니다. [공개 발표](https://openai.com/index/introducing-gpt-6-1-terra/) · [출시 기록](https://help.openai.com/en/articles/9624314-model-release-notes) |
| Anthropic | Claude Fable 5.2·Mythos 5.2 · 2026-11-09 / Haiku 5.5 · 2026-10-07 | 복잡한 기술 작업용과 반복 처리용 모델을 제공하는 사례. 어려운 장애 문의와 단순 분류의 요구사항을 비교합니다. [Fable·Mythos 발표](https://www.anthropic.com/claude-fable-and-mythos-5-2) · [Haiku 발표](https://www.anthropic.com/claude-haiku-5-5) |
| Google | Gemini 4 Carbon · 2026-11-10 | 에이전트 작업을 위한 모델 사례. 앱에서 바로 쓰는 흐름과 API로 자사 서비스에 연결하는 흐름을 비교합니다. [공개 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) |
| DeepSeek | DeepSeek-V4.1-Flash-1017 · 2026-10-17 | API 공지와 다운로드 가능한 모델 카드가 함께 공개된 사례입니다. [출시 문서](https://api-docs.deepseek.com/news/news261017/) · [모델 카드](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |
| Mistral AI | Mistral Large 4 · 가중치 공개 사례 | 공식 모델 문서에서 입력 형식과 배포 옵션을 확인합니다. [가중치 공개 발표](https://mistral.ai/news/mistral-large-4-oss/) · [모델 문서](https://docs.mistral.ai/models/mistral-large) |
| Alibaba Qwen | Qwen3.5-9B · 공개 가중치 사례 | 모델 카드에 표시된 Apache 2.0 라이선스와 텍스트·이미지 입력 예제를 확인합니다. [Qwen 모델 카드](https://huggingface.co/Qwen/Qwen3.5-9B) |
| Meta | Llama 4 Scout · 공개 가중치 사례 | 가중치 접근 조건과 Llama 4 Community License, 지원 언어를 읽습니다. [Meta 모델 카드](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct) |
| NAVER Cloud | HyperCLOVAX-SEED-Think-32B · 국내 공개 모델 사례 | 한국어 예시, 추론 사용법, 모델별 이용 조건을 확인합니다. [NAVER 소개](https://www.navercorp.com/en/tech/hyperclovax) · [모델 카드](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-32B) |

공개 가중치는 학습된 모델 파일을 배포한다는 뜻입니다. 사용 조건, 재배포 조건, 실행에 필요한 메모리와 소프트웨어는 모델 카드에서 모델별로 확인합니다. [Hugging Face 모델 카드 읽기](https://huggingface.co/docs/hub/model-cards)

### 국내 사례 · LG AI연구원, KT, SK텔레콤

국내 사례에서도 **가중치로 공개된 모델**, **API로 호출할 수 있는 모델**, **앱이나 업무에 적용한 기능**을 구분해 봅니다. 같은 회사의 모델이라도 공개 방식과 이용 조건은 모델별로 확인합니다.

| 개발사 | 공개 모델과 개발 현황 | 서비스와 적용 사례 |
|---|---|---|
| **LG AI연구원** | **EXAONE 4.5**는 텍스트와 이미지를 함께 처리하는 공개 가중치 모델입니다. **K-EXAONE 2.0**도 가중치를 공개했습니다. [EXAONE 4.5 소개](https://www.lgresearch.ai/blog/view?seq=640) · [K-EXAONE 2.0 발표](https://www.lgresearch.ai/news/view?seq=677) | **K-EXAONE 2.5**는 추가 학습을 적용한 기술 검증 모델입니다. LG AI연구원은 2026년 11월 9일 EXAONE API Platform에서 API 키를 발급받아 무료로 호출할 수 있다고 발표했습니다. [K-EXAONE 2.5 API 발표](https://www.lgresearch.ai/news/view?seq=754) |
| **KT** | **믿:음 K 2.0**은 한국어와 국내 언어·문화 맥락을 고려해 개발한 LLM입니다. **Omni Basic**은 텍스트·이미지·음성을 받아 텍스트와 음성으로 응답하도록 개발한 모델로, KT가 개발 과정을 공개했습니다. [믿:음 K 2.0 공개 발표](https://kode.kt.com/blog/article/3893) · [Omni Basic 개발기](https://kode.kt.com/blog/article/15503) | KT Enterprise는 **전화요금 상담 요약**과 상담 지식 시스템을 검색해 **답변을 추천하는 기능**을 활용 사례로 소개합니다. KT 토큰팩토리는 국내 호스팅 모델 목록에 Mi:dm을 안내합니다. [믿:음 K 활용 사례](https://enterprise.kt.com/pd/P_PD_NE_00_316.do) · [KT 토큰팩토리](https://tokenfactory.kt.com/) |
| **SK텔레콤** | **A.X K2**는 A.X K1의 후속 모델로, 2026년 7월 29일 가중치가 공개됐습니다. SK텔레콤은 같은 발표에서 비전·음성 등 경량 모델과 후속 대형 모델 개발 방향도 소개했습니다. [A.X K2 공개 발표](https://news.sktelecom.com/228501) | SK텔레콤은 **A.X K2 계열 경량 모델**을 에이닷 전화의 **AI 제안** 기능과 에이닷 **노트**의 기록 정리 기술 일부에 적용했다고 밝혔습니다. 전화 기능은 통화에서 일정이나 할 일을 뽑아내는 사례입니다. [에이닷 적용 사례](https://news.sktelecom.com/228501) |

고객 요금 문의에 적용해 보면, **청구서 이미지 읽기**, **상담 대화 요약**, **통화에서 할 일 뽑기**는 입력과 기대 결과가 서로 다릅니다. 모델을 고르기 전에 고객이 제공하는 자료와 상담사가 확인해야 할 결과를 먼저 정해 보세요.

### 모델 이름, 앱, API 구분하기

| 구분 | 무엇을 가리키나 | 수업 예시 |
|---|---|---|
| 모델 | 입력을 받아 출력을 만드는 학습 결과 | GPT-6.1 Terra, Gemini 4 Carbon, Qwen3.5-9B처럼 비교할 모델을 기록합니다. |
| 앱 | 사람이 직접 사용하는 화면과 기능 | 채팅 화면은 대화를 제공하고, Codex는 프로젝트의 코드 변경과 확인을 돕습니다. |
| API | 프로그램이 모델이나 서비스에 요청하는 인터페이스 | Python 코드로 가상 문의를 전달하고 답변을 받습니다. |
| 모델 카드 | 모델의 용도, 지원 범위, 배포 조건을 설명하는 문서 | Hugging Face에서 텍스트·이미지 지원과 라이선스를 확인합니다. |

같은 개발사의 앱과 API에서도 선택 가능한 모델과 기능은 다를 수 있습니다. 모델을 비교할 때는 개발사 이름과 함께 **정확한 모델명, 사용한 앱 또는 API, 실행 날짜**를 기록합니다.

## 2. 챗봇을 넘어서면 무엇을 연결할까?

![텍스트만 전달하는 기본 호출과 이미지, 고객 안내 문서, 조회 도구를 붙이는 흐름](../../assets/images/llm-app-patterns.png)

| 상황 | 방식 | 학생이 확인할 결과 |
|---|---|---|
| 오류 화면의 문구를 읽어야 한다 | 이미지와 텍스트를 함께 입력하는 멀티모달 모델을 씁니다. | 모델이 화면에 있는 오류 코드와 추측을 구분하는가? [GPT-4o 사례](https://openai.com/index/hello-gpt-4o/) |
| 요금 안내 기준이 바뀌었다 | 검색으로 최신 매뉴얼을 찾아 모델 입력에 포함합니다. 이 구성이 RAG입니다. | 답변이 검색된 문서와 일치하고 출처를 제시하는가? [RAG 원 논문](https://arxiv.org/abs/2005.11401) |
| 티켓의 현재 상태를 확인해야 한다 | 모델이 조회 도구를 요청하고 앱이 실행 결과를 다시 전달합니다. | 답변에 적힌 상태가 실제 조회 결과와 일치하는가? [도구 호출 안내](https://developers.openai.com/api/docs/guides/function-calling) |
| 매일 같은 문의 수천 건을 분류한다 | 여러 모델에 같은 평가셋을 넣고 정확도, 응답 시간, 호출 비용을 비교합니다. | 작은 모델도 우리 분류 기준을 충족하는가? [평가 설계 안내](https://developers.openai.com/api/docs/guides/evals) |

## 3. 수업 활동 · 같은 입력으로 비교하기

아래 문의를 선생님이 준비한 두 모델 화면에 그대로 넣습니다. 학생은 채팅에 **근거 확인 / 다음 행동 / 모르는 부분 표시** 세 항목을 각각 통과 또는 미통과로 적습니다. 한 번의 결과는 관찰 사례로 기록하고, 평가 교과에서 고정 평가셋으로 비교합니다.

> 이번 달 요금이 지난달보다 많이 나왔어요. 지금 아는 사실과 추가로 물어볼 질문을 구분하고, 바로 확인할 수 있는 단계 한 가지를 제시하세요.

이어 **“티켓 KT-102가 처리됐나요?”**를 넣어 봅니다. 조회 결과를 받지 않은 모델의 답변에서 실제로 확인 가능한 정보가 무엇인지 함께 표시합니다.

## 모델 비교에서 기록하면 좋은 정보

모델 이름과 실행 날짜 외에 **입력 문장, 응답에서 확인한 문장, 청구 자료 제공 여부**를 적습니다. 서로 다른 자료를 제공했다면 응답이 달라진 이유를 모델 차이만으로 설명하기 어렵습니다. [워크숍 03 비교표](../workshops/01-customer-questions/compare-models.md)에서 같은 입력을 유지하는 방식으로 연습합니다.
