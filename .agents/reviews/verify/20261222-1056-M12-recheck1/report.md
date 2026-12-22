# M12 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M12 내 애플리케이션의 사용자에게 액세스 권한 부여하기(Amazon Cognito). ko `webapp/public/content/M12-Access_Summary.md`, en `webapp/public/content/en/M12-Access_Summary.md`, `pipeline/facts/citations/M12.json`(75건), `pipeline/facts/deprecations/M12.yaml`(23건) |
| 범위 | `바뀐 절만`. `git diff f3358b2..06e907d -- <M12 파일 4개>`에 나온 절: 1장 "이 모듈에서 다루는 것", 3.2, 3.3, 3.5, 4.5(en 576 참조), 4.7, 4.11, 4.12, 5.1, 6.3, 6.5, 7.1, 7.3, 7.4, 7.7, 8.2, 8.4, 10.2, 10.3, 11.3, 11.4, 그리고 citations·deprecations 변경분 |
| 기준 커밋 | `06e907d`(builder 수정 1차). 검증 시점 HEAD는 `3b44f36`이고 그 사이 M12 파일 변경은 없음(`git diff --stat 06e907d..HEAD -- <M12 파일 4개>` 결과 없음) |
| 이전 보고서 | `.agents/reviews/verify/20261222-1034-M12/report.md` (FAIL, 차단 2·권고 10·참고 6·판단 보류 2) |
| builder 보고서 | `.agents/tasks/builder/20261222-1049-M12-fix-round1.md` (읽었으나 처리표는 믿지 않고 diff와 원문으로 직접 확인) |
| 다시 읽은 출처 | **45개 URL**(바뀐 절이 인용한 고유 URL 44개 + citations에 새로 기록된 `cognito-user-pool-settings-message-customizations.html`). 모두 tier1, 모두 리디렉션 없이 HTTP 200 |
| 읽은 방법 | 45개 전부 HTTP로 받아 본문 텍스트에서 주장별 문맥을 대조(`_workspace/verify-M12-r1/kw.py`, 캐시 `_workspace/verify-M12-r1/cache/`, git 무시 대상). 새로 근거가 된 문장 가운데 판단이 갈린 두 페이지(`cognito-user-pools-social-idp-google.html`, `cognito-integrate-apps.html`)는 AWS Documentation MCP `read_documentation`으로 다시 읽어 같은 문구를 확인함 |

모듈 범위(content-relevance-review 1단계): Amazon Cognito 사용자 풀·자격 증명 풀로 인증·권한 부여를 구현하고, 토큰(JWT)을 이해·검증하고, API Gateway 앞에 권한 부여를 세우고, 구현 모범 사례를 관찰하는 것. 실습 6(캡스톤)으로 이어짐. 문서 길이 ko·en 각 2,019줄.

## 2. 판정

**PASS (차단 0)**: 차단 0 · 권고 1 · 참고 7 · 판단 보류 1

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M12-Access_Summary` | `M12-Access_Summary.md` 통과, `en/M12-Access_Summary.md` 통과 (2개 대상 · 통과 2 · 실패 0, 링크 검사 포함) |
| `python3 pipeline/check_parity.py M12-Access_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 종료 코드 1, **집계 불일치 28건**. 전부 M16 2.1 표(M02~M13 행, ko·en)와 README 수치. M12 행: 문서 (32, 20, 6, 5, 1) / deprecations (23, 20, 1, 2, 0). M12 N장 표 ↔ deprecations 행 대응 불일치는 없음. 지시에 따라 `참고`(M16 재집계 때 처리) |

## 4. 이전 지적 처리 확인

### 차단 2건

| # | 이전 지적 | 판정 | 확인 내용 |
|---|---|---|---|
| B1 | C8/L1 4.7 "`ExplicitAuthFlows` 에 지정하는 값은 넷" | **해소** | ko·en 644행이 "로그인 방식별로 자주 쓰는 것"으로 바뀜. 653행에 `ALLOW_REFRESH_TOKEN_AUTH`·`ALLOW_CUSTOM_AUTH`, 미지정 시 기본값 `ALLOW_REFRESH_TOKEN_AUTH`·`ALLOW_USER_SRP_AUTH`·`ALLOW_CUSTOM_AUTH`, `ALLOW_CLIENT_TOKEN_AUTH`(5.5절 참조)가 추가됨. [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html) "If you don't specify a value for ExplicitAuthFlows, your app client supports ALLOW_REFRESH_TOKEN_AUTH, ALLOW_USER_SRP_AUTH, and ALLOW_CUSTOM_AUTH"와 일치. 4.7 출처 줄에 같은 API 참조가 ko·en 모두 추가됨. citations `auth-flows`(partial)·`explicit-auth-flows-api`(신설)의 claim이 본문과 맞음. 같은 문서 안의 5.5절(1024)·11.4(1999) 서술과 더 이상 모순 없음 |
| B2 | L1/C8 11.4 "리소스 서버는 도메인 필요" | **해소** | ko·en 1978행이 "토큰 엔드포인트와 managed login을 통한 OAuth 흐름에는 도메인 필요(M2M 액세스 토큰은 `GetClientToken` 으로 도메인 없이 가능)"로 바뀜. [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html) "the token endpoint requires a user pool domain … while GetClientToken requires no domain"과 일치. 5.4절(5행째)·5.5절 서술과 같음. citations `resource-server-custom-scopes` 의 `corrects_courseware`·`recheck_note` 도 같은 기준으로 고쳐짐 |

### 권고 10건

| # | 이전 지적 | 판정 | 확인 내용 |
|---|---|---|---|
| A1 | DEP Cognito Sync 등재 기준 | **해소** | `cognito-sync-closed` 와 `ended` 구분 주석이 deprecations에서 빠짐(24→23). ko·en 11.3 행 삭제, 11.4 끝(2005행)에 행 추가. 본문 3.10(450~463행)은 그대로 남아 "신규 고객에게 열려 있지 않습니다(no longer open to new customers)", 기존 고객 중단 없음·새 기능 없음, 대안 AppSync·DynamoDB, What's new 7/30·문서 이력 7/31을 표시함. [Amazon Cognito Sync availability change](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html)·[What's new](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-whats-new.html)("July 30, 2026")·[문서 이력](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-document-history.html)("July 31, 2026")과 일치. 11.5 "도입일이 문서마다 다른 항목"(2019행)도 같은 날짜 |
| A2 | C7 en:576 앵커 | **해소** | en 569행 `[Section 11.4](#114-what-this-material-adds)`. ko 대응 참조와 같은 절을 가리킴 |
| A3 | L7 출처 줄·근거 기록 ①~⑦ | **해소** | ① 7.3 출처에 `authentication-flow.html` 추가, 원문 "users can request a new identity ID at any time via the GetId API. The application is expected to cache this identity ID" 확인, citations `identity-pool-getid-cache` 신설 ② 7.7 출처에 같은 페이지 추가, "developer authentication is a shortcut around validation … Secure the secrets" 확인, `developer-auth-shortcut-warning` 신설 ③ 7.4 출처에 `iam-roles.html` 추가, "Enhanced-flow authentication requires that the IAM role be in the same AWS account … basic authentication … can request to assume a role in a different account" 확인, `identity-pool-cross-account-roles` 신설, `enhanced-vs-basic-flow` claim에서 해당 문장 제거 ④ 4.12를 Google 예시로 좁히고 출처 추가(아래 확인한 것 참조), `social-idp-list` partial·claim을 허브 페이지 내용으로 갱신 ⑤ 6.3 출처에 `amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html` 추가, "The kid is a truncated reference to a 2048-bit RSA private signing key" 확인 ⑥ 11.3 근거 칸에 App client types 추가, "isn't compatible with PKCE and doesn't return refresh tokens" 확인, `implicit-grant-pkce-incompatible` 신설 ⑦ `message-customizations-page` 신설, SMS 140자·이메일 20,000자 확인 |
| A4 | L7 4.11 재시도 미반영 | **해소** | ko·en 806행 "동기 호출과 5초" 행에 재시도 서술 추가. [Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html) "If it doesn't and if the call can be retried, Amazon Cognito may retry the call. If all retry attempts fail, the function times out … doesn't retry function calls that return an Invoke error with an HTTP status code of 500-599"와 일치. recheck_note도 실제 반영으로 고쳐짐 |
| A5 | 사실 누락 3.5 `AdvancedSecurityMode` | **해소** | ko·en 303행. [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) "If you set AdvancedSecurityMode to AUDIT or ENFORCED, your user pool tier must be PLUS and default to PLUS when not specified"와 일치 |
| A6 | L3 4.7 코드 주석 | **해소** | 주석이 "`ALLOW_USER_PASSWORD_AUTH` 는 켜지 않고 … `AllowedFirstAuthFactors` 에 `PASSWORD` 가 있으면 `USER_AUTH` 로도 평문 암호 로그인이 됩니다"로 범위를 밝힘. [Authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html) "The PASSWORD value in AllowedFirstAuthFactors includes both the plaintext-password and SRP authentication flow options", API 참조 "ALLOW_USER_AUTH … can do username-password and SRP authentication without other ExplicitAuthFlows permitting them"와 일치 |
| A7 | L2/L3 10.3 노력 열·"OIDC 라이브러리가 필요" | **해소** | 노력 열은 managed login만 "가장 적음(문서 표현: lowest-effort integration)", Amplify·AWS SDK는 `—`, 표 아래에 "나머지 방식 사이의 노력은 비교하지 않습니다"(ko·en). "OIDC 라이브러리가 필요합니다"는 [Integrating Amazon Cognito … with web and mobile apps](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html) "User pool authentication with managed login requires OpenID Connect (OIDC) libraries"에 근거가 있음(MCP로 재확인). 이전 보고서의 "문서에 없음" 전제가 틀렸고 builder가 유지한 판단이 맞음 |
| A8 | L1(범위) 8.4 `REQUEST` 행 | **해소** | 열 제목 "자격 증명 소스 검사와 캐싱", "캐싱 여부와 관계없이", "캐싱을 켜면 지정한 자격 증명 소스가 순서대로 캐시 키", `TOKEN` 행 "캐싱을 켜면"(ko·en 1742~1745). [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) "whether or not authorization caching is turned on … uses the specified identity sources, in order, to derive the authorizer's cache key", "If you turn on authorization caching for a TOKEN authorizer, the header name … becomes the cache key"와 일치 |
| A9 | R6 간접 대조 문구 | **해소** | "표지 · 어젠다 · 모듈 목표"→"모듈 목표", "요약"→"용어 정리", "이 접근은 지금도 유효합니다" 삭제, 3.2 "요약" 열 삭제, 6.3 "가장 중요한 교정"→"가장 먼저 알아 둘 점", "문서 기준으로는"→"문서는 이렇게 설명합니다", 10.2 "실습 가이드가 이 자료에 없습니다" 삭제(ko·en). N장 밖 본문에서 "교재는", "슬라이드 N", "강사 노트", "책에는", "교정"(앵커 슬러그 제외)을 다시 찾았으나 없음 |
| A10 | R3 반복 | **해소(부작용 1건)** | 3.3 표 삭제·7.4 참조, 5.1은 4.9 참조 한 줄, 7.1은 3.2 참조, 6.5·8.2는 5.4 참조로 줄임. 참조 대상 절이 실제로 그 내용을 담고 있음(3.2 230행, 4.9 733행, 5.4 25행째, 7.4 표). 다만 9장 표가 아직 5.1을 가리켜 새 권고 N1로 적음 |

### 이전 참고·판단 보류

| 이전 항목 | 현재 |
|---|---|
| en 11.2 오타 "materialsay" | 미해소(en 1949). 참고 유지 |
| deprecations `ended` 주석 아래 `discouraged` | 해소(주석 블록이 Cognito Sync와 함께 빠짐) |
| 3.5 `ALLOW_USER_AUTH` 는 Essentials 이상 | 본문 미반영, citations `explicit-auth-flows-api` 에만 기록. 참고 유지 |
| 4.10 `EmailMessage` 도 `DEVELOPER` 일 때만 | 미반영. 참고 유지(바뀐 절 아님) |
| 8.2 "유예 기간을 두는 것이 모범 사례" | 미반영(ko·en 1656). 참고 유지 |
| 판단 보류 `cognito:roles` 와 액세스 토큰 | 그대로. 판단 보류 유지 |

### N장 ↔ deprecations (C3)

| 절 | ko 행 | en 행 | deprecations |
|---|---|---|---|
| 11.1 교재와 다른 점 | 20 | 20 | `incorrect` 20 |
| 11.2 동작·기본값 변경 | 1 | 1 | `changed` 1 (`advanced-security-features-renamed`) |
| 11.3 비권장·지원 종료 | 2 | 2 | `discouraged` 2 (`implicit-grant-legacy`, `identity-pool-basic-classic-flow`) |
| (지원 종료) | 0 | 0 | `ended` 0 |
| 11.4 이 자료에서 더한 점 | 44 | 44 | (등재 대상 아님) |

합계 23건, 양방향 1:1, 상태와 절이 맞음.

## 5. 발견

### 차단

없음.

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | C7 | ko:1809, en:1809 (9장 표 "앱 클라이언트 최소 속성 권한" 행) | "… 필요한 최소 집합으로 제한하는 것이 모범 사례입니다 \| [5.1절](#51-속성)" / "… is a best practice \| [Section 5.1](#51-attributes)" | R3 정리로 5.1(ko·en 897)은 "기본값과 제한 방법은 4.9절에 있고, 모범 사례로서의 정리는 9장에 있습니다"라는 참조 한 줄만 남음. 9장 → 5.1 → 9장으로 참조가 돌고, 실제 내용(기본 전체 읽기·쓰기, `*_verified` 쓰기 불가)은 4.9(ko·en 733)에 있음 | 9장 행의 참조를 `[4.9절](#49-앱-클라이언트-퍼블릭과-기밀)` / `[Section 4.9](#49-app-clients-public-and-confidential)` 로 바꿈(ko·en). 5.1의 "9장에 있습니다" 문구는 그대로 둬도 됨 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | `check_consistency.py` | 집계 불일치 28건(M16 2.1 표·README) | 지시에 따라 참고. M12 deprecations 수치는 (23, 20, 1, 2, 0) | M16 재집계 때 |
| 참고 | 표기 | en:1949 (11.2) | "A note in the original materialsay" | 이전 보고서의 참고 항목이 남음 | "A note in the original material says" |
| 참고 | 근거 차이 | ko:653, en:653 (4.7) | "M2M 액세스 토큰을 `GetClientToken` 으로 받을 때 쓰는 `ALLOW_CLIENT_TOKEN_AUTH` 는 [5.5절]에 있습니다" | [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html)의 `ExplicitAuthFlows` Valid Values에는 `ALLOW_CLIENT_TOKEN_AUTH` 가 없음. 같은 날 읽은 [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html)는 `--explicit-auth-flows ALLOW_CLIENT_TOKEN_AUTH` 예시와 "only the ALLOW_CLIENT_TOKEN_AUTH authentication flow"를 씀. 본문은 이 값을 5.5절(개발자 안내서 근거)로 넘기고 API 목록에 있다고 쓰지 않으므로 틀린 문장은 아님. 두 문서가 서로 다름 | 고치지 않아도 됨. citations `explicit-auth-flows-api` 의 recheck_note에 "API 참조 Valid Values에는 `ALLOW_CLIENT_TOKEN_AUTH` 가 없고 개발자 안내서만 씀"을 남겨 두면 다음 재검증 때 도움이 됨 |
| 참고 | 누락 | ko·en 3.5 표, 4.7 | (없음) | API 참조: `ALLOW_USER_AUTH` 를 켜려면 사용자 풀이 Essentials 이상. 4.7 예제가 `ALLOW_USER_AUTH` 를 씀 | 이전 참고와 같음. 3.5 요금제 표에 한 행 추가 검토 |
| 참고 | 누락 | ko·en 755 (4.10) | "`EmailSubject` 는 자체 Amazon SES 구성(…`DEVELOPER`)일 때만" | [MessageTemplateType](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_MessageTemplateType.html)은 `EmailMessage` 에도 같은 조건을 둠 | 이전 참고와 같음 |
| 참고 | L3(표현) | ko·en 1656 (8.2) | "유예 기간을 두는 것이 모범 사례입니다" | HTTP API JWT 문서는 지시형("allow a grace period")이고 "best practice" 표현은 없음 | 이전 참고와 같음. "유예 기간을 두라고 안내합니다" |
| 참고 | 기록 | ko·en 3.10, 11.4 2005 | Cognito Sync를 "신규 고객 불가"로만 표시 | What's new 항목에는 "Deprecated · Amazon Cognito Sync · July 30, 2026" 라벨이 붙어 있음. deprecations에서 뺀 것은 정해진 결정(교재에 등장하지 않음)이고 본문 표시는 공지 페이지 표현과 맞으므로 차단·권고 아님 | 고치지 않음. M16 재집계 때 같은 항목을 다른 모듈·M16에서 어떻게 부르는지만 맞춤 |

### 판단 보류

| 항목 | 위치 | 이유 |
|---|---|---|
| `cognito:roles` 가 액세스 토큰에도 들어가는지 | ko·en 5.3 표, 6.4 | 이전 보고서와 같음. 바뀐 절이 아니어서 이번에 다시 판정하지 않음. [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) 문장의 범위가 모호하고 [Understanding the access token](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-access-token.html)에는 `cognito:roles` 가 없음 |

## 6. 확인한 것 (문제 없음)

- **builder가 확인을 요청한 곳.**
  - 4.12 Google 예시: [Using social identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-social-idp.html)는 이제 "Each provider has its own developer console, its own values to enter, and its own pitfalls"라며 공급자별 페이지로 연결함. 본문의 "공급자마다 개발자 콘솔과 입력할 값이 다르고"는 이 문장과 일치하고, Google 절차("register an OAuth client in the Google Auth Platform … Securely store the Client ID and Client secret … You enter these values when you add Google to your user pool")도 [Add Google](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-social-idp-google.html)과 일치함(MCP 재확인). 다른 공급자를 단정하지 않으므로 충분함.
  - 10.3 "OIDC 라이브러리가 필요합니다": 근거 있음(A7).
  - 3.2 두 번째 표: "문서의 설명" 한 열로 줄었고 내용은 그대로. 학습 흐름 문제 없음. 문장 다듬기는 윤문 단계 몫.
  - 3.3·5.1·7.1·6.5·8.2 참조: 대상 절에 내용이 있음. 3.3에는 "사용자 풀에서 넘기는 것은 액세스 토큰이 아니라 ID 토큰"이 남아 있고 [Identity pools authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html)의 공급자별 아티팩트 표와 일치. 7.1의 "두 구성 요소가 서로 통합을 요구하지 않는다"는 3.2와 [What is Amazon Cognito?](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html) "User pools don't require integration with an identity pool … Identity pools don't require integration with a user pool"과 일치. 9장 참조 하나만 권고 N1.
- **L6(ko·en).** 바뀐 줄을 모두 나란히 대조함. 수치(5초, 500~599, 140, 20,000), API·파라미터 이름, 부정·긍정, 참조 대상 절이 같음. en 11.4 Sync 행 "Not open to new customers (no longer open to new customers)"는 ko와 같은 구조.
- **L4·L5.** `ended` 항목 없음. 바뀐 절에 지난 날짜를 미래형으로 쓴 곳, 날짜 없는 "최신/최근/새로운" 없음.
- **R1·R2·R4·R5·R7·R8.** 새로 들어간 문장은 모두 모듈 범위 안이고 citations에 근거가 있음. 새로 생긴 반복·메타 서술·지나친 세부 없음. 4.7의 추가 단락은 값 세 개와 기본값만 적고 레거시·토큰 교환 값까지 나열하지 않아 R8에 해당하지 않음.
- **L7.** 새 citations 7건(`explicit-auth-flows-api`, `social-idp-google-register`, `identity-pool-cross-account-roles`, `identity-pool-getid-cache`, `developer-auth-shortcut-warning`, `implicit-grant-pkce-incompatible`, `message-customizations-page`)의 claim을 원문과 대조해 모두 일치. 판정 변경(`auth-flows`·`social-idp-list` → partial)에 recheck_note가 있음. id 75개 중복 없음. 판정 분포 confirmed 56 · partial 19.
- **C5.** 본문 검증일 2026-12-22(ko·en 25행), citations `verified_on`·새 항목 `rechecked_on` 2026-12-22, deprecations `verified_on` 2026-12-22.
- **자격 증명 형태 문자열.** 본문·citations에서 `AKIA`·`ASIA`·`AIDA` 형태 문자열을 찾지 못함. 이 보고서에도 인용하지 않음.

## 7. 검증 불가

없음. 45개 URL 모두 읽음.

## 8. 사용자 판단이 필요한 항목

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | 권고 N1(9장 참조) 처리 | (a) 이번에 고침 (b) 윤문 단계에서 함께 | PASS이므로 "자율 진행" 기본 방침상 남은 권고로 기록하고 더 고치지 않음. 한 줄짜리 앵커 교체라 윤문 단계(묶음 7~12)에서 같이 고치는 것이 부담이 적음 |
| 2 | `ALLOW_CLIENT_TOKEN_AUTH` 의 API 참조·개발자 안내서 차이 | (a) 그대로 (b) citations recheck_note에만 기록 | (b). 본문은 바꿀 필요 없음 |

## 9. 중간 산출물

`_workspace/verify-M12-r1/` (git 무시 대상): `urls.txt`(45개), `kw.py`, `cache/`(페이지 HTML·텍스트).
