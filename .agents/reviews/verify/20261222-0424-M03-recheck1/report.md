# M03 재검증 보고서: 수정 1차 뒤 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M03 `M03-Environment_Summary.md` (ko `webapp/public/content/`, en `webapp/public/content/en/`), `pipeline/facts/citations/M03.json`(53건, unverified 6건), `pipeline/facts/deprecations/M03.yaml`(18건) |
| 범위 | `바뀐 절만`. `git diff 0070833..f256432`에 나온 2.5, 3.2, 3.7, 4.2, 5.3, 8.1~8.3, 8.5와 그 절이 인용한 출처. 8장은 행을 합치고 옮겼으므로 8.1~8.3 표 전체를 다시 봤습니다 |
| 기준 커밋 | `f256432`(M03 수정 1차 내용). `git log -1` 기준 HEAD는 `339d765`(M04 수정 커밋)이고, `f256432..HEAD` 사이에 M03 파일 변경은 없습니다 |
| 이전 보고서 | `.agents/reviews/verify/20261222-0410-M03/report.md` (FAIL, 차단 2·권고 8·참고 7) |
| builder 보고서 | `.agents/tasks/builder/20261222-0420-M03-fix-round1.md` (처리표는 믿지 않고 항목마다 diff와 문서로 다시 확인했습니다) |
| 다시 읽은 출처 | **17개.** tier1 MCP 12개: `net-dg-supported-platforms.html`, `choosing-sdk.html`(Python v4), `cli/v1/.../cli-chap-welcome.html`, `cli-chap-authentication.html`, `version-support-matrix.html`(search_table, .NET 행), `handling-exceptions.html`, `migration-waiters.html`, `security-creds-programmatic-access.html`, `cli-configure-retries.html`, `boto3/.../error-handling.html`, `reference_sigv.html`, `example_dynamodb_CreateTable_section.html`(표 없음 확인). tier2 `web_fetch` 1개: .NET V3 지원 종료 공지 블로그. curl로 교재 옛 URL 6개의 리디렉션·404 확인. 나머지 출처 링크는 `validate.py` 링크 검사(200)로 확인 |
| 범위에서 다시 읽지 않은 출처 | 8.2·8.3에서 **글자가 바뀌지 않은 행**의 출처(`metrics.html`, `cliv2-migration-changes.html`, `runtime-support-policy.html`, CLI v1 공지, `cloud9 welcome.html`, Boto3 Resources, Q Developer 지원 종료, JS v2·Go V1 공지와 안내서). 같은 날(2026-12-22) 이전 verifier가 내용을 모두 대조했고 이번 diff에서 해당 문장이 바뀌지 않았습니다. 링크는 게이트에서 200 |
| 검증 불가 | 없음 |

## 2. 판정

**PASS (차단 0)** · 권고 3 · 참고 3

## 3. 기계 검사 결과

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M03-Environment_Summary` | ko·en 모두 **통과**(링크 포함). 경고 9번(지원 종료 항목 등장) 로케일당 7건: AWS SDK for JavaScript v2, AWS SDK for Java 1.x(4건), AWS SDK for Go V1, AWS SDK for .NET 3.x. 이전 8건에서 AWS Cloud9가 빠졌습니다(M04가 `339d765`에서 `aws-cloud9-new-customers`를 `discouraged`로 바꿈) |
| `python3 pipeline/check_parity.py M03-Environment_Summary` | **일치** (1개 모듈, 불일치 0). ko·en 모두 1,048줄 |
| `python3 pipeline/check_consistency.py` | 불일치 10건. M03 해당: M16(ko·en) 2.1 표 M03 문서 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5). 나머지는 M02·M04 행과 README 수치. 지시에 따라 M16 재집계 때 맞출 `참고`입니다 |

## 4. 이전 지적 처리 확인

| # | 이전 등급·코드 | 지적 | 결과 | 확인 내용 |
|---|---|---|---|---|
| 1 | 차단 C3 | 8.1 표 8행 ↔ `incorrect` 5건 | **해소** | 8.1은 5행(상태 코드의 위치, CLI 명령 구조, SDK 지원 언어 목록, .NET 예제 코드, 끊어지거나 옮겨진 문서 링크) = `status-code-in-request-header`, `cli-subcommand-labeling`, `sdk-language-list-mismatch`, `dotnet-createtable-example-var`, `courseware-broken-doc-urls`. 양방향 1:1. Java 예외·waiter 내용은 `java-sdk-v1` detail에 원래 있었고 8.3 Java 1.x 행 "대체" 열로 옮겨 대응이 맞습니다. `boto3.readthedocs.org`·옛 경로 리디렉션은 `courseware-broken-doc-urls` detail에 있습니다 |
| 2 | 차단 C3 | 8.2 표 5행 ↔ `changed` 3건 | **해소** | 8.2는 3행(재전송 공격 방어 기준, Java SDK 지표 활성화, `api_versions`) = `sigv4-replay-window`, `sdk-metrics-owner`, `cli-v2-api-versions`. 8.3 10행 = `ended` 5 + `discouraged` 5. 합계 18행 = 18건. "자격 증명 제공 방식"은 8.3 IAM 장기 키 행(`iam-user-long-term-access-keys`, detail에 교재 문구와 권장 순서가 이미 있음)으로, "문서 경로 이전"은 8.1 링크 행으로 합쳐졌습니다 |
| 3 | 권고 L4·L7 | .NET 3.x 지원 종료일 누락 | **해소** | 공지 블로그(web_fetch): "AWS SDK for .NET V3 has now reached end-of-support as of June 1, 2026". 3.2 문장·8.3 행·`dotnet-sdk-v3` detail·evidence·citations `dotnet-sdk-v3-eos-date` 모두 2026-06-01. 수명 주기 표(search_table)는 .NET 1.x·2.x·3.x End-of-Support, 4.x GA 4/28/2025로 본문과 일치 |
| 4 | 권고 L6 | en 3.2 ".NET 종료일 표에 없음" 단정 | **해소** | ko·en 217이 같은 뜻(3.x 2026-06-01, 표는 1.x·2.x도 지원 종료 분류) |
| 5 | 권고 L2 | 2.5 "콘솔·CLI는 SDK 기준" 단정 | **해소** | `cli-chap-welcome.html`(v1): "The AWS CLI version 1 is built using `botocore`, the low-level Python library that also underpins the AWS SDK for Python (Boto3)". 본문은 v1만 단정하고, 콘솔·CLI v2는 "확인하지 못했습니다"로 밝힘. 8.5 행·`unverified[cli-botocore-and-console-sdk-based]`도 같은 범위. 재시도 방법론·로깅, `botocore.retryhandler`/`botocore.retries.standard`, botocore가 Boto3 종속 패키지라는 점도 원문과 일치 |
| 6 | 권고 L3 | 3.7 v4 미지원 기능 범위 | **해소** | `choosing-sdk.html` Key differences: Paginators and waiters "Not yet available", "IAM Identity Center and console sign-in credentials aren't supported yet". 7.2절에 `aws login`(967행)과 IAM Identity Center(956행)가 실제로 있어 참조가 맞습니다 |
| 7 | 권고 L3 | 5.3 동기 예제 범위 | **해소** | `net-dg-supported-platforms.html`: .NET 8 이상 "support only asynchronous calling patterns", .NET Standard 2.0 "provides only asynchronous methods", .NET Framework 4.7.2 "support synchronous and asynchronous calling patterns". 5.3 문장과 8.1 .NET 행, citations `dotnet-v4-supported-platforms` 일치 |
| 8 | 권고 R3 | 4.2 표 날짜 반복 | **해소** | 첫 행 "유지 관리 모드(Maintenance). AWS 공지 기준", 날짜는 "유지 관리 모드 진입" 행에만 남음(ko·en) |
| 9 | 권고 C3(모듈 간) | Cloud9 M03 `discouraged` ↔ M04 `ended` | **해소** | M04 `aws-cloud9-new-customers`가 `339d765`에서 `discouraged`. 두 모듈 상태가 같고, 게이트 9번에서 Cloud9 경고가 사라짐. M03 본문 6.3·8.3은 바뀌지 않았고 "신규 고객 제공 중단, 기존 고객 계속 사용" 범위 그대로 |
| 10 | 권고 L7 | `sdk-version-lifecycle` claim에 SAP ABAP 누락 | **해소** | claim 언어 목록에 SAP ABAP 추가, 본문 3.2 표·`sdk-language-list-mismatch` replacement와 일치 |
| - | 참고 7건 | 3.7 유지, CLI v1 시제, 6.2·8.5 "세 가지뿐", 5.4 waiter 호출, 3.2 열 이름, SigV4a·접두사 중복, M16·README 집계 | 고치지 않음 | 모두 `참고`라 고치지 않아도 되는 항목입니다. 내용은 바뀌지 않았고 이전 판단 그대로입니다(아래 참고 행에 묶어 남김) |

## 5. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 권고 | 분류(C3 관련) | ko·en 994 (8.2 첫 행) / `deprecations/M03.yaml` `sigv4-replay-window` (`changed`) | "재전송 공격 방어 기준 / '도착까지 걸리는 시간이 너무 긴 이벤트를 만료' / 대부분의 경우 요청이 타임스탬프로부터 5분 이내에…" | `.kiro/steering/agent-delegation.md` 자율 진행 표: "지금도 참인 교재 서술을 `changed`로 등재한 항목 → 등재하지 않습니다. 행은 N.4 또는 N.5로". YAML 제목도 "설명의 구체성"이고, `reference_sigv.html`의 5분 기준은 교재 서술(타임스탬프로 너무 늦게 도착한 요청을 만료)과 어긋나지 않습니다. builder 보고서 4장도 이 항목을 N.4 후보로 올렸습니다 | `sigv4-replay-window`를 deprecations에서 빼고 8.2 행을 8.4(이 자료에서 더한 점)로 옮깁니다. 2.2절 본문(5분·보안 토큰·SigV4a)은 그대로 둡니다. 옮기면 M03 건수가 (17, 5, 2, 5, 5)가 되므로 `cross-module-notes.md` 12행의 M16 재집계 값도 함께 고칩니다. 지금 표와 YAML은 1:1이라 C3 차단은 아닙니다 |
| 권고 | R3 | ko·en 162 (2.5절) | "botocore는 Boto3가 의존하는 Python 패키지입니다. AWS CLI v1은 Boto3의 기반이기도 한 저수준 Python 라이브러리 botocore로 만들어졌습니다." | 같은 단락에서 botocore를 연속 두 문장으로 설명 | 앞 문장을 지우고 뒤 문장만 둡니다. 예(ko): "AWS CLI는 Boto3의 재시도 방법론과 로깅을 쓰고, 재시도 로그 메시지는 **botocore**가 생성합니다. AWS CLI v1은 Boto3의 기반이기도 한 저수준 Python 라이브러리 botocore로 만들어졌습니다. 관리 콘솔과 AWS CLI v2가 …" en도 "botocore is a Python package that Boto3 depends on." 문장만 지웁니다. 출처 줄은 그대로 둡니다(1문장 감소) |
| 권고 | R3 | ko·en 988 (8.1 "끊어지거나 옮겨진 문서 링크" 행, 셋째 열) | "…현재 경로(`docs.aws.amazon.com/boto3/latest/`, `Programming.Errors.html`, `service_code_examples.html`)로 이동합니다. Boto3 문서는 `docs.aws.amazon.com/boto3/latest/`로 옮겨졌습니다" | 같은 칸에서 Boto3 경로를 두 번 씀. 리디렉션 자체는 curl로 확인: `boto3.readthedocs.org` 302→302→301→200(`docs.aws.amazon.com/boto3/latest/guide/quickstart.html`), `ErrorHandling.html` 301→301→200(`Programming.Errors.html`), `LowLevelDotNetWorkingWithTables.html` 301→200(`service_code_examples.html`), `boto3.amazonaws.com/.../dynamodb.html` 301→200, .NET V3 설치·`pt_br/cli` 경로 404 | 마지막 문장("Boto3 문서는 …옮겨졌습니다" / "The Boto3 documentation moved to …")을 지웁니다 |
| 참고 | C2 | `check_consistency.py` | M16 2.1 표 M03 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5), README 수치 | `pipeline/facts/deprecations/M03.yaml`, `.agents/tasks/cross-module-notes.md` 12행 | M16 재집계 때 맞춥니다. 위 첫 권고를 반영하면 M03 값은 (17, 5, 2, 5, 5)입니다 |
| 참고 | 이전 참고 유지 | ko·en 812·1044(6.2·8.5 "세 가지뿐"/"lists only"), 654(5.4 `get_waiter`), 211(3.2 "지원 종료된 메이저 버전" 열의 CLI 1.x), 66·468~469(SigV4a·`AKIA`/`ASIA`) | 이전 보고서 4장 참고 행과 같음 | 이전 보고서 `.agents/reviews/verify/20261222-0410-M03/report.md` | 고치지 않아도 됩니다. 윤문 단계에서 다룰 수 있습니다 |
| 참고 | L3 판단 보류 | ko 1011 / en 1011 (8.3 IAM 장기 키 행 "대체" 열) | "IAM 단기 자격 증명" / "IAM short-term credentials" | `cli-chap-authentication.html` 셋째 행은 "IAM user short-term credentials" | 원문과 같게 "IAM 사용자 단기 자격 증명"(en "IAM user short-term credentials")으로 쓸 수 있습니다. deprecations detail과 7.2절도 같은 표현을 쓰므로 뜻이 달라지지는 않아 판단 보류로 둡니다 |

## 6. 바뀐 절 재점검 (L1~L7, R1~R8, C1~C8)

| 절 | L(사실) | R(불필요) | C(일관성) |
|---|---|---|---|
| 2.5 | L1 일치(CLI v1 botocore, 재시도 방법론·로그 모듈), L2 해소(콘솔·CLI v2는 확인 못 함으로 밝힘). citations `cli-v1-botocore` claim이 원문과 일치 | R3 권고 1건(botocore 설명 반복) | 8.5 행과 같은 범위(C8 없음) |
| 3.2 | L1 일치(.NET 3.x 2026-06-01, 1.x·2.x 지원 종료). L4: Java 1.x·JS v2·Go V1·.NET 3.x 모두 날짜·대체·출처 표시. L5: 2026-06-01은 오늘 이전이라 과거형("종료일은 …입니다", "지원 종료")으로 맞음 | 없음 | 3.2 표 ".NET 4.x / 1.x, 2.x, 3.x", 8.3 행, YAML detail이 서로 같음 |
| 3.7 | L1·L3 해소(waiter, `aws login`·IAM Identity Center만 미지원으로 좁힘) | 3.7 유지는 정해진 결정 | 5.4·7.2 참조 내용이 맞음(C7) |
| 4.2 | 날짜 2026-07-15(진입, 과거형)·2027-07-15(예정) 유지 | R3 해소 | 8.3 CLI v1 행과 같은 날짜 |
| 5.3 | L1 일치(.NET v4 빌드별 호출 패턴) | 없음 | 8.1 .NET 행과 같은 서술 |
| 8.1 | 모든 행의 "지금 확인된 내용"이 근거 문서·curl 결과와 일치 | R3 권고 1건(Boto3 경로 반복). R6은 N장이라 대상 아님 | C3 5행 ↔ 5건 |
| 8.2 | 남은 3행 내용은 바뀌지 않음 | 없음 | C3 3행 ↔ 3건. `sigv4-replay-window` 분류 권고 1건 |
| 8.3 | Java 1.x 행: `AwsServiceException`이 `SdkServiceException`의 하위 클래스, `SdkClientException`, `client.waiter()`·`waitUntilTableExists` 모두 원문 일치. IAM 장기 키 행: 권장 순서 5단계가 `cli-chap-authentication.html` 표 순서와 일치("The options are in order of recommendation"), 프로그래밍 방식 액세스 문서의 IAM 역할·인스턴스 프로파일·IAM Roles Anywhere·CloudShell도 원문에 있음. 5.5·5.6 앵커가 waiter 예제와 예외 절을 가리킴(C7) | 없음 | C3 10행 ↔ 10건. 상태 열에 교재 문구를 둔 것은 N장이라 R6 대상 아님 |
| 8.5 | "관리 콘솔과 AWS CLI v2가 SDK 기반" 행이 2.5·`unverified`와 같은 범위 | 없음 | 없음 |

ko·en 대조(C1·L6): `check_parity.py` 일치. 바뀐 줄의 숫자를 줄 번호별로 비교한 결과 차이는 한국어 월 표기(예: "6월 1일" ↔ "June 1")에서 생긴 것뿐입니다. 문장 수준 차이는 찾지 못했습니다.

R6(본문 교재 대조 문구): 바뀐 절 가운데 N장 밖(2.5, 3.2, 3.7, 4.2, 5.3)에 "교재", "슬라이드", "강사 노트", "책에는"이 없습니다. 날짜 없는 "최신"·"최근"·"새로운"·"이제"도 새로 생기지 않았습니다.

C5(검증일): citations `verified_on` 2026-12-22, 새 3건 `rechecked_on` 2026-12-22, deprecations `verified_on` 2026-12-22, 본문 표기 설명 검증일은 바뀌지 않음(2026-12-22). 서로 맞습니다.

## 7. 검증 불가 / 판단 보류

| 구분 | 항목 |
|---|---|
| 검증 불가 | 없음 |
| 판단 보류 | 8.3 IAM 장기 키 행의 "IAM 단기 자격 증명" 표현(5장 참고 행). 이전 보고서의 6.2·8.5 "세 가지뿐" 강도도 그대로 보류 |
