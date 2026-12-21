# M07 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M07 데이터베이스 시작하기. `webapp/public/content/M07-Database1_Summary.md`, `webapp/public/content/en/M07-Database1_Summary.md`, `pipeline/facts/citations/M07.json`(58건), `pipeline/facts/deprecations/M07.yaml`(15건) |
| 범위 | 전체(ko·en). 절차 1~4. 5(문체 잔존)는 윤문 전이라 생략 |
| 기준 커밋 | `dff8d1d`(builder 재검증). 검증 시점 HEAD는 `b25cd51`(M06 커밋)이고 `git diff dff8d1d..HEAD`에서 M07 파일 4개는 바뀌지 않음 |
| 비교 | `git diff b85e5e6..dff8d1d -- <M07 파일>` |
| builder 보고서 | `.agents/tasks/builder/20261222-0455-M07-revalidation.md` |
| 다시 읽은 출처 | 43건. 본문 출처 URL 41개 전부(tier1 40개는 AWS Documentation MCP, tier2 `aws.amazon.com/dynamodb/pricing/`는 `web_fetch`)와 citations의 `link_check` 2건(`Limits.html`, `pricing/on-demand/`, curl로 301 뒤 200 확인). 판정 근거로 tier1 3쪽을 더 읽음: Aurora 사용자 안내서 `CHAP_AuroraOverview.html`, .NET `DeclarativeTagsList.html`, `sdk-for-javascript/v2/developer-guide/welcome.html` |

모듈 범위: 학습 목표는 DynamoDB 주요 구성 요소, DynamoDB 연결 방법, SDK 종속성·설정, 요청·응답 객체입니다. AWS 데이터베이스 옵션 비교(2장)는 교재 범위이고, DynamoDB 쓰기·쿼리 작업과 캐싱은 M08 범위입니다. 1단계 초안 대신 `pipeline/extracted/M07.txt`(원문 대장)를 대조 기준으로 썼습니다. ko 1,396줄, en 1,396줄입니다. 아래 권고를 모두 받아들이면 ko·en 각각 약 25~40줄이 줄어듭니다. 이 추정에는 R2 축약을 넣지 않았고, 축약해도 게이트 최소 구조(h2·표·코드·출처 수)는 유지됩니다.

## 2. 판정

**FAIL (차단 2)**. 차단 2, 권고 13, 참고 6입니다.

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M07-Database1_Summary` | ko·en 모두 `통과`. 경고는 지원 종료 항목 'AWS SDK for Java 1.x' 등장 알림이 로케일마다 4건씩입니다. 표시가 제대로 되었는지는 L4 항목에서 확인했고 문제가 없었습니다 |
| `python3 pipeline/check_parity.py M07-Database1_Summary` | `일치` (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 16건, exit 1. M07 관련은 `M16(ko/en) 2.1 표 M07: 문서 (15, 6, 7, 1, 1) / deprecations (15, 6, 6, 2, 1)` 2건입니다. 나머지는 M02~M06 행과 README 수치입니다. 지시에 따라 `참고`(N1)로만 둡니다 |

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 | ko:87, en:87 | "**Amazon Aurora는 RDS가 지원하는 엔진 중 하나가 아니라 별도 계열**로 분류됩니다." / "Amazon Aurora is classified as its own family, not as one of the engines RDS supports." | [What is Amazon Aurora?](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html): "Aurora is part of the managed database service Amazon Relational Database Service (Amazon RDS)." [RDS 사용자 안내서](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html): "This guide covers Amazon RDS database engines other than Amazon Aurora." [결정 안내서](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html): "nine popular engines for Amazon Aurora and Amazon RDS"이고, 서비스 표에 Aurora와 RDS가 별도 행으로 있음 | 부정문("아니라")을 지웁니다. 예: "결정 안내서는 Aurora 계열과 Amazon RDS를 별도 항목으로 소개하고 둘을 합쳐 관계형 엔진 9개로 셉니다. Aurora 문서는 Aurora를 Amazon RDS의 일부로 설명합니다." 2.1 출처 줄에 Aurora 사용자 안내서를 더하고(tier1) citations에 새 항목을 만듭니다. ko·en을 같이 고칩니다 |
| 차단 | L1 | ko:1350, en:1350 (9.2 "AWS 데이터베이스 서비스 비교 표" 행), `deprecations/M07.yaml` `aws-database-service-table`의 `detail`, `citations/M07.json` `rds-engines-excluding-aurora` | "…Aurora는 별도 계열입니다. RDS 사용자 안내서도 Aurora를 제외한 엔진을 다룹니다." / "with Aurora as its own family. The Amazon RDS User Guide also covers only the engines other than Aurora." | 위와 같은 세 문서. RDS 안내서의 문장은 Aurora를 RDS 엔진의 하나로 전제하고 Aurora를 다른 안내서로 넘긴다는 뜻이라, 교재의 "RDS가 지원하는 엔진: Amazon Aurora, PostgreSQL…"(`pipeline/extracted/M07.txt` 슬라이드 6 강사 노트)과 맞습니다. 근거를 반대로 읽었습니다 | "현재" 열과 yaml `detail`에서 Aurora 관련 주장과 RDS 안내서 인용을 뺍니다. 이 항목은 RDS 엔진 목록에 **Db2**가 있다는 점(교재 목록에는 없음)을 근거로 `changed`를 유지할 수 있습니다. Redshift는 "결정 안내서가 OLTP만 다루고 Redshift를 OLAP으로 따로 안내한다"는 범위 설명으로만 둡니다. `rds-engines-excluding-aurora`의 `claim`도 "RDS 안내서는 Aurora 외 RDS 엔진을 다루고 Aurora는 Aurora 안내서로 안내한다"로 고치고, 이 항목을 Aurora 별도 계열의 근거로 쓰지 않습니다. 같은 항목의 yaml `replacement` "시계열(Timestream)"을 본문과 같은 "Timestream for InfluxDB"로 맞춥니다. 처리 방향은 6장 표의 1번 항목을 보세요 |

### 4.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | C3 | ko:845·852·860, en 같은 줄 (5.2 🔄) | 표의 "Java, .NET, Node.js, **JavaScript SDK**" | 교재는 "AWS SDK for JavaScript in the Browser"(`extracted/M07.txt` 783행)입니다. 이번 커밋이 본문의 대조 문장("…'AWS SDK for JavaScript in the Browser'가 아닙니다")을 지웠지만 9장 행과 deprecations 항목을 만들지 않아, 교재 표기가 기록 없이 바뀐 상태입니다(content-rules 3). [Programmatic interfaces](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.SDKs.Interfaces.html): "Document interfaces are available in the AWS SDKs for Java, .NET, Node.js, and JavaScript SDK"(v3 API 참조로 링크) | 9.2에 "문서 인터페이스 지원 SDK 표기" 행을 더하고 yaml에 `changed` 항목을 만듭니다(교재 "AWS SDK for JavaScript in the Browser" → 문서 "JavaScript SDK", v3 문서로 링크). "in the Browser"를 JavaScript SDK v2와 같은 것으로 보는 문서 근거는 찾지 못했으므로 v2 지원 종료(`ended`)로는 등재하지 않습니다. 6장 표 2번 |
| 권고 | C3 | ko:349, en:349 (3.5 표) | 이번 커밋에서 "생성되는 인덱스" 열(정렬되지 않은 인덱스 / 정렬된 인덱스)을 삭제 | 교재 슬라이드 강사 노트(`extracted/M07.txt` 398~399행)에 있는 서술입니다. builder 보고서 3.3은 "어느 문서에서도 확인되지 않음"이라고 적었지만, 9.5에 행이 없어 교재 서술이 기록 없이 사라졌습니다 | 9.5(검증하지 못한 항목)에 "교재의 '기본 키 속성 기반 정렬되지 않은/정렬된 인덱스 생성' 서술은 문서에서 확인하지 못해 본문에서 뺌" 행을 더하고 ko·en을 맞춥니다. 6장 표 3번 |
| 권고 | R6 | ko:302·449·546·552, en 같은 줄 | "(\"다중 값 형식\"이 아닙니다)", "RCU·WCU는 온디맨드가 아니라 …", "(단순히 \"스칼라 속성\"이 아닙니다)", "\"항목 컬렉션의 총 크기는 10GB를 초과할 수 없다\"는 제약은 조건 없이 늘 적용되는 것이 아니라 …" | `pipeline/HANDOFF-tone-rewrite.md` 3.1("교재는 X라고 하지만 Y" → "Y")과 M01 지적 패턴. "교재는", "슬라이드" 같은 명시 문구는 없어서 차단으로 올리지 않았습니다. 대조 내용은 9.1에 이미 있습니다 | 부정·대조 부분을 지우고 사실만 남깁니다. 예: "세 번째 범주의 공식 문서 이름은 세트 형식(Set Types)입니다." / "RCU·WCU는 프로비저닝된 용량 모드의 단위입니다." / 괄호 삭제 / "항목 컬렉션 10GB 제약은 LSI가 하나 이상 있는 테이블에만 적용됩니다." |
| 권고 | R6, R3 | ko:195~199, ko:255, en 같은 줄 | "#### 지연 시간 표현 … '10밀리초 미만'이라는 표현이 문서에 있는지는 확인하지 못했습니다", "문서가 기술하는 파티션 추가 할당 조건은 위 표의 두 가지입니다." | 2.5 표의 "지연 시간이 짧은 쿼리" 행이 같은 사실을 이미 적습니다. 남은 문장은 교재 표현과 견주는 문장과 메타 서술이고, 같은 내용이 9.5에 있습니다 | `#### 지연 시간 표현` 소절(출처 줄 포함)과 3.2의 마지막 문장을 지웁니다. 2.5 표에 출처가 필요하면 표 아래에 Introduction 출처 줄 하나만 둡니다 |
| 권고 | R6, R3 | ko:685, ko:807, en:685·807 | "예전 화면 캡처와 달리 기본 설정으로 만든 테이블이 온디맨드 모드가 됩니다." (4.2와 4.6에서 거의 같은 문장이 되풀이됨) | 문서 안 반복이고, "예전 화면 캡처"는 교재 화면을 가리키는 암시적 대조입니다 | 4.6의 문장을 지우고 4.2의 문장은 "3.13.5부터 기본 설정으로 만든 테이블은 온디맨드 모드입니다"로 줄입니다 |
| 권고 | R6, L3 | ko:896, en:896 | "언어별 하위 수준·상위 수준 API의 네임스페이스를 흔히 다음과 같이 정리합니다." / "commonly summarized as follows" | "흔히"는 근거가 없는 일반화이고, 교재 표라는 사실을 감춘 표현입니다 | "아래 표는 언어별 하위·상위 수준 네임스페이스를 정리한 것으로, Java 열은 AWS SDK for Java 1.x 기준입니다." 같은 중립 서술로 바꿉니다 |
| 권고 | C3 | ko:106 (2.2 🔄), ko:753 (4.4 🔄), ko:1256·1281 (8.5 🔄와 "🔄 공식 문서 예시에서는 이 메시지가 `Table: tablename not found` 로 표기됩니다…"), en 같은 줄 | 🔄 표기에 대응하는 9장 행이 없음 | 표기 설명은 "무엇이 어떻게 달라졌는지는 9장에 모아 두었습니다"라고 약속합니다. 2.2와 4.4는 원문 대장과 비교해도 교정한 내용이 없습니다. 8.5의 문장은 예시 테이블 이름 차이(UserNote / tablename)일 뿐이고 교정이 아닙니다 | 2.2·4.4·8.5 헤딩의 🔄을 지우거나(헤딩 변경이므로 ko·en 목차와 앵커를 같이 확인), 교정 내용이 있으면 9장 행을 더합니다. 8.5의 1281행 문장은 지웁니다. 3.3의 "세트 형식" 🔄(302행)은 R6 항목대로 고치면 함께 해소됩니다 |
| 권고 | L5 | ko:976 "최신 기능 경로", ko:1101 "최신 서비스 기능이 여기로 제공됨", ko:1376·en:1376 "`CreateTable` 신규 파라미터" / "New `CreateTable` parameters" | 날짜 없는 시점어 | 문서 원문은 "newer service features"이고 en은 "newer"로 옮겼는데 ko는 "최신"이라 원문보다 강합니다. "신규 파라미터"는 기준 날짜가 없습니다 | ko는 "새로 추가되는 서비스 기능은 클라이언트 인터페이스로 제공(문서 표현: newer service features)"처럼 원문 인용임을 밝힙니다. 9.4 행 제목은 "교재 예제에 없는 `CreateTable` 파라미터" / "`CreateTable` parameters not in the courseware example"로 바꿉니다 |
| 권고 | L7 | ko:330·334·341 (3.4 표 "테이블 크기", "인코딩 … 대소문자를 구분", "가능한 짧게 유지하는 것이 모범 사례"), 출처 줄 ko:343, en 같은 줄; citations `item-size-limit`, `attribute-name-limits` | 3.4의 출처는 Constraints.html 하나뿐 | Constraints.html에는 세 문장이 없습니다. 테이블 크기는 [ServiceQuotas.html](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html) "There is no practical limit on a table's size"에, 대소문자 구분과 모범 사례는 [NamingRulesDataTypes.html](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html) "All names must be encoded using UTF-8, and are case-sensitive", "It is considered best practice to keep your attribute names as short as possible"에 있습니다 | 3.4 출처 줄에 두 페이지를 더하고(ko·en), citations의 두 항목에서 해당 문장을 떼어 올바른 URL의 항목으로 옮깁니다 |
| 권고 | L7 | ko:316, en:316 (3.3 "숫자는 정밀도 보존을 위해 네트워크 전송 시 문자열로 표현됩니다"); citations `attribute-data-types` | 3.3의 출처는 NamingRulesDataTypes.html | 이 페이지는 이유를 "to maximize compatibility across languages and libraries"라고 적습니다. "정밀도 보존"은 [Programming.LowLevelAPI.html](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.LowLevelAPI.html)의 "numbers are represented as strings to preserve precision"에 있습니다 | 3.3 출처 줄에 LowLevelAPI 페이지를 더하고 citations `attribute-data-types`의 해당 문장 근거를 바로잡습니다 |
| 권고 | L7 | ko:1009, en:1009 (6.4 "필수 속성(attribute) \| `DynamoDBTable`, `DynamoDBHashKey` 두 개뿐"); citations `dotnet-object-persistence` | 출처는 DotNetSDKMidLevel·DotNetSDKHighLevel | 두 페이지에 이 문장이 없습니다. [DeclarativeTagsList.html](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DeclarativeTagsList.html): "In the following attributes, only `DynamoDBTable` and `DynamoDBHashKey` are required." | 6.4 출처 줄에 DeclarativeTagsList를 더하고 citations에 항목을 만듭니다(새 도메인 아님) |
| 권고 | R2 | ko:135~148(2.2 ACID 표), ko:508~519·587~609(3.10 인덱스 할당량, 3.13 LSI·GSI 비교), ko:969~980(6.3 boto3 상위 수준), en 같은 줄 | 🆕 확장이 M08 절과 겹침 | M08 7.5(트랜잭션 표), M08 2.4(GSI·LSI 비교와 할당량, 프로젝션 100개), M08 7.6(boto3 리소스 인터페이스 표)이 같은 사실을 자세히 다룹니다. `cross-module-notes.md`에 이 중복을 다루는 행은 없습니다 | 한 곳에만 세부를 두고 다른 곳은 한 줄과 상호 참조로 줄입니다. M07은 "시작하기"이므로 M07을 개념 위주로 남기고 세부 한도는 M08로 넘기는 쪽을 제안합니다. 다만 M08은 아직 재검증 전이므로 어느 모듈을 줄일지는 6장 표 4번으로 넘깁니다 |
| 권고 | R8, L3 | ko:1129, ko:1246, en 같은 줄 | 7.3 "그 밖의 선택 파라미터" 9개 나열, 8.4 "응답 필드" 21개 나열 | [CreateTable API](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateTable.html)에는 `GlobalTableSettingsReplicationMode`, `GlobalTableSourceArn`도 있어 7.3 목록은 전체 목록처럼 읽히지만 일부만 담았습니다. 8.4는 "등"을 붙였지만 문서 응답 구문을 옮겨 적은 수준입니다 | 7.3은 "그 밖의 주요 선택 파라미터 … 등"으로 바꾸거나 학습에 쓰는 몇 개만 남깁니다. 8.4는 `TableStatus`, `KeySchema`, `ItemCount`, `TableSizeBytes`, `BillingModeSummary` 정도만 남기고 문서 링크로 대신합니다 |

### 4.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README, M16 2.1 표 M07 행 | `M16 2.1 표 M07: 문서 (15, 6, 7, 1, 1) / deprecations (15, 6, 6, 2, 1)` | `check_consistency.py` | M16 재집계 때 맞춥니다. `cross-module-notes.md` M07-1에 이미 적혀 있습니다 |
| 참고 | (보완) | ko:738~749, en 같은 줄 (4.3 "웹 서비스와의 차이" 표) | 차이 목록에 벡터 인덱스가 없음 | [DynamoDB local usage notes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.UsageNotes.html): "Vector indexes are not supported. `CreateTable` accepts the `VectorIndexes` parameter without error and then ignores it…" | 3.14에서 벡터 인덱스를 소개하므로 한 행을 더할 수 있습니다. 넣지 않아도 사실 오류는 아닙니다 |
| 참고 | L3 | ko:1383, en:1383 (9.4 ExtendDB 행 "왜" 열) | "로컬 개발 흐름이 달라짐" / "which changes the local workflow" | 문서는 새 로컬 개발·테스트에 ExtendDB를 권장한다고만 적습니다 | "DynamoDB local 문서가 새 로컬 개발·테스트에 ExtendDB를 권장함"으로 줄일 수 있습니다 |
| 참고 | R3 | ko:867·871, en 같은 줄 (5.2) | 표 "Java 1.x (2025년 12월 31일 지원 종료)"와 바로 아래 문장 "Java 1.x는 … 지원이 종료되었으므로 …" | L4 표시 목적의 반복 | 지원 종료 표시(content-rules 3-1)가 목적이므로 유지해도 됩니다 |
| 참고 | (기록) | `deprecations/M07.yaml` `dynamodb-stores-data-in-rows-quiz` | id가 'quiz'를 가리키지만 내용은 "Notes 열 이름" 오기 | 파일 내부 | 기능 문제는 없습니다. id를 바꾸면 다른 집계에 영향이 있을 수 있으니 그대로 두어도 됩니다 |
| 참고 | (모듈 간 메모) | `.agents/tasks/cross-module-notes.md` M07-1~3, M05-1 | builder가 더한 행 | 문서 이력 대조(M07-2 날짜 일치), yaml 건수(M07-1 일치). M08 본문에는 "DynamoDB local" 서술이 없어(`grep` 0건) M07-3은 실제로 처리할 것이 없을 가능성이 큽니다. M05-1의 M07 몫은 본문·yaml에 `boto3.amazonaws.com`이 0건이고 citations에는 `recheck_note`의 옛 주소 2건만 남아 처리된 상태입니다 | 새 행은 추가하지 않았습니다 |

## 5. 확인한 항목 (문제 없음)

| 항목 | 결과 |
|---|---|
| refuted `elasticache-engines` (2.1 ElastiCache 표) | 결정 안내서(2026-12-17 갱신) 서비스 표와 일치합니다. "Microsecond reads and sub-millisecond writes as a cache", "Durability requires a node-based cluster on Valkey 9.0 or later", MemoryDB는 "active-active writes in more than one Region", 단일 리전은 지속성을 켠 ElastiCache for Valkey. ko·en이 같습니다 |
| partial 6건 | `aws-database-lineup`(갱신일 2026-12-17, Timestream for InfluxDB, 301 이동 확인), `dynamodb-acid-transactions`(transaction-apis: TransactWriteItems 요청 4MB, TransactGetItems 항목 합계 4MB. Constraints: 고유 항목 100개·4MB), `vector-indexes`(ServiceQuotas: 기본 5개, "Yes, up to 20", GSI 할당량에 포함, 문서 이력 2026-10-26), `dynamodb-local`(ExtendDB 권장 박스), `boto3-dynamodb-customizations`·`boto3-dynamodb-guide`(Key는 KeyConditionExpression, Attr는 FilterExpression), `describetable-shape`·`describetable-index-stats-refresh`(6시간 갱신 문장은 SecondaryIndexes에 있음). 모두 본문과 맞습니다 |
| 새 🆕 | ExtendDB(문서 이력 2026-11-18, ExtendDB.html 서술 일치), GSI 기본 테이블 50TB(ServiceQuotas 표, 문서 이력 2026-11-11), 벡터 인덱스 문서 추가 2026-08-05, Timestream LiveAnalytics 신규 고객 접근 종료 2025-06-20("effective 6/20/25", 기존 고객 계속 사용, 신규 고객에게 InfluxDB 평가 권장). 날짜는 모두 문서 이력이나 공지에 있습니다 |
| DynamoDB 수치·한도·기본값 | 400KB, 1KB=1024B, 키 길이 2048/1024B, 이름 3~255자, RCU·WCU·RRU·WRU 정의와 트랜잭션 2배, 온디맨드 기본·권장, 초기 4,000 쓰기/12,000 읽기, 2배·30분, 테이블당 40,000, 계정 80,000(프로비저닝만), 감소 27회, 테이블 2,500개, 모드 전환 4회/24시간, Auto Scaling 2분·70% 권장·콘솔 기본 활성, LSI 5·GSI 20, 프로젝션 100(INCLUDE만), 10GB 항목 컬렉션(LSI 있을 때), PITR 35일·1~35일, 3 AZ·99.99%/99.999%, 최대 처리량 최소 1 단위, CreateTable GSI 20·LSI 5·GSI당 키 4+4, `BillingMode` 권장 표현("We recommend"), GetItem 기본 최종 일관성, DescribeTable 오류 500/400, HTTP 400 예외 14개와 재시도 가능 여부, 5xx 2개. 모두 문서와 일치합니다 |
| `ended` L4 (AWS SDK for Java 1.x) | 4.3 표, 5.2 표·문장, 5.3, 6.1, 6.2, 9.3 모두 지원 종료일(2025-12-31)과 대체 수단(2.x, Enhanced Client)을 적었고 출처가 [getting-started.html](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/getting-started.html)("reached end-of-support on December 31, 2025. We recommend that you migrate…")입니다. 1.x 예제 코드는 없습니다. ko·en 같습니다 |
| deprecations 등재·삭제 | 삭제한 `dynamodb-latency-10ms-wording`은 지금도 참인 교재 서술이라 빼는 것이 방침과 맞고 N.5로 옮겨졌습니다. 추가한 `timestream-liveanalytics-new-customers`(`discouraged`)는 신규 고객 접근 종료·기존 고객 계속 사용이라 `ended`가 아니고, 문서에 권장 표현("We recommend that new customers evaluate…")이 있습니다. 문제는 `aws-database-service-table`의 Aurora 부분뿐입니다(차단 2) |
| N장 ↔ deprecations | incorrect 6 ↔ 9.1 6행, changed 6 ↔ 9.2 6행, ended 1·discouraged 2 ↔ 9.3 3행. 양방향 1:1이고 상태와 절이 맞습니다(ko·en) |
| 301·200 표현 | 3.7 "301 뒤 200"이 맞습니다(curl: `pricing/on-demand/` 301 → `pricing/` 200). 5.1·8.3의 "HTTP 200"은 리다이렉트 문맥이 아닙니다 |
| ko·en | `check_parity.py` 일치. 절별 숫자 집합을 비교한 결과 달라진 것은 월 표기·수사(3개/three) 차이뿐이었습니다. 문장 수준에서 사실 차이는 찾지 못했습니다 |
| C5·C6·C7 | 표기 설명 검증일, citations `verified_on`, deprecations `verified_on`, `rechecked_on` 최댓값이 모두 2026-12-22입니다. `navigationTree.js` 제목, H1, README 표가 같습니다. 상호 참조(2.5→9.5, 3.9→3.6, 4.3→6.2, 7.3→3.7·3.8·3.14, 8.2→3.3, 4.5→9.5)가 가리키는 절에 해당 내용이 있습니다 |

## 6. 사용자 판단이 필요한 항목 (메인 에이전트가 자율 진행 표로 정할 것)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | `aws-database-service-table`(changed)에서 Aurora 근거를 뺀 뒤 항목을 남길지 | (a) Db2 포함(교재 RDS 엔진 목록에 Db2 없음)을 근거로 `changed` 유지 (b) 지금도 참인 교재 서술로 보고 등재를 빼고 9.4로 옮김 | (a)를 권합니다. 교재 강사 노트의 RDS 엔진 목록(Aurora, PostgreSQL, MySQL, MariaDB, Oracle, SQL Server)과 현재 목록(Db2 포함)이 다르고, RDS 안내서·결정 안내서가 Db2를 적습니다. "교재 이후 추가"라고 쓰지 않고 "현재 목록에 Db2가 있다"만 씁니다. Redshift는 범위 설명으로만 둡니다 |
| 2 | 5.2 "AWS SDK for JavaScript in the Browser" → "JavaScript SDK" 변경 기록 | (a) 9.2 행 + yaml `changed` 추가 (b) 본문을 교재 표기로 되돌리고 문서 표기를 병기 | (a)를 권합니다. 문서 표기와 링크 대상(v3)이 바뀐 것은 확인됩니다. "in the Browser"를 v2와 같은 것으로 보는 문서 근거가 없으므로 `ended`로는 올리지 않습니다 |
| 3 | 3.5 "생성되는 인덱스" 열 삭제 기록과 3.10 같은 종류의 문장(ko:506 "기본 키에 근거하여 인덱스를 자동으로 생성") | (a) 9.5에 행을 더하고 3.10 문장도 같은 기준으로 처리(문서가 말하는 "인덱스를 자동으로 유지·갱신"만 남김) (b) 3.10은 교재 서술로 두고 3.5만 9.5에 기록 | (a)를 권합니다. 같은 근거 수준의 교재 서술을 한쪽만 지우면 기준이 갈립니다 |
| 4 | R2 중복(트랜잭션, 인덱스 할당량·비교, boto3 리소스)을 어느 모듈에 둘지 | (a) M07을 개념·한 줄 + "모듈 8 참조"로 줄임 (b) M08을 줄임 (c) 둘 다 유지 | (a)를 권합니다. M07은 "시작하기"이고 M08이 테이블 설계·트랜잭션·상위 수준 인터페이스 절을 따로 둡니다. M08 재검증 전이므로 M08 builder에게 넘길지 함께 정해야 합니다 |

## 7. 검증 불가 · 판단 보류

| 구분 | 항목 | 이유 |
|---|---|---|
| 검증 불가 | 없음 | 출처 43건을 모두 읽었습니다 |
| 판단 보류 | ko:506 "DynamoDB는 테이블의 기본 키에 근거하여 인덱스를 자동으로 생성하고…" | 교재 문장(`extracted/M07.txt` 465행)입니다. 앞부분("기본 키에 근거하여 인덱스를 자동으로 생성")을 뒷받침하는 문서 서술은 이번에 찾지 못했지만, 틀렸다는 문서도 없습니다. L2로 올리지 않고 6장 3번으로 넘깁니다 |
| 판단 보류 | `java-sdk-using-html-path`(changed) | 교재가 인용한 `using.html`은 지금 장 목차 페이지이고 하위 페이지로 이어집니다. 교재 시점에 이 주소가 본문 페이지였는지는 확인할 수 없어, "교재가 틀렸다는 근거"로 보기에는 약합니다. 다만 이번 커밋에서 바뀐 항목이 아니고 링크 대상의 차이는 사실이므로 등급을 매기지 않았습니다 |
