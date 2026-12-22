# M10 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M10 API 관리: `webapp/public/content/M10-Gateway_Summary.md`(ko), `webapp/public/content/en/M10-Gateway_Summary.md`(en), `pipeline/facts/citations/M10.json`, `pipeline/facts/deprecations/M10.yaml` |
| 범위 | `바뀐 절만`. `git diff 66faf69..55e9fbd`에 나온 절(2.2, 2.3, 2.4, 3.4, 3.7, 3.8, 4.4, 4.5, 4.6, 6.2, 6.3, 7.1, 7.4, 7.6, 8.3, 9.1~9.5)과 deprecations·citations 변경분. 바뀐 H2가 2·3·4·6·7·8·9장으로 문서 대부분이어서, 바뀐 H3 절의 출처를 대상으로 삼았습니다 |
| 기준 커밋 | `fd82f04` (`git log -1 --format=%h`). 내용 커밋은 `55e9fbd`이고 `fd82f04`는 builder 보고서 해시 기록만 바꿨습니다(M10 콘텐츠·facts 변경 없음) |
| 이전 산출물 | `.agents/reviews/verify/20261222-0906-M10/report.md`·`findings.json`(FAIL 차단 4·권고 11), builder 수정 보고서 `.agents/tasks/builder/20261222-0917-M10-fix-round1.md`(처리표는 참고만 하고 항목마다 직접 확인) |
| 다시 읽은 출처 | **28개 URL.** tier1 27개는 AWS Documentation MCP(`read_documentation`·`read_sections`·`search_table`), tier2 1개(카나리 블로그)는 `web_fetch`. 바뀐 절의 출처 26개 전부와, 바뀐 문장의 근거를 확인하려고 함께 읽은 `models-mappings.html`(9.5 본문 링크)·`api-gateway-api-integration-types.html`(3.5 출처) |
| 검증일 | 2026-12-22 |

모듈 범위(학습 목표): API Gateway 구성 요소 설명, AWS 서비스와 통합하는 리소스 개발, 요청·응답 처리 구성, 테스트와 배포. 8장(관측 가능성)은 🆕 장입니다. 윤문 전이라 절차 5(문체 잔존)는 하지 않았습니다.

## 2. 판정

**PASS (차단 0)**. 권고 6, 참고 7(판단 보류 1 포함).

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M10-Gateway_Summary` | 통과 3/3 (facts/citations, ko, en). 경고 1건은 `citations/M08.json[dotnet-v4-async-createtable]`(M08 몫) |
| `python3 pipeline/check_parity.py M10-Gateway_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 22건. M10 몫은 M16 ko·en 2.1 표 M10 행 두 줄 `문서 (25, 12, 8, 5, 0) / deprecations (14, 10, 3, 1, 0)`뿐이고 나머지는 다른 모듈과 README입니다. 지시대로 M16 재집계 몫의 `참고`로 둡니다(N1) |

## 4. 이전 지적 해소 여부

### 4.1 차단 4건

| # | 지적 | 판정 | 직접 확인한 것 |
|---|---|---|---|
| B1 | 3.4 `REQUEST` 401 조건(L1) | **해소** | ko·en 297행과 `lambda-authorizer-renamed` claim이 [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) "Choosing a type of Lambda authorizer"의 "clients must include all of them in every request, whether or not authorization caching is turned on … returns a `401 Unauthorized` … without calling the Lambda authorizer function"과 같습니다. `verdict: partial`, `recheck_note`에 전·후가 있습니다 |
| B2 | 3.8 `DeleteRestApi` 엣지 한정(L1) | **해소** | 관리 작업 표를 지우고 ko·en 439행 한 문장으로 줄였습니다. [Amazon API Gateway quotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html): "The following fixed quotas … These quotas can't be increased", `CreateDeployment` "1 request every 5 seconds per account / No"와 일치. `account-throttle-quota` claim의 `DeleteRestApi`도 표("1 request every 30 seconds per account", 유형 구분 없음)와 일치 |
| B3 | `$elem` 실행 결과 단정(L2) | **해소** | "값이 채워지지 않습니다", "`Notes` 값이 비어 있습니다", "항상"이 ko·en·9.1·yaml·citations에서 모두 빠졌습니다. 4.5는 "어떤 값을 내는지는 문서로 확인하지 못했습니다(9.5)"로 단정을 거뒀습니다. 남은 문구의 범위 문제는 새 권고 A1로 따로 적습니다 |
| B4 | Stage Editor `changed`(L2) | **해소** | `stage-editor-window`가 yaml·9.2에서 빠지고 9.4 행으로 옮겨졌습니다. 7.1의 🆕 문장(ko·en 937)은 [Set up a stage for a REST API](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-stages.html) "Modify stage settings"(Stage editor로 하는 절차, Stages → 스테이지 → Stage details의 Edit … Logs and tracing의 Edit)와 일치하고, en의 "no longer matches" 대조 문구도 사라졌습니다 |

### 4.2 권고 11건

| # | 지적 | 판정 | 확인 |
|---|---|---|---|
| 1 | 2.2·2.4 헤딩·2.2 본문 🔄(L3) | 해소 | ko·en 88·98·138행 🔄 없음. 2.2의 남은 대조 문장은 새 권고 A6 |
| 2 | 빈도 문구 6곳(L3) | 해소 | 98·281·594·657·1070·1154행의 "자주 보이지만/오해하기 쉽지만/흔히 보이는/이해하기 쉽지만"(en 대응 포함) 모두 사라짐. 같은 7.4절 1066행의 "자주 나오는"은 지적 목록 밖이라 새 권고 A4 |
| 3 | 문자열 `"false"` 추측(L3) | 해소 | ko·en 536행, 9.1 행, yaml `request-validator-string-booleans`, citations `request-validator-fields` 모두 "Boolean이므로 따옴표 없이"까지만. [RequestValidator](https://docs.aws.amazon.com/apigateway/latest/api/API_RequestValidator.html) 일치 |
| 4 | yaml `console-method-execution-test` detail(L7) | 해소 | "현재 문서의 테스트 절차에는 Method Execution 창과 Client 상자가 나오지 않습니다"로 본문과 같은 범위 |
| 5 | `courseware-doc-links` "여섯 개"(L7) | 해소 | "여러 개" |
| 6 | `canary-blog` claim(L7) | 해소 | claim에 밑줄 표기 추가. 블로그 본문 "The form is "API-Gateway-Execution-Logs_<api id>/<api stage>"와 일치(`web_fetch`) |
| 7 | 3.8 관리 작업 표(R8) | 해소 | 표 삭제, 한 문장과 링크 |
| 8 | 2.3 111행 중복(R3) | 해소 | 111행 "주요 기능 대조표입니다."만 남고 134행 한 곳에 결론 |
| 9 | 6.3 끝 요약(R3) | 해소 | 삭제됨(ko·en) |
| 10 | 8.3과 M14 중복(R2) | 해소 | 8.3 표에서 두 행을 빼고 1297행 상호 참조. `M14-Observability_Summary.md` 12.1(ko 1446~1517, en 1497~)이 "켜는 단위: API 스테이지 단위. 콘솔, API, CLI"와 "통과 동작"을 실제로 담고 있어 참조가 맞습니다(C7) |
| 11 | 6.2 도입 구절(R7) | 해소 | "중요한 주의가 있습니다.", "한 가지 덧붙일 점은 로그입니다." 삭제(ko·en) |

### 4.3 판단 보류 H1~H3 처리 (이미 정해진 결정, 차단 대상 아님)

| # | 항목 | 이동 | 사실 손실 여부 |
|---|---|---|---|
| H1 | 통합 패스스루 | 9.2 → 9.4 "통합 패스스루의 세 선택지와 권장값", 3.7 🔄→🆕 | 옛 9.2 행의 세 선택지·권장값·415 모두 9.4에 있음. 새로 더한 문장 두 개에 권고 A2·A3 |
| H2 | API 키 액세스 통제 | 9.3 → 9.4 "API 키와 액세스 통제" | 9.4 행에는 "대신 IAM 역할·Lambda 권한 부여자·Cognito 사용자 풀을 쓰라"는 대체 수단이 없지만 본문 7.6(ko·en 1176) 모범 사례 행에 그대로 있어 사실이 빠지지 않았습니다(참고 N2). 옛 행의 "API 키는 클라이언트 식별과 사용량 계획 연결에만 씁니다"는 문서보다 좁은 서술이었으므로 빠진 것이 맞습니다 |
| H3 | `$elem` 템플릿 | 9.1 → 9.5 "`#foreach` 없이 `$elem`을 참조하는 매핑 템플릿" | 옛 9.1·9.5 두 행의 내용이 새 9.5 행에 모두 있고, [Mapping template transformations](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings.html)의 `"dogId" : "dog_"$elem.id` → `"dog_1"`도 문서와 일치 |
| B4 | Stage Editor | 9.2 → 9.4 "스테이지 설정 화면(Stage editor)" | Stage details(캐시·제한·방화벽·인증서)와 Logs and tracing(로깅 수준·Data tracing·Detailed metrics·액세스 로깅·X-Ray) 구분, 재배포 안내 차이(9.5) 모두 문서와 일치. 옛 행의 사실이 빠지지 않았습니다 |

### 4.4 N장 ↔ deprecations (C3)

양방향 1:1 성립합니다. 상태와 절도 맞습니다.

| 절 | 행 | yaml `state` | 대응 id |
|---|---|---|---|
| 9.1 | 10 | `incorrect` 10 | `method-authorization-two-values`, `http-api-mock-integration`, `request-validator-string-booleans`, `canary-settings-string-values`, `canary-on-new-stage`, `stage-variable-lambda-alias-syntax`, `slide13-resource-list-mismatch`, `slide14-mock-passthrough-cell`, `slide18-payload-key-mismatch`, `courseware-doc-link-spaces` |
| 9.2 | 3 | `changed` 3 | `swagger-to-openapi`, `throttling-two-basic-types`, `console-method-execution-test` |
| 9.3 | 1 | `discouraged` 1 | `mapping-templates-over-proxy` |
| — | 0 | `ended` 0 | 9.3 첫 줄 "지원이 종료된 항목이 없습니다"와 일치(L4 점검 대상 없음) |

합계 14건(교재 오류 10, 변경 3, 비권장 1, 지원 종료 0). en 9.1~9.3 표 행 수도 같습니다(`check_parity.py` 일치). 본문 🔄 표기(3.4, 3.5, 4.4, 5.1, 6.2, 7.2, 7.3, 7.4, 7.6)는 모두 9.1~9.3의 남은 행에 대응하고, 옮긴 네 항목을 가리키던 🔄는 남아 있지 않습니다.

## 5. 발견

### 5.1 차단

없음.

### 5.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:584, ko:647, ko:1407 / en:584, en:647, en:1407 (4.5·4.6·9.5), `citations/M10.json:322`(`mapping-template-examples` claim) | ko "`$elem`은 `#foreach`가 정의하는 루프 변수이고, 배열을 순회하는 공식 예제(예제 2)는 …", ko:647 "`$elem`은 `#foreach` 안에서 씁니다", 9.5 "공식 예제에서 배열 순회는 `#foreach` ... `#end`로 표현하고 …(예제 2)", claim "배열 순회 예(예제 2)" | [Examples using variables for mapping template transformations](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-mapping-variable-examples.html) 예제 2는 `#foreach($type in $allParams.keySet())`·`#foreach($paramName in $params.keySet())`로 **요청 파라미터 맵의 키**를 순회하고, 루프 변수는 `$type`·`$paramName`입니다. 배열도 `$elem`도 나오지 않습니다. [Mapping template transformations](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings.html)는 `#foreach` 없이 `$elem`을 씁니다. 따라서 "`$elem`은 `#foreach`가 정의하는 루프 변수"를 일반 사실로 말하는 AWS 문서는 없고, "배열을 순회하는 예제 2"는 예제의 대상과 다릅니다. en:584 "The documentation does not say what … produces"는 ko "문서로 확인하지 못했습니다"보다 강한 단정입니다 | ko:584 → "아래 두 번째 형태에서 `$elem`은 `#foreach($elem in $inputRoot.Notes)`가 정의하는 루프 변수입니다. 공식 예제 2는 중첩 `#foreach`로 요청 파라미터 맵의 키를 순회하고 `#end`로 닫으며 `$foreach.hasNext`로 쉼표를 넣습니다. `#foreach` 없이 `$elem`을 쓴 템플릿이 어떤 값을 내는지는 문서로 확인하지 못했습니다(9.5)". ko:647 → "4.5절의 두 번째 형태처럼 `#foreach`로 `$inputRoot.Notes`를 순회하는 형태입니다". 9.5 행과 claim의 "배열 순회"를 "요청 파라미터 맵 순회(중첩 `#foreach`)"로. en은 같은 뜻으로 옮기고 584의 "does not say"를 "We could not confirm from the documentation"으로 맞춥니다 |
| 권고 | L7 | ko:418, ko:1395 / en:418, en:1395 (3.7 본문, 9.4 "통합 패스스루의 세 선택지와 권장값" 행) | "프록시 통합에서는 API Gateway가 전체 요청을 백엔드로 전달하며 패스스루 동작을 수정할 수 없습니다", 9.4 "프록시 통합에서는 패스스루 동작을 수정할 수 없습니다" | 두 곳이 인용한 [Method request behavior for payloads without mapping templates](https://docs.aws.amazon.com/apigateway/latest/developerguide/integration-passthrough-behaviors.html)를 2026-12-22에 다시 읽었고 프록시 통합에 대한 문장이 없습니다. 같은 뜻의 전제는 3.5의 출처 [Choose an API Gateway API integration type](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-integration-types.html)에 있습니다(`AWS_PROXY`·`HTTP_PROXY`: "you do not set the integration request or the integration response. API Gateway passes the incoming request …"). 418행은 이전부터 있던 문장이고 9.4 행은 이번에 새로 쓴 문장입니다. 교재(슬라이드 14 표 프록시 행)와도 같은 내용이라 사실 오류로 보지 않고 출처 귀속 문제로 둡니다 | 두 곳을 문서 표현으로 바꿉니다: "프록시 통합(`AWS_PROXY`·`HTTP_PROXY`)은 통합 요청·통합 응답을 설정하지 않고 API Gateway가 요청을 그대로 백엔드로 전달합니다". 3.7 출처 줄에 integration-types 링크를 더하고, 9.4 행 근거 칸에도 같은 링크를 더합니다(ko·en). `integration-passthrough-three-options` 또는 `integration-types` claim에 이 문장의 근거를 적습니다 |
| 권고 | L3 | ko:1395 / en:1395 (9.4 같은 행) | "`NEVER`와 `WHEN_NO_TEMPLATES`는 매핑되지 않은 콘텐츠 유형을 `415 Unsupported Media Type`으로 거부합니다" | 같은 문서: `WHEN_NO_TEMPLATES`는 "If a template is defined when this option is selected, … will be rejected with an HTTP 415", 예제 3(템플릿 없음)에서 `WHEN_NO_TEMPLATES`는 모든 콘텐츠 유형을 변환 없이 전달하고 `NEVER`만 415로 거부합니다. 본문 3.7 표는 조건을 바르게 적었고 9.4 요약만 조건을 뺐습니다 | "템플릿이 하나라도 정의되어 있으면 `WHEN_NO_TEMPLATES`와 `NEVER`는 매핑되지 않은 콘텐츠 유형을 415로 거부하고, 템플릿이 하나도 없으면 `NEVER`만 거부합니다"(ko·en) |
| 권고 | L3 | ko:1066 / en:1066 (7.4) | "카나리 설정 코드를 쓸 때 자주 나오는 표기 문제가 있습니다." / "Canary settings code often has notation problems:" | 빈도를 말하는 문서가 없습니다. 이전 라운드 권고 2(근거 없는 빈도 문구)와 같은 유형인데 지적 목록에 없어 남았습니다 | "`percentTraffic`·`useStageCache`·`metricsEnabled`를 문자열로 적거나 따옴표가 깨지거나 닫는 중괄호가 빠지면 API 참조의 유형·JSON 형식과 맞지 않습니다." 정도로 사실만 씁니다(ko·en) |
| 권고 | R6 (경계) | ko:834 / en:834 (6.2) | "🔄 \"Method Execution 창의 Client 상자에서 TEST를 선택한다\"는 경로는 현재 문서의 절차에 나오지 않습니다." | 본문(N장 밖)에서 교재 경로를 인용해 현재 문서와 대조합니다. "교재는/슬라이드/강사 노트" 같은 단어는 없어 차단으로 올리지 않았지만, `pipeline/HANDOFF-tone-rewrite.md` 3.1("2단 구조 → 하나의 지식 서술로 통합")과 맞지 않습니다. 대조는 9.2 "콘솔 테스트 경로" 행에 이미 있습니다 | "🔄 현재 문서의 콘솔 테스트 절차는 다음과 같습니다."로 줄입니다(ko·en). 9.2 행은 그대로 둡니다 |
| 권고 | R6 (경계) | ko:98 / en:98 (2.2 끝 문장) | "\"HTTP API가 REST API보다 대기 시간이 짧다\"는 서술은 이 문서에서 확인하지 못했으므로 [9.5절]에 남겨 두었습니다." | 같은 문단 첫 문장이 이미 "대기 시간은 비교 항목으로 나오지 않습니다"라고 씁니다. 끝 문장은 본문에서 교재 주장을 인용해 대조하는 구조이고, 확인하지 못한 내용은 9.5 행에 있습니다 | 끝 문장을 지웁니다(ko·en). 9.5 첫 행은 그대로 둡니다 |

### 5.3 참고 (판단 보류 포함)

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | `M16-NewFeatures_Summary.md` 2.1 표 M10 행(ko·en) | (25, 12, 8, 5, 0) | `check_consistency.py`: deprecations (14, 10, 3, 1, 0) | M16 재집계 때 맞춤. `cross-module-notes.md` M10-4 행에 기록되어 있습니다(작업 트리 변경, 아직 커밋 전) |
| 참고 | — | ko:1396 / en:1396 (9.4 "API 키와 액세스 통제" 행) | 대체 수단 문장 없음 | [Usage plans and API keys](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html) "Instead, to control access to your API, use an IAM role, a Lambda authorizer, or an Amazon Cognito user pool". 본문 7.6(ko·en 1176)에 같은 문장이 있어 사실은 빠지지 않았습니다 | 원하면 9.4 행에 한 구절 더합니다. 고치지 않아도 됩니다 |
| 참고 | — | en:134 (2.3), en:1064 (7.4 표) | "… usage plans — most of what this module covers — …", "**Promote the canary** — copy …" | 본문 em dash(영어 윤문 규칙). 바뀐 절 안이지만 이번 수정과 무관한 문장 | 영어 윤문 단계에서 처리 |
| 참고 | L3 | ko:335 (3.5), en:749 (5.x) | "🆕 자주 헷갈리는 세 지점입니다.", "It is easy to omit the `type` property …" | 권고 A4와 같은 유형이지만 이번 범위(바뀐 절) 밖입니다 | 윤문 단계나 다음 재검증 때 같이 처리 |
| 참고 | — | ko:1385 / en:1385 (9.4 "개발자 포털과 Quick create" 행) | — | [Document history](https://docs.aws.amazon.com/apigateway/latest/developerguide/history.html)의 최신 항목이 "API Portal"(2026-11-23)입니다. 바뀐 절 밖이라 범위 판단은 하지 않았습니다 | 다음 재검증 때 개발자 포털 행과의 관계를 확인 |
| 참고 | — | ko·en 3.7·4.5 헤딩 🆕 | "### 3.7 통합 패스스루 동작 🆕", "### 4.5 매핑 템플릿: 요청 방향 🆕" | 두 절에는 교재 내용(패스스루 정의, VTL 설명)도 있습니다. 다만 이 문서는 절 안에 표기된 문장이 있으면 헤딩에도 같은 표기를 붙이는 관례(3.4·4.4·7.6 등)를 쓰고 있어 일관성 문제는 아닙니다 | 없음 |
| 참고 (판단 보류) | L1/L3 | 권고 A1 | "배열을 순회하는 공식 예제(예제 2)" | 예제 2의 순회 대상이 배열이 아니므로 L1(사실 오류, 차단)로 볼 여지가 있습니다. 문장이 전하려는 핵심("공식 예제의 순회는 `#foreach` … `#end`와 `$foreach.hasNext`를 쓴다")은 문서와 맞고, 이 표현은 이전 verifier 보고서의 B3 제안 문구를 그대로 옮긴 것이어서 권고(L3)로 두었습니다 | 메인 에이전트가 차단으로 다루려면 builder에 A1 수정을 함께 넘깁니다 |

## 6. 검증 불가 목록

없음. 28개 URL을 모두 읽었습니다.

## 7. 판단 보류 목록

| # | 항목 | 이유 | 의견 |
|---|---|---|---|
| H1 | 권고 A1의 등급 | 예제 2를 "배열 순회"로 쓴 것은 대상이 다르지만 문장의 핵심 주장은 맞고, 이전 verifier 제안 문구에서 왔음 | 권고 유지. 자율 진행 방침상 PASS이므로 남은 권고로 기록 |

## 8. 사용자 판단이 필요한 항목

없음. 남은 권고 6건은 자율 진행 방침("재검증이 PASS면 남은 권고는 더 고치지 않고 run-log와 최종 보고에 기록")에 따라 메인 에이전트가 기록합니다.
