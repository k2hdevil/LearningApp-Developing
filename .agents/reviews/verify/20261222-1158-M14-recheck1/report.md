# M14 재검증 보고서 1회차 (content-verifier)

## 1. 대상·범위·기준

| 항목 | 값 |
|---|---|
| 대상 | M14 애플리케이션 관찰. ko `webapp/public/content/M14-Observability_Summary.md`, en `webapp/public/content/en/M14-Observability_Summary.md`, `pipeline/facts/citations/M14.json`(150건), `pipeline/facts/deprecations/M14.yaml`(16건, 이번 수정에서 바뀌지 않음) |
| 범위 | `바뀐 절만`. `git diff 3f78d82 c5443d9` 에 나온 절 6.3, 6.4, 6.5, 7.3, 7.4, 7.5, 9.3, 10.1, 10.4, 10.6, 11.3, 11.7, 12.1, 12.3, 12.4, 12.7, 13.4, 13.5 와 그 절들이 인용한 출처. 문체 잔존(절차 5)은 M14 가 윤문 전이라 생략 |
| 기준 커밋 | 수정 전 `fddc64a`(M14 내용은 `3f78d82` 와 같음), builder 수정 커밋 `c5443d9`, 검증 시점 HEAD `fed8a50`(보고서 커밋 해시 기록만 더한 커밋, M14 파일 변경 없음) |
| 이전 산출물 | 1차 검증 `.agents/reviews/verify/20261222-1137-M14/report.md`·`findings.json`, builder 수정 보고서 `.agents/tasks/builder/20261222-1153-M14-fix1.md` |
| 다시 읽은 출처 | 대상 절의 출처 URL **31개 전부**를 AWS Documentation MCP 로 다시 읽었다(모두 tier1). 바뀐 문장과 직접 닿는 페이지(PutMetricAlarm `TreatMissingData`, alarms-and-missing-data, DynamoDB `ConsumedWriteCapacityUnits`, http-api-vs-rest Monitoring 표, invocation-recursion, EMF, What is AWS X-Ray, CloudWatch_Alarms 복합 경보, xray-sdk-migration Lambda 절, Use a console, trace map, Transaction Search, alarm-evaluation-window, X-Ray concepts 주석 절, Application Insights, Java 1.x 문서 이력)는 해당 문단을 원문으로 대조했다. 문서 이력 2종(CloudWatch, X-Ray)은 `search_table` 로 행을 읽었다. 모듈 간 대조로 `M09-Compute_Summary.md` 6.7절, `M10-Gateway_Summary.md` 2.3절과 12장 X-Ray 절을 읽었다 |

## 2. 판정

**PASS (차단 0)** · 권고 1 · 참고 4

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M14-Observability_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0). 경고는 지원 종료 항목 `AWS SDK for Java 1.x` 등장 알림 ko 5건·en 5건뿐이고 1차와 같다. 모두 12.4절·13.3절의 지원 종료 표시 문장 안이다 |
| `python3 pipeline/check_parity.py M14-Observability_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0). 10.4절 🆕, 12.4절 🔄 인라인 표기를 더한 뒤에도 표기 기호 수가 맞는다 |
| `python3 pipeline/check_consistency.py` | 불일치 32건. M14 몫은 M16 2.1 표 M14 행(ko·en)이고 deprecations 수치 (16, 10, 3, 2, 1)는 이번 수정으로 바뀌지 않았다. 지시에 따라 지적 대상이 아니다(메모 M14-1, M14-5) |

## 4. 1차 지적 처리 확인

### 4.1 차단 1 (6.5절 L1)과 참고 1 (6.3절)

두 문서를 직접 다시 읽었다.

| 문서 | 원문 |
|---|---|
| [PutMetricAlarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_PutMetricAlarm.html) `TreatMissingData` | "If `TreatMissingData` is omitted, the default behavior of `missing` is used. … Alarms that evaluate metrics in the `AWS/DynamoDB` namespace always `ignore` missing data even if you choose a different option for `TreatMissingData`. When an `AWS/DynamoDB` metric has missing data, alarms that evaluate that metric remain in their current state." |
| [Configuring how CloudWatch alarms treat missing data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html) | "for a metric that generates data points only when an error occurs, such as `ThrottledRequests` in Amazon DynamoDB, you would want to treat missing data as `notBreaching`. The default behavior is `missing`." / Important: "Alarms that evaluate metrics in the `AWS/DynamoDB` namespace default to ignore missing data. You can override this if you choose a different option…" |
| [DynamoDB Metrics and dimensions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html) `ConsumedWriteCapacityUnits` | "`SampleCount` – represents the frequency at which the metric is emitted. Even tables with zero traffic will have the `SampleCount` emitted regularly, but the sample values will always be zero." |

판정:

- **6.5절(차단 1) 해소.** 교정 명령에서 `--treat-missing-data notBreaching` 이 빠졌고(ko 589 부근, en 616 부근), 틀린 이유 문장("트래픽이 없으면 데이터가 생기지 않을 수 있어서")이 없어졌다. 새 문단은 옵션을 지정하지 않은 이유를 6.3절의 문서 차이로 돌리고, `SampleCount` 서술을 DynamoDB 문서 범위에서 쓴다. 옵션을 빼면 API 기본값 `missing` 이 되고 DynamoDB 경보는 두 문서 모두에서 `ignore` 로 처리된다고 읽히므로 명령 자체도 어느 문서와도 충돌하지 않는다. 6.5절 출처 줄에 PutMetricAlarm 과 DynamoDB Metrics 가 있다. 다만 ko 문장의 "그 값은 항상 0" 은 표현 문제가 하나 남았다(권고 1).
- **6.3절(참고 1) 정확.** "경보 사용 설명서는 이것이 기본값이고 다른 값을 선택해 덮어쓸 수 있다고 적고, PutMetricAlarm API 레퍼런스는 … 항상 `ignore` 로 처리한다고 적습니다"는 두 원문과 일치한다. "어느 쪽이 현재 동작인지 문서로 정할 수 없으므로 … 가정하지 않는 편이 안전합니다"는 AWS 권장으로 쓰지 않은 이 자료의 판단이고 문서 범위를 넘는 단정이 아니다. 선택 기준 항목의 "문서가 드는 예: DynamoDB `ThrottledRequests`"와 "다만 `AWS/DynamoDB` 네임스페이스 경보에는 아래 첫 번째 예외가 있습니다"도 같은 페이지 서술과 맞다. 출처 줄에 PutMetricAlarm 이 더해졌다. en(507~545행) 문장도 같은 범위다.
- citations: `cw-alarm-dynamodb-default`(partial, 두 문서 차이 기록), `cw-putmetricalarm-dynamodb-ignore`, `ddb-zero-traffic-samplecount` 의 claim 이 위 원문과 일치한다.

### 4.2 권고 12건

| # | 절 | 확인 결과 | 근거 |
|---|---|---|---|
| 1 | 6.4 복합 경보 | 반영 정확. "예를 들어 하위 경보가 모두 `ALARM` 일 때만 사람을 부르도록 규칙을 짤 수 있습니다"는 원문 "For example, a composite might go into ALARM state only when all of the underlying metric alarms are in ALARM state"의 범위와 같다. 같은 문단의 EC2·Auto Scaling 불가, SNS·조사·OpsItem·인시던트 가능도 원문과 일치 | [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) |
| 2 | 6.4 월 클럭 창 | 반영 정확. 6.4절 출처 줄에 alarms-and-missing-data 가 더해졌고 Note("Alarms that use a wall clock evaluation window retrieve exactly the data points in the aligned window … and do not query additional data points from farther back")가 본문과 맞다. 지원 기간·고해상도 제외·Auto Scaling 비권장은 alarm-evaluation-window 와 일치. citation `cw-alarm-wallclock-no-lookback` 분리 확인 | [alarms-and-missing-data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html) · [Alarm evaluation window](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-evaluation-window.html) |
| 3 | 7.5 EMF | 반영 정확. "Lambda 함수 같은 임시(ephemeral) 컴퓨팅"(en "ephemeral compute such as Lambda functions")은 원문 그대로다. `cw-emf-permission` claim 도 맞춰졌다 | [Embedding metrics within logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Embedded_Metric_Format.html) |
| 4 | 12.7 5번 | 반영 정확. "CloudWatch 콘솔의 Trace Map 에서도 확인했는가(X-Ray 콘솔에서도 트레이스를 볼 수 있습니다)"는 Use a console 의 "You can use either the Amazon CloudWatch console … or the X-Ray console"와 X-Ray 콘솔 Traces 기능 서술에 맞는다. 10.5절 링크 유효 | [Use a console](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html) |
| 5 | 7.3 | 반영. 순위 표현 문장이 ko·en 모두 빠졌다 | — |
| 6 | 7.4 | 반영. "가장 자주 비어 있는 부분입니다"가 ko·en 모두 빠졌다 | — |
| 7 | 10.1 | 반영 정확. "많은 계측 시나리오는"(en "Many instrumentation scenarios")은 원문 "Many instrumentation scenarios require only configuration changes"와 같다 | [What is AWS X-Ray?](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html) |
| 8 | 12.1·13.5 HTTP API | 반영 정확. Monitoring 표 "AWS X-Ray tracing — REST API: Yes / HTTP API: No"와 일치. 12.1 API Gateway 표의 "HTTP API / X-Ray 트레이싱을 지원하지 않습니다(REST API 는 지원)" 행과 출처 줄이 ko·en 에 있고 13.5 행은 ko·en 모두 빠졌다. **M10 2.3절**(모니터링 행 "실행 로그, Amazon Data Firehose 액세스 로그, AWS X-Ray 추적 — 지원 / 미지원")과 같은 페이지·같은 서술이다. M10 12장 X-Ray 절의 "스테이지 단위 활성화 방법과 추적 통과 동작은 모듈 14의 12.1절에서 다룹니다"도 그대로 맞다 | [Choose between REST APIs and HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html) · [Trace user requests to REST APIs using X-Ray](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-xray.html) |
| 9 | 9.3 축약 | 반영 정확. 남은 서술(기본으로 감지해 호출 중단·알림, 같은 요청 체인에서 약 16번 호출되면 다음 호출 중단, 모든 고객 기본 활성·무료, DynamoDB 가 끼면 감지 못함, CloudWatch 경보·청구 경보·Cost Anomaly Detection 권장)이 원문과 맞다. 원문 "we recommend that you configure Amazon CloudWatch alarms…"에 권장 표현이 있다. **M09 6.7절**은 "감지 방식"(X-Ray 트레이싱 헤더), "감지 범위"(SQS·S3·SNS·EventBridge 사용자 지정 이벤트 버스, Lambda 끼리의 루프), "SDK 요구 사항"(최소 버전 표) 행을 모두 갖고 있어 "감지 방식, 감지 대상 서비스, 최소 SDK 버전은 모듈 9의 6.7절을 참조하세요"는 정확하다. 참조 형식("모듈 9의 6.7절")은 M10·M11·M13 의 모듈 간 참조와 같다. 9.3절 앵커는 바뀌지 않았고 9장 안 참조(ko 954, en 990)와 13.4 행 링크가 유효하다. 빠진 SAM `RecursiveLoop` 예제는 참고 4 | [Use Lambda recursive loop detection](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) |
| 10 | 11.7 MTTR | 반영 정확. 9.1절에 같은 서술과 출처가 있고 원문 "helps reduce mean time to repair (MTTR)"와 맞다. "확인하지 못한 부분" 주의는 남아 있다. 13.5 행 링크는 참고 3 | [Application Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-application-insights.html) |
| 11 | 10.6·13.4 | 반영 정확. 남은 세 행(스팬 정의, 스팬 100% 수집·최대 10,000개, `aws/spans`·시맨틱 컨벤션 자동 변환)은 Transaction Search 페이지와 일치. 13.4 행에서 "자체 로그 그룹으로 스팬 전송"과 X-Ray 문서 이력 링크가 ko·en 모두 빠졌고 남은 날짜(Application Signals GA 2024-06-10, Transaction Search GA 2024-11-21)는 CloudWatch 문서 이력 행과 일치 | [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html) · [Document history](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/DocumentHistory.html) |
| 12 | 11.3 | 반영. "이 수치는 현재도 맞습니다"가 ko·en 모두 빠졌다. "X-Ray indexes up to 50 annotations per trace" 원문 일치 | [AWS X-Ray concepts](https://docs.aws.amazon.com/xray/latest/devguide/xray-concepts.html) |

### 4.3 1차 참고 중 builder 가 반영한 것

| # | 절 | 확인 결과 |
|---|---|---|
| 2 | 12.3 Lambda 레이어 | 정확. 원문은 "choose one of these setup options"로 자동 계측 레이어와 수동 설정을 들고 레이어 쪽에 "(Recommended) AWS Lambda Layer for OpenTelemetry", 트레이스만 쓰려면 `OTEL_AWS_APPLICATION_SIGNALS_ENABLED=false`. 본문(ko·en)과 `xray-lambda-adot-layer` claim 이 맞다 |
| 3 | 10.4 🆕, 12.4 🔄 | 정확. 10.4 문장은 trace map 페이지의 X-Ray 콘솔 "coloring"(초록·빨강·노랑·보라)과 CloudWatch 콘솔 "outlining"(빨강·노랑·보라)에 맞고 13.4 행이 있다. 12.4 문장은 Java 1.x 문서 이력 첫 줄("reached end-of-support on December 31, 2025. We recommend that you migrate to the AWS SDK for Java 2.x")과 X-Ray SDK for Java 문서의 `TracingInterceptor` 서술에 맞고 13.3 행이 있다. 🔄 는 표기 설명의 "교정한 항목" 정의에 맞는다. ko·en 같은 위치 |
| 5 | citations EventBridge 2건 | `recheck_note` 에 "본문 미사용" 기록 확인 |

## 5. 새 차단 여부 점검

| 점검 | 결과 |
|---|---|
| 교재 대조 문구(R6) | 더해진 줄(ko·en)에 "교재", "슬라이드", "강사 노트", "courseware", "slide", "instructor" 가 없다 |
| 출처 누락 | 🆕·🔄 절은 모두 출처 줄이 있다(게이트 5번 통과). 새 사실 문장(6.3 PutMetricAlarm 서술, 6.5 `SampleCount`, 12.1 HTTP API)은 같은 절 출처 줄과 citations 에 근거가 있다 |
| 지원 종료 표시(L4) | `java-sdk-v1-ended` 는 12.4절(🔄 추가)·13.3절에 날짜·대체 수단·출처와 함께 남아 있다. X-Ray SDK·데몬 유지 관리 모드(2026-02-25 시작, 종료 N/A)는 지원 일정 표와 일치. 지난 날짜를 미래형으로 쓴 곳 없음(L5) |
| deprecations ↔ N장(C3) | `deprecations/M14.yaml` 변경 없음. 13.1~13.3 표도 diff 에 없다. 1차에서 확인한 1:1 대응(incorrect 10, changed 3, discouraged 2 + ended 1)이 유지된다 |
| 절 제목·앵커 | 바뀐 헤딩 없음. 새 내부 링크 `#63-누락-데이터-처리` / `#63-treating-missing-data`, 기존 `#91-…`, `#105-…`, `#121-…` 가 실제 헤딩과 맞다(게이트 2번 통과) |
| 교정 명령 ↔ 13.1 | 13.1 의 교재 명령은 `--treat-missing-data missing` 을 쓰고 13.1 표는 이 옵션을 오류로 들지 않는다. 6.5 교정 명령이 이 옵션을 빼도 13.1 서술과 충돌하지 않는다 |

## 6. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko 601~602 (6.5절 이유 문단) | "`ConsumedWriteCapacityUnits` 의 `SampleCount` 는 트래픽이 없는 테이블에서도 정기적으로 게시되고 그 값은 항상 0 입니다." | 원문: "Even tables with zero traffic will have the `SampleCount` emitted regularly, but the **sample values** will always be zero." 0 인 것은 게시되는 샘플 값이고 `SampleCount` 자체가 아니다. ko 의 "그 값"은 `SampleCount` 값이 0 이라고 읽힐 수 있다. en 630행 "its sample values are always zero" 는 원문 범위와 같다 | "…정기적으로 게시되지만 샘플 값은 항상 0 입니다." en 은 그대로 둔다 |
| 참고 | 문체 | en 1006~1008 (9.3절) | "Roughly 16 invocations in the same chain of requests, then the next invocation is stopped." | 주어·동사가 없는 조각 문장이다. ko("같은 요청 체인에서 함수가 약 16번 호출되면 다음 호출을 중단하고")와 뜻은 같다 | 영어 윤문 때 "If the function is invoked roughly 16 times in the same chain of requests, Lambda stops the next invocation." 정도로 고친다 |
| 참고 | C4(판단 보류) | ko 1833 이하 / en 1903 이하 (13.4절) | 12.1절에 새로 들어간 "HTTP API 는 X-Ray 트레이싱을 지원하지 않습니다" | 이 사실은 13.5(검증하지 못한 항목)에서 빠지고 본문에 들어왔지만 13.4(이 자료에서 더한 점)에는 행이 없다. 12.1절은 🆕 절이라 게이트 위반은 아니고, 13.4 가 모든 추가 사실을 나열해야 하는지는 규칙에 명시되어 있지 않아 판단을 보류한다 | 13.4 에 "API Gateway HTTP API 의 X-Ray 트레이싱 미지원 / 12.1절 / http-api-vs-rest" 행을 더할지 builder 가 정한다(ko·en 동시) |
| 참고 | 상호 참조 | ko 1877 / en 1947 (13.5절 MTTD·MTTI·MTBF 행) | "MTTR 만 Application Insights 문서에서 쓰이는 것을 확인했습니다([11.7절](#117-운영-지표-약어))" | 권고 10 반영으로 출처가 있는 서술은 9.1절에만 남았고 11.7절은 9.1절을 가리키는 한 줄이다. 링크는 유효하다 | 링크 대상을 [9.1절](#91-무엇을-하는가)(en `#91-what-it-does`)로 바꾸면 한 번에 닿는다 |
| 참고 | 모듈 간 | ko 967~980 / en 1002~1015 (9.3절) | SAM `RecursiveLoop` 예제 삭제 | M09 6.7절에는 "함수 구성을 바꿔 재귀 호출을 허용할 수 있습니다"만 있고 `RecursiveLoop` 속성 예제는 없다. builder 가 cross-module-notes M14-4 로 이미 올렸다 | M09 몫. 이 모듈에서 할 일 없음 |

## 7. 검증 불가·판단 보류

**검증 불가**: 없음. 대상 절의 출처 31개를 모두 읽었다.

**판단 보류**:

| 항목 | 이유 |
|---|---|
| `AWS/DynamoDB` 경보에서 `TreatMissingData` 지정이 효과가 있는지 | 경보 사용 설명서와 PutMetricAlarm 레퍼런스가 여전히 다르게 적는다(2026-12-22 재조회). 본문은 이 차이를 밝히고 단정하지 않으므로 지적 대상이 아니다. 문서가 한쪽으로 고쳐지면 6.3·6.5절을 다시 본다 |
| 13.4 에 HTTP API X-Ray 미지원 행이 필요한지(참고 2) | 위 6장 참조 |
