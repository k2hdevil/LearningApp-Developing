# M11 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M11 모던 애플리케이션 구축: `webapp/public/content/M11-Microservices_Summary.md`(ko), `webapp/public/content/en/M11-Microservices_Summary.md`(en), `pipeline/facts/citations/M11.json`, `pipeline/facts/deprecations/M11.yaml` |
| 범위 | `전체` (윤문 전이므로 절차 5 문체 잔존은 생략) |
| 기준 커밋 | `b763459` (`git log -1 --format=%h`). 비교 기준 `015ecc7..b763459` |
| builder 보고서 | `.agents/tasks/builder/20261222-0959-M11-revalidation.md` (읽었고, "고침"은 직접 다시 확인함) |
| 다시 읽은 출처 | 본문 출처 **42개 URL 전부**(tier1 40개는 AWS Documentation MCP `read_documentation`·`read_sections`·`search_table`, tier2 2개 `aws.amazon.com/step-functions/pricing/`·`aws.amazon.com/serverless/`는 `web_fetch`). 그 밖에 citations에만 남은 `eb-cwe-now-eb.html`과 옛 주소 3개(`serverless/latest/devguide/serverless-transition.html`, `step-functions/.../concepts-states.html`, `reliability-pillar/rel_service_architecture_business_domains.html`)의 응답 코드를 직접 확인했고, 새 근거 1개(`lambda/latest/dg/nodejs-handler.html`)를 읽었습니다 |
| 검증일 | 2026-12-22 |

모듈 범위(학습 목표): 기존 아키텍처의 과제, 마이크로서비스 아키텍처와 이점, 마이크로서비스 설계 방법, 모놀리스 디커플링 단계, AWS Step Functions로 Lambda 함수를 조정하는 방법. 서버리스 운영 모델(4장)과 Step Functions 세부(6~9장)가 중심이고, Lambda 자체의 동시성·시간 제한은 모듈 9가 다룹니다.

## 2. 판정

**FAIL (차단 1)**. 권고 10, 참고 7(판단 보류 1 포함).

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M11-Microservices_Summary` | 통과 2 · 실패 0 (ko, en) |
| `python3 pipeline/check_parity.py M11-Microservices_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 24건. M11 몫은 M16(ko·en) 2.1 표 M11 행 `문서 (15, 8, 5, 1, 1) / deprecations (8, 8, 0, 0, 0)` 두 줄이고, 나머지는 다른 모듈과 README 합계입니다. 지시에 따라 `참고`로만 둡니다(cross-module-notes M11-1에 이미 기록됨) |

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L4 | ko:973–992, en:973–992 (7.7 Lambda 핸들러 예제), `citations/M11.json`(`iterate-tutorial`) | `export const handler = function (event, context, callback) { … callback(null, { index, step, count, continue: index < count }) }` 와 주석 "(문서 튜토리얼의 코드)" | [Define Lambda Event Function handler in Node.js](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-handler.html) "Callback-based function handlers": "Callback-based function handlers are only supported up to Node.js 22. Starting from Node.js 24, asynchronous tasks should be implemented using async function handlers." 같은 페이지는 async 핸들러를 권장(recommend)합니다. 모듈 9 3.4절 런타임 표에 `nodejs24.x`가 있고 `nodejs22.x` 폐기 예정일은 2027-05-30입니다. 이번 커밋 전에는 async 핸들러였는데(입력 경로만 틀렸음) 튜토리얼 코드로 바꾸면서 Node.js 24 이상에서 지원하지 않는 형태가 됐습니다. 튜토리얼 문장 자체("Runtime: Node.js")는 맞게 옮겼지만, 수강생이 현재 런타임(`nodejs24.x`)으로 이 코드를 붙여 넣으면 동작하지 않는다는 표시가 없습니다 | 코드 앞에 표시를 둡니다: "문서 튜토리얼은 콜백 방식 핸들러를 쓰지만, 콜백 방식은 Node.js 22까지만 지원되고 Node.js 24부터는 async 핸들러를 써야 합니다." 출처 줄 `> — 출처: [Define Lambda Event Function handler in Node.js](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-handler.html)`(en `Source:`). 예제는 `event.iterator`를 읽는 async 형태로 바꿉니다(예: `export const handler = async (event) => { let { index, step, count } = event.iterator; index = index + step; return { index, step, count, continue: index < count } }`). 튜토리얼 원문 코드를 함께 두려면 그 앞에 같은 표시를 답니다. citations에 `nodejs-handler-callback`(mcp) 근거를 더하고 `iterate-tutorial`의 `recheck_note`에 이 사실을 적습니다. 10.4에 행을 하나 둘지는 builder가 정합니다(교재에는 핸들러 코드가 없으므로 deprecations 등재는 하지 않습니다). ko·en 같이 고칩니다 |

### 4.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:97–99, en:97–99 (2.1), ko:1441, en:1441 (10.5 첫 행) | "AWS의 모던 애플리케이션 정의는 다음과 같습니다. > AWS는 모던 애플리케이션을 … 클라우드 네이티브 애플리케이션으로 정의합니다." / 10.5 "이 문서는 교재의 정의를 **교재 서술로 명시**해 옮겼습니다" | 10.5가 스스로 "같은 문장을 담은 AWS 문서 페이지는 조회하지 못했습니다"라고 적습니다. 이번에 `https://aws.amazon.com/modern-apps/`도 읽었으나 이 정의 문장은 없습니다. 본문은 출처 없이 "AWS의 정의"로 단정하고, 10.5는 본문이 교재 서술로 명시했다고 적어 두 곳이 맞지 않습니다(R6 정리 때 본문의 교재 표시가 빠진 결과로 보입니다) | 본문 첫 문장을 "모던 애플리케이션은 다음과 같이 정의됩니다. 같은 문장을 담은 AWS 문서는 확인하지 못했습니다([10.5절](#105-검증하지-못한-항목))."처럼 단정을 거두고, 10.5 마지막 문장을 실제 처리("본문은 이 정의를 출처 없이 옮기고 10.5로 안내합니다")에 맞춥니다. ko·en 같이 |
| 권고 | L3 | ko:138, en:138 (2.3) | "이 다섯 특징은 백서의 서술과 일치합니다." | [Implementing Microservices on AWS](https://docs.aws.amazon.com/whitepapers/latest/microservices-on-aws/microservices-on-aws.html) 첫 페이지는 "small, loosely coupled services that communicate through well-defined APIs, which are managed by autonomous teams"까지만 말하고 "엄격하고 범위가 지정됨", "강력하게 캡슐화됨", "독립적으로 배포할 수 있음"을 나열하지 않습니다 | "이 가운데 작고 소결합된 서비스라는 점은 백서의 서술과 같은 방향입니다."로 범위를 줄입니다 |
| 권고 | L3 | ko:1082, ko:848, ko:1408 / en 같은 줄 (8.2, 7.5, 10.4 `Choice` 행) | "마지막 줄이 실습에서 가장 자주 막히는 지점입니다. AWS SDK 통합을 쓰면 상태 머신은 만들어지지만 실행이 권한 오류로 실패합니다." / "실무에서 상태 머신을 깨뜨리는 지점이 여기라서" / "실무에서 가장 자주 깨지는 지점을 막아 줍니다" | [AWS SDK service integrations](https://docs.aws.amazon.com/step-functions/latest/dg/supported-services-awssdk.html)는 "Step Functions cannot autogenerate IAM policies for AWS SDK integrations. After you create your state machine, you will need to … configure your role policies"까지만 말합니다. 빈도("가장 자주")와 무조건 실패 단정은 근거가 없습니다. [Choice workflow state](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html)도 `Default` 누락 시 오류를 말할 뿐 빈도는 말하지 않습니다 | 8.2: "역할 정책을 직접 구성하지 않으면 실행이 권한 오류로 실패할 수 있습니다." 7.5·10.4: "가장 자주", "깨뜨리는 지점"을 빼고 "`Default`를 빠뜨리면 상태 머신이 런타임 오류로 멈출 수 있어"처럼 씁니다 |
| 권고 | L7 | ko:498, en:498 (4.5 출처 줄), `citations/M11.json`(`lambda-concurrency-reuse-m09` recheck_note) | 출처 줄 제목 "Understanding Lambda function scaling" / recheck_note "페이지 제목이 'Understanding Lambda Event Function scaling'으로 바뀜(본문 출처 줄 제목을 맞춤)" | [lambda-concurrency.html](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html)의 현재 제목은 "Understanding Lambda Event Function scaling"입니다. 기록은 맞췄다고 하지만 본문은 그대로입니다 | 두 로케일 출처 줄 제목을 "Understanding Lambda Event Function scaling"으로 바꿉니다(또는 recheck_note를 사실대로 고칩니다) |
| 권고 | R2 | ko:484–498, en:484–498 (4.5 동시성 표) | "모듈 9에서 확인한 Lambda 동시성 개념을 여기서 다시 씁니다." 이하 5행 표(정의, 계정 한도 1,000, 계산식, 예약·프로비저닝 동시성 요금) | 모듈 9 4.7절(동시성)과 10.4(예약·프로비저닝 동시성)가 같은 내용을 더 자세히 다룹니다(`M09-Compute_Summary.md` 591·1919행 근처) | 표를 지우고 "Lambda의 자동 크기 조정은 계정의 리전당 동시성 한도(기본 1,000, 증액 가능) 안에서 일어나고, 마이크로서비스들이 이 한도를 함께 씁니다. 동시성 계산과 예약·프로비저닝 동시성은 [모듈 9 4.7절]을 보세요." 두 문장으로 줄입니다. 지워도 표 수는 렌더 기준(5개)을 크게 넘습니다 |
| 권고 | R2 | ko:500–520, en:500–520 (4.6 Fargate·Lambda 비교 표와 "문서마다 수치가 다릅니다" 문단) | Fargate·Lambda 5행 비교 표, 15분·30분 차이 문단 | 모듈 9 2.4절이 같은 출처(`fargate-or-lambda.html`)로 같은 비교 표와 같은 "문서마다 수치가 다릅니다" 문단을 이미 둡니다(`M09-Compute_Summary.md` 129–140행) | 4.6을 "Fargate는 장기 실행·배치, Lambda는 이벤트 기반 처리에 맞습니다. 서버리스 서비스 선택 안내서는 배치 데이터 처리에는 Fargate, 온디맨드 처리에는 Lambda가 더 간단하다고 안내합니다. 두 서비스의 상세 비교와 Lambda 시간 제한(문서마다 15분·30분)은 [모듈 9 2.4절]을 보세요."로 줄이고, 10.4·10.5의 해당 행도 참조로 바꿉니다. 받아들이지 않으면 보고서에 이유를 적습니다 |
| 권고 | R3 | ko:120·138, ko:138·385 / en 같은 줄 (2.2, 2.3, 3.9) | 2.2와 2.3이 백서의 "잘 정의된 API로 통신하고 자율적인 팀이 관리하는 작고 소결합된 서비스"를 두 번 옮김. 2.3과 3.9가 "팀은 서비스의 생성부터 배포·유지 관리까지 전적인 책임"을 두 번 옮김 | 같은 문서 안 반복 | 2.3의 백서 인용 문장을 지우고(2.2에 있음), 3.9의 "팀은 … 전적인 책임" 구절을 지웁니다(2.3에 있음) |
| 권고 | R3 | ko:399·417, ko:1310–1321 / en 같은 줄 (4.1·4.2, 9.2) | 4.1과 4.2가 "AWS 서버리스 제품 페이지는 … 용량 프로비저닝·패치 같은 인프라 관리 작업을 없애 주므로 … 집중할 수 있다"를 두 번 씀 / 9.2 표 바로 아래 "CloudTrail은 API 호출을 감사하고, EventBridge 이벤트 전달은 …, User Notifications는 …"가 표 내용을 되풀이 | 같은 문서 안 반복 | 4.2 첫 문단에서 제품 페이지 문장을 지우고 "4.1의 서버리스 정의를 기준으로"만 남깁니다. 9.2 표 아래 문단은 지웁니다 |
| 권고 | R6 | ko:1280, en:1280 (9장 머리) | "데모에서 다루지 않는 것이 **테스트**입니다. 언급이 없어 이 장에서 보강합니다." / "What the demonstration does not cover is **testing.** Because it goes unmentioned, this section fills the gap." | 본문(N장 밖)에서 과정의 데모가 무엇을 언급하지 않았는지 대조하는 문장입니다. `교재는`·`슬라이드`라는 말은 없어 차단으로 올리지 않았습니다(M10 검증의 같은 유형 판단과 같은 등급) | "상태 머신을 배포하기 전에 개별 상태를 확인하는 방법은 다음과 같습니다."로 바꿉니다. 대조는 10.4 `TestState` 행의 "왜 더했는가"에 이미 있습니다 |
| 권고 | R7 | ko:146, en:146 (2.4) | "강의에서 이 단서를 함께 말해야 하는 이유는 두 가지입니다." / "There are two reasons to state this caveat in class." | 강사에게 하는 메타 서술이라 독립 학습자료 톤에 맞지 않습니다 | "이 단서가 중요한 이유는 두 가지입니다." / "This caveat matters for two reasons." |

### 4.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | R6(판단 보류, cross-module-notes 14) | ko:674, ko:792 / en 같은 줄 | "공식 이름은 **Workflow Studio**입니다(\"State Function Workflow Studio\"가 아닙니다)" / "\"모든 작업을 Lambda 함수로 수행한다\"가 아닙니다" | 교재 문장(7.2의 것은 지워진 퀴즈의 거짓 보기, `pipeline/extracted/M11.txt` 880행)을 인용해 부정하는 "흔한 오해" 구조입니다. cross-module-notes 14가 윤문 단계에서 전 모듈 기준으로 정하기로 했습니다 | 윤문 단계에서 처리 |
| 참고 | L3 | ko:740, en:740 (6.7) | "실습이나 데모에서 처음에 느리게 느껴진다면 이 때문일 수 있습니다." | [Quotas for Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/service-quotas.html)는 "New AWS accounts have reduced state transition quotas"까지만 말합니다. 체감 속도와의 관계는 추정이고 "수 있습니다"로 완화되어 있습니다 | 지우거나 "처음에 상태 전환이 스로틀링될 수 있습니다"로 문서 범위에 맞춥니다 |
| 참고 | C2 | `M16-NewFeatures_Summary.md` 2.1 표 M11 행(ko·en), README 합계 | `문서 (15, 8, 5, 1, 1) / deprecations (8, 8, 0, 0, 0)` | `check_consistency.py` | M16 재집계 때(cross-module-notes M11-1에 기록됨) |
| 참고 | C6 | `README.md:57` | "모듈 11: 모던 애플리케이션 구축" | `navigationTree.js` `title.ko`와 ko H1은 "모듈 11: 모던 애플리케이션(Modern Application) 구축" | README 갱신 때 맞출지 정합니다 |
| 참고 | 다른 모듈 | `M09-Compute_Summary.md:140` | "이 비교표의 출처인 서버리스 서비스 선택 안내서(2026년 8월 21일 갱신)는 …" | 8월 21일 갱신 문서는 `fargate-or-lambda.html`(AWS Fargate or AWS Lambda?)이고, 서버리스 서비스 선택 안내서(`choosing-aws-serverless-service.html`)는 2026년 9월 4일 갱신입니다(이번에 두 페이지의 Last updated를 읽음). M11 4.6은 둘을 바르게 구분합니다. cross-module-notes에 이 행은 **없습니다**(지시에 따라 새 행은 추가하지 않음) | 메인 에이전트가 M09 몫으로 넘길지 정합니다 |
| 참고 | 문체 | en 본문 em dash 35곳(출처 줄 제외), 예: en:120 "several disciplines — agile software development…" | | 윤문 전 | 영어 윤문 단계에서 처리 |
| 참고 | 판단 보류 H1 | `deprecations/M11.yaml` `slide16-strikethrough-lost`, `slide27-smart-quotes`(둘 다 `incorrect`, `courseware_internal: true`), ko:1384·1387 | 10.5 "교재 안에서 서로 어긋나거나 **추출 과정에서 표기가 깨진 것**" | 취소선 소실은 텍스트 추출에서 생긴 것일 수 있고, 왼쪽 큰따옴표도 원본 오타인지 추출·자동 교정 결과인지 텍스트로 구분되지 않습니다. 교재 자체가 틀렸다는 근거가 약한 항목을 `incorrect`로 두는 것이 `agent-delegation` 기준("교재가 틀렸다는 근거 없이 등재 금지")에 맞는지 판단이 필요합니다. 등재는 N.1 행과 1:1이라 C3 위반은 아닙니다 | 아래 6장 표 |

## 5. 확인한 것 (문제 없음)

- **cross-module-notes 행 3** (`serverless/latest/devguide`): 직접 확인한 결과 `serverless-transition.html`은 301 뒤 `decision-guides/.../choosing-aws-serverless-service.html`로 갑니다. 본문(ko·en)에 이 옛 주소의 링크·출처 줄은 없고, 10.5에 인라인 코드로만 남아 있습니다. citations `eda-transition`의 url은 새 주소로 바뀌었고 `recheck_note`에 옛 주소가 있습니다. 옮겨 간 페이지(Last updated 2026-09-04)를 처음부터 읽어 본문 3.5의 네 주장(이벤트 = 상태 변화·업데이트와 세 예시, "Event producers don't need to know which downstream services will respond", "connection pools are not necessary", "Fargate suits a microservice that primarily handles batch data processing. Lambda is simpler … for on-demand processing")을 모두 확인했고, 빠진 서술("학습 경로의 첫 단계", 요청/응답 여덟 단계, 식별자만 담는 이벤트)은 본문에 남아 있지 않습니다. 4.4의 서비스 범주와 4.6의 15분 서술도 같은 페이지에 있습니다.
- **옛 주소 처리**: `concepts-states.html`(301 → `workflow-states.html`), `reliability-pillar/rel_service_architecture_business_domains.html`(200이지만 historical reference 배너) → `framework/latest/rel03-bp02.html`, `eb-cwe-now-eb.html`(302 → 안내서 첫 페이지) 모두 builder 보고대로입니다. 본문 출처 URL 집합은 ko·en이 같습니다.
- **partial 10건 전·후**: `optimized-vs-sdk-integrations`(통합 표 "Over 400 services", `integrate-services.html` "over 19,000 API actions for over 400 AWS services", "we **recommend** using the optimized integrations"), `http-task`("We recommend using `InvocationConfig` over `Authentication`", 프라이빗 API 공개 인증서 단서, mTLS 미지원), `testing-workflows`/`testing-teststate-api`(INFO 기본·DEBUG·TRACE는 HTTP Task 전용, 2025년 11월 개선 안내), `iterate-tutorial`(입력 `event.iterator`는 맞음. 핸들러 형태는 4.1 차단), `arn-account-id-format`·`account-id-12-digit`, `ddd-bounded-context`, `eventbridge-buses-pipes-scheduler`·`eventbridge-custom-event-bus`(1~365일, FIFO, 재생, "For new applications, start with the Custom Event Bus"), `fargate-vs-lambda-reuse-m09`(비교 안내서 Last updated 2026-08-21, 15분 / `lambda-services.html` "An Event Function can run for up to 30 minutes"), `state-types-eight` 모두 문서와 맞습니다.
- **not_found 1건** `eventbridge-cwe-rename`: MCP 검색으로도 "formerly CloudWatch Events / same API" 서술을 찾지 못했습니다. 본문 3.6에서 단정이 빠졌고 10.5에 있습니다.
- **deprecations ↔ N장 (C3)**: `incorrect` 8건 ↔ 10.1 8행이 1:1입니다. `changed`·`discouraged`·`ended` 0건이고 10.2·10.3은 "해당 없음" 한 줄입니다. 등재 해제한 6건(JSONPath만 설명, 워크플로 유형 미언급, 통합 대상 9개, Map 한 줄 설명, Map `Iterator`·`Parameters`, Step Functions Local)은 `pipeline/extracted/M11.txt`에 Local·`ItemProcessor`·JSONata·Express가 없고 통합 목록은 "그 외 다수"로 끝나 교재가 틀린 서술이 아니므로 기준에 맞습니다. 10.4로 옮겨졌습니다.
- **L4 (ended)**: `ended` 등재 0건. Step Functions Local과 데이터 흐름 시뮬레이터는 본문 9.1에 문서 표현("unsupported")과 대체 수단(`TestState` API)으로 표시되어 있습니다. Map의 `Iterator`·`Parameters`는 7.6에 "사용 중단"과 대체 필드로 표시되어 있습니다.
- **L5·시점어**: "교재 이후" 표현 없음. "최신·최근·새로운"은 문서 용어("가장 최근 개정", redrive의 "최근 14일")와 10.5의 "최신화 후보"뿐입니다. 날짜는 모두 과거형입니다.
- **301·200 표현**: 10.5의 리다이렉트 서술은 301·302만 적고 200 응답을 단정하지 않습니다.
- **M08~M10 확정값과의 비교**: Lambda 동시성 기본 1,000(M09와 같음), Lambda 호출당 최대 30분과 15분 병기(M09 2.4와 같은 방식), API Gateway는 REST·HTTP 비교 한 문장만 있고 수치 없음(M10과 충돌 없음), DynamoDB는 "연결 풀 불필요"만 있음(M08과 충돌 없음).
- **자격 증명 형태 문자열**: 본문·citations에 `AKIA`·`AIDA`·`ASIA`·`AROA` 문자열 없음. 계정 ID 예시 `123456789012`만 있습니다.
- **C5 검증일**: ko·en 표기 설명 2026-12-22, citations `verified_on` 2026-12-22, `rechecked_on` 44건 모두 2026-12-22, deprecations `verified_on` 2026-12-22로 맞습니다.
- **C6 제목**: `navigationTree.js` `title.ko`·`title.en`과 ko·en H1이 같습니다(README만 참고 C6).
- **L6 ko·en**: 절별 숫자 집합 비교에서 차이는 한국어 날짜·수사 표기("8월"·"three-tier" 등)뿐이고 사실 차이는 없습니다.

## 6. 검증 불가 · 판단 보류 · 사용자 판단 필요

### 검증 불가

| 출처 | 상태 |
|---|---|
| `https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cwe-now-eb.html` | 302로 안내서 첫 페이지로 이동해 내용을 읽을 수 없음. citations에 `not_found`로만 남아 있고 본문은 인용하지 않으므로 조치 불필요 |

### 판단 보류

| # | 항목 | 이유 |
|---|---|---|
| H1 | `slide16-strikethrough-lost`, `slide27-smart-quotes`의 `incorrect` 등재 | 추출 과정의 표기 손실일 수 있어 교재 오류라는 근거가 약함(4.3 참고 표) |

### 사용자 판단이 필요한 항목 (메인 에이전트가 자율 진행 표로 정할 것)

| # | 항목 | 선택지 | verifier 의견 |
|---|---|---|---|
| 1 | 차단 L4 수정 방식(7.7 핸들러) | (가) async 핸들러로 바꾸고 표시·출처를 단다 (나) 튜토리얼 콜백 코드를 그대로 두고 앞에 "Node.js 22까지만 지원" 표시만 단다 | (가). 수강생이 현재 런타임에서 그대로 실행할 수 있어야 하고, 문서도 async 핸들러를 권장합니다. 튜토리얼 원문과 다르다는 점은 표시 문장에 밝힙니다 |
| 2 | H1 추출 손실 항목의 `incorrect` 등재 | (가) 그대로 둔다 (나) deprecations에서 빼고 10.1 행을 10.5로 옮긴다 | `slide16-strikethrough-lost`는 (나)가 기준에 가깝습니다(본문 4.2가 이미 "이 자료가 정리한 것"이라고 밝힘). `slide27-smart-quotes`는 원본 덱을 열어 확인할 수 없으면 (나), 확인되면 (가). 어느 쪽이든 10.1 머리 문장("뒤의 네 항목")과 M16 집계를 함께 맞춥니다 |
| 3 | 권고 R2(4.5·4.6과 모듈 9 중복) | (가) 참조로 줄인다 (나) 이 모듈의 서버리스 운영 모델 설명에 필요하다고 보고 유지 | 4.6은 (가)를 권합니다(모듈 9 2.4와 표·문단이 사실상 같음). 4.5는 두 문장으로 줄이는 정도면 충분합니다 |
| 4 | 권고 L3(2.1 "AWS의 정의") | (가) 단정을 거두고 10.5로 안내 (나) 10.5 문장만 실제 처리에 맞춘다 | (가). 출처 없는 "AWS는 …로 정의합니다"를 AWS 문서의 정의처럼 두지 않는 편이 규칙 2장에 맞습니다. 본문에 "교재는"을 쓰지 않는 R6 기준도 지킵니다 |

## 7. 분량

ko·en 각 1,456줄. 권고를 모두 받아들이면 줄이는 양은 ko·en 각 약 30줄(4.5 표 약 9줄, 4.6 표·문단 약 12줄, R3 반복 약 5줄, 9.2 문단 1줄 등)로 추정합니다. 차단 수정은 표시 문장·출처 줄로 약 4줄이 늘어납니다.
