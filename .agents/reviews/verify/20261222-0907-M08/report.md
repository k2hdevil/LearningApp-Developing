# M08 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | M08 데이터베이스 작업 처리. `webapp/public/content/M08-Database2_Summary.md`(ko), `webapp/public/content/en/M08-Database2_Summary.md`(en), `pipeline/facts/citations/M08.json`(57건), `pipeline/facts/deprecations/M08.yaml`(18건) |
| 범위 | 전체(ko·en). 절차 1~4. 5(문체 잔존)는 윤문 전이라 생략 |
| 기준 커밋 | `7879f1c` (`git log -1`). 콘텐츠 변경 커밋은 `02dc72c`이고 `7879f1c`는 builder 보고서 해시 기록만 바꿈. 비교 기준 `8e98db6..02dc72c` |
| builder 보고서 | `.agents/tasks/builder/20261222-0853-M08-revalidation.md` |
| 다시 읽은 출처 | 본문 출처 URL 50개 전부(표본 없음). tier1 49개는 AWS Documentation MCP, tier2 1개(AWS Developer Tools Blog)는 `web_fetch`. 대조용으로 2개를 더 읽음(`provisioned-capacity-mode.html`, `ql-reference.select.html`). 합계 52개 |
| 오늘 날짜 | 2026-12-22 |

모듈 범위(학습 목표): AWS SDK로 DynamoDB와 상호 작용하는 프로그램 개발, 테이블·인덱스·데이터에 대한 CRUD, DynamoDB 개발 모범 사례, 성능을 높이는 캐싱 옵션(DAX 중심) 검토. 테이블 수명 주기(계획 → 생성 → 데이터 로드 → 데이터 처리)를 따릅니다.

## 2. 판정

**FAIL (차단 3)**. 권고 5, 참고 9.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M08-Database2_Summary` | 통과 3 · 실패 0. 경고: ko·en 각 5건 "지원 종료 항목 'AWS SDK for Java 1.x'(·Document API) 등장"(표시는 L4로 확인, 아래 4장), `citations/M08.json[dotnet-v4-async-createtable]` fetched_with=web_fetch 경고 1건 |
| `python3 pipeline/check_parity.py M08-Database2_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 22건(전체). M08 관련: M16(ko·en) 2.1 표 M08 행 문서 (25, 10, 12, 2, 1) / deprecations (18, 12, 5, 0, 1), README 수치. 지시대로 `참고`로만 둠(M16 재집계 때) |

기계 검사 실패는 없습니다.

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L2 | ko:1235, en:1235 (7.5 PartiQL) | "PartiQL이 SQL처럼 보이더라도 파티션 키를 지정하지 않으면 내부적으로 전체 스캔이 되는 성질은 변하지 않습니다." | 이 절의 출처 `ql-reference.html`에는 전체 스캔 서술이 없고, citations `partiql` claim에도 없음. 내용은 `https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.select.html`에 있으나 범위가 더 좁음: "can result in a full table scan if an equality or IN condition with a partition key is not provided in the WHERE clause"(`WHERE OrderID > 1`처럼 파티션 키를 써도 등호·IN이 아니면 전체 스캔) | `ql-reference.select.html`을 MCP로 읽어 citations에 기록하고 출처 줄에 더합니다. 문장은 문서 범위로: "`SELECT` 문의 `WHERE` 절에 파티션 키에 대한 등호(`=`) 또는 `IN` 조건이 없으면 전체 테이블 스캔이 될 수 있습니다." ko·en 함께. (변경 전 8e98db6에도 있던 문장) |
| 차단 | L1·C8 | ko:1192·1201, en:1192·1201 (7.4 문서 모델 예제) | `Document doc = await table.GetItemAsync("StudentA", config);` / `note["UserId"] = "StudentB"; // 기본 키` 뒤 `await table.UpdateItemAsync(note);` | 이 문서의 `Notes` 테이블은 복합 기본 키(`UserId`, `NoteId`)입니다(3.1·3.4). GetItem API: "For a composite primary key, you must provide values for both the partition key and the sort key" (`https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html`). 같은 문서 5.1 표도 "복합 기본 키에서는 파티션 키와 정렬 키 값을 모두 제공"이라고 적음. 두 예제는 파티션 키만 넘겨 문서 안에서 모순되고, 그대로 실행하면 키 스키마 불일치로 실패하는 코드입니다. 교재 원문(슬라이드 44, `GetItem(StudentA, config)`, `table.Update(note)`)의 문제를 이 자료가 메서드 이름만 바꿔 옮겼고 N.1에 기록이 없음 | 두 예제에 정렬 키를 넣습니다(예: `GetItemAsync("StudentA", 11, config)` 형태의 해시·레인지 키 오버로드와 `note["NoteId"] = 23;`). 오버로드 이름·시그니처는 AWS SDK for .NET 문서로 확인한 뒤 씁니다. 교재 코드의 정렬 키 누락을 N.1 행과 deprecations `incorrect` 항목으로 1:1 등재합니다(근거: GetItem API). 교재의 `note["Favorite"] = null;` 줄을 뺀 사실도 그 행이나 N.5 행에 "교재 코드에서 뺐다"고 분명히 적습니다 |
| 차단 | C8 | ko:1066·1076·1078·1112·1120, en 같은 줄 (7.2·7.3 Java 확장 클라이언트) | `private String noteId;` / `public String getNoteId()` / `note.setNoteId("9");` / `Key.builder().partitionValue("UserA").sortValue("9")` | 같은 문서가 `NoteId`를 숫자(`N`)로 통일했다고 적음: ko:301 "이 자료는 CLI 예제와 일관되게 `NoteId`를 **`N`(숫자)으로 통일**", ko:273 Java 하위 수준 `ScalarAttributeType.N`, 3.4 CLI `AttributeType=N`, N.1 `NoteId` 행. 그런데 7.2·7.3은 같은 `Notes` 테이블(`enhancedClient.table("Notes", ...)`)의 `NoteId`를 `String`으로 매핑하고 문자열 정렬 키 값으로 조회합니다. BatchWriteItem API는 "Primary key attributes specified on an item in the request do not match those in the corresponding table's primary key schema"이면 요청을 거부한다고 적음(`API_BatchWriteItem.html`). 문서 안 사실(속성 유형)이 두 곳에서 다름 | 데이터 클래스의 `noteId` 필드·getter·setter를 숫자 타입(`Integer` 또는 `Long`)으로 맞추고 `note.setNoteId(9)`, `.sortValue(9)`로 바꿉니다. 7.2 오해 표의 `setNoteId(Integer)` 행 "올바른 방식"과 N.1 "확장 클라이언트 예제" 행, deprecations `enhanced-client-note-class-inconsistency`의 replacement를 같은 방향으로 고칩니다. 확장 클라이언트의 `String`→`S`, `Integer`→`N` 기본 변환은 `https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/ddb-en-client-adv-features-conversion.html` 등 SDK 문서로 확인해 근거를 남깁니다. 방향 선택은 6장 "사용자 판단" 표 참조 |

### 4.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L7 | ko:190·207·1513, en 같은 줄 (2.5 용량 모드 표, 용량 모드 전환 한도 표, N.2 "테이블 생성 시 용량" 행) | "프로비저닝 \| … **예측 가능한 성장세를 가진 안정적 워크로드**에 적합. 실제 소비량이 아니라 프로비저닝한 시간당 용량으로 과금…" / "`BillingMode`는 **필수가 아닙니다.** … 문서는 대부분의 워크로드에 `PAY_PER_REQUEST`를 권장합니다" | 출처 줄의 `on-demand-capacity-mode.html`과 `bp-switching-capacity-modes.html`에는 이 문장들이 없음(두 페이지 전체를 읽음). 과금 서술은 `provisioned-capacity-mode.html`("charged based on the hourly read and write capacity you have provisioned, not how much … consumed"), 안정적 워크로드·`PAY_PER_REQUEST` 권장·`BillingMode` 비필수는 `API_CreateTable.html`("We recommend using `PAY_PER_REQUEST` for most…", "We recommend using `PROVISIONED` for steady workloads with predictable growth…")에 있음. citations `capacity-modes` claim도 on-demand URL에 프로비저닝 서술을 붙여 둠 | 2.5 용량 모드 표 출처 줄에 `provisioned-capacity-mode.html`과 `API_CreateTable.html`을, 용량 모드 전환 한도 표 출처 줄에 `API_CreateTable.html`을 더하고, N.2 행 근거 열에도 CreateTable API를 더합니다. citations `capacity-modes` claim을 on-demand 페이지 내용으로 줄이고 프로비저닝 페이지 항목을 새로 만듭니다. 사실은 맞으므로 본문 문장은 그대로 |
| 권고 | L7 | ko:1529, en:1529 (N.4 "보조 인덱스 할당량") | "… LSI는 파티션 키 값당 10GB \| [DynamoDB 할당량](…ServiceQuotas.html)" | `ServiceQuotas.html` Secondary indexes 표에는 10GB가 없음(LSI 5, GSI 20 조정 가능, 50TB만). builder도 recheck_note에서 10GB 근거를 `LSI.html`로 옮겼다고 적었고 2.4 출처 줄은 고쳤으나 N.4 근거 열은 그대로 | N.4 행 근거 열에 `LSI.html`(또는 `SecondaryIndexes.html`)을 더합니다. ko·en 함께 |
| 권고 | R2 | ko:192–197·231–244, en 같은 줄 (2.5 "온디맨드의 추가 성질", 2.6 "그 밖의 테이블 할당량") | "새 온디맨드 테이블은 초당 **쓰기 4,000건·읽기 12,000건**…", "계정·리전당 테이블 수 \| 초기 할당량 **2,500개**…" | 모듈 7(`M07-Database1_Summary.md`) 396행(4,000/12,000), 425~427행(감소 27회, 테이블 2,500개, 모드 전환 4회)이 같은 값을 이미 다룸. M08 2.6은 🆕(교재 밖) 확장이라 R1 보호 대상이 아님. 3.8(감소 27회)·2.5 전환 한도는 교재 대조(N.2)가 있으므로 유지 | 2.6 표는 테이블당·계정당 처리량처럼 이 모듈의 처리량 선택에 필요한 행만 남기고 나머지(2,500개, 크기 단위, 테이블 크기 무제한)는 "모듈 7 참조" 한 줄로 줄입니다. 2.5 온디맨드 추가 성질의 4,000/12,000 문장도 모듈 7 참조로 줄일 수 있습니다. 줄여도 표·출처 최소 구조는 유지됨. 대응하는 N.4 행("기타 테이블 할당량", "온디맨드 초기 처리량")도 함께 정리 |
| 권고 | R8 | ko:1310–1328(8.1 ElastiCache 형식 표), ko:1425–1474(8.5 클러스터 구성·8.6 노드 유형), en 같은 줄 | "Valkey 7.2 이상, Memcached 1.6.22 이상, Redis OSS 7.1과 호환…", "`dax.t3.small`은 시간당 24 CPU 크레딧…최대 576 CPU 크레딧" 등 | 모듈 목표는 "성능을 향상하는 DynamoDB 캐싱 옵션 검토"입니다. ElastiCache 엔진 변경(N.2)은 필요하지만 서버리스 엔진 버전 호환·노드 기반 durability, DAX 노드 유형의 CPU 크레딧 수치·보안 그룹 포트·엔드포인트 형식은 운영 세부입니다. 내용은 출처와 일치함(다시 읽어 확인) | 8.1은 엔진 세 개와 두 배포 형식 한 줄로 줄이고 형식별 표는 삭제 또는 축약. 8.6은 "고정 성능(R 계열)과 버스트 가능(T 계열)이 있고 T2는 표준, T3는 무제한 모드" 수준으로 줄이고 크레딧 예시는 링크로 대체. 8.5는 노드 수 상한·프로덕션 3노드·리전 제약 등 설계 판단 행만 남김. N.4의 "DAX 클러스터 구성", "DAX 노드 유형" 행도 같이 줄임 |
| 권고 | C7 | ko:1580, en:1580 (N.5 "GSI의 다중 속성 키") | "도입 시점과 쿼리 방법은 확인하지 않아 2.4절 표에는 반영하지 않았습니다" | DynamoDB 문서 이력(`DocumentHistory.html`)에 "Multi-attribute keys for secondary indexes", **April 16, 2026** 항목이 있음(search_table로 확인). 모듈 7 ko:1332 N.4는 같은 CreateTable 근거로 "GSI의 다중 파티션 키·정렬 키 지원"을 이미 적음. builder 보고서 3.6도 "날짜 확인 못함"으로 둠 | N.5 행을 날짜(2026-04-16 문서 이력)와 모듈 7 N.4 참조로 고치거나, 모듈 7이 다루므로 M08에서는 행을 빼고 "모듈 7 참조" 한 줄로 둡니다. 2.4 표에 넣을지는 범위 판단(모듈 7이 다루므로 넣지 않는 쪽 권장) |

### 4.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | R6(판단 보류) | ko:163·205·254·407·508·726·916·1036, en 같은 줄 | "2KB 항목 하나를 읽는 데 1 RCU가 부과된다고 말할 때는…", "흔한 오해 \| 실제 동작", "감소는 "언제든 하루 최대 4번"이 아니라…", "잘못 쓰기 쉬운 형태" | 본문에 "교재는", "슬라이드 N", "강사 노트", "책에는" 같은 명시적 대조 문구는 없음(grep 확인). 다만 교재 문장을 따옴표로 인용해 부정하는 2단 구조가 남아 있어 `HANDOFF-tone-rewrite.md` 3.1("2단 구조 → 하나의 지식 서술로 통합")과 어긋날 여지가 있음. M06 검증(20261222-0619)도 "흔한 오해" 머리글을 참고로만 둠 | 정책 판단이 필요해 등급을 올리지 않음. 6장 사용자 판단 표 참조 |
| 참고 | C2 | `README.md`, M16 2.1 표 M08 행 | M16 (25, 10, 12, 2, 1) / deprecations (18, 12, 5, 0, 1) | `check_consistency.py` | M16 재집계 때 맞춤(cross-module-notes M08-1에 이미 있음) |
| 참고 | L7 | `pipeline/facts/citations/M08.json` `dotnet-v4-async-createtable` | `fetched_with: web_fetch` | 이 페이지(`example_dynamodb_CreateTable_section.html`)를 이번에 MCP `read_documentation`으로 읽어 `.NET (v4)` 예제의 `CreateTableAsync`, `BillingMode.PAY_PER_REQUEST`, `ResourceInUseException` 처리를 확인함 | 다음 수정 때 MCP로 다시 읽고 `fetched_with: mcp`로 바꾸면 게이트 경고가 사라짐 |
| 참고 | L7 | ko:409·1499, en 같은 줄 | "`DynamoDbClient.createTable`은 **요청 객체 또는 빌더 `Consumer`** 를 받는 오버로드만 있으므로" | 출처 줄 `ddb-en-client-gs-ddbtable.html`에는 오버로드 목록이 없음. citations `java-v2-createtable-response`의 recheck_note가 "DynamoDbClient 페이지"를 근거로 들지만 그 URL은 기록되어 있지 않음 | `DynamoDbClient.html`(docs.aws.amazon.com/java/api) URL을 citations에 기록하고 출처 줄·N.1 근거에 더함 |
| 참고 | 판단 보류 | ko:645–659 (4.3 bulk put items) | — | `BulkPutItems.Considerations.html` "Bulk writes bypass DAX, so items cached in DAX stay stale until their DAX TTL expires" | 8장(DAX)과 연결되는 사실이라 4.3 표에 한 행 더할 수 있음. 필수 아님. 4.3 나머지 내용(입력 필수 항목, 테이블 상태, 성능 계층, 항목별 조건, OutputType, `MaxWriteRequestUnits` 최소 1,024, 한도 5/5/1/100GB/1TB/50,000/5GB, 글로벌 테이블 미지원, 지표)과 문서 이력 2026-11-05는 문서와 모두 일치. 모듈 3단계(데이터 로드) 범위 안 |
| 참고 | 판단 보류 | builder 보고서 3.6(범위 밖 제외 목록) | — | 문서 이력에 제외 목록에 없는 항목이 있음: Bulk Executor for DynamoDB(2026-08-06), `dynamodb:ReturnValues` 조건 키(2026-10-13), DynamoDBMapper 낙관적 잠금(2026-08-24, Java 1.x), 글로벌 테이블 복제본 분리(2026-10-20), 스트림 타임스탬프 읽기(2026-10-14), 벡터 인덱스 할당량(2026-10-26) | 모두 M08 학습 목표 밖이거나 지원 종료 SDK여서 넣지 않는 것이 맞다고 봄. 보고서 제외 목록에만 더하면 됨 |
| 참고 | R3 | ko:1539, en:1539 (N.4 "Java 2.x의 세 인터페이스") | "`queryPaginator`·`scanPaginator` 자동 페이지 매김" | 본문 7.1에는 이 내용이 없음(3.6 코드에 `listTablesPaginator`만 있음). 사실은 `ProgrammingWithJava.html` Pagination 절과 일치 | N.4 요약에서 빼거나 7.1에 한 줄 더함 |
| 참고 | 판단 보류 | `deprecations/M08.yaml` `dotnet-sync-dynamodb-methods`(changed), `elasticache-memcached-redis-only`(changed) | — | .NET: v4 문서상 .NET Framework 4.7.2 빌드는 동기 호출도 지원하므로 교재 동기 코드가 모든 대상에서 틀린 것은 아님(builder가 범위를 한정해 적음). ElastiCache: 교재 서술("Memcached 또는 Redis 프로토콜을 준수하는 서버 노드")은 노드 기반 클러스터에는 지금도 맞고, 엔진 이름·서버리스 형식이 더해짐. 모듈 7도 같은 항목을 변경으로 둠 | 두 항목 모두 changed 유지 의견. 6장 표 참조 |
| 참고 | 판단 보류 | ko:224, en:224 (2.5 버스트 용량) | "사용하지 않은 읽기·쓰기 용량을 **최대 5분(300초)** 까지 보유합니다" | `burst-adaptive-capacity.html`: "DynamoDB **currently** retains up to five minutes…", "these burst capacity details might change in the future". citations는 `time_sensitive`로 기록됨 | 본문에 "문서는 이 값이 바뀔 수 있다고 밝힙니다" 한 구절을 더하면 시점 의존이 드러남. 필수 아님 |

## 5. 확인한 것 (문제 없음)

- **partial 4건·time_sensitive 1건 처리**: `secondary-index-quotas`(GSI 20 조정 가능, 10GB 근거 이동, 2.4 출처 줄 갱신) 확인. `rcu-wcu-consumption`·6.2: WorkingWithItems("dependent on the size of the existing item (or a minimum of 1)… 1 if the condition fails")와 read-write-operations("existing item or a new one… 310 KB for the new item") 두 서술을 정확히 옮겼고 단정 범위가 문서와 맞음. N.4·N.5 행과도 맞음. `transactions`·7.5: `TransactWriteItems` 4MB는 "applies to the request itself, not to the stored size", `TransactGetItems`는 "aggregate size of the items… 4 MB"로 표가 일치. `java-sdk-v1-eos`: ProgrammingWithJava는 종료일과 블로그 링크만 적고, 블로그에 유지 관리 모드 2024-07-31·종료 2025-12-31이 있음. 발표일 삭제가 맞음. `burst-adaptive-capacity`: 5분(300초) 현재 값 일치.
- **deprecations 25→18건**: 뺀 8건(`failed-conditional-write-1-wcu`, `lastevaluatedkey-means-more-data`, `putitem-attribute-value-null`, `dax-write-ops-missing-transactwriteitems`, `dotnet-document-model-null-assignment`, `listtables-no-pagination-mention`, `boto3-resource-interface-m08`, `legacy-conditional-parameters-m08`)의 판단을 문서로 다시 확인함. 조건 실패 쓰기는 WorkingWithItems가 교재("없으면 1 WCU")와 일치하고 read-write-operations와 서술이 갈려 두 표기 공존 → 등재 안 함이 규칙에 맞음. `LastEvaluatedKey`·`ListTables`는 교재 절차가 지금도 참(Query.Pagination·ListTables API). 빈 값은 BatchWriteItem 문서가 "Attribute values must not be null"이라 적어 교재와 모순되지 않음. DAX 쓰기는 DAX.concepts 4개·DAX.consistency 5개로 공존. 문서 모델 null 대입은 문서가 다루지 않음(N.5). boto3 리소스·레거시 파라미터는 M08 교재에 없음. 사실은 모두 N.4·N.5에 남아 빠진 것이 없음(단, 7.4 교재 코드 변경 기록은 차단 2번 제안 참조). `java-createtableresult` changed→incorrect, 문자열 인자 항목 분리도 교재 코드 오류라 맞음.
- **N장 ↔ deprecations 양방향 1:1**: N.1 12행 ↔ incorrect 12건, N.2 5행 ↔ changed 5건, N.3 1행 ↔ ended 1건. 상태와 절이 모두 맞음(C3 통과).
- **cross-module-notes 행 13**: M07이 "모듈 8 참조"로 줄인 트랜잭션(작업 수·크기·용량 → 7.5), 프로젝션 합산 한도(2.4), GSI·LSI 비교표(2.4, 쿼리 범위·처리량·프로젝션·추가삭제), boto3 스레드 안전성(7.6)이 M08에 있고 2026-12-22 문서와 일치(C7 통과).
- **L4 지원 종료 표시**: Java 1.x가 나오는 3.1 표, 3.6, 7.1, N.3 모두 종료일(2025-12-31)과 대체(2.x)가 그 자리에 있음. 3.6의 1.x 문법은 바로 뒤에 종료 표시와 2.x 대체 코드가 있음.
- **DynamoDB 수치·한도·기본값**: RCU/WCU, 4KB·1KB 올림, 400KB, 16MB, 25/100개, 키 길이 2,048/1,024바이트, 52개 예시, 1MB 페이지, IN 100개, GSI 20·LSI 5·프로젝션 100, 10GB, 2,500/10,000, 40,000/80,000, 감소 4·27회, 모드 전환 4회, 온디맨드 4,000/12,000, 파티션 3,000/1,000, 트랜잭션 100·4MB·10분, DAX 11노드·3노드·500테이블·8111·TTL 5분·적중률 90%·T3 24/20%/576, ListTables 100·1~100 모두 일치.
- **액세스 키 마스킹**: M08 ko·en에 액세스 키 예시가 없음(해당 없음).
- **ko·en 대응(L6)**: 줄 단위 숫자·인라인 코드 비교에서 차이는 한국어 월·횟수 표기 차이뿐. en에만 있는 대조 문구 없음.
- **날짜 없는 시점어(L5)·"교재 이후"·301/200 표현**: 위반 없음. "더 새로운 서비스 기능"은 boto3 문서 원문("newer service features") 인용. 4.3은 "교재 이후" 대신 문서 이력 날짜만 적음.
- **C5 검증일**: ko·en 표기 설명 2026-12-22, citations `verified_on` 2026-12-22, `rechecked_on` 전부 2026-12-22, deprecations `verified_on` 2026-12-22.
- **C6 제목**: `navigationTree.js` ko "모듈 8: 데이터베이스 작업 처리" / en "Module 8: Processing Your Database Operations", 두 H1, README 표가 같음.

## 6. 사용자 판단이 필요한 항목 (의견 포함)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | 차단 3번(Java 확장 클라이언트 `NoteId` 유형) 수정 방향 | (가) 데이터 클래스 `noteId`를 숫자 타입으로 바꿔 테이블 `N`과 맞춤 (나) `String` 유지하고 이 예제만 다른 테이블로 분리 | (가). 문서가 이미 "N으로 통일"을 선언했고 교재 원문도 setter가 `Integer`여서 숫자 쪽이 교재 의도에 가깝습니다. N.1 확장 클라이언트 행과 deprecations replacement를 같이 고칩니다 |
| 2 | 7.4 교재 코드의 `note["Favorite"] = null;` 줄 | (가) 뺀 채로 두고 N장에 "교재 코드에서 뺐다"고 명시 (나) 줄을 되살리고 "문서로 동작을 확인하지 못함" 주석을 붙임 | (나). 근거 없이 교재 코드를 지운 상태라 수강생이 대조할 때 설명이 필요합니다. 되살리면서 `REMOVE` 대안을 그대로 두는 편이 교재 대조와 정확성을 함께 지킵니다 |
| 3 | R6 판단 보류(교재 문장을 인용해 부정하는 "흔한 오해" 표 구조) | (가) 현행 유지 (나) 전 모듈 윤문 단계에서 하나의 지식 서술로 통합 | (나). 사실 문제는 아니므로 이번 수정에서는 고치지 말고 윤문 묶음에서 전 모듈 기준을 정해 일괄 처리하는 편이 일관됩니다 |
| 4 | `dotnet-sync-dynamodb-methods`·`elasticache-memcached-redis-only`의 changed 분류 | (가) changed 유지 (나) 지금도 부분적으로 참이므로 N.4로 이동 | (가). 두 항목 모두 교재 서술의 적용 범위가 실제로 좁아졌고(.NET 8 이상·.NET Standard에서 동기 불가, 엔진 이름·서버리스 형식 변화) builder가 범위를 문서대로 한정해 적었습니다. 모듈 7의 ElastiCache 분류와도 맞습니다 |

## 7. 검증 불가

없음. 본문 출처 50개를 모두 다시 읽었습니다.

## 8. 판단 보류 목록

| 항목 | 이유 |
|---|---|
| R6 암묵적 대조 구조(4.3 참고 1행) | 명시적 대조 문구 규칙에는 걸리지 않고 정책 판단이 필요 |
| bulk put items의 DAX 우회 서술 추가 | 필수 아님, 범위 판단 |
| 문서 이력 미기재 제외 항목 | 범위 밖으로 보지만 보고서 기록만 필요 |
| .NET 동기·ElastiCache changed 분류 | 6장 4번 |
| 버스트 용량 시점 의존 표기 | citations에 time_sensitive로 남아 있어 필수 아님 |
