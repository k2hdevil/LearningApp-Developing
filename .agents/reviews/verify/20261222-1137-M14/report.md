# M14 검증 보고서 (content-verifier)

## 1. 대상·범위·기준

| 항목 | 값 |
|---|---|
| 대상 | M14 애플리케이션 관찰. ko `webapp/public/content/M14-Observability_Summary.md`(1,906줄), en `webapp/public/content/en/M14-Observability_Summary.md`(1,973줄), `pipeline/facts/citations/M14.json`(145건), `pipeline/facts/deprecations/M14.yaml`(16건) |
| 범위 | `전체` (ko·en 전체, 절차 1~4. 5번 문체 잔존은 M14 가 아직 윤문 전이라 생략) |
| 기준 커밋 | `3f78d82` (builder 재검증 커밋, 검증 시점 HEAD 와 같음). 비교 기준 `git diff 3c8897d 3f78d82` |
| builder 보고서 | `.agents/tasks/builder/20261222-1126-M14-revalidation.md` |
| 다시 읽은 출처 | 본문 출처 줄·표 근거 열의 고유 URL **48개 전부**를 AWS Documentation MCP 로 다시 읽었다(모두 tier1). 문서 이력 3종(CloudWatch, X-Ray, Java 1.x)은 `search_table` 로 해당 행을 읽었다. 판정을 위해 추가로 읽은 tier1 페이지 1개: `apigateway/latest/developerguide/http-api-vs-rest.html`. 교재 옛 주소 `AmazonCloudWatch/latest/DeveloperGuide/AlarmThatSendsEmail.html` 은 `curl` 로 301 두 번 뒤 200(`CloudWatch_Alarms.html`)을 확인했다. citations 에만 있고 본문이 인용하지 않는 EventBridge 2건(`eb-cwe-now-eb.html`, `eb-what-is.html`)은 본문 근거가 아니어서 다시 읽지 않았다 |

**모듈 범위(content-relevance-review 기준).** 학습 목표는 모니터링과 관측가능성 구별, 현대적 개발에서 관측가능성이 필요한 이유, CloudWatch 의 역할, CloudWatch Application Insights 로 애플리케이션 모니터링, X-Ray 로 디버깅이다. 다루는 서비스는 CloudWatch(지표·경보·Logs·에이전트·Application Insights), X-Ray 와 그 후속 경로(OpenTelemetry, Application Signals, Transaction Search), Lambda·API Gateway 트레이싱 설정이다. 이 범위 안의 확장은 R1 로 보지 않았다.

## 2. 판정

**FAIL (차단 1)** · 권고 12 · 참고 9(판단 보류 1 포함)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M14-Observability_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0). 경고는 지원 종료 항목 `AWS SDK for Java 1.x` 등장 알림 ko 5건·en 5건뿐이다. 다섯 곳 모두 12.4절·13.3절의 지원 종료 표시 문장 안이라 L4 위반이 아니다(아래 L4 점검 참조) |
| `python3 pipeline/check_parity.py M14-Observability_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 32건. 모두 M16 2.1 표와 README 수치다. M14 몫은 M16 2.1 표 M14 행(ko·en): 문서 (37, 21, 12, 3, 1) / deprecations (16, 10, 3, 2, 1). 지시에 따라 M16 재집계 단계로 넘기고 차단으로 세지 않는다(메모 M14-1 에 이미 있음) |

절별 ko·en 숫자·인라인 코드 대조에서 나온 차이는 날짜 표기(`12월` / `December`)와 en 이 작은 수를 단어로 쓴 경우, 번역된 코드 주석뿐이었다. 수치·날짜·서비스 이름·부정 긍정이 다른 곳(L6)은 없다.

**L4(지원 종료 표시) 점검.** `ended` 항목은 `java-sdk-v1-ended` 1건이다. 12.4절 표의 Java 행 바로 아래에 "AWS SDK for Java 1.x 는 2025년 12월 31일에 지원이 종료되었습니다"와 2.x 마이그레이션 안내, `TracingInterceptor` 대체 예제, 출처 2개가 있고 13.3절에도 있다. Java SDK 1.x 문서 이력 페이지 첫 줄("reached end-of-support on December 31, 2025. We recommend that you migrate to the AWS SDK for Java 2.x")과 X-Ray SDK for Java 문서("AWS SDK for Java 2.2 and later … configuring them with a `TracingInterceptor`")로 확인했다. `discouraged` 인 X-Ray SDK·데몬은 표기 설명, 10.2절 주의, 12.3절, 12.4절 첫 문단, 13.3절에 유지 관리 모드(2026-02-25, 보안 릴리스만, 종료일 N/A)로 표시되어 있고 지원 일정 표와 일치한다. 지난 날짜를 미래형으로 쓴 곳(L5)은 없다. AWS 문서의 X-Ray SDK 페이지 배너는 아직 "will enter maintenance mode"라고 쓰지만 본문은 현재형으로 맞게 썼다.

**C3(N장 ↔ deprecations).** 13.1 표 10행 = `incorrect` 10건, 13.2 표 3행 = `changed` 3건, 13.3 표 3행 = `discouraged` 2건 + `ended` 1건으로 양방향 1:1 이다. 상태와 절도 맞다.

**C5·C6.** 표기 설명 검증일, citations `verified_on`, deprecations `verified_on`, citations `rechecked_on` 최댓값·최솟값이 모두 2026-12-22 이다. `navigationTree.js` 의 `title.ko`·`title.en`, 두 문서의 H1, README 모듈 표가 같다.

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 | ko 592 / en 619 (6.5절 교정 명령 아래 설명) | "`--treat-missing-data` 를 `notBreaching` 으로 바꾼 이유는 6.3절에 있습니다. `AWS/DynamoDB` 지표는 트래픽이 없으면 데이터가 생기지 않을 수 있어서, 누락을 위반으로 보면 안 됩니다." | 같은 절이 인용한 두 문서와 맞지 않는다. ① [DynamoDB Metrics and dimensions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html) `ConsumedWriteCapacityUnits`: "Even tables with zero traffic will have the `SampleCount` emitted regularly, but the sample values will always be zero." 이 경보의 지표는 트래픽이 없어도 값 0 이 정기적으로 게시된다. ② [PutMetricAlarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_PutMetricAlarm.html) `TreatMissingData`: "Alarms that evaluate metrics in the `AWS/DynamoDB` namespace always `ignore` missing data even if you choose a different option for `TreatMissingData`." API 레퍼런스대로면 `notBreaching` 지정은 이 경보에서 효과가 없다. 교정 명령의 설명이 학습자에게 틀린 이유를 가르친다 | 이유 문장을 문서가 말하는 범위로 바꾼다. 예: "`AWS/DynamoDB` 네임스페이스 지표의 경보는 누락 데이터를 `ignore` 로 처리합니다. PutMetricAlarm API 레퍼런스는 다른 값을 지정해도 항상 `ignore` 로 처리한다고 적고, 경보 사용 설명서는 기본값이 `ignore` 이고 덮어쓸 수 있다고 적습니다([6.3절](#63-누락-데이터-처리)). `ConsumedWriteCapacityUnits` 는 트래픽이 없어도 값 0 이 정기적으로 게시됩니다." 명령의 `--treat-missing-data notBreaching` 은 빼거나 "예시이며 DynamoDB 경보에는 적용되지 않을 수 있음"으로 둔다. 코드 주석·en 동일. 6.3절 판단 보류(참고 1)와 함께 고친다 |

### 4.2 권고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| 1 | 권고 | L3 | ko 535 / en 553 (6.4절 복합 경보) | "지표 경보를 여러 개 만들고 복합 경보 하나에만 알림을 붙이면, 모든 하위 경보가 `ALARM` 일 때만 사람을 부릅니다." | [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html): "For example, a composite might go into ALARM state only when all of the underlying metric alarms are in ALARM state." 문서는 규칙 표현식에 따른 예로 든다. 본문은 언제나 그렇다고 읽힌다 | "…알림을 붙이면, 예를 들어 하위 경보가 모두 `ALARM` 일 때만 사람을 부르도록 규칙을 짤 수 있습니다"(en 동일) |
| 2 | 권고 | L7·L2 | ko 553 / en 573 (6.4절 월 클럭 창 문단) | "월 클럭 창은 … 더 과거 데이터를 추가로 조회하지 않습니다(즉 6.2절의 넓은 평가 범위가 적용되지 않습니다)." | 이 서술은 6.4절이 인용한 두 페이지(`CloudWatch_Alarms.html`, `alarm-evaluation-window.html`)에 없고 [Configuring how CloudWatch alarms treat missing data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html)의 Note("Alarms that use a wall clock evaluation window retrieve exactly the data points in the aligned window … and do not query additional data points from farther back")에 있다. citation `cw-alarm-window` 의 `recheck_note` 도 이 페이지에서 확인했다고 적는다. 사실은 맞고 출처 줄만 빠졌다 | 6.4절 출처 줄에 `alarms-and-missing-data.html` 을 더한다(ko·en). `cw-alarm-window` claim 에 그 페이지에서 읽은 문장임을 적거나 별도 citation 으로 나눈다 |
| 3 | 권고 | L7 | ko 788 / en 817 (7.5절 EMF 표 "왜 유용한가") | "Lambda 함수나 컨테이너처럼 **임시(ephemeral) 리소스**에서 별도 계측 코드를 유지하지 않고 사용자 지정 지표를 만들 수 있습니다" | [Embedding metrics within logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Embedded_Metric_Format.html) 현재 문서: "Embedded metric format helps you generate actionable custom metrics from ephemeral compute such as Lambda functions." "Lambda or other ephemeral compute". 컨테이너는 EMF 쪽 예에서 빠졌고 컨테이너(ECS·EKS)는 오히려 OpenTelemetry 를 쓸 경우로 든다. citation `cw-emf-permission` claim 은 "Lambda 함수나 컨테이너"를 그대로 두고 `confirmed` 판정 | "Lambda 함수 같은 임시 컴퓨팅에서"로 고치고(en "ephemeral compute such as Lambda functions") `cw-emf-permission` claim 을 맞춘다 |
| 4 | 권고 | L3 | ko 1769 / en 1834 (12.7절 확인 순서 5번) | "X-Ray 콘솔이 아니라 CloudWatch 콘솔의 Trace Map 을 보고 있는가" | [Use a console](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html): X-Ray 콘솔은 "no longer developing"이지만 여전히 "offers distributed tracing for application requests"이고 서비스 맵·Traces 기능이 있다. 본문 10.5절도 "여전히 쓸 수 있습니다"라고 쓴다. "트레이스가 보이지 않을 때" 원인 목록에 콘솔 선택을 넣으면 X-Ray 콘솔에서는 트레이스가 안 보인다고 읽힌다 | 이 행을 빼거나 "권장 경로인 CloudWatch 콘솔의 Trace Map 에서 확인하고 있는가(X-Ray 콘솔도 쓸 수는 있음)"처럼 원인이 아닌 확인 위치로 바꾼다(en 동일) |
| 5 | 권고 | L3 | ko 692 / en 719 (7.3절 첫 문단) | "실습 계정에서 가장 흔한 비용 누수 지점입니다." | 인용한 Logs 문서 3개 어디에도 빈도·순위 서술이 없다 | "방치하면 실습 계정에서도 비용이 계속 나갑니다"처럼 순위 표현을 뺀다(en "the most common cost leak" 동일) |
| 6 | 권고 | L3 | ko 732 / en 760 (7.4절 첫 문장) | "**가장 자주 비어 있는 부분입니다.**" | 근거 없는 최상급이고 무엇과 비교해 비어 있다는지(교재)를 암시하는 우회 대조이기도 하다 | 문장을 빼고 바로 다음 문장("로그를 CloudWatch로 보내는 데서 멈추면…")으로 시작한다(en "This is the part most often left empty." 동일) |
| 7 | 권고 | L3 | ko 1029 / en 1063 (10.1절 끝 문단) | "계측 시나리오 대부분은 **구성 변경만으로** 됩니다." | [What is AWS X-Ray?](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html): "Many instrumentation scenarios require only configuration changes." many 를 "대부분"(en "Most")으로 넓혔다 | "많은 계측 시나리오는 구성 변경만으로 됩니다"(en "Many instrumentation scenarios") |
| 8 | 권고 | C7(모듈 간) | ko 1904 / en 1971 (13.5절 "HTTP API(API Gateway v2)의 X-Ray 지원 여부" 행) | "HTTP API 의 지원 여부는 확인하지 못했으므로 이 문서는 REST API 범위로만 서술했습니다" | [Choose between REST APIs and HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html) Monitoring 표: "AWS X-Ray tracing — REST API: Yes / HTTP API: No". M10 2.3절(`M10-Gateway_Summary.md` 129행)이 같은 페이지를 인용해 "미지원"이라고 쓴다. 두 모듈이 같은 사실을 다르게 다룬다 | 근거를 만들고(citation 추가) 12.1절 API Gateway 표에 "HTTP API 는 X-Ray 트레이싱을 지원하지 않습니다" 한 줄과 출처를 더한 뒤 13.5 행을 뺀다. M10 과 서술을 맞춘다(ko·en) |
| 9 | 권고 | R2 | ko 958~995 / en 992~1030 (9.3절 전체) | "### 9.3 무한 루프는 이제 Lambda 가 막아 줍니다 🆕" (감지 기준 16회, 기본 활성·무료, 동작 원리, 감지 범위, SAM `RecursiveLoop` 예제) | M09 6.7절(`M09-Compute_Summary.md` 987행 이하)이 같은 문서(`invocation-recursion.html`)로 같은 내용(기본 동작, 약 16회, 감지 범위, 최소 SDK 버전)을 더 자세히 다룬다 | M14 9.3절은 교재의 "흔한 결함 패턴" 맥락에서 2~3문장(기본으로 감지·중단, DynamoDB 등이 끼면 감지 못함, 경보 권장)과 "자세한 내용은 모듈 9 6.7절" 참조로 줄인다. SAM 예제는 M09 쪽에 없으면 옮기는 것도 검토. 줄이면 9장의 출처는 2개에서 1개로 줄지만 렌더 검사 최소 기준(출처 5개)에는 영향이 없다 |
| 10 | 권고 | R3 | ko 1457~1460 / en 1512~1514 (11.7절 MTTR 문단과 출처) | "MTTR 은 AWS 문서에서도 쓰입니다. Application Insights 문서는 … **평균 수리 시간(MTTR)** 을 줄이는 데 도움이 된다고 서술합니다." | 같은 서술과 출처가 9.1절(ko 933 "**MTTR 을 줄이는 것이 목적입니다.**")에 이미 있다 | 11.7절은 "MTTR 은 Application Insights 문서에서도 쓰입니다([9.1절](#91-무엇을-하는가))" 한 줄로 줄이고 출처 줄은 9.1절에 둔다(ko·en). 아래 "확인하지 못한 부분" 주의는 유지 |
| 11 | 권고 | R8 | ko 1150~1165 / en 1192~1207 (10.6절 Transaction Search 표) | "인덱싱", "CloudWatch Logs 기능 활용", "자체 로그 그룹으로 스팬 전송" 행 | 10.6절은 모듈 목표 2("현대적 개발")를 받치는 개요 절인데 Transaction Search 표가 8행으로 운영 세부(트레이스 요약 인덱싱, 지표 필터·구독 필터·데이터 마스킹, OTLP 헤더 이름)까지 옮겼다. 3.2절 표에도 `aws/spans` 서술이 있다 | "무엇을 하는가 / 스팬 100% 수집 / 저장 위치" 정도만 남기고 나머지는 문서 링크로 대신한다. 13.4 행의 "자체 로그 그룹으로 스팬 전송"도 함께 정리한다(ko·en) |
| 12 | 권고 | R7 | ko 1267 / en 1309 (11.3절) | "**X-Ray 는 트레이스당 최대 50개의 주석을 인덱싱합니다.** 이 수치는 현재도 맞습니다." | "현재도 맞습니다"는 교재 수치와 대조했다는 메타 서술이고 학습자에게 정보가 없다 | 두 번째 문장을 뺀다(en "That number is still correct." 동일) |

### 4.3 참고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| 1 | 참고(판단 보류) | L1 | ko 515 / en 532 (6.3절 두 가지 예외 첫 항목) | "**`AWS/DynamoDB` 네임스페이스** 지표를 평가하는 경보는 누락 데이터를 `ignore` 로 처리하는 것이 기본입니다. 다른 값을 선택해 덮어쓸 수 있습니다." | 인용한 [alarms-and-missing-data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html)는 "default to ignore missing data. You can override this"라고 쓰지만 [PutMetricAlarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_PutMetricAlarm.html) `TreatMissingData` 는 "always `ignore` missing data even if you choose a different option"이라고 쓴다. tier1 두 문서가 서로 다르다 | 어느 쪽이 맞는지 문서로 판정할 수 없어 보류한다. 두 문서가 다르게 적는다는 것을 한 문장으로 밝히고 PutMetricAlarm 을 출처에 더하는 것을 권한다. 차단 1번을 고칠 때 함께 맞춘다 |
| 2 | 참고 | L3 | ko 1601 / en 1662 (12.3절) | "Lambda 함수에는 자동 계측 Lambda 레이어를 쓰며, 문서는 AWS Lambda Layer for OpenTelemetry 를 권장합니다" | [xray-sdk-migration](https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html) "Lambda environment instrumentation changes"는 자동 계측 레이어와 수동 설정 두 선택지를 들고 그중 레이어 쪽에 "(Recommended) AWS Lambda Layer for OpenTelemetry"를 둔다 | "자동 계측 Lambda 레이어나 수동 설정 중에서 고르며, 레이어로는 AWS Lambda Layer for OpenTelemetry 가 권장됩니다" 정도로 범위를 맞추면 정확하다 |
| 3 | 참고 | 표기 | ko 1084·1653 / en 1120·1717 (10.4절, 12.4절) | 10.4절 "X-Ray 콘솔의 서비스 맵은 노드를 이 네 색으로 칠하고, CloudWatch 콘솔의 트레이스 맵은 … 테두리"; 12.4절 Java 2.x `TracingInterceptor` 예제 | 두 내용 모두 출처가 있고 13.4 표에 "이 자료에서 더한 점"으로 올라 있지만 헤딩이나 문장에 🆕·🔄 가 없다. 게이트 위반은 아니다 | 문장 앞에 인라인 🆕(10.4) / 🔄(12.4 지원 종료 교정)를 붙이면 13장과 표기가 맞는다. ko·en 표기 기호 수를 함께 맞춘다 |
| 4 | 참고 | R6(우회) | ko 82, 235, 464, 1370 / en 대응 위치 | "이 모듈에서 가장 강조되는 한 문장입니다"(2.1), "대시보드는 … 스치듯 언급되기 쉽지만"(4.3), "'**연속** 기간 3개'라고만 이해하기 쉽지만"(6.2), "…세 단계로 그리는 도식이 있습니다(`code-start` 로 적힌 것은 `cold start` 의 오타입니다)"(11.6) | 교재·슬라이드를 이름으로 부르지 않는 우회 대조로 2026-12-22 결정상 허용된다 | 윤문 단계에서 전 모듈 기준(cross-module-notes 14)으로 정리한다 |
| 5 | 참고 | L7 | `pipeline/facts/citations/M14.json` `eventbridge-rename`(not_found), `eventbridge-what-is`(partial) | 본문이 인용하지 않는 근거 2건 | 본문에서 EventBridge 서술을 거두면서 근거 기록만 남았다. 게이트 위반은 아니다 | 재검증 기록으로 두는 것이면 그대로 두고, 아니면 `recheck_note` 에 "본문 미사용"을 적는다 |
| 6 | 참고 | C3 | `pipeline/facts/deprecations/M14.yaml` `three-pillars-inconsistent` | `courseware_internal: false`, `evidence: obs-three-signals` | 파일 머리 주석은 "교재 안에서 서로 어긋나는 경우 courseware_internal: true, evidence 비움"이라고 정한다. 본문 13.1 은 이 항목을 "교재 안에서 서로 어긋나는 것" 소제목 아래 둔다. 근거를 외부 문서로 보강해 false 로 바꾼 것은 이해되지만 머리 주석·소제목과 어긋난다 | 머리 주석 규칙에 맞춰 true 로 두되 evidence 를 남겨도 되는지 정하거나, 소제목을 그대로 두고 YAML 주석에 예외를 한 줄 적는다 |
| 7 | 참고 | — | ko 160, 1186 / en 162, 대응 위치 (3.1절, 11.1절) | `text` 코드 블록의 ASCII 도식 2개 | 서비스 사이 흐름을 그린 ASCII 도식이다. 다이어그램 변환 D4(M12 M13 M14)에서 다룰 대상이라 이번 재검증 범위가 아니다 | D4 때 처리 |
| 8 | 참고 | C2 | M16 2.1 표 M14 행(ko·en), README 수치 | 문서 (37, 21, 12, 3, 1) / deprecations (16, 10, 3, 2, 1) | `check_consistency.py` 결과. 메모 M14-1 에 이미 있다 | M16 재집계 때 맞춘다 |
| 9 | 참고 | 용어 | ko 553 등 6.4절·13.4 (en 은 "wall clock window") | "월 클럭 창" | `wall clock` 을 소리대로 옮긴 "월"이 달(月)로 읽힐 수 있다 | "벽시계 창(wall clock window)"처럼 처음 한 번 영어를 병기하는 것을 검토한다. 사실 문제는 아니다 |

## 5. 검증 불가·판단 보류

**검증 불가**: 없음. 본문이 인용한 48개 페이지를 모두 읽었다.

**판단 보류**:

| 항목 | 이유 |
|---|---|
| 6.3절 `AWS/DynamoDB` 누락 데이터 처리를 "덮어쓸 수 있다"고 한 서술(참고 1) | 경보 사용 설명서(`alarms-and-missing-data.html`)와 PutMetricAlarm API 레퍼런스가 서로 다르게 적는다. 어느 문서가 현재 동작인지 공식 문서만으로 정할 수 없다 |

## 6. 확인한 것(문제 없음)

builder 보고서 6장이 확인을 요청한 절은 다음과 같이 판정했다.

| 절 | 결과 |
|---|---|
| 8.2 에이전트 구성 모델 | Install 페이지의 세 모델 서술(Classic: `CWAgent` 기본·사용자 지정 지표 과금, StatsD·collectd·procstat·JMX·Application Signals / Curated OpenTelemetry(recommended): OTLP·PromQL·GB 과금 / Native OpenTelemetry: YAML, `collectd`·`statsd` 수신기), StatsD(Linux·Windows Server)·collectd(Linux 만), `metrics_destinations`(`cloudwatch`·`amp`)와 일치. `1.300025.0` 은 마이그레이션 페이지 Note "can collect OpenTelemetry traces"와 일치 |
| 7.3 로그 클래스·보존 | Essentials(formerly Infrequent Access), "Starting December 2026 … return `ESSENTIALS`", 두 입력값 모두 허용, Delivery 2일 고정·Logs Insights 없음, 클래스 변경 불가, 수집 요금만 다름, 계정 수준 보존 정책(리전당 20개, 최소 30일, 24시간 뒤 적용, 로그 그룹이 더 길어도 덮어씀) 모두 일치. 오늘(2026-12-22) 기준으로 시점 서술도 문제 없음 |
| 10.4 노드 색상 | trace map 페이지: X-Ray 콘솔은 "coloring", CloudWatch 콘솔은 "outlining"(빨강 500·노랑 400·보라 429). 일치 |
| 12.3·13.3 지원 일정 | 지원 일정 표(GA 종료 2026-02-25, 유지 관리 모드 시작 2026-02-25, 종료 N/A), X-Ray 문서 이력 2025-08-22("discontinue support … February 25th, 2027")·2025-11-26("Updated … support timeline") 행 일치. `discouraged` 분류 타당 |
| 12.4·13.3 Java 1.x | 위 L4 점검 참조 |
| 12.5·13.1 C# | X-Ray .NET 문서 .NET Core 2.1 예제가 `Configure(IApplicationBuilder app, IHostingEnvironment env)` 에서 `UseXRay` 를 먼저 호출, SQL 비동기 예제가 `private void QuerySql` 안에서 `await` 사용. 서술 일치 |
| 6.2·6.4 🆕 전환 | M out of N 문서 이력 2017-12-08 행 확인. 월 클럭 창 지원 기간·고해상도·PromQL 제외·Auto Scaling 비권장 일치(출처 줄 누락은 권고 2) |
| 13.4 날짜 | Application Signals GA 2024-06-10, Transaction Search GA 2024-11-21, X-Ray 이력 2022-01-24·2026-11-25·2025-08-22·2025-11-26 모두 문서 이력 행과 일치. "교재 이후" 표현 없음 |
| 5.5 OpenTelemetry 지표 | Counter·Gauge·Histogram(`metrics-otel-send.html`), 두 히스토그램 모두 지수 히스토그램 저장(`metrics-otel-histograms.html`), 150 레이블·15개월 포함·지표당 요금 없음·GB 과금·새 워크로드 권장(`metrics-otel-overview.html`), Query Studio 일치 |
| 9.3 재귀 루프 | EventBridge Custom event buses 추가, 약 16회, 기본 활성·무료, X-Ray 액티브 트레이싱 불필요, 경보·Cost Anomaly Detection 권장 일치(중복은 권고 9) |
