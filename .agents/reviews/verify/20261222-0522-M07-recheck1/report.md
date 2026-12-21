# M07 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M07 데이터베이스 시작하기. `webapp/public/content/M07-Database1_Summary.md`, `webapp/public/content/en/M07-Database1_Summary.md`, `pipeline/facts/citations/M07.json`(64건), `pipeline/facts/deprecations/M07.yaml`(16건) |
| 범위 | 바뀐 절만. `git diff dff8d1d..599c25a -- <M07 파일 4개>`에 나온 절(2.1, 2.2, 2.5, 3.2, 3.3, 3.4, 3.7, 3.10, 3.11, 3.13, 4.2, 4.4, 4.6, 6.1, 6.3, 6.4, 7.2, 7.3, 8.4, 8.5, 9.2, 9.4, 9.5)과 그 절이 인용한 출처, yaml·citations에서 바뀐 항목 |
| 기준 커밋 | `599c25a` (`git log -1 --format=%h`) |
| 이전 보고서 | `.agents/reviews/verify/20261222-0503-M07/report.md` (FAIL, 차단 2·권고 13·참고 6) |
| builder 보고서 | `.agents/tasks/builder/20261222-0525-M07-fix-round1.md` (처리표는 믿지 않고 항목마다 diff와 문서로 직접 확인) |
| 다시 읽은 출처 | 18건, 모두 tier1이고 AWS Documentation MCP로 읽음. `CHAP_AuroraOverview.html`, `databases-on-aws-how-to-choose.html`, `AmazonRDS/latest/UserGuide/Welcome.html`, `transactions.html`, `transaction-apis.html`, `HowItWorks.NamingRulesDataTypes.html`, `Programming.LowLevelAPI.html`, `Constraints.html`, `ServiceQuotas.html`, `SecondaryIndexes.html`, `DocumentHistory.html`, `WorkbenchDocumentHistory.html`, `Programming.SDKs.Interfaces.html`, `boto3/latest/guide/resources.html`, `DotNetSDKHighLevel.html`, `DeclarativeTagsList.html`, `API_CreateTable.html`, `API_DescribeTable.html` |

바뀐 절에서 문장을 지우기만 하고 남은 문장은 그대로인 곳(2.5 Introduction, 3.2 Partitions, 3.11 Errors, 8.5 Errors, 6.3 boto3 customizations·guide, 6.4 DotNetSDKMidLevel, 2.1 Timestream 공지)은 출처를 다시 읽지 않았습니다. 같은 날 이전 검증에서 모두 읽고 일치를 확인한 출처이고, 남은 문장도 바뀌지 않았습니다.

모듈 범위: 학습 목표는 DynamoDB 주요 구성 요소, DynamoDB 연결 방법, SDK 종속성·설정, 요청·응답 객체입니다. 데이터베이스 옵션 비교(2장)는 교재 범위이고, DynamoDB 쓰기·쿼리 작업, 트랜잭션 세부, 상위 수준 인터페이스 세부, 캐싱은 M08 범위입니다. ko·en 모두 1,351줄(수정 전 1,396줄)입니다.

## 2. 판정

**PASS (차단 0)**. 차단 0, 권고 2, 참고 5입니다.

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M07-Database1_Summary` | ko·en 모두 `통과` (2개 대상 · 통과 2 · 실패 0). 경고는 지원 종료 항목 'AWS SDK for Java 1.x' 등장 알림이 로케일마다 4건이고, 표시 내용은 수정 전과 같습니다 |
| `python3 pipeline/check_parity.py M07-Database1_Summary` | `일치` (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 16건. M07 관련은 `M16(ko/en) 2.1 표 M07: 문서 (15, 6, 7, 1, 1) / deprecations (16, 6, 7, 2, 1)` 2건입니다. 나머지는 M02~M06 행과 README 수치입니다. 지시에 따라 `참고`(N1)로만 둡니다 |

## 4. 이전 지적 처리 확인

| 이전 # | 등급·코드 | 위치 | 판정 | 확인한 내용 |
|---|---|---|---|---|
| 차단 1 | L1 | 2.1 ko·en:87 | **해소** | "별도 계열" 부정문이 없어졌습니다. 새 문장 "결정 안내서는 Aurora 계열과 Amazon RDS를 별도 항목으로 소개하고, 둘을 합쳐 관계형 엔진 9개로 셉니다. Aurora 문서는 Aurora를 Amazon RDS의 일부로 설명합니다."는 결정 안내서("Covered services"에 Aurora와 RDS가 따로 있음, "nine popular engines for Amazon Aurora and Amazon RDS")와 Aurora 안내서("Aurora is part of the managed database service Amazon Relational Database Service")에 맞습니다. 2.1 출처 줄에 Aurora 안내서가 ko·en 모두 들어갔습니다. `grep "별도 계열\|own family"` 결과 본문에는 0건이고, citations에는 정정 기록 2건만 남았습니다 |
| 차단 2 | L1 | 9.2 ko·en:1305, yaml `aws-database-service-table`, citations `rds-engines-excluding-aurora`·`aws-database-lineup` | **해소** | "현재" 열에서 "Aurora는 별도 계열"과 "RDS 안내서도 Aurora를 제외한 엔진을 다룹니다"가 빠졌고, "현재 RDS 엔진 목록에 Db2가 있습니다"가 들어갔습니다. yaml `detail`은 교재 RDS 엔진 목록(Aurora, PostgreSQL, MySQL, MariaDB, Oracle, SQL Server)과 "Aurora를 RDS 엔진으로 적은 교재 서술 자체는 틀리지 않습니다"를 적고, `replacement`는 "Timestream for InfluxDB"입니다. citations 두 항목의 `claim`·`corrects_courseware`도 Db2 기준으로 바뀌었습니다. 교재 강사 노트(`extracted/M07.txt` 슬라이드 6)와 RDS 안내서 엔진 목록(IBM Db2 포함)으로 `changed` 근거가 섭니다(정해진 결정). 남은 표현 문제는 권고 A2로 따로 적었습니다 |
| 권고 1 | C3 | 5.2 JavaScript SDK 표기 | 해소 | 9.2 ko·en에 행이 있고 yaml `dynamodb-document-interface-javascript-sdk-name`(`changed`, 슬라이드 31)이 있습니다. 문서 원문 "Document interfaces are available in the AWS SDKs for Java, .NET, Node.js, and JavaScript SDK"와 v3 링크(`AWSJavaScriptSDK/v3/latest/`)를 확인했습니다. "교재 이후"류 표현은 없습니다 |
| 권고 2 | C3 | 3.5 "생성되는 인덱스" 열 삭제 기록 | 해소 | 9.5 ko·en:1351에 행이 있고 citations `unverified`에 `courseware-index-auto-creation`이 있습니다. 3.10 문장도 같은 기준으로 고쳤습니다(SecondaryIndexes "Every secondary index is automatically maintained by DynamoDB…"와 일치). 슬라이드 번호(14, 17)는 원문 대장과 맞습니다. 인용 문구의 작은 ko·en 차이는 참고 N2 |
| 권고 3 | R6 | 3.3·3.7·3.11 대조 문구 4곳 | 해소 | 네 곳 모두 부정·대조 부분이 빠지고 사실만 남았습니다(ko·en). 본문(27~1284행)에서 "교재·슬라이드·강사·책에·예전·흔히"를 다시 찾았고 남은 대조 문구가 없습니다 |
| 권고 4 | R6·R3 | `#### 지연 시간 표현`, 3.2 마지막 문장 | 해소 | 둘 다 지워졌고 2.5 표 아래 Introduction 출처 줄 하나가 남았습니다. 9.5 "10밀리초 미만" 행은 유지되어 있습니다 |
| 권고 5 | R6·R3 | 4.2·4.6 온디맨드 기본값 반복 | 해소 | 4.6 문장이 빠지고 4.2는 "3.13.5부터 기본 설정으로 만든 테이블은 온디맨드 모드입니다."입니다. WorkbenchDocumentHistory 3.13.5(2025-02-24) 행과 맞습니다. 4.6이 한 문장만 남은 점은 참고 N5 |
| 권고 6 | R6·L3 | 6.1 "흔히" | 해소 | "아래 표는 … 정리한 것입니다."로 바뀌었고 Java 1.x 지원 종료 설명은 바로 아래 문단(ko·en 866행)에 있습니다 |
| 권고 7 | C3 | 2.2·4.4·8.5 🔄, 8.5 예시 문장 | 해소 | 세 헤딩의 🔄와 8.5 문장이 ko·en에서 빠졌습니다. 앵커는 이모지가 끝에 있어 바뀌지 않고 게이트도 통과합니다. 본문의 나머지 🔄 헤딩은 모두 9.1~9.3 행(또는 3.3은 JSON 문법 행, 3.10 인라인 🔄는 할당량 문서 경로 행)에 대응합니다 |
| 권고 8 | L5 | 6.3·7.2 "최신", 9.4 "신규 파라미터" | 해소 | ko는 "문서 표현으로 newer service features"로 원문을 밝혔고(boto3 Resources "Customers can find access to newer service features through the client interface"와 일치), 9.4 행 제목은 "교재 예제에 없는 `CreateTable` 파라미터" / "`CreateTable` parameters not in the courseware example"입니다. 문체 문제는 참고 N4 |
| 권고 9 | L7 | 3.4 출처 | 해소 | 출처 줄에 ServiceQuotas·NamingRulesDataTypes가 들어갔고 문서에 "There is no practical limit on a table's size", "All names must be encoded using UTF-8, and are case-sensitive", "It is considered best practice to keep your attribute names as short as possible"가 있습니다. citations `table-size-no-limit`·`naming-rules-utf8-case-brevity`가 새로 생기고 `item-size-limit`·`attribute-name-limits`에서 해당 문장이 빠졌습니다 |
| 권고 10 | L7 | 3.3 "정밀도 보존" | 해소 | 출처 줄에 LowLevelAPI가 들어갔고 문서에 "numbers are represented as strings to preserve precision"이 있습니다. `attribute-data-types`의 `claim`은 NamingRules 원문("to maximize compatibility across languages and libraries")대로 바뀌었습니다 |
| 권고 11 | L7 | 6.4 필수 속성 | 해소 | 출처 줄에 DeclarativeTagsList가 들어갔고 문서에 "only `DynamoDBTable` and `DynamoDBHashKey` are required"가 있습니다. `dotnet-object-persistence`에서 해당 문장이 빠졌습니다 |
| 권고 12 | R2 | 2.2·3.10·3.13·6.3 | 해소(3.13은 새 권고 A1) | 2.2 "작업 수·크기 한도와 용량 소비"는 M08 7.5 트랜잭션 표에, 3.10 "프로젝션 속성 합산 한도"는 M08 2.4에, 6.3 "스레드 안전성"은 M08 7.6에 있습니다. 2.2에 남은 문장("all-or-nothing … 테이블 내부와 테이블 간", "Transactions cannot be performed using indexes")은 transactions·transaction-apis 원문과 맞습니다. 3.13 참조 문구만 M08 실제 내용과 다릅니다(A1) |
| 권고 13 | R8·L3 | 7.3 선택 파라미터, 8.4 응답 필드 | 해소 | 7.3은 "그 밖의 주요 선택 파라미터 … 등. 전체 목록은 CreateTable API 문서를 참조"로, 8.4는 5개 필드 + "전체 목록은 DescribeTable API 문서를 참조"로 바뀌었습니다. 남은 이름은 모두 CreateTable 요청 파라미터와 DescribeTable 응답 구문에 있습니다 |

이전 `참고` 6건은 지시대로 고치지 않았고, 이번 판정에도 영향이 없습니다.

## 5. 발견

### 5.1 차단

없음.

### 5.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | C7 | ko:571, en:571 (3.13) | "키 스키마, 크기 제약, 쿼리 범위, 처리량, 프로젝션 속성을 항목별로 비교한 표는 모듈 8을 참조하세요." / "For a side-by-side comparison of key schema, size restrictions, query scope, throughput, and projected attributes, see Module 8." | M08 2.4(`M08-Database2_Summary.md:140~147`)의 GSI·LSI 표 행은 파티션 키, 정렬 키, 기본 키 값의 고유성, 테이블당 개수, 읽기 일관성, 크기 제한입니다. 참조 문구가 말하는 **쿼리 범위, 처리량, 프로젝션 속성** 행과 키 스키마(단순/복합) 행이 M08에 없습니다. 이번 수정으로 M07에서 빠진 [SecondaryIndexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SecondaryIndexes.html)의 사실 가운데 "GSI 쿼리는 프로젝션된 속성만 요청 가능, LSI는 테이블에서 자동으로 가져옴", "보조 인덱스가 있는 테이블은 순차적으로 생성(동시 생성 시 `LimitExceededException`)", "보조 인덱스는 기본 테이블과 같은 테이블 클래스·용량 모드"는 지금 M07과 M08 어디에도 없습니다. 쿼리 범위와 처리량은 M07 3.11·3.12에 일부 남아 있습니다 | 둘 중 하나를 고릅니다. (a) 참조 문구를 M08 2.4의 실제 행에 맞춥니다. 예: "파티션 키·정렬 키, 읽기 일관성, 개수 할당량, 크기 제약 비교는 모듈 8의 2.4절을 참조하세요." 이때 M07에만 있던 "프로젝션 속성 요청 방식" 한 행은 3.13에 한 문장으로 남기는 쪽을 권합니다(SecondaryIndexes 출처는 이미 3.13에 있음). (b) 문구는 두고 `cross-module-notes.md` 13행에 "M08 2.4 표에 쿼리 범위·처리량·프로젝션 속성·키 스키마 행이 없음"을 덧붙여 M08 재검증 때 채우게 합니다. 지금 시점에 참조가 사실과 맞으려면 (a)가 맞습니다. ko·en을 같이 고칩니다 |
| 권고 | L3 | ko:1305, en:1305 (9.2 "AWS 데이터베이스 서비스 비교 표" 행) | 교재 기재 "…Aurora를 RDS가 지원하는 엔진 중 하나로 기재" / 현재 "…Aurora 계열과 Amazon RDS를 별도 항목으로 소개합니다" | 변경 표(9.2) 안에서 두 칸을 나란히 두면 Aurora 서술이 바뀐 것처럼 읽힙니다. yaml `detail`은 "Aurora 를 RDS 엔진으로 적은 교재 서술 자체는 틀리지 않습니다"라고 적고, 2.1 본문도 "Aurora 문서는 Aurora를 Amazon RDS의 일부로 설명합니다"를 둡니다. 9.2 행만 이 문장이 없어 yaml·2.1보다 넓게 읽힙니다. [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html): "Aurora is part of the managed database service Amazon Relational Database Service (Amazon RDS)." | "교재 기재" 열을 변경 근거에 맞춰 "관계형 행에 RDS와 Redshift를 함께 넣고, 강사 노트의 RDS 엔진 목록(Aurora, PostgreSQL, MySQL, MariaDB, Oracle, SQL Server)에 Db2가 없음"으로 바꾸거나, "현재" 열에 "Aurora 문서는 Aurora를 Amazon RDS의 일부로 설명합니다"를 더하고 근거 열에 Aurora 안내서를 더합니다. ko·en을 같이 고칩니다. 분류(`changed`)는 그대로 둡니다(정해진 결정) |

### 5.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README, M16 2.1 표 M07 행 | `M16 2.1 표 M07: 문서 (15, 6, 7, 1, 1) / deprecations (16, 6, 7, 2, 1)` | `check_consistency.py` | M16 재집계 때 맞춥니다. `cross-module-notes.md` M07-4에 새 건수가 적혀 있습니다 |
| 참고 | (ko·en 문구) | ko:1351, en:1351 (9.5 새 행) | ko "기본 키 속성을 기반으로 정렬되지 않은 인덱스, 정렬 키 속성을…" / en "creates an unordered index based on the partition key attribute and an ordered index based on the sort key attribute" | 교재 강사 노트 `extracted/M07.txt:399`는 "파티션 키 속성을 기반으로 정렬되지 않은 인덱스를, 정렬 키 속성을 기반으로 정렬된 인덱스를"입니다. en이 원문에 가깝고 ko는 398행("이 기본 키 속성")과 399행을 섞었습니다. 사실 차이는 아닙니다 | ko의 "기본 키 속성을"을 "파티션 키 속성을"로 맞추면 ko·en과 원문이 같아집니다 |
| 참고 | (출처 표기) | ko·en:304 (3.3 출처 줄) 외 3곳(ko·en 1106·1152·1184) | 같은 URL `Programming.LowLevelAPI.html`을 3.3은 "DynamoDB low-level API", 나머지 3곳은 "Working with the low-level DynamoDB API"로 표기 | 현재 페이지 제목은 "DynamoDB low-level API"입니다(MCP로 확인, Constraints.html 안의 링크 제목도 같음) | 나머지 3곳의 링크 제목을 현재 페이지 제목으로 맞출 수 있습니다. 게이트에는 영향이 없습니다 |
| 참고 | (문체) | ko:935 (6.3), ko:1058 (7.2 표), `deprecations/M07.yaml:43` | "문서 표현으로 newer service features는 **클라이언트(client) 인터페이스**로 제공됩니다", "문서 표현으로 newer service features가 여기로 제공됨" | 사실은 원문과 맞습니다. 한국어 문장 안에 영어 구가 조사와 바로 붙어 읽기 어렵습니다 | 윤문 단계에서 "더 새로운 서비스 기능(문서 표현: newer service features)은 …"처럼 citations `boto3-resource-interface`와 같은 형태로 다듬을 수 있습니다 |
| 참고 | R7 | ko:771, en:771 (4.6) | "[4.2절]의 두 도구(데이터 모델러, 작업 빌더)를 직접 화면으로 다뤄 보면 이해가 굳어집니다." | 반복 문장을 지운 뒤 4.6 절에 정보가 없는 한 문장만 남았습니다. 교재 실습 절에 대응하는 H3라 지우는 것은 권하지 않습니다 | 그대로 두거나, 실습에서 확인할 점(예: 3.13.5 이후 기본 설정 테이블이 온디맨드)을 4.2 참조로 한 줄 적을 수 있습니다 |

## 6. 새로 생긴 문제 점검 결과 (문제 없음)

| 항목 | 결과 |
|---|---|
| N장 ↔ deprecations 양방향 1:1 (C3) | yaml 16건: `incorrect` 6 ↔ 9.1 6행, `changed` 7 ↔ 9.2 7행, `discouraged` 2 + `ended` 1 ↔ 9.3 3행. 행 제목과 yaml `title`을 하나씩 대조했고 빠지거나 남는 행이 없습니다. 상태와 절도 맞습니다. ko·en 같습니다 |
| 9.4·9.5 (C3, R3) | 9.4는 14행이고, 본문에서 뺀 "트랜잭션 세부 한도"·"프로젝션 속성 합산 한도" 행이 없습니다. 남은 14행의 요약은 모두 본문에 대응 서술이 있습니다(GSI 50TB는 3.10, `CreateTable` 파라미터는 7.3). 9.5는 5행입니다 |
| "모듈 8 참조" 축약 (C7, 사실 손실) | 2.2(→M08 7.5), 3.10(→M08 2.4), 6.3(→M08 7.6)은 M08에 해당 내용이 있습니다. 2.2에서 빠진 "트랜잭션 활성화에 추가 비용 없음"은 M08에 없지만 참조 문구가 이를 가리키지 않으므로 C7 위반이 아닙니다. 3.13만 문제입니다(A1) |
| 축약 뒤 남은 사실 (L1) | 2.2 ACID·all-or-nothing·인덱스 불가, 3.10 LSI 5·GSI 20(조정 가능 여부 포함)·50TB(AWS Support 조정, 문서 이력 2026-11-11 "Secondary index quotas" 항목), 3.10 자동 유지·갱신, 3.13 GSI 추가·삭제 가능·LSI 생성 시에만, 6.3 리소스 인터페이스 상태, 7.3·8.4의 파라미터·필드 이름. 모두 원문과 맞습니다 |
| 새 citations 6건 (L7) | `aurora-part-of-rds`("fully managed relational database engine that's compatible with MySQL and PostgreSQL", "part of … Amazon RDS"), `table-size-no-limit`, `naming-rules-utf8-case-brevity`, `numbers-as-strings-low-level`("To avoid unwanted implicit conversions to a double value…"), `dotnet-required-attributes`, `secondary-index-auto-maintenance`. `claim`이 모두 원문과 맞고 `fetched_with: mcp`, 도메인 tier1입니다 |
| 바뀐 citations `claim` (L7) | `attribute-data-types`, `item-size-limit`, `attribute-name-limits`, `dotnet-object-persistence`, `boto3-resource-interface`, `rds-engines-excluding-aurora`, `aws-database-lineup`. 본문 서술과 맞고 `recheck_note`에 옮긴 이유가 있습니다 |
| 헤딩 🔄 제거와 앵커 (C1) | 2.2, 3.3 `데이터 형식 세 범주`, 4.4, 8.5. ko·en 같고 `check_parity.py` 일치, 게이트 앵커 검사 통과 |
| L4 | 바뀐 절에 Java 1.x 표시가 빠진 곳이 없습니다(5.2 표·문장, 6.1, 6.2, 9.3 그대로) |
| L5 | 바뀐 절에 날짜 없는 "최신/최근/새로운"이 없습니다. 3.10의 2026년 11월 11일, 4.2의 3.13.5(2025년 2월 24일)는 문서 이력과 맞습니다 |
| L6 | 바뀐 절의 숫자·날짜·서비스 이름·부정/긍정을 ko·en에서 대조했고 차이가 없습니다 |
| R6 | 본문(N장 밖)에 교재 대조 문구가 새로 생기지 않았습니다. 9.5 새 행의 "3.5절 표에서 … 열을 뺐고"는 N장 안의 기록이라 허용 범위입니다 |
| C8 | 3.10(LSI 5, GSI 20)과 7.3(생성 시 GSI 20, LSI 5), 3.10의 50TB와 9.4 행, 4.2와 9.4 NoSQL Workbench 행이 서로 맞습니다 |

## 7. 사용자 판단이 필요한 항목 (메인 에이전트가 자율 진행 표로 정할 것)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | 3.13 참조 문구(A1) | (a) M07 참조 문구를 M08 2.4의 실제 행에 맞추고 "프로젝션 속성 요청 방식" 한 문장을 M07에 남김 (b) 문구는 두고 M08 재검증 때 M08 2.4에 행을 채우도록 `cross-module-notes.md` 13행에 덧붙임 | (a)를 권합니다. 지금 시점에 참조가 가리키는 내용이 M08에 없고, M08 재검증이 같은 묶음이 아니라 다음 묶음입니다. PASS이므로 자율 진행 방침상 남은 권고로 기록만 해도 됩니다 |
| 2 | 9.2 Aurora 표현(A2) | (a) "교재 기재" 열을 Db2 누락 기준으로 바꿈 (b) "현재" 열에 "Aurora 문서는 Aurora를 RDS의 일부로 설명" 추가 | (a)를 권합니다. 변경 근거(Db2)와 기재 내용이 바로 대응하고, Aurora 서술이 바뀐 것처럼 읽힐 여지가 없어집니다 |

## 8. 검증 불가 · 판단 보류

| 구분 | 항목 | 이유 |
|---|---|---|
| 검증 불가 | 없음 | 다시 읽기로 한 출처 18건을 모두 읽었습니다 |
| 판단 보류 | 없음 | |
