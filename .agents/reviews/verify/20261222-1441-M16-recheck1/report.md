# 재검증 보고서: M16·README (검증 지적 수정 1회차 뒤)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M16-NewFeatures_Summary.md`(ko·en), `pipeline/facts/citations/M16.json`, `pipeline/facts/citations/M01.json`(추가 2항목), `README.md`(숫자 3곳) |
| 범위 | 바뀐 절만. `git diff 58ae97d f60d679 -- <대상 파일>`로 바뀐 줄(M16 3.2·3.5·3.1 표·4.2·4.3·4.6·4.7·6.1·8.2·8.3·8.4·8.6·10.1, M16.json 12항목, M01.json 2항목, README 36·37·288행) |
| 기준 커밋 | 검증 기준 `58ae97d`, 수정 커밋 `f60d679`, 보고서 커밋 `2239ce0`. 검증 시점 HEAD `2239ce0`(`git log -1 --format=%h`). `f60d679..HEAD` 사이에 대상 파일 변경 없음 |
| 이전 산출물 | 1차 검증 `.agents/reviews/verify/20261222-1427-M16/report.md`(FAIL, 차단 2·권고 7·참고 6), builder 수정 `.agents/tasks/builder/20261222-1437-M16-fix1.md` |
| 다시 읽은 출처 | **21개.** tier1 20개는 `@aws-docs` MCP: `invocation-recursion`, `rest-api-execution-logging`, `runtime-support-policy`(Deprecated runtimes 절·표), 이번에 더한 출처 줄 17개 중 tier1 16개(JetBrains `setup-credentials`, Cognito App client types·feature plans·managed login, S3 block public access·WebsiteEndpoints·presigned URL, CloudWatch OTel metrics·Logs Insights·EMF·Log classes, Lambda `monitoring-logs`, DynamoDB 문서 이력·DynamoDB local·PutItem API), M01 추가 근거 2개(CloudWatch·SAM 문서 이력). tier2 1개는 `web_fetch`(ML – Specialty 자격증 페이지). 새로 더한 출처 줄은 표본으로 고르지 않고 17개 전부를 읽었다. 고치지 않은 절의 기존 출처는 1차에서 99개 전부를 읽었으므로 다시 읽지 않았다 |

## 2. 판정

**PASS (차단 0)** · 권고 1 · 참고 2

## 3. 기계 검사

`python3` 기본 경로에는 PyYAML이 없어 `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`로 실행했다.

| 명령 | 결과 |
|---|---|
| `validate.py M16-NewFeatures_Summary` | 2개 대상 통과 2 · 실패 0. 경고는 9번(`AWS SDK for Java 1.x`·`AWS SDK for Go V1` 등장 알림)뿐 |
| `validate.py M01-Intro_Summary` | 2개 대상 통과 2 · 실패 0 |
| `validate.py`(전체, 링크 검사 포함) | 34개 대상 통과 34 · 실패 0, 경고 90건 |
| `check_parity.py`(전체) | 17개 모듈 일치 17 · 불일치 0 |
| `check_consistency.py` / `--stats` | 불일치 0건. citations 948, deprecations 238(125·66·30·17), 출처 줄 ko 976 / en 976 |

기계 검사 실패는 없다.

## 4. 1차 지적별 확인

### 4.1 차단 2건: 둘 다 해소됨

| 1차 지적 | 확인 결과 |
|---|---|
| 차단 L1: 재귀 루프 감지 범위에서 EventBridge가 빠짐 | `invocation-recursion.html`을 MCP로 다시 읽었다. "Supported AWS services" 절: "Lambda currently detects recursive loops between your functions, Amazon SQS, Amazon S3, Amazon SNS, and Amazon EventBridge Custom event buses. Lambda also detects loops comprised only of Lambda Event Functions". ko 773행은 "Amazon SQS · S3 · SNS · Amazon EventBridge 사용자 지정 이벤트 버스", en 784행은 "Amazon SQS, S3, SNS, and Amazon EventBridge custom event buses"라고 쓴다. 같은 행의 다른 값(약 16회, X-Ray 추적 헤더, 활성 추적 불필요, 무료, Health Dashboard·이메일 알림, DynamoDB가 끼면 감지 못함)도 문서와 맞다. **해소** |
| 차단 R6: 잘린 교재 인용 줄이 남음 | ko 358행 `좋다"고 권장하기까지 합니다.`가 지워졌다. 이제 ko 360~361행("…여섯 모듈의 Python 예제가 이 인터페이스를 씁니다.")과 바로 다음 문단이 en 369~370행과 같은 구성이다. 4.3절 산문에 "교재는 …" 대조 문구가 남아 있지 않다. **해소** |

### 4.2 권고 7건: 모두 반영됨

| 1차 지적 | 확인 결과 |
|---|---|
| C7 4.6 끝 문장(8.6절로 둔 이유) | ko 424행 "모듈이 교재 오류·변경·비권장으로 분류하지 않은 항목이라", en 433행 "are not classified by their modules as courseware errors, changes, or discouraged items". 8.6 머리말과 이유가 같고 ko·en 뜻이 같다. **반영** |
| L7 Data tracing 출처 | 8.6 출처 줄이 `rest-api-execution-logging.html`로 바뀌었다(ko·en 같은 URL). 다시 읽은 페이지에 "we recommend that you use execution logging at the `ERROR` or `INFO` level"와 "We recommend that you don't use **Data tracing** for production APIs"가 있고 "This can result in logging sensitive data"도 있다. ko 784행·en 795행 서술과 맞는다. M16.json 항목도 같은 주소·claim·section으로 바뀌었고, `primary_record`인 M10.json에 같은 URL 기록(`execution-logging-details`)이 있다. **반영** |
| L7 절별 출처 줄 ①~⑧ | 출처 줄 17개가 더해졌고 17개를 모두 읽었다. 결과는 5장 표에 있다. 1차가 짚은 주장은 더한 출처로 모두 확인된다. **반영**(8.2절에 남은 공백은 권고 1로 따로 적음) |
| L7 M16.json 정리 | "(교재가 권한 항목이 아닌 것은 8.6절로 옮김)" 문구가 9개 항목에서 지워졌다(10번째는 `set-up-logging` 교체 항목). 중복 `id`가 0이 됐다(`cloud9-welcome`·`go-v1-welcome`·`java-v1-welcome`·`jetbrains-welcome`, 첫 항목 `cli-v1-maintenance`). 본문과 M16.json에 `set-up-logging` 참조가 남아 있지 않다. **반영** |
| L7 M01.json 두 항목 | `cloudwatch-doc-history`·`sam-doc-history`가 추가됐다(`mcp`, `rechecked_on 2026-12-22`, `confirmed`). 다시 읽은 CloudWatch 문서 이력에 "CloudWatch Application Signals is generally available"(June 10, 2024)이 있고, SAM 문서 이력에 "AWS SAM connectors now generally available"(October 6, 2022)과 "New embedded connectors syntax"(February 8, 2023)가 있다. claim과 맞는다. **반영** |
| L3 3.2 "폐기, 지원 종료 아님" | ko 179행 "Lambda 문서는 이 단계를 폐기(deprecated)라고 부르고, 폐기 런타임 표의 머리말에는 지원 종료(end of support)라고도 적습니다", en 182행이 같은 뜻이다. 다시 읽은 "Deprecated runtimes" 절 머리말은 "The following runtimes have reached end of support:"이다. 10.1 #2의 "모두 지원 종료"와도 이제 어긋나지 않는다. 표본으로 본 `python3.8` 행(폐기 2024-10-14, 생성 차단 2027-07-29, 업데이트 차단 2027-08-31)도 그대로다. **반영** |
| C7 10.1 표 7행 근거 절 | ko `[3.1](#31-aws-sdk-메이저-버전) · [6.2]`, en `[3.1](#31-aws-sdk-major-versions) and [6.2]`. 앵커 검사 통과. **반영** |

1차 참고 중 "고급 DynamoDB 명령"이 ko 305행에서 "고수준 DynamoDB 명령"으로 바뀌었다. 공지 원문 "high-level DynamoDB commands", en "High-level"과 뜻이 같다.

### 4.3 README 숫자 3곳 (C2, C5)

| 줄 | 값 | 현재 값 | 결과 |
|---|---|---|---|
| 36 | 본문 출처 인용 1,952건(로케일별 976건) | `check_consistency.py --stats`: ko 976 / en 976 | 맞음 |
| 37 | `facts/citations/*.json` 948건 | citations 948 | 맞음 |
| 288 | `citations/MNN.json` 조회한 근거 948건 | citations 948 | 맞음 |

README·M16 어디에도 옛 값(959, 946, 1,918)이 남아 있지 않다. 바뀌지 않은 README 수치도 그대로 맞다. 게이트는 34개 통과에 경고 90건(159행)이고, 콘텐츠는 43,361줄이라 "43,000줄 이상"(35행)과 맞는다. 출처 줄은 ko·en에 같은 17개씩 늘었다(959+17=976). 8.6의 1개는 교체라 수가 늘지 않았다. builder가 지침 밖 변경으로 적은 README 숫자 수정은 `check_consistency.py` 통과에 필요한 최소 수정이고 다른 문장은 바뀌지 않았다.

### 4.4 ko·en 대응과 새 차단 여부 (C3, L6)

- `check_parity.py`가 일치한다. 바뀐 문장 6곳(3.2 머리글, 4.6 끝 문장, 8.6 재귀 루프 행, 8.6 Data tracing 출처, 10.1 7행, 3.1 표 "고수준")을 ko·en에서 한 줄씩 대조했다. 숫자·서비스 이름·부정과 긍정이 같다.
- 헤딩과 번호는 바뀌지 않았다. 새 앵커 참조는 `#31-aws-sdk-메이저-버전`과 `#31-aws-sdk-major-versions` 두 개이고 게이트 2번을 통과했다.
- 바뀐 줄에 날짜 없는 시점어, 지난 날짜의 미래형, 교재 대조 문구는 없다. 4.6 끝 문장의 "교재 오류·변경·비권장으로 분류"는 8.6 머리말과 같은 분류 설명이다. 교재 문장을 인용한 것이 아니어서 R6에 해당하지 않는다(M16 대조 문서 허용 범위, run-log #46).
- 이번 수정에서 새 차단은 없다.

## 5. 더한 출처 줄 17개 대조

| 절 | 출처 | 절의 주장 | 다시 읽은 원문 | 결과 |
|---|---|---|---|---|
| 3.5 | ML – Specialty 자격증 페이지(tier2) | 제공 종료, 마지막 응시일 2026-03-31 | "before March 31, 2026, the last day of delivery for this exam" | 맞음 |
| 4.2 | JetBrains `setup-credentials` | "목적이 있는 소프트웨어를 개발하거나 실제 데이터를 다룰 때는 IAM 사용자로 인증하지 말라" | "don't use IAM users for authentication when developing purpose-built software or working with real data" | 맞음 |
| 4.7 | App client types | 암묵적 그랜트는 refresh 토큰 없음, PKCE와 호환되지 않음. 퍼블릭 클라이언트는 권한 부여 코드만 켜고 PKCE 구현 | "isn't compatible with PKCE and doesn't return refresh tokens"; "As a best security practice in public-client apps, activate only the authorization-code grant … implement … PKCE" | 맞음 |
| 6.1 | Block public access | 계정 수준 `BlockPublicAcls`가 켜져 있으면 `PUT Bucket` 실패 | "If this setting is applied to an account, then `PUT Bucket` calls fail if the request includes a public ACL" | 맞음 |
| 6.1 | Website endpoints | 웹 사이트 엔드포인트는 HTTPS·액세스 포인트 미지원, Amplify Hosting 권장 | "do not support HTTPS or access points … (Recommended) Use AWS Amplify Hosting" | 맞음 |
| 6.1 | Presigned URLs | 미리 서명된 URL 일반(SigV4, CLI·SDK 최대 7일) | SigV4 IAM 사용자 최대 7일, CLI·SDK 최대 7일 | 맞음(파라미터 목록·기본 3600초는 같은 절의 `aws s3 presign` 출처가 뒷받침) |
| 8.2 | CloudWatch OpenTelemetry Metrics | OTLP 수집, PromQL 조회, 레이블 최대 150개, 새 구현에 권장 | "OTLP for ingestion and PromQL for querying … up to 150 labels"; "You are starting new workloads and want the recommended path" | 맞음 |
| 8.2 | Logs Insights | 쿼리 언어 3가지, 필드 인덱스, 패턴, 자연어 쿼리 생성 | 세 언어, field indexes, patterns, "Query generation using natural language" | 맞음 |
| 8.2 | EMF | `logs:PutLogEvents`만 필요, `cloudwatch:PutMetricData` 불필요 | "you need the `logs:PutLogEvents` permission but you don't need … `cloudwatch:PutMetricData`" | 맞음 |
| 8.2 | Log classes | Standard, Essentials(이전 Infrequent Access), Delivery | 세 클래스와 이름 변경 모두 있음 | 맞음(삭제 보호는 이 페이지에 없음, 권고 1) |
| 8.2 | Lambda `monitoring-logs` | 로그 형식·수준(`FATAL`~`TRACE`)·로그 그룹, S3·Firehose 대상 | 고급 로깅 제어 세 항목, "configure Lambda to send logs to Amazon S3 and Firehose" | 맞음 |
| 8.3 | User pool feature plans | Lite·Essentials·Plus, 사용자 풀 단위, 앱 클라이언트별 불가, 신규 기본 Essentials, `Settings`→`Feature plans` | "You can't apply separate feature plans to app clients … default plan selection for new user pools is Essentials"; 콘솔 절차 | 맞음 |
| 8.3 | Managed login | hosted UI (classic)은 1세대, 패스키 불가, 자기 서비스 프로필 관리 미지원 | "first-generation version … passkey sign-in isn't available"; "doesn't support user self-service profile management like attribute changes and setting of MFA preference" | 맞음 |
| 8.4 | DynamoDB 문서 이력 | bulk put items 2026-11-05, ExtendDB 2026-11-18 | "DynamoDB bulk put items is now available" November 5, 2026; "ExtendDB for local development" November 18, 2026 | 맞음 |
| 8.4 | DynamoDB local | DynamoDB local 문서가 새 로컬 개발·테스트에 ExtendDB 권장 | "For new local development and testing, we recommend ExtendDB" | 맞음 |
| 8.6 | Block public access | 신규 버킷·액세스 포인트·객체는 퍼블릭 액세스 불허, 네 설정 모두 켜기 권장 | "By default, new buckets, access points, and objects don't allow public access"; "we recommend that you turn on all four settings" | 맞음 |
| 8.6 | PutItem API | 키가 아닌 속성의 빈 문자열·이진 허용, 키는 길이 0 초과, 세트는 비어 있으면 안 됨 | "Empty String and Binary attribute values are allowed … greater than zero if … key attribute … Set type attributes cannot be empty" | 맞음 |

## 6. 발견

### 6.1 차단

없음.

### 6.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L7 | `M16-NewFeatures_Summary.md:671`·672·673, `en/…:682`·683·684 | "CloudWatch Query Studio 에서 다룹니다" / "로그 그룹 **삭제 보호**도 있습니다" / "**PromQL 경보, 로그 경보, 복합 경보**" | 8.2절 출처 줄 9개 중에는 이 세 주장을 담은 페이지가 없다. 다시 읽은 `metrics-otel-overview.html`에는 Query Studio가 없고, `CloudWatch_Logs_Log_Classes.html`에는 삭제 보호가 없다(기능 표에 "deletion" 행 없음). 경보 종류를 적은 페이지는 출처 줄에 없다. 세 주장은 M14.json에 기록이 있다: `cw-otel-metric-types`(`metrics-otel-send.html`, "Query Studio 에서 PromQL 로 확인"), `cw-logs-deletion-protection`(`CloudWatchLogsConcepts.html`), `cw-alarm-types`(`CloudWatch_Alarms.html`). 그래서 L2(근거 없음)는 아니고, 1차 ④에서 남은 공백이다 | 8.2절 출처 줄에 `[Publish custom metrics with OpenTelemetry](…/metrics-otel-send.html)`, `[Amazon CloudWatch Logs concepts](…/CloudWatchLogsConcepts.html)`, `[Using Amazon CloudWatch alarms](…/CloudWatch_Alarms.html)`를 ko·en 같은 URL로 더한다(제목은 M14 본문 출처 줄의 제목을 따른다). 그러면 README 출처 수치도 함께 바뀐다. PASS이므로 자율 진행 방침에 따라 "남은 권고"로 기록만 해도 된다 |

### 6.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | 판단 보류 (L3) | `M16-NewFeatures_Summary.md:963`, `en/…:975` | "프로덕션에 Data tracing 켜기 \| 민감한 데이터가 로깅됩니다. **문제 해결 중에만 임시로**" | 다시 읽은 [Execution logging for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-execution-logging.html)는 "This can result in logging sensitive data", "We recommend that you don't use Data tracing for production APIs"라고만 적는다. "문제 해결 중에만 임시로"라는 사용 지침은 없다. 10.2는 이번 수정에서 바뀌지 않은 표이고 1차 검증도 지적하지 않았다. 체크리스트식 요약이라 과장이라고 단정하지 않았다 | 다음에 M16을 고칠 때 "프로덕션 API 에는 쓰지 않습니다"처럼 문서 범위로 줄이는 것을 검토한다 |
| 참고 | — | `M16-NewFeatures_Summary.md` 3.5 | ML – Specialty 마지막 응시일 2026-03-31 | tier2 페이지 문구는 "You can still recertify … on or before March 31, 2026"로 현재형이 남아 있다. 본문은 "제공 종료. 마지막 응시일"로 과거 기준으로 썼다 | 본문은 맞다. 고치지 않는다 |

1차 참고 중 처리되지 않은 항목은 이번 범위 밖이라 다시 판정하지 않았다. 모듈 제목 "교재 이후 신규 기능"(run-log #46), 내비게이션 🆕 표기 정책, Lambda 코드 저장 위치 암호화 문장이 여기에 해당한다. 문체 잔존(5단계)은 M16 윤문 전이라 건너뛰었다.

## 7. 검증 불가, 판단 보류

| 구분 | 항목 |
|---|---|
| 검증 불가 | 없음. 다시 읽기로 한 21개 출처를 모두 읽었다 |
| 판단 보류 | 10.2 Data tracing "문제 해결 중에만 임시로"(참고 1행) |
