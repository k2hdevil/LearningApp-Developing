# M08 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | M08 데이터베이스 작업 처리. `webapp/public/content/M08-Database2_Summary.md`(ko), `webapp/public/content/en/M08-Database2_Summary.md`(en), `pipeline/facts/citations/M08.json`(66건), `pipeline/facts/deprecations/M08.yaml`(19건) |
| 범위 | `바뀐 절만`. `git diff 02dc72c..1c3ec68`에 나온 절: 2.5(용량 모드·전환 한도), 2.6, 3.5 출처 줄, 7.2, 7.3, 7.4, 7.5(PartiQL), 8.1, 8.5, 8.6, 9.1, 9.2, 9.4, 9.5와 citations 신규 9건·수정 2건, deprecations 신규 1건·수정 1건. 절차 1~4. 5(문체 잔존)는 윤문 전이라 생략 |
| 기준 커밋 | `b304b46` (`git log -1`). 콘텐츠 변경 커밋은 `1c3ec68`이고 `b304b46`은 builder 보고서 해시 기록만 바꿈 |
| 이전 산출물 | verifier `.agents/reviews/verify/20261222-0907-M08/report.md`·`findings.json`(FAIL, 차단 3·권고 5), builder `.agents/tasks/builder/20261222-0923-M08-fix-round1.md` |
| 다시 읽은 출처 | 28개. 바뀐 절의 본문 출처 URL 22개 전부(표본 없음)와 검증용 6개(.NET v4 API 참조 `TTable`·`GetItemAsync(Primitive, Primitive, GetItemOperationConfig, CancellationToken)`·`ToAttributeUpdateMap`, Java API 참조 `Key.Builder`·`IntegerAttributeConverter`, `DocumentHistory.html`). 모두 `docs.aws.amazon.com`이고 AWS Documentation MCP로 읽음. 예외: `DynamoDbClient.html`은 MCP가 메서드 표를 돌려주지 않아 같은 URL을 HTTP로 받아 `createTable(...)` 시그니처만 추출함 |
| 오늘 날짜 | 2026-12-22 |

## 2. 판정

**PASS (차단 0)**. 권고 3, 참고 5.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M08-Database2_Summary` | 통과 2 · 실패 0. 경고는 ko·en 각 5건 "지원 종료 항목 'AWS SDK for Java 1.x'(·Document API) 등장"뿐(이전과 같음. 표시는 이전 검증에서 L4로 확인, 이번 수정에서 해당 줄 변경 없음). `dotnet-v4-async-createtable` `web_fetch` 경고는 사라짐 |
| `python3 pipeline/check_parity.py M08-Database2_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 22건(전체). M08 관련: M16(ko·en) 2.1 표 M08 행 문서 (25, 10, 12, 2, 1) / deprecations (19, 13, 5, 0, 1), README 수치. 지시대로 `참고`(M16 재집계 때) |

## 4. 이전 지적 처리 확인

| 이전 등급 | 코드 | 지적 | 판정 | 확인 내용 |
|---|---|---|---|---|
| 차단 | L2 | 7.5 PartiQL "파티션 키를 지정하지 않으면 전체 스캔" | **해소** | ko:1244·en:1244 "`SELECT` 문의 `WHERE` 절에 파티션 키에 대한 등호(`=`) 또는 `IN` 조건이 없으면 전체 테이블 스캔이 될 수 있습니다." `ql-reference.select.html` 원문 "can result in a full table scan if an equality or IN condition with a partition key is not provided in the WHERE clause"와 범위가 같음. 출처 줄·citations `partiql-select-full-scan` 있음 |
| 차단 | L1·C8 | 7.4 .NET 문서 모델 예제가 복합 기본 키에 파티션 키만 넘김 | **해소** | `GetItemAsync("StudentA", 11, config)`(ko:1195), `note["NoteId"] = 23;`(ko:1207). GetItem·UpdateItem API "For a composite primary key, you must provide values for both the partition key and the sort key" 일치. 키 값 `StudentA`/11, `StudentB`/23은 같은 문서의 CLI 예제(ko:670, 989, 1219)와 맞음. N.1 13번째 행(ko:1492) ↔ deprecations `dotnet-document-model-key-missing-sortkey`(incorrect) 1:1. replacement 문자열이 코드와 같음. `note["Favorite"] = null;` 줄을 교재 주석과 함께 되살리고 "문서로 확인하지 못했다(9.5절). 확실한 방법은 아래 REMOVE 절" 주석을 붙임(ko:1208–1210). N.1 행·N.5 행(ko:1567)·deprecations detail이 "줄을 그대로 두었고 동작은 확인하지 못함"으로 서로 맞음 |
| 차단 | C8 | 7.2·7.3 Java 확장 클라이언트 `NoteId`가 `String` | **해소** | `private Integer noteId;`(ko:1066), `public Integer getNoteId()`(1076), `public void setNoteId(Integer noteId)`(1078), `note.setNoteId(9)`(1114), `.sortValue(9)`(1122). 3.1 `ScalarAttributeType.N`(273), 3.3 .NET `ScalarAttributeType.N`(335), 3.4 CLI `AttributeType=N`(384), 301행 "N으로 통일"과 일치. 7.2 오해 표 "올바른 방식"(1039), N.1 확장 클라이언트 행(1491), deprecations `enhanced-client-note-class-inconsistency` replacement가 모두 `Integer`·`setNoteId(9)`로 같은 방향. 코드도 문서상 맞음: `Key.Builder.sortValue(Number sortValue)` "Numeric value to be used for the single sort key", `IntegerAttributeConverter` "This stores values in DynamoDB as a number"(아래 권고 2) |
| 권고 | L7 | 2.5 용량 모드 표·전환 한도·N.2 행 출처 | **해소** | 출처 줄에 `provisioned-capacity-mode.html`("charged based on the hourly read and write capacity you have provisioned")과 `API_CreateTable.html`("We recommend using `PAY_PER_REQUEST` for most…", "We recommend using `PROVISIONED` for steady workloads with predictable growth…", `BillingMode` Required: No)을 더함. N.2 근거 열도 더함. citations `capacity-modes` 축소·신규 2건 일치 |
| 권고 | L7 | N.4 보조 인덱스 할당량 10GB 근거 | **해소** | 근거 열에 `LSI.html` 추가. "The maximum size of any item collection for a table which has one or more local secondary indexes is 10 GB" 확인 |
| 권고 | R2 | 2.5·2.6이 모듈 7과 겹침 | **일부 해소** | 4,000/12,000, 이진 단위, 테이블 수 2,500개는 모듈 7 참조로 줄임. 참조 대상도 맞음(M07 3.4절 314행 이진 단위, 3.7절 396행 4,000/12,000, 426행 2,500개). 그러나 "테이블 크기" 행은 "모듈 7에 없어 남겼다"는 builder 판단과 달리 M07 3.4절 315행 "테이블 크기 \| 실질적인 제한 없음"에 있음 → 아래 권고 3 |
| 권고 | R8 | 8.1 ElastiCache 형식 표, 8.5, 8.6 세부 | **해소** | 8.1은 엔진·배포 형식 두 행, 8.5는 노드 수·프로덕션 3노드·500테이블·리전·페일오버 등 설계 판단 행, 8.6은 계열 표와 T2 표준/T3 무제한 한 줄. 남은 값은 모두 `DAX.concepts.cluster.html`·`DAX.Burstable.html`·`WhatIs.html`과 일치. 지운 값(8111, `dax://`, `dax.t3.small` 크레딧)을 본문·N장 다른 곳에서 참조하지 않음(grep 확인). N.4 두 행도 같이 줄임 |
| 권고 | C7 | N.5 GSI 다중 속성 키 날짜 | **해소** | `DocumentHistory.html` "Multi-attribute keys for secondary indexes", April 16, 2026 확인. 모듈 7 N.4(M07:1332)가 "GSI의 다중 파티션 키·정렬 키 지원"을 다룸. 2.4 표에 넣지 않음 |
| 참고 | L7 | `dotnet-v4-async-createtable` `fetched_with` | 해소 | `mcp`로 바뀌고 게이트 경고 사라짐 |
| 참고 | L7 | `DynamoDbClient.createTable` 오버로드 근거 URL | 해소 | `DynamoDbClient.html`에 `createTable(CreateTableRequest)`, `createTable(Consumer)` 두 개뿐. 3.5 출처 줄·N.1 근거 열·citations에 기록 |
| 참고 | R3 | N.4 Java 2.x 행의 `queryPaginator`·`scanPaginator` | 해소 | N.4에서 뺌 |
| 참고 | — | 흔한 오해 표 구조, .NET·ElastiCache changed 분류, 버스트 시점 표기, bulk put DAX 우회, 제외 목록 | 결정대로 미처리 | 지시 3에 따라 차단으로 올리지 않음 |

## 5. 발견

### 5.1 차단

없음.

### 5.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L7 | ko:1198·1563, en:1198·1563 (7.4 설명 문단, N.5 ".NET 문서 모델 `GetItemAsync`의 `config` 오버로드") | "`config`를 함께 받는 오버로드의 시그니처는 문서로 확인하지 못했습니다" | AWS SDK for .NET v4 API 참조가 이 오버로드를 문서화함: `public virtual Task<Document> GetItemAsync(Primitive hashKey, Primitive rangeKey, GetItemOperationConfig config, CancellationToken cancellationToken)` (https://docs.aws.amazon.com/sdkfornet/v4/apidocs/items/DynamoDBv2/MTableGetItemAsyncPrimitivePrimitiveGetItemOperationConfigCancellationToken.html, `Table` 클래스 메서드 목록 https://docs.aws.amazon.com/sdkfornet/v4/apidocs/items/DynamoDBv2/TTable.html). 본문 코드는 맞고, "확인하지 못함"이 틀린 쪽. 참고: API 참조의 구문 표기에는 `CancellationToken` 기본값이 보이지 않지만, 같은 형식으로 표기된 `GetItemAsync(Primitive, Primitive, CancellationToken)`을 개발자 안내서가 `table.GetItemAsync(guid, datetime)`처럼 두 인자로 호출하므로 생략 호출은 문서 예제와 같은 방식임 | 7.4 문단의 마지막 문장을 "`config`까지 받는 `GetItemAsync(hashKey, rangeKey, config, cancellationToken)` 오버로드는 .NET v4 API 참조에 있습니다"로 바꾸고 출처 줄에 API 참조 URL을 더합니다. N.5 행은 빼거나 N.4로 옮깁니다. citations에 새 항목(`fetched_with: mcp`), `dotnet-v4-document-get-item-hash-range` claim의 "이 페이지에는 … 나오지 않는다"는 그대로 둬도 됨. ko·en 함께 |
| 권고 | L7 | ko:1560, en:1560 (N.5 "확장 클라이언트 예제의 이름·타입 불일치"), deprecations `enhanced-client-note-class-inconsistency` detail 마지막 문장 | "확장 클라이언트가 `Integer`를 DynamoDB `N`으로 저장한다고 적은 문서 문장은 찾지 못했습니다 … `Key.builder().sortValue(9)`처럼 숫자를 받는 오버로드도 문서에서 직접 확인하지 못했습니다" | 둘 다 문서에 있음. ① `IntegerAttributeConverter`: "A converter between Integer and AttributeValue. This stores values in DynamoDB as a number." (https://docs.aws.amazon.com/java/api/latest/software/amazon/awssdk/enhanced/dynamodb/internal/converter/attribute/IntegerAttributeConverter.html. 이 클래스는 `@SdkInternalApi`이고, `ddb-en-client-use.html`이 기본 변환기 목록으로 가리키는 `AttributeConverter`의 구현 클래스임) ② `Key.Builder.sortValue(Number sortValue)`: "Numeric value to be used for the single sort key." (https://docs.aws.amazon.com/java/api/latest/software/amazon/awssdk/enhanced/dynamodb/Key.Builder.html). 또 7.2가 이미 인용한 `ddb-en-client-use.html`의 기본 메서드 예제에 `Key.builder().partitionValue("a123").sortValue(456).build()`가 있음 | N.5 행에서 두 "확인하지 못함" 문장을 빼고, 7.2 출처 줄(또는 7.3 출처 줄)에 `Key.Builder`·`IntegerAttributeConverter` API 참조를 더합니다. 7.2 본문 문단에 "`Integer`는 숫자(`N`)로 저장됩니다" 한 구절을 더할 수 있습니다. citations `java-enhanced-client-attribute-types` claim의 "직접 적은 문장은 없다(N.5에 기록)"와 deprecations detail의 같은 문장도 고칩니다. 행 전체는 "코드 내부 불일치" 기록으로 N.5에 남겨도 됨. ko·en 함께 |
| 권고 | R2 | ko:237, en:237 (2.6 "테이블 크기" 행), ko:1519·en:1519 (N.4 "기타 테이블 할당량") | "테이블 크기 \| 실질적인 상한이 없고 항목 수·바이트 수에 제약이 없습니다" | 모듈 7 `M07-Database1_Summary.md` 315행(3.4절) "테이블 크기 \| 실질적인 제한 없음"이 같은 사실을 다룸. builder 보고서 3장 6번 "테이블 크기 무제한 행은 모듈 7에 없어 남김"은 사실과 다름. 내용 자체는 `ServiceQuotas.html` "There is no practical limit on a table's size"와 일치 | 2.6 표에서 "테이블 크기" 행을 빼고 242행 참조 문장을 "이진 단위, 테이블 크기, 계정·리전당 테이블 수 같은 그 밖의 할당량은 모듈 7의 3.4절과 3.7절에 있습니다"로 바꿉니다. N.4 "기타 테이블 할당량" 행도 같이 줄입니다. 2.6 표는 3행이 남아 표 최소 구조 영향 없음 |

### 5.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C8(판단 보류) | ko:1039, en:1039 (7.2 "잘못 쓰기 쉬운 형태" 표) | 첫 열 "`public void setNoteId(Integer noteId)`" | 같은 절 코드(ko:1078)가 바로 이 시그니처를 올바른 형태로 씀. 행의 "문제" 열(필드·getter는 `String`인데 setter만 `Integer`)과 "올바른 방식" 열(모두 `Integer`)을 함께 읽으면 모순은 아님. 다만 첫 열만 보면 지금 코드가 "잘못된 형태"로 읽힘. 사실이 다른 것은 아니어서 등급을 올리지 않음 | 첫 열을 "`String` 필드·getter와 `setNoteId(Integer)` 혼용"으로 바꾸면 헷갈림이 없어짐. "흔한 오해" 표 구조 재작성(cross-module-notes 14)과 함께 윤문 단계에서 처리해도 됨 |
| 참고 | L7 | `pipeline/facts/deprecations/M08.yaml` `dotnet-document-model-key-missing-sortkey` replacement | `GetItemAsync("StudentA", 11, config) 와 note["NoteId"] = 23;` | 권고 1을 반영하면 이 replacement는 그대로 맞음. 변경 불필요 | — |
| 참고 | L7 | ko:1562, en:1562 (N.5 ".NET 문서 모델의 동기 메서드 지원 여부", 이번에 바뀌지 않은 행) | "문서 모델의 `Table` 클래스가 동기 `GetItem`·`Update`를 노출하는지는 별도로 확인하지 않았습니다" | `TTable.html` 메서드 목록에 동기 `GetItem(Primitive, Primitive, GetItemOperationConfig)` 등이 있고 "Asynchronous operations (methods ending with Async) in the table below are for .NET 4.7.2 or higher"라고 적음. 동기 메서드의 지원 대상 플랫폼은 이 페이지만으로는 확정되지 않음 | 권고 1을 고칠 때 같은 페이지로 이 행을 좁힐 수 있음(필수 아님) |
| 참고 | L7 | `pipeline/facts/citations/M08.json` `capacity-modes` | claim에 "새 온디맨드 테이블은 초당 쓰기 4,000건·읽기 12,000건" 유지 | 본문은 모듈 7 참조로 줄였고 recheck_note가 "근거는 이 항목에 남김"이라 적음. 내용은 `on-demand-capacity-mode.html` "New on-demand tables will be able to sustain up to 4,000 writes per second and 12,000 reads per second"와 일치 | 그대로 둬도 됨 |
| 참고 | C2 | `README.md`, M16 2.1 표 M08 행 | M16 (25, 10, 12, 2, 1) / deprecations (19, 13, 5, 0, 1) | `check_consistency.py` | M16 재집계 때(cross-module-notes `M08-4`) |

## 6. 확인한 것 (문제 없음)

- **N장 ↔ deprecations 양방향 1:1(C3)**: N.1 13행 ↔ incorrect 13건, N.2 5행 ↔ changed 5건, N.3 1행 ↔ ended 1건. ko·en 행 수 같음(N.4 33행, N.5 15행 포함). 새 항목 `dotnet-document-model-key-missing-sortkey`는 `incorrect` → N.1. 상태와 절 대응 맞음.
- **2.5 온디맨드**: "직전 최고 트래픽의 두 배까지 즉시 수용"("instantly accommodates up to double the previous peak traffic"), 최대 처리량, 30분·사전 워밍 권장("We recommend that you either pre-warm your table or space your traffic growth over at least 30 minutes") 일치.
- **2.5 전환 한도**: 24시간 롤링 윈도 4회·언제든, 전환 중 이전 프로비저닝 처리량 제공 일치(`bp-switching-capacity-modes.html`, `provisioned-capacity-mode.html`).
- **2.6 남은 행**: 테이블당 40,000, 계정당 80,000(온디맨드 계정 할당량 없음), 최소 1단위는 이전 검증과 같고 이번에 바뀌지 않음.
- **7.2 새 문단**: "`int`·`long` 같은 기본형이 아니라 `Integer`·`Long` 같은 객체 타입"("should be objects types, not primitives. For example, always use `Long` and `Integer`"), "`Integer`·`String` 같은 여러 타입에 기본 변환기"("supports attribute converters for a large number of types, such as Integer, String…") 일치. "권장"이 아니라 "쓰라고 한다"로 적어 L3 없음.
- **7.3**: `createTable()` 빌더 생략 시 온디맨드(`ddb-en-client-gs-ddbtable.html`) 일치. 바뀐 문장 "숫자를 넘깁니다"는 `sortValue(Number)`와 맞음.
- **7.4**: .NET v4 개발자 안내서 `GetItemAsync(guid, datetime)` "uses the hash-and-range primary key" 일치. 객체 지속성 모델·문서 모델의 테이블 생성 불가, `DynamoDBNull`, 빈 문자열 제거, `REMOVE` 서술은 각 문서와 일치.
- **7.5**: PartiQL 기본 서술(`ql-reference.html`)과 전체 스캔 문장(`ql-reference.select.html`) 일치.
- **8.1, 8.5, 8.6**: 남긴 값 전부 문서와 일치(위 4장). "운영 값은 문서를 참고" 링크는 출처 줄과 같은 URL.
- **N.4 바뀐 행**: 보조 인덱스 할당량(LSI 5, GSI 20 조정 가능, 프로젝션 100 `INCLUDE`, 10GB), 온디맨드 즉시 수용 범위, Java 2.x 세 인터페이스(하위 수준·확장 클라이언트·Document `fromJson`·`toJson`, `@DynamoDbImmutable`, `ProgrammingWithJava.html`), DAX 클러스터 구성·노드 유형 일치.
- **C7 상호 참조**: "모듈 7 3.7절"(4,000/12,000), "모듈 7의 3.4절과 3.7절"(이진 단위, 테이블 수), "모듈 7 N.4"(GSI 다중 키)가 가리키는 내용이 실제로 그 절에 있음.
- **R6**: 본문(1장~8장)에 "교재", "슬라이드", "강사 노트", "책에는", "courseware", "slide" 없음(grep). en의 `Changes from the Courseware`는 목차·표기 설명의 9장 이름뿐.
- **L5**: 바뀐 문장에 날짜 없는 "최근·최신·새로운" 없음. 날짜는 문서 이력의 2026년 4월 16일뿐.
- **L6 ko·en**: 바뀐 줄의 숫자(11, 23, 9, 4,000/12,000 참조, 2026-04-16), 코드, 부정·긍정이 같음. en에만 있는 대조 문구 없음.
- **citations 신규 9건**: 각 claim이 읽은 페이지 내용과 일치(`partiql-select-full-scan`, `provisioned-capacity-billing`, `createtable-billingmode-recommendation`, `dotnet-v4-document-get-item-hash-range`, `getitem-composite-key`, `updateitem-composite-key`, `java-enhanced-client-attribute-types`, `java-v2-dynamodbclient-createtable-overloads`, `gsi-multi-attribute-keys-document-history`). 단 `java-enhanced-client-attribute-types`의 "N.5에 기록" 부분은 권고 2 참조.

## 7. 사용자 판단이 필요한 항목 (의견 포함)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | 권고 1·2(문서에 있는데 "확인하지 못함"으로 적은 세 곳) | (가) API 참조를 인용하고 N.5에서 뺌 (나) 그대로 둠 | (가). 본문 코드가 문서와 맞으므로 "확인하지 못함"을 남기면 수강생이 코드를 의심하게 됩니다. 모두 `docs.aws.amazon.com`이라 새 도메인 등재가 필요 없습니다. 다만 판정이 PASS이므로 기본 방침상 "남은 권고"로 기록만 하고 넘어가도 규칙 위반은 아닙니다 |
| 2 | 7.2 오해 표 첫 열(참고 1) | (가) 지금 고침 (나) 윤문 단계에서 "흔한 오해" 표 재작성 때 함께 | (나). 사실 문제가 아니고 표 구조 결정(cross-module-notes 14)과 겹칩니다 |

## 8. 검증 불가

없음. 바뀐 절의 본문 출처 22개를 모두 다시 읽었습니다.

## 9. 판단 보류 목록

| 항목 | 이유 |
|---|---|
| 7.2 오해 표 첫 열의 `setNoteId(Integer)` 표기(참고 1) | 행 전체로는 모순이 아니고 표현 문제라 C8 차단으로 올리지 않음 |
| `.NET` `CancellationToken` 인자 생략 호출 | API 참조 구문에 기본값이 표시되지 않음. 개발자 안내서가 같은 표기의 오버로드를 인자 생략으로 호출하므로 문제로 보지 않음 |
