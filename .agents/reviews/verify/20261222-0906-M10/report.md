# M10 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M10 API 관리: `webapp/public/content/M10-Gateway_Summary.md`(ko), `webapp/public/content/en/M10-Gateway_Summary.md`(en), `pipeline/facts/citations/M10.json`, `pipeline/facts/deprecations/M10.yaml` |
| 범위 | `전체` (윤문 전이므로 절차 5 문체 잔존은 생략) |
| 기준 커밋 | `66faf69` (`git log -1 --format=%h`). 비교 기준 `8e98db6..66faf69` |
| builder 보고서 | `.agents/tasks/builder/20261222-0851-M10-revalidation.md` (읽었고, "고침"은 직접 다시 확인함) |
| 다시 읽은 출처 | **55개 URL 전부** (본문 출처 54개 + citations에만 있는 카나리 블로그 1개). tier1 53개는 AWS Documentation MCP(`read_documentation`·`read_sections`·`search_table`), tier2 블로그 2개는 `web_fetch` |
| 검증일 | 2026-12-22 |

모듈 범위(학습 목표): API Gateway 구성 요소 설명, AWS 서비스와 통합하는 리소스 개발, 요청·응답 처리 구성, 테스트와 배포. 8장(관측 가능성)은 애플리케이션 아키텍처에 CloudWatch·X-Ray가 등장한다는 이유로 넣은 🆕 장입니다.

## 2. 판정

**FAIL (차단 4)**. 권고 11, 참고 9(판단 보류 3 포함).

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M10-Gateway_Summary` | 통과 3/3 (facts/citations, ko, en). 경고 1건은 `citations/M08.json[dotnet-v4-async-createtable]`(다른 모듈 몫) |
| `python3 pipeline/check_parity.py M10-Gateway_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 22건. M10 몫은 M16(ko·en) 2.1 표 M10 행 `문서 (25, 12, 8, 5, 0) / deprecations (18, 11, 5, 2, 0)` 두 줄뿐이고 나머지는 다른 모듈과 README. 지시에 따라 `참고`로만 둡니다 |

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 | ko:297, en:297 (3.4 Lambda 권한 부여자 표 `REQUEST` 행), `citations/M10.json:132`(`lambda-authorizer-renamed` claim) | "캐싱을 켜면 지정된 자격 증명 소스가 없거나 `null`이거나 비어 있으면 함수를 호출하지 않고 `401 Unauthorized`를 반환합니다" / "With caching on, if a specified identity source is missing…" | [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html): "If you specify identity sources for a `REQUEST` authorizer, clients must include all of them in every request, **whether or not authorization caching is turned on**. If a specified identity source is missing, null, or empty, API Gateway returns a 401…" | 조건을 바꿉니다. ko "자격 증명 소스를 지정하면 권한 부여 캐싱 여부와 관계없이 모든 요청에 포함해야 하고, 하나라도 없거나 `null`이거나 비어 있으면 함수를 호출하지 않고 `401 Unauthorized`를 반환합니다", en 같은 뜻으로. citations claim도 같은 문장으로 고치고 `verdict: partial`, `recheck_note`에 전·후를 적습니다 |
| 차단 | L1 | ko:445, en:445 (3.8 관리 작업 할당량 표), `citations/M10.json:176`(`account-throttle-quota` claim) | "`CreateRestApi` / `ImportRestApi` / `DeleteRestApi` (엣지 최적화) \| 계정당 30초에 1회" | [Amazon API Gateway quotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html) 관리 작업 표: `DeleteRestApi`는 엔드포인트 유형 구분 없이 "1 request every 30 seconds per account". "for edge-optimized API" 한정은 `CreateRestApi`·`ImportRestApi`에만 붙어 있음 | `DeleteRestApi`를 별도 행 "`DeleteRestApi` \| 계정당 30초에 1회(엔드포인트 유형 무관)"로 분리하고 엣지 최적화 행은 `CreateRestApi` / `ImportRestApi`만 남깁니다(ko·en). claim도 같이 고치고 `partial`로 기록합니다. 아래 권고 R8(이 표 축약)을 받아들이면 행 자체를 지워도 됩니다 |
| 차단 | L2 | ko:594, ko:596, ko:1349 / en:594, en:596, en:1349 (4.5 본문, 9.1 `$elem` 행), `deprecations/M10.yaml:89`(`mapping-template-elem-undefined` detail) | "흔히 보이는 다음 템플릿은 그대로 실행하면 값이 채워지지 않습니다", "(그대로 실행하면 `Notes` 값이 비어 있습니다)", "이 템플릿을 그대로 붙여 넣으면 값이 채워지지 않습니다", yaml "정의되지 않은 참조는 값이 채워지지 않으므로…기대한 출력이 나오지 않습니다" | 실행 결과를 말하는 문서가 없습니다. 오히려 [Mapping template transformations](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings.html) 예제는 `#foreach` 없이 `"dogId" : "dog_"$elem.id`를 쓰고 출력이 `"dog_1"`이라고 보여 줍니다. 본문 9.5(ko:1420)도 "문서가 금지한다고 말할 근거는 없습니다"라고 적어 본문·9.1의 단정과 어긋납니다. 또 "공식 예제에서 컬렉션 순회는 항상 `#foreach`로 시작"(ko:594, 1349, `mapping-template-examples` claim)은 예제 문서 한 페이지(예제 2의 `#foreach`) 범위를 넘는 일반화입니다(L3) | 실행 결과 단정("값이 채워지지 않습니다", "`Notes` 값이 비어 있습니다")을 지웁니다. 남길 수 있는 서술은 "`$elem`은 `#foreach`가 정의하는 루프 변수이고, 배열을 순회하는 공식 예제(예제 2)는 `#foreach` … `#end`와 `$foreach.hasNext`를 씁니다. `#foreach` 없이 `$elem`을 쓴 템플릿이 어떤 값을 내는지는 문서로 확인하지 못했습니다(9.5)" 정도입니다. "항상"을 빼고, 9.1 행과 yaml detail도 같은 범위로 줄입니다. 등재 상태는 판단 보류 H3 참조 |
| 차단 | L2 | ko:949, ko:1366 / en:949, en:1366 (7.1 🔄 문단, 9.2 "스테이지 설정 UI" 행), `deprecations/M10.yaml:215`(`stage-editor-window`, `changed`) | ko "🔄 '배포가 완료되면 **Stage Editor 창**에서 설정한다'는 흐름 대신, 현재 문서는…", en "…no longer matches the documented flow", yaml "이름 자체가 사라진 것은 아니고 설정 위치가 바뀐 것입니다" | [Set up a stage for a REST API](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-stages.html) "Modify stage settings": "The following steps show you how to do so using the **Stage editor** of the API Gateway console", 이어서 캐시·스로틀·로깅 설정. 교재(슬라이드 30 노트)는 "Stage Editor를 사용하여 캐싱 활성화, 요청 제한 사용자 지정, 로깅 구성"이라고 적어 현재 문서와 같은 이름·같은 용도입니다. "설정 위치가 바뀌었다"는 이전 화면 배치를 보여 주는 문서 없이 단정한 것입니다. en은 ko보다 더 강하게("no longer matches") 써서 문장 수준 차이도 있습니다 | `agent-delegation` 자율 진행 표("지금도 참인 교재 서술을 `changed`로 등재한 항목 → 등재하지 않고 N.4/N.5로")대로 `stage-editor-window`를 deprecations와 9.2에서 빼고, 9.4에 "스테이지 설정 화면(Stage editor): Stages → 스테이지 → Stage details / Logs and tracing의 Edit 두 곳, 재배포 안내 차이는 9.5" 행을 둡니다. 7.1의 🔄를 🆕로 바꾸고 문장을 "현재 문서의 Stage editor 절차는 Stages 창에서 스테이지를 고른 뒤 Stage details와 Logs and tracing의 Edit 두 곳으로 나뉩니다"처럼 대조 없이 씁니다(ko·en 같은 뜻). M16 2.1 집계와 M16 ko 504행은 재집계 때 맞춥니다(참고 N2) |

### 4.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:88, ko:98, ko:138 / en 같은 줄 (2.2·2.4 헤딩 🔄, 2.2 본문 🔄) | "### 2.2 API Gateway가 만드는 API는 세 가지입니다 🔄", "### 2.4 WebSocket API 작업 🔄", "🔄 'HTTP API가 REST API보다 대기 시간이 짧다'는…" | 표기 설명(ko:22–23): 🔄는 "교정한 항목, 9장에 모음", "외부 문서로 판별할 수 없는 항목은 표기를 붙이지 않고". 2.2의 대기 시간은 9.5(ko:1418)의 미검증 항목이고, 2.4에는 9.1~9.3·deprecations에 대응 항목이 없습니다(9.5 ko:1427은 번역 품질 문제) | 2.2·2.4 헤딩과 2.2 본문의 🔄를 뺍니다(2.4의 🆕 표는 그대로). 2.2는 🆕 문장이 없으면 표기 없이 두고, 게이트 5번(🆕/🔄 섹션 출처)은 출처가 이미 있어 영향 없습니다 |
| 권고 | L3 | ko:98, 281, 594, 657, 1070, 1154 / en 같은 줄 | "자주 보이지만", "오해하기 쉽지만", "흔히 보이는 다음 템플릿", "흔히 보이는 템플릿도", "이해하기 쉽지만" (en "It is easy to assume", "The commonly seen template") | 근거 없는 빈도 주장이고 사실상 교재 대조 문구를 돌려 쓴 것입니다(교재 대조는 N장에만, `pipeline/HANDOFF-tone-rewrite.md` 3.1 "사실만 남기고 대조 프레임 제거") | 사실만 씁니다. 예: ko:281 "`PutMethod` API 참조에서 `authorizationType`은 필수 파라미터이고 유효값은 다섯 개입니다", ko:1154 "현재 문서는 제한 설정을 네 가지로 나누고 적용 순서를 명시합니다", ko:594·657 "다음 템플릿은 `$elem`을 반복 지시자 없이 참조합니다" |
| 권고 | L3 | ko:546, ko:1348 / en:546, en:1348, `deprecations/M10.yaml:35` | "문자열 `\"false\"`로 적으면 JSON에서 참으로 취급될 수 있어 의도와 다르게 동작할 위험이 있습니다" | [RequestValidator](https://docs.aws.amazon.com/apigateway/latest/api/API_RequestValidator.html)는 두 필드가 Boolean이라는 것만 적습니다. 문자열을 넣었을 때 API Gateway가 참으로 처리하는지 거부하는지는 문서에 없습니다 | "API 참조에서 두 필드는 Boolean이므로 따옴표 없이 씁니다"까지만 남기고 "참으로 취급될 수 있어" 부분을 지웁니다(ko·en·yaml). 교재 오류 판정은 "타입이 Boolean"만으로 성립합니다 |
| 권고 | L7 | `deprecations/M10.yaml:202` (`console-method-execution-test` detail) | "Method Execution 창과 Client 상자는 이전 콘솔의 UI 입니다" | 본문(ko:844, ko:1365)은 "현재 문서의 절차에 나오지 않습니다"로 이미 낮췄지만 yaml은 그대로입니다. [Use the API Gateway console to test a REST API method](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-test-method.html)는 이전 콘솔에 대해 말하지 않습니다 | yaml detail을 본문과 같은 범위("현재 문서의 테스트 절차는 Resources 창 → 메서드 → Test 탭이고 Method Execution 창의 Client 상자는 나오지 않는다")로 고칩니다 |
| 권고 | L7 | `citations/M10.json:581` (`courseware-doc-links` claim) | "교재 노트의 URL 문자열 중 여섯 개는 … 공백이 들어가 있어"(괄호 안에는 9개 페이지 나열) | 같은 claim 안에서 개수가 맞지 않습니다. 본문 9.1(ko:1356)·yaml detail은 "여러 개"로 씁니다 | claim의 "여섯 개"를 괄호 목록과 맞는 수로 고치거나 "여러 개"로 바꿉니다 |
| 권고 | L7 | ko:1421, en:1421 (9.5 실행 로그 그룹 이름 행), `citations/M10.json:538`(`canary-blog`) | "(AWS 컴퓨팅 블로그의 카나리 예제는 밑줄 표기를 씁니다)" | [카나리 블로그](https://aws.amazon.com/blogs/compute/performing-canary-deployments-for-service-integrations-with-amazon-api-gateway/) 본문 "The form is "API-Gateway-Execution-Logs_<api id>/<api stage>"로 맞습니다. 다만 `canary-blog` claim에 이 내용이 기록되어 있지 않습니다 | claim에 로그 그룹 이름 표기(밑줄)를 한 문장 더합니다 |
| 권고 | R8 | ko:439–447 / en 같은 줄 (3.8 관리 작업 할당량 표) | "관리 작업 자체에도 할당량이 있고 모두 상향 불가입니다. 자동화 스크립트를 쓸 때 걸립니다." + 7행 표 | 학습 목표(구성·통합·요청 처리·테스트·배포)에 직접 닿지 않는 제어 플레인 API 호출 빈도 나열입니다 | 표를 지우고 "관리 API 호출에도 고정 할당량이 있습니다(`CreateDeployment` 계정당 5초에 1회 등)" 한 문장과 [Amazon API Gateway quotas] 링크로 줄입니다(약 −9줄, ko·en). 차단 L1(DeleteRestApi)도 함께 해소됩니다. 본문 표 수는 5개 이상 유지됩니다 |
| 권고 | R3 | ko:111, ko:134, ko:1216 / en 같은 줄 | "이 모듈이 다루는 기능 대부분이 REST API 전용이라는 점을 확인해 두면 좋습니다." / "**이 모듈이 REST API를 쓰는 데는 이유가 있습니다.** … 대부분 REST API에만 있기 때문입니다." / 8장 도입 "모두 REST API 전용이거나…" | 같은 절(2.3) 안에서 같은 결론을 두 번 씁니다 | ko:111의 뒤 문장을 지우고 ko:134 한 곳에만 둡니다(ko·en) |
| 권고 | R3 | ko:894 / en:894 (6.3 끝) | "즉 Mock 통합은 200 상태 코드에만 응답하는 것이 아니라, 위 예처럼 500이나 조건부 상태 코드도 반환할 수 있습니다." | 바로 위 세 예제가 이미 보여 준 내용의 요약 반복이고, "200에만 응답하는 것이 아니라"는 교재 대조 프레임입니다 | 문장을 지웁니다(ko·en) |
| 권고 | R2 | ko:1299–1311 / en 같은 줄 (8.3 X-Ray 추적) | "이미 추적 중인 서비스에서 API를 호출하면 … 추적을 통과시킵니다", 활성화 단위 | M14(`M14-*.md` 12.1, ko:1508–1515 근처)가 API Gateway 트레이싱 설정·추적 통과를 따로 다룹니다 | 8.3을 "스테이지 단위로 켜는 X-Ray 추적은 REST API의 세 엔드포인트 유형 모두 지원합니다. 설정과 추적 통과 동작은 모듈 14 12.1절 참조" 정도로 줄이는 것을 검토합니다. 9.4 행은 남깁니다 |
| 권고 | R7 | ko:855, ko:857 / en 같은 줄 (6.2) | "중요한 주의가 있습니다.", "🆕 한 가지 덧붙일 점은 로그입니다." | 정보 없이 길이만 늘리는 도입 문장 | 두 도입 구절을 지우고 바로 사실로 시작합니다("🆕 Test 결과의 Logs는 …") |

### 4.3 참고 (판단 보류 포함)

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | `webapp/public/content/M16-NewFeatures_Summary.md:83` (ko·en) | M16 2.1 표 M10 행 (25, 12, 8, 5, 0) | `check_consistency.py`: deprecations (18, 11, 5, 2, 0) | M16 재집계 때 맞춤. `cross-module-notes.md` M10-2에 이미 있음. 차단 B4·판단 보류 H1~H3을 반영하면 값이 더 바뀝니다 |
| 참고 | C4 | `M16-NewFeatures_Summary.md:503–504, 591` | "API Gateway **Method Execution** 창…", "API Gateway **Stage Editor** 창", "통합 패스스루 조건 두 가지" | M10-2 메모는 404~416, 516, 592~593, 820~823행만 적고 503~504·591행은 적지 않았습니다 | 이 verifier는 새 행을 추가하지 않습니다. builder가 B4·H1을 처리할 때 M10-2 상태 칸에 503~504·591행을 덧붙이도록 메인 에이전트가 판단 |
| 참고 | — | ko:1401 (9.4 "개발자 포털과 Quick create" 행) | 개발자 포털·Quick create | builder 보고서는 Developer portals를 "범위 밖"으로 제외했다고 적었으나 9.4에는 이전부터 있던 행이 남아 있고 본문 절은 없습니다(N장 항목이므로 R 판정 대상 아님) | 그대로 두어도 됨. 범위 판단을 통일하려면 builder가 이유를 보고서에 적습니다 |
| 참고 | — | cross-module-notes 행 9 | M10 2.3 JWT·Cognito 행 | [Choose between REST APIs and HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html) 권한 부여 표(JWT REST·HTTP Yes, Cognito Yes¹ "You can use Amazon Cognito with a JWT authorizer"), M02 ko:339·341과 일치 | 처리 확인. M12 몫은 M10-1로 대기 |
| 참고 | — | 전체 | 액세스 키 예시, `ended` 항목 | 본문에 AWS 액세스 키 예시가 없어 5~8번째 문자 `#` 마스킹 점검 대상이 없습니다. deprecations에 `ended` 0건이고 9.3이 "지원이 종료된 항목이 없습니다"라고 적어 L4 점검 대상도 없습니다 | 없음 |
| 참고 | — | en:1070 | "the canary is not a separate stage — it is …" | 본문 em dash(영어 윤문 규칙) | 영어 윤문 단계에서 처리 |
| 참고 (판단 보류) | C3 | ko:1364 / en:1364 (9.2 "통합 패스스루" 행), ko:410, `deprecations/M10.yaml:233` (`passthrough-two-conditions`, `changed`) | 교재 "비프록시 통합을 사용하면 … 다음 조건에서 변환 없이 백엔드로 전달할 수 있습니다: ① Content-Type 불일치 ② 매핑 템플릿 미정의" | [Method request behavior for payloads without mapping templates](https://docs.aws.amazon.com/apigateway/latest/developerguide/integration-passthrough-behaviors.html): 세 선택지(`WHEN_NO_MATCH`·`WHEN_NO_TEMPLATES`·`NEVER`). 교재의 두 조건은 앞의 두 선택지에서 지금도 참이고("~할 수 있습니다"), 교재 표도 "패스스루 동작을 선택할 수 있습니다"라고 적습니다. yaml detail도 "교재 ①에 해당 … 교재 ②에 해당"이라고 씁니다. 교재가 틀렸다는 근거가 약합니다 | 의견: builder가 뺀 7건과 같은 기준이면 N.4로 옮기는 것이 맞습니다(9.2 행 → 9.4 "패스스루 설정의 세 선택지와 권장값", 3.7의 🔄 → 🆕). 사용자 판단 표 H1 |
| 참고 (판단 보류) | C3 | ko:1375 / en:1375 (9.3 "API 키로 API 액세스 통제" 행), `deprecations/M10.yaml:263` (`api-keys-for-access-control`, `discouraged`) | 교재 "고객이 선택된 API에 액세스할 수 있도록 사용량 계획과 API 키를 구성", "API 키가 메서드를 호출하게 하려면 API Key Required를 true로" | [Usage plans and API keys](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html) 모범 사례 "Don't use API keys for authentication or authorization". 같은 페이지와 [concepts](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-basic-concept.html)는 "You can use API keys together with Lambda authorizers … to control access"라고도 씁니다. 교재는 API 키를 인증 수단으로 권하지 않았고 액세스 제어 메커니즘 목록(IAM·리소스 정책·CORS·Lambda 권한 부여자)에도 넣지 않았습니다 | 의견: builder가 `usage-plan-quota-for-cost-control`을 뺀 기준("교재가 권하지 않은 항목")과 같으면 N.4로 옮깁니다. "API Key Required"를 액세스 통제로 읽으면 유지할 수 있습니다. 사용자 판단 표 H2 |
| 참고 (판단 보류) | C3 | `deprecations/M10.yaml:89` (`mapping-template-elem-undefined`, `incorrect`), ko:1349 | 교재 템플릿 `$elem`을 `#foreach` 없이 참조 | 차단 B3의 근거와 같습니다. 공식 문서 예제도 같은 패턴을 쓰므로 "교재 오류"의 문서 근거는 "배열 순회 예제가 `#foreach`를 쓴다"는 것뿐입니다 | 의견: 정책("교재가 틀렸다는 근거 없이 등재하지 않음")에 따르면 9.1·deprecations에서 빼고 9.5로 옮기고, 본문 4.5·4.6에는 `#foreach` 형태를 "배열을 순회하는 형태"로 🆕 표기해 남기는 쪽이 안전합니다. 유지하려면 detail을 B3 제안 범위로 줄입니다. 사용자 판단 표 H3 |

## 5. builder 보고서 항목 직접 확인

| 항목 | 확인 결과 |
|---|---|
| refuted 1건 `mapping-template-variables` | 확인. [Variables for data transformations](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-mapping-template-reference.html) "Calling `$context.authorizer.claims` returns the whole claims map", JWT 권한 부여자 문장도 있음. ko·en 4.7(ko:699) 반영됨 |
| partial 7건 | `apigateway-three-api-types`(최대 수십만 건 동시 호출) 확인. `apigateway-rest-vs-http`(JWT·Cognito 행) 확인. `method-authorization-types`(다섯 개) 확인. `access-control-mechanisms`(JWT 추가) 확인. `caching-ttl-and-size`(압축 크기 적용) 확인. `stage-definition-and-settings`(재배포 안내 차이) 확인, 다만 "Stage editor" 명칭 확인 결과는 차단 B4로 이어짐. `logging-execution-vs-access`(`{UUID}_REPLACED_INVALID_REQUEST_ID`, 하위 페이지 분리) 확인 |
| not_found 3건 | 교재 원문(`pipeline/extracted/M10.txt` 427·442·580행)에서 내부 모순 확인. 공식 문서로 판별할 성질이 아니라는 판정에 동의 |
| deprecations 25→18건, 뺀 7건 | 7건 모두 타당합니다. `endpoint-type-default-regional`: 교재 문맥이 콘솔이고 [Step 2: Create a REST API](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-rest-new-console.html) "Keep API endpoint type set to Regional". `custom-authorizer-renamed`: 교재가 이미 현재 이름 사용. `canary-promote-mechanism`: 승격 결과 서술은 지금도 참. `http-integration-vpc-wording`: `HTTP_PROXY`+`VPC_LINK`로 프라이빗 엔드포인트 통합은 문서와 같음. `usage-plan-quota-for-cost-control`·`stage-variables-for-sensitive-data`·`data-tracing-in-production`: 교재가 권하지 않음. 7건의 정보는 모두 9.4(ko:1402~1410)에 옮겨져 있어 사실이 빠지지 않았습니다. 같은 기준을 적용하면 남은 항목 중 `stage-editor-window`(차단 B4), `passthrough-two-conditions`(H1), `api-keys-for-access-control`(H2)도 검토 대상입니다 |
| N장 ↔ deprecations 양방향 1:1 | 성립. 9.1 11행 = incorrect 11, 9.2 5행 = changed 5, 9.3 2행 = discouraged 2. 상태와 절도 맞습니다 |
| 새 🆕 (3.4 JWT, 8.1 CloudWatch Logs 전송, 9.4 행) | 3.4 JWT 문단: 발급자 10·대상 100·추가 클레임 10(상향 불가), 401/403 조건, 서명 알고리즘 6개, 세 엔드포인트 유형, 선택 기준 모두 [JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-jwt-authorizer.html)·[REST API quotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-execution-service-limits-table.html)와 일치. 문서 이력 날짜(2026-11-17, 2025-11-21)는 [Document history](https://docs.aws.amazon.com/apigateway/latest/developerguide/history.html)와 일치하고 "교재 이후" 표현은 없습니다. 8.1 전송 문단은 [Execution logging](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-execution-logging.html)과 일치 |
| 날짜 없는 시점어, 301·200 표현 | "최신·최근·새로운·예정"을 날짜 없이 쓴 곳 없음("latest version"은 문서 인용). 리다이렉트 서술 없음 |
| 검증일 | ko·en 표기 설명 2026-12-22, citations `verified_on`·deprecations `verified_on` 2026-12-22, `rechecked_on` 59건 모두 2026-12-22. 제목은 `navigationTree.js`·H1·README 표가 같음 |

## 6. 검증 불가 목록

없음. 55개 URL을 모두 읽었습니다.

## 7. 판단 보류 목록

| # | 항목 | 이유 | 의견 |
|---|---|---|---|
| H1 | `passthrough-two-conditions` (changed) | 교재의 두 조건이 지금도 참이라 "변경"의 근거가 약함 | N.4로 이동 |
| H2 | `api-keys-for-access-control` (discouraged) | 교재가 API 키를 인증 수단으로 권하지 않음. "API Key Required"를 액세스 통제로 읽느냐에 달림 | N.4로 이동(뺀 7건과 같은 기준) |
| H3 | `mapping-template-elem-undefined` (incorrect) | 공식 문서 예제도 같은 `$elem` 패턴을 쓰고 출력 값을 보여 줌 | 9.5로 이동하고 본문 교정 형태는 🆕로 유지. 유지한다면 B3 제안 범위로 축소 |

## 8. 사용자 판단이 필요한 항목 (메인 에이전트가 자율 진행 표로 결정)

| # | 항목 | 선택지 | verifier 의견 | 해당 자율 진행 방침 |
|---|---|---|---|---|
| H1 | 통합 패스스루 `changed` 유지 여부 | 유지 / N.4로 이동 | N.4로 이동 | "지금도 참인 교재 서술을 `changed`로 등재한 항목 → 등재하지 않음, N.4 또는 N.5로" |
| H2 | API 키 액세스 통제 `discouraged` 유지 여부 | 유지 / N.4로 이동 | N.4로 이동 | 같은 기준(교재가 권하지 않은 항목)을 builder가 비권장 3건에 이미 적용함 |
| H3 | `$elem` 템플릿 `incorrect` 유지 여부 | 유지(서술 축소) / 9.5로 이동 | 9.5로 이동 | "교재가 틀렸다는 근거 없이 등재하지 않음" |
| B4 | Stage Editor `changed` | 차단이므로 수정 필수. 이동 위치만 선택: N.4 / N.5 | N.4(현재 문서의 화면 구성과 재배포 안내 차이를 더한 점으로 기록) | 같은 방침 |

모두 반영하면 M10 deprecations는 (총 14, 교재 오류 10, 변경 3, 비권장 1, 지원 종료 0)이 됩니다. 이 값은 M16 재집계 때 `check_consistency.py`로 맞춥니다.
