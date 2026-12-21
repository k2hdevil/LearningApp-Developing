# M03 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M03 `M03-Environment_Summary.md` (ko `webapp/public/content/`, en `webapp/public/content/en/`) |
| 대장 | `pipeline/facts/citations/M03.json`(50건, unverified 6건), `pipeline/facts/deprecations/M03.yaml`(18건) |
| 범위 | `전체` (ko·en 전체, 절차 1~4. 5 문체 잔존은 윤문 전이라 생략) |
| 기준 커밋 | `c43b973` (내용 커밋 `0070833`, 비교 기준 `ff1360f..0070833`) |
| builder 보고서 | `.agents/tasks/builder/20261222-0356-M03-revalidation.md` (읽었고, "고침"은 직접 다시 확인함) |
| 다시 읽은 출처 | 본문 고유 URL **52개 전부**(tier1 46개는 AWS Docs MCP, tier2 블로그 3개는 `web_fetch`, 링크 표 3개와 `aws.amazon.com/cli/`는 curl). 근거 기록에만 있는 `service_code_examples.html` 1개(curl). 교재 옛 URL 10개(curl, 404·301·302 확인). 판정 보강용 추가 조회 4개(.NET V3 지원 종료 공지 블로그, `net-dg-v37.html`, `revision-history.html`, `net-dg-supported-platforms.html`) |
| 검증 불가 | 없음 |

모듈 범위(content-relevance-review 1단계): 학습 목표는 "AWS 서비스에 프로그래밍 방식으로 액세스하는 방법 설명"과 "AWS SDK 안의 프로그래밍 패턴 나열"입니다. REST API·서명·HTTP 구조, SDK(언어별 지원 상태·수명 주기·API 수준), AWS CLI(설치 위치·버전·명령 구조·자격 증명), SDK 패턴(동기/비동기, waiter, 예외, 재시도, 관찰 가능성), IDE와 개발 환경 설정이 범위 안입니다.

## 2. 판정

**FAIL (차단 2)** · 권고 8 · 참고 7

## 3. 기계 검사 결과

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M03-Environment_Summary` | ko·en 모두 **통과**. 경고 9번(지원 종료 항목 등장) 로케일당 8건: AWS SDK for JavaScript v2, AWS SDK for Java 1.x(4건), AWS SDK for Go V1, AWS SDK for .NET 3.x, AWS Cloud9 |
| `python3 pipeline/check_parity.py M03-Environment_Summary` | **일치** (1개 모듈, 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 8건. M03 해당: M16(ko·en) 2.1 표 M03 문서 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5). 나머지는 M04 행과 README 수치. 지시에 따라 M16 재집계 때 맞출 `참고`로 둡니다 |

기계 검사 실패는 없습니다. 경고 9번 8건은 위치를 모두 열어 L4로 확인했습니다(6장).

## 4. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 차단 | C3 | ko·en 987, 989, 991 (8.1 표) | "Java 예외 클래스명과 인용 링크", "Java waiter 예제 코드 / 지원 종료된 1.x 문법이고 괄호가 하나 빠짐", "AWS 소유가 아닌 도메인 인용 / `boto3.readthedocs.org`" | `deprecations/M03.yaml`의 `incorrect`는 5건(`cli-subcommand-labeling`, `status-code-in-request-header`, `sdk-language-list-mismatch`, `courseware-broken-doc-urls`, `dotnet-createtable-example-var`)인데 8.1 표는 8행. 세 행에 대응하는 `incorrect` 항목이 없음. 앞의 두 행은 `java-sdk-v1`(`ended`, 8.3 행)의 detail에, 셋째 행은 `courseware-broken-doc-urls`(8.1 "끊어진 문서 링크" 행)의 detail에 섞여 있음. builder 보고서의 "N.1·N.2의 모든 행이 deprecations와 대응하도록 맞춤"은 성립하지 않음 | 둘 중 하나로 맞춥니다. (가) 세 행을 각각 `incorrect` 항목으로 등재(예: `java-exception-link-mismatch`, `java-waiter-example-syntax`, `boto3-quickstart-non-aws-domain`). (나) 행을 줄여 기존 항목에 합침: Java 두 행은 8.3 Java 1.x 행의 "대체" 열이나 본문 5.5·5.6에만 두고, `boto3.readthedocs.org` 행은 "끊어진 문서 링크" 행에 합침. 어느 쪽이든 M03 `incorrect` 건수가 바뀌면 M16 2.1 표는 재집계 때 맞춥니다 |
| 차단 | C3 | ko·en 998, 1001 (8.2 표) | "자격 증명 제공 방식 / IAM 사용자를 사용하는 것이 좋다", "문서 경로 이전 / Boto3·DynamoDB 오류 처리·.NET 저수준 테이블 작업의 옛 경로" | `changed`는 3건(`sdk-metrics-owner`, `sigv4-replay-window`, `cli-v2-api-versions`)인데 8.2 표는 5행. "자격 증명 제공 방식"은 `iam-user-long-term-access-keys`(`discouraged`, 8.3 마지막 행과 중복), "문서 경로 이전"은 `courseware-broken-doc-urls`(`incorrect`) detail의 리디렉션 문장에만 대응 | "자격 증명 제공 방식" 행은 8.3 "IAM 사용자 장기 액세스 키" 행과 같은 사실이므로 8.2에서 빼고 8.3 행에 권장 순서를 합치거나, `changed` 항목을 따로 등재합니다. "문서 경로 이전" 행은 8.1 "끊어진 문서 링크" 행에 합치거나 `changed` 항목(예: `courseware-doc-redirects`)을 등재합니다 |
| 권고 | L4·L7 | ko·en 217, 1010 / `deprecations/M03.yaml:56` (`dotnet-sdk-v3`) | "AWS SDK for .NET 3.x도 위 표에서 지원 종료로 분류되지만 종료일은 표에서 확인하지 못했습니다" / 8.3 ".NET 3.x **지원 종료**" (날짜 없음) | V3 개발자 안내서 배너(https://docs.aws.amazon.com/sdk-for-net/v3/developer-guide/net-dg-v37.html)가 링크하는 공지 https://aws.amazon.com/blogs/developer/aws-sdk-for-net-v3-end-of-support-announcement/ : "entered maintenance mode on March 1, 2026 … reached end-of-support as of June 1, 2026". 수명 주기 표의 `6/01/2026`(General Availability Date 열)은 이 지원 종료일과 같은 값임 | content-rules 3-1("날짜(문서에 있으면)")에 따라 3.2 문장과 8.3 행에 "2026년 6월 1일 지원 종료"를 넣고 출처 줄에 위 블로그(tier2, `web_fetch`)를 더합니다. citations에 근거 항목을 추가하고 `dotnet-sdk-v3` detail에도 날짜를 넣습니다. 표 열 값은 해석하지 않고 공지 날짜만 인용하면 됩니다 |
| 권고 | L6 | en 217 | "The table also classifies AWS SDK for .NET 3.x as end-of-support, but it does not give an end date." | ko 217은 "종료일은 표에서 확인하지 못했습니다"(확인 못 함). en은 "표에 종료일이 없다"고 단정. 표에는 `6/01/2026`이라는 값이 있음(열 이름만 GA Date) | 위 권고대로 날짜를 넣으면 해소됩니다. 날짜를 넣지 않는다면 en을 ko와 같은 뜻("we could not confirm the end date from the table")으로 맞춥니다. 숫자·긍부정이 뒤집힌 것은 아니어서 차단으로 올리지 않았습니다 |
| 권고 | L2 | ko·en 162 (2.5절) | "관리 콘솔과 AWS CLI는 모두 SDK를 기준으로 만들어졌습니다." | 본 절 출처(cli-configure-retries.html, Boto3 error-handling.html) 어디에도 없는 서술. builder도 `unverified[cli-botocore-and-console-sdk-based]`와 8.5에 올림. 그러나 본문 문장은 단정형이고 끝에 8.5 링크만 붙어 있음 | 2.4절처럼 본문에서 확인하지 못했다고 밝힙니다. 예: "관리 콘솔과 AWS CLI가 SDK를 기준으로 만들어졌다는 서술은 AWS 공식 문서로 확인하지 못했습니다([8.5절])." (교재 대조 문구는 쓰지 않습니다) |
| 권고 | L3 | ko·en 338 (3.7절) | "이 모듈의 waiter 예제(5.4절)와 자격 증명 설정(7.2절)이 쓰는 기능이 v4 Developer Preview에는 아직 없습니다." | https://docs.aws.amazon.com/sdk-for-python/v4/guide/choosing-sdk.html Key differences: v4는 환경 변수, 공유 config·credentials 파일, process, static 자격 증명을 지원하고 선택 패키지로 컨테이너·인스턴스 메타데이터·assume role·web identity도 지원. 지원하지 않는 것은 IAM Identity Center와 콘솔 로그인 자격 증명뿐 | 범위를 좁힙니다. 예: "5.4절의 waiter와 7.2절의 콘솔 자격 증명(`aws login`)·IAM Identity Center 자격 증명은 v4 Developer Preview에서 아직 지원하지 않습니다." |
| 권고 | L3 | ko·en 636 (5.3절) | "현재 .NET SDK(v4) 코드 예제는 같은 폴링 패턴을 비동기 메서드…로 구현합니다. 위 예제는 동기 호출 형태입니다." | https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-supported-platforms.html : .NET 8 이상 빌드와 .NET Standard 2.0 빌드는 "support only asynchronous calling patterns", 동기 호출은 .NET Framework 4.7.2 빌드만 지원 | 동기 예제가 어디서 동작하는지 한 문장 더합니다. 예: "AWS SDK for .NET v4에서 동기 메서드는 .NET Framework 4.7.2 빌드에만 있고, .NET 8 이상·.NET Standard 2.0 빌드는 비동기 메서드만 제공합니다." 출처 줄과 citations에 위 페이지를 더합니다. 8.1 ".NET 예제 코드" 행의 "교정했습니다"가 모든 대상에서 컴파일된다고 읽히지 않게 됩니다 |
| 권고 | R3 | ko·en 369~370 (4.2 표) | "수명 주기 단계 / 유지 관리 모드(Maintenance). AWS 공지 기준으로 2026년 7월 15일부터" 바로 다음 행 "유지 관리 모드 진입 / 2026년 7월 15일" | 같은 날짜를 연속 두 행이 반복 | 둘째 행을 지우거나, 첫 행을 "유지 관리 모드(Maintenance, AWS 공지 기준)"로 줄이고 날짜는 둘째 행에만 둡니다(1행 감소) |
| 권고 | C3(모듈 간) | `deprecations/M03.yaml:94` `aws-cloud9`(`discouraged`) ↔ `deprecations/M04.yaml:19` `aws-cloud9-new-customers`(`ended`) | 같은 사실("신규 고객에게 더 이상 제공되지 않음, 기존 고객은 계속 사용")을 두 모듈이 다른 상태로 등재 | https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html : "no longer available to new customers. Existing customers … can continue to use the service as normal." 게이트 9번이 M03 본문의 Cloud9를 `ended`로 경고하는 이유가 M04 항목임 | 두 모듈의 상태를 하나로 맞춥니다. 기존 고객이 계속 쓸 수 있으므로 `discouraged`(M03)가 문서에 더 가깝다고 보지만 정할 근거 규칙이 없어 사용자·builder 판단으로 넘깁니다. `.agents/tasks/cross-module-notes.md`에 이 행은 **없습니다**(지시에 따라 추가하지 않음) |
| 권고 | L7 | `citations/M03.json` `sdk-version-lifecycle` claim | "이 문서에 등재된 공식 SDK 언어는 C++, Go, Java, JavaScript, Kotlin, .NET, PHP, Python, Ruby, Rust, Swift 이다." | 같은 claim 앞부분과 본문 3.2 표, `sdk-language-list-mismatch` replacement는 SDK for SAP ABAP을 포함. 수명 주기 표에도 SAP ABAP 1.x GA 행이 있음 | claim의 언어 목록에 SAP ABAP을 더합니다 |
| 참고 | R1 | ko·en 324~340 (3.7절) | "AWS SDK for Python v4 (Developer Preview) 🆕" | choosing-sdk.html, doc-history.html 두 문서를 다시 읽어 본문 서술(개발·테스트 전용, 최초 릴리스 2026-08-26, Developer Preview 릴리스 2026-11-16, 비교표 7행)이 모두 맞음을 확인. 범위: 3장(언어별 SDK 선택)과 3.3(Phase 0 Developer Preview)에 직접 닿고, 5.4·7.2와의 차이를 짚어 학습 목표 안에 있음 | **유지 권장**(사용자 판단 표 참조). 위 L3 권고만 반영하면 됩니다. 표를 더 줄이려면 "릴리스 단계·프로덕션 사용" 두 행은 첫 문단과 겹치므로 뺄 수 있습니다(2행) |
| 참고 | L5 | ko·en 211, 369, 380, 1012 | "1.x는 2026년 7월 15일 유지 관리 모드에 진입", "다만 AWS SDK 및 도구 수명 주기 표(2026년 12월 22일 조회)에는 v1이 아직 Maintenance Announcement 단계로 적혀 있어…" | 공지(web_fetch)는 "will enter maintenance mode on July 15, 2026 and reach end-of-support on July 15, 2027". 수명 주기 표(search_table)는 2026-12-22에도 AWS CLI 1.x "Maintenance Announcement" | 시제 처리 적절합니다. 지난 날짜(진입)는 과거형, 미래 날짜(지원 종료)는 "예정"이고, 두 공식 출처의 차이를 숨기지 않고 조회일과 함께 밝혔습니다. 고칠 것 없음 |
| 참고 | L3 판단 보류 | ko·en 812, 1049 | "공식 문서가 안내하는 AWS IDE 도구 키트는 JetBrains, VS Code, Visual Studio용 세 가지입니다", 8.5 "…세 가지뿐이지만" (en "lists only") | downloads.html 원문: "In addition to the AWS Toolkit for JetBrains, AWS also offers IDE Toolkits for VS Code and Visual Studio." "세 가지"는 이 페이지 기준으로 맞지만 "뿐/only"는 원문보다 강함 | 8.5의 "뿐"(en "only")을 빼고 "이 페이지가 안내하는 것은 …세 가지이고"로 쓰면 원문 범위와 같아집니다. 사실이 틀린 것은 아니어서 판단 보류로 둡니다 |
| 참고 | L7 | ko·en 654 (5.4절 코드) | `table.meta.client.get_waiter('table_exists').wait(TableName='Notes')` | 출처 줄의 Boto3 DynamoDB 안내서(https://docs.aws.amazon.com/boto3/latest/guide/dynamodb.html) 예제는 `table.wait_until_exists()`를 씀. 본문 호출은 페이지에 없음 | 교재 예제라 그대로 둘 수 있습니다. 출처와 맞추려면 코드 주석에 "Boto3 안내서 예제는 `table.wait_until_exists()`를 씁니다" 한 줄을 더합니다 |
| 참고 | 표 구조 | ko·en 211 | 3.2 표 "지원 종료된 메이저 버전" 열에 "🔄 1.x는 2026년 7월 15일 유지 관리 모드에 진입" | AWS CLI 1.x는 지원 종료가 아니라 유지 관리 단계(공지) / Maintenance Announcement(표) | 열 이름과 셀 내용이 어긋납니다. 셀 문구가 상태를 정확히 말하므로 오독 위험은 낮습니다. 고치려면 열 이름을 "지원 종료·유지 관리 중인 메이저 버전"으로 바꿉니다 |
| 참고 | R2 | ko·en 66, 468~469 | 🆕 SigV4a 한 줄, 🆕 `AKIA`/`ASIA` 접두사 2행 표 | M04가 같은 내용을 더 자세히 다룸(M04 1051 "SigV4a — 비대칭 서명" H4, 128·754 접두사) | M03 쪽은 짧은 요약이라 유지해도 됩니다. 줄이려면 M04 해당 절로 상호 참조 한 줄을 더합니다 |
| 참고 | C2 | `check_consistency.py` | M16 2.1 표 M03 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5), README 근거·출처 수치 | `pipeline/facts/deprecations/M03.yaml` | M16 재집계 때 맞춥니다. 위 차단 2건을 고치면 M03 건수가 다시 바뀝니다 |

## 5. 사실 대조 요약 (L1·L4·L5)

builder가 고친 partial 7건, time_sensitive 3건(+신규 1건)을 모두 문서로 다시 확인했습니다.

| 항목 | 본문 | 문서(2026-12-22 조회) | 판정 |
|---|---|---|---|
| SigV4 정의·SigV4a 자동 전환 (2.2) | "AWS API 요청에 인증 정보를 추가하는 AWS 서명 프로토콜", "다중 리전 서명이 필요한 기능을 호출하면 … 자동으로 SigV4a로" | reference_sigv.html 같은 문장. 5분 기준·보안 토큰·Authorization 헤더/쿼리 문자열도 일치 | 일치 |
| CLI 재시도 (2.5, 5.7) | standard 총 3회·최대 20초, legacy 총 5회·DynamoDB 10회, adaptive 실험적, 로그 모듈 이름 | cli-configure-retries.html 일치. "Boto3's retry methodology and logging" | 일치 |
| 프로그래밍 방식 액세스 (7.2) | 첫 행만 "권장", 둘째·셋째 행은 "단기 자격 증명. 문서는 가능하면 단기 액세스 키 권장" | security-creds-programmatic-access.html 표 첫 행만 "(Recommended)", 첫 문단 "We recommend using short-term access keys when possible" | 일치 |
| Lambda Node.js (4.5, 8.3) | nodejs26.x 2029-04-30, nodejs24.x 2028-04-30, nodejs22.x 2027-05-30 예정. nodejs20.x 2026-04-30, nodejs18.x 2025-09-01 지원 중단. nodejs12.x 2023-03-31 중단·생성 차단, 2023-04-30 업데이트 차단 | lambda-runtimes.html Supported runtimes, runtime-support-policy.html Deprecated runtimes 모두 일치. nodejs18.x·20.x 생성 차단 2027-07-29는 본문에 쓰지 않았고, 본문 "일정 기간이 지나면 차단"은 정책 표("At least 30/60 days after deprecation")와 맞음 | 일치 |
| IDE 도구 키트 (6.2) | JetBrains, VS Code, Visual Studio 세 가지 | downloads.html 일치(위 판단 보류 참조) | 일치 |
| MCP (6.5) | Anthropic이 도입한 오픈 프로토콜, 세 프리미티브, 다섯 이점 | what-is-the-model-context-protocol-mcp.html 일치 | 일치 |
| Java 지표 (5.8) | 기본 비활성, CloudWatchMetricPublisher=장시간 실행, Lambda=EmfMetricLoggingPublisher, LoggingMetricPublisher | metrics.html·metric-pub-impl-cwmp.html 일치 | 일치 |
| SDK 수명 주기 표 (3.2) | 표 전체 행 | version-support-matrix.html 30행 전체 대조 일치(SAP ABAP 1.x GA 6/30/2023, .NET 4.x GA 4/28/2025, CLI 2.x GA 2/10/2020) | 일치 |
| CLI v1 (3.2, 4.2, 8.3) | 2026-07-15 진입(과거형), 2027-07-15 지원 종료 예정, upgrade debug mode(1.44.0)·Migration Tool | 공지 일치 | 일치 |
| Q Developer (6.4) | 2027-04-30 지원 중단(미래형), Kiro 안내, IDE 기능 표 | q-developer-ide-end-of-support.html, q-in-IDE.html 일치 | 일치 |
| 지원 종료일 | Java 1.x 2025-12-31, JavaScript v2 2025-09-08, Go V1 2025-07-31 | Java v1 안내서 배너 "reached end-of-support on December 31, 2025". JS v2·Go V1 공지 블로그 "reach end-of-support on September 8, 2025 / July 31, 2025". 두 안내서 배너 "has reached end-of-support" | 일치 |
| .NET 3.x 지원 종료일 | 날짜 없음 | 공지 블로그 2026-06-01(권고 1) | 날짜 누락 |
| Python v4 (3.7) | 비교표 7행, 날짜 2건 | choosing-sdk.html·doc-history.html 일치. 자격 증명 연결 문장만 범위가 넓음(권고) | 표 일치 |
| `api_versions` (3.6, 8.2) | CLI v2 미지원, 최신 API 호출 | cliv2-migration-changes.html 해당 절 일치 | 일치 |
| 링크 확인 7건 | 404 2건, 301·302 뒤 200 | curl: AWSSdkDocsNET/V3 404, pt_br/cli 404, http CLI reference 301→200, boto3.readthedocs 302→200, ErrorHandling 301(2회)→200, boto3.amazonaws.com 301→200, LowLevelDotNet 301→200, sdk.amazonaws.com/java 301→200, AWSJavaSDK javadoc 200 | 일치 |

그 밖에 다시 읽은 페이지(S3 CreateBucket 예제, DynamoDB 저수준 API·오류 처리, CreateTable API, Lambda S3 알림, Boto3 Resources·Configuration·Error handling·DynamoDB·Quickstart, CLI 명령 구조·인증·구성 파일, Java 예외·waiter 2건, CreateTable .NET 예제, Cloud9, JetBrains·VS Code 도구 키트, Kiro 백서, Agentic AI Lens, SDK 유지 관리 정책)의 본문 서술은 모두 원문과 맞았습니다.

## 6. 지원 종료 표시 점검 (L4, 게이트 9번 단서)

| 항목 | 본문 위치 | 표시 | 판정 |
|---|---|---|---|
| AWS SDK for Java 1.x | 3.2 표·문장(201, 217), 5.5 문장·표 열 제목 "v1 (지원 종료)"(664, 691), 5.6 문장(720), 8.3 | 지원 종료일, 대체(2.x), 출처. v1 코드는 "v1 (지원 종료)" 열 안에만 있고 예제 코드 블록은 2.x | 적절 |
| AWS SDK for JavaScript v2 | 3.2(202, 217), 8.3 | 날짜, 대체(v3), 출처 2건 | 적절 |
| AWS SDK for Go V1 | 3.2(200, 217), 8.3 | 날짜, 대체(V2), 출처 2건 | 적절 |
| AWS SDK for .NET 3.x | 3.2(204, 217), 8.3 | 지원 종료·대체(4.x) 표시. 날짜 없음 | 날짜만 보강(권고) |
| Lambda `nodejs12.x` | 4.5 문단·표(526, 542), 8.3 | 중단일·차단일, 대체 런타임, 예제는 `nodejs24.x` | 적절 |
| AWS Cloud9 (M03은 `discouraged`) | 6.3(840~852), 8.3 | 신규 고객 제공 중단, 기존 고객 계속 사용, 대체 | 적절. 상태 분류만 M04와 다름(권고) |

수명 주기 표의 `.NET 3.x`·`PowerShell 4.x` 날짜 열(`6/01/2026`) 처리에 대한 의견: builder가 열 값을 해석하지 않은 판단은 맞습니다. 열 이름이 General Availability Date라 그 값을 "지원 종료일"로 쓰면 근거가 표가 아니라 추론이 됩니다. 다만 .NET은 V3 안내서 배너가 링크하는 공식 공지가 2026-06-01 지원 종료를 명시하므로, 표가 아니라 공지를 근거로 날짜를 쓰면 됩니다(권고 1). PowerShell 4.x는 본문이 "지원 종료된 메이저 버전" 열에 이름만 두고 날짜를 쓰지 않으므로 지금 처리로 충분합니다.

## 7. 불필요한 내용 탐지 (R1~R8)

- 줄 수: ko·en 각 1,053줄(파일 끝 빈 줄 포함 1,054). 권고·참고 제안을 모두 받아들이면 약 1~3줄 줄고, 권고 3건(L2·L3·L3)은 각각 문장 하나를 고치거나 더해 순증감은 0~+2줄입니다.
- R6(본문 교재 대조 문구): 8장 밖에서 "교재", "슬라이드", "강사 노트", "책에는"을 찾지 못했습니다(ko·en 모두). 표기 설명의 "강의에서 다루지 않은 내용", "강의 당시와 달라져"는 표기 설명 블록이라 대상 밖입니다.
- R5·날짜 없는 시점어: 본문의 "최신"은 문서 원문 표현(newer service features, latest version of the service APIs, latest models)이나 "최신 테이블 정보"처럼 시점과 무관한 뜻뿐입니다. "이제", "최근", "새로운"은 없습니다.
- R4: 🆕·🔄 절마다 출처가 있고 citations와 대응합니다. 근거 없는 확장은 찾지 못했습니다(2.5의 단정은 L2로 보고).
- R2: 다른 모듈과 겹치는 🆕 추가분(SigV4a, 접두사)은 M03 쪽이 짧은 요약이라 참고로만 적었습니다. Cloud9·자격 증명 설정은 M03·M04 덱 모두에 있는 교재 내용이라 보고하지 않았습니다.
- 3.7(Python v4)의 범위 판단은 4장 참고 행과 9장에 있습니다.

## 8. 일관성 (C1~C8)

| 코드 | 결과 |
|---|---|
| C1 | `check_parity.py` 일치. 숫자 대조 스크립트로 같은 줄 번호의 수치를 비교해 차이 없음(영어 "five"·"one" 같은 단어 표기만 다름). 문장 수준 차이는 3.2 .NET 문장 1건(권고 L6) |
| C2 | M16·README 불일치(참고, M16 재집계 때) |
| C3 | 8.1 8행 ↔ `incorrect` 5건, 8.2 5행 ↔ `changed` 3건(차단 2). 8.3 10행 ↔ `ended` 5 + `discouraged` 5 일치. Cloud9 상태가 M04와 다름(권고) |
| C4 | M16 서술은 이번 범위에서 보지 않음(M16 재집계 때) |
| C5 | 본문 표기 설명 검증일 2026-12-22(ko·en), citations `verified_on` 2026-12-22, `rechecked_on` 50건 모두 2026-12-22, deprecations `verified_on` 2026-12-22. 서로 일치. README 검증일은 M16 재집계 때(참고) |
| C6 | `navigationTree.js` `M03-Environment_Summary` title ko "모듈 3: AWS에서 개발 시작하기", en "Module 3: Getting Started with Development on AWS" = 각 H1 = README 49행. 일치 |
| C7 | 본문의 절 참조(4.2, 3.4, 3.7, 5.3, 5.4, 6.2, 7.2, 8.2, 8.3, 8.5)가 모두 가리키는 내용을 담고 있음 |
| C8 | 문서 안에서 같은 사실을 다르게 쓴 곳 없음(CLI v1 날짜, Lambda 날짜, 재시도 기본값, 대체 런타임 목록 모두 일치) |

## 9. 사용자 판단이 필요한 것

| 주제 | verifier 의견 |
|---|---|
| 3.7절(AWS SDK for Python v4 Developer Preview)을 M03에 둘지 | **유지 권장.** 3장 SDK 선택과 3.3 Phase 0에 직접 닿고, 이 모듈 예제(5.4 waiter, 7.2 자격 증명)가 v4에서 아직 안 되는 점을 알려 주므로 학습 목표 안입니다. 분량은 H3 1개·표 7행입니다. GA 전이라 `time_sensitive`로 기록된 점도 맞습니다 |
| Cloud9 상태 분류(M03 `discouraged` / M04 `ended`) | 한쪽으로 맞춰야 M16 집계와 게이트 9번 경고가 일관됩니다. 문서는 "기존 고객은 계속 사용"이므로 `discouraged` 쪽이 가깝다고 봅니다. M03·M04 어느 builder가 맞출지 정해 주세요(cross-module-notes에 행 없음) |
| 차단 2건의 해소 방식 | (가) 항목 5건 신규 등재 또는 (나) 행 병합. (나)가 표가 짧아지고 같은 사실의 중복(8.2 자격 증명 ↔ 8.3 IAM 장기 키)도 없어집니다. builder가 고르되 결과 건수를 보고서에 적게 해 주세요 |

## 10. 검증 불가 / 판단 보류

| 구분 | 항목 |
|---|---|
| 검증 불가 | 없음. 본문 출처 52개를 모두 읽었습니다 |
| 판단 보류 | 6.2·8.5 "세 가지(뿐)"의 강도(4장 참고 행). 사실이 틀리지 않아 등급을 올리지 않았습니다 |
