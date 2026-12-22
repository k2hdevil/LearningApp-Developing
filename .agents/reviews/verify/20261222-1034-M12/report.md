# M12 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M12 내 애플리케이션의 사용자에게 액세스 권한 부여하기(Amazon Cognito). ko `webapp/public/content/M12-Access_Summary.md`, en `webapp/public/content/en/M12-Access_Summary.md`, `pipeline/facts/citations/M12.json`(68건), `pipeline/facts/deprecations/M12.yaml`(24건) |
| 범위 | `전체` (ko·en 전 장, N장 포함) |
| 기준 커밋 | `f3358b2`(builder 재검증). 검증 시점 HEAD는 `b7f27f9`이고 그 사이 M12 파일 변경은 없음(`git diff --stat f3358b2..HEAD -- <M12 파일 4개>` 결과 없음) |
| 비교 | `git diff 015ecc7..f3358b2 -- <M12 파일>` |
| builder 보고서 | `.agents/tasks/builder/20261222-1014-M12-revalidation.md` (읽었으나 "반영함" 서술은 따로 확인함) |
| 다시 읽은 출처 | **52개 URL** 전부(citations의 고유 URL 51개 + 본문에만 있는 `cognito-user-pool-settings-message-customizations.html` 1개). tier1 50개, tier2 2개. 보조로 API 참조 2개(`API_CreateUserPoolClient.html`, `authorization-endpoint.html`)를 더 읽음 |
| 읽은 방법 | tier1: AWS Documentation MCP(`read_documentation`·`read_sections`·`search_table`)로 기능 요금제, managed login, 세션 관리, What's new, Sync 공지, OAuth 그랜트, PKCE, 앱 클라이언트, 인증 흐름, 할당량을 읽음. 나머지 tier1 페이지는 컨텍스트 한도 때문에 같은 URL을 HTTP로 받아 본문 텍스트에서 주장별 키워드 문맥을 대조함(`_workspace/verify-M12/kw.py`, 캐시 `_workspace/verify-M12/cache/`). tier2 2개는 응답 코드만 확인(둘 다 리디렉션 없이 200, `link_check` 항목) |

모듈 범위(content-relevance-review 1단계): Amazon Cognito 사용자 풀·자격 증명 풀로 인증·권한 부여를 구현하고, 토큰(JWT)을 이해·검증하고, API Gateway 앞에 권한 부여를 세우고, 구현 모범 사례를 관찰하는 것. 실습 6(캡스톤)으로 이어짐. `pipeline/drafts/M12.stage1.md`는 있으나 이번 검증에서는 원문 대조에 쓰지 않음(R4는 citations 기준으로만 봄).

## 2. 판정

**FAIL (차단 2)** — 차단 2 · 권고 10 · 참고 6 · 판단 보류 2

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M12-Access_Summary` | `M12-Access_Summary.md` 통과, `en/M12-Access_Summary.md` 통과 (2개 대상 · 통과 2 · 실패 0, 링크 검사 포함) |
| `python3 pipeline/check_parity.py M12-Access_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 종료 코드 1, **집계 불일치 28건**. 전부 M16 2.1 표(M02~M13 행, ko·en)와 README 수치. M12 행: 문서 (32, 20, 6, 5, 1) / deprecations (24, 20, 1, 3, 0). M12 N장 표 ↔ deprecations 행 대응 불일치는 없음. 지시에 따라 `참고`로만 둠(M16 재집계 때 처리, cross-module-notes M12-1) |

## 4. 발견

### 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | C8 / L1 | ko:651, en:651 (표 ko·en 653–658) | "앱 클라이언트의 `ExplicitAuthFlows` 에 지정하는 값은 넷입니다." / "There are four values you specify in the app client's `ExplicitAuthFlows`." | API 참조 [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html)의 `ExplicitAuthFlows` 유효값: `ALLOW_ADMIN_USER_PASSWORD_AUTH`·`ALLOW_CUSTOM_AUTH`·`ALLOW_USER_PASSWORD_AUTH`·`ALLOW_USER_SRP_AUTH`·`ALLOW_REFRESH_TOKEN_AUTH`·`ALLOW_USER_AUTH`·`ALLOW_TOKEN_EXCHANGE_*`(그리고 레거시 값). 같은 문서 안에서도 668행 코드가 `ALLOW_REFRESH_TOKEN_AUTH` 를, 5.5절(ko·en 1026)·11.4(1996)가 `ALLOW_CLIENT_TOKEN_AUTH` 를 쓰므로 "넷"과 모순. 인용 페이지(`authentication-flow-methods`)에는 네 값만 나오지만 "넷뿐"이라고 하지 않음. citations `auth-flows` claim도 같은 과잉 일반화 | "인증 방식별로 자주 쓰는 값은 다음과 같습니다" 정도로 바꾸고, 표 아래에 `ALLOW_REFRESH_TOKEN_AUTH`(토큰 갱신)·`ALLOW_CUSTOM_AUTH`(사용자 지정 인증)·`ALLOW_CLIENT_TOKEN_AUTH`(5.5절)가 따로 있다는 한 줄과 API 참조 출처를 ko·en 함께 추가. `ExplicitAuthFlows` 를 지정하지 않으면 `ALLOW_REFRESH_TOKEN_AUTH`·`ALLOW_USER_SRP_AUTH`·`ALLOW_CUSTOM_AUTH` 가 기본이라는 문장도 같은 참조에 있음. citations `auth-flows` claim 수정 |
| 차단 | L1 / C8 | ko:1975, en:1975 (11.4 "범위 세 종류와 리소스 서버" 행) | "리소스 서버는 **도메인 필요.**" / "A resource server **requires a domain.**" | builder가 `resource-server-custom-scopes` 를 partial로 판정하며 "도메인이 없으면 리소스 서버를 만들 수 없다는 서술은 문서에 없다"고 적고 5.4절은 고쳤으나 11.4 행에 같은 단정이 남음. [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html)는 도메인을 구성하면 권한 부여 서버가 프로비저닝된다고만 하고, M2M은 `GetClientToken` 으로 도메인 없이 가능(5.4·5.5절 서술과 모순) | "토큰 엔드포인트·managed login OAuth 흐름에는 도메인 필요(M2M은 `GetClientToken` 으로 도메인 없이 가능)"로 ko·en 함께 수정 |

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | DEP(등재 기준) | `deprecations/M12.yaml` `cognito-sync-closed`, ko:1953, en:1953 (11.3) | "교재에는 등장하지 않지만 자격 증명 풀 문서가 IAM 역할의 예로 Amazon Cognito Sync를 언급하므로 상태를 명시해 둡니다." | deprecations 파일 머리 주석은 "교재에 등장하지만 … 종료·비권장·변경된 항목"을 등재 대상으로 정함. builder는 같은 재검증에서 `UnusedAccountValidityDays`·개발자 속성을 "교재에 없어" N.4로 옮겼고, M11은 교재에 없는 Step Functions Local을 지원 종료 표에서 N.4로 옮김(cross-module-notes M11-1). Cognito Sync만 교재 미등장인데 N.3·deprecations에 남아 기준이 갈림. N장 ↔ deprecations 1:1 대응 자체는 맞음 | Cognito Sync를 deprecations에서 빼고(24→23, 비권장 3→2) 11.4 행으로 옮김. 본문 3.10의 "신규 고객 불가·기존 고객 계속 사용·대안 AppSync/DynamoDB·날짜 두 가지" 표시는 그대로 유지. **사용자 판단 표 1** |
| 권고 | C7 | en:576 | "([Section 11.3](#113-discouraged-and-unsupported-items))" | ko:576은 `#114-이-자료에서-더한-점`. `UnusedAccountValidityDays` 를 N.3에서 N.4로 옮긴 뒤 en 참조만 그대로 남음(ko·en 참조 대상이 다름, `check_parity.py` 는 앵커 대상까지 비교하지 않음) | en:576을 `[Section 11.4](#114-what-this-material-adds)` 로 수정 |
| 권고 | L7 | ko·en 7.3(1436), 7.7(1604), 7.4(1485), 4.12(850), 6.3(1112), 11.3 암묵적 행(1951), 4.10(782) | 출처 줄이 실제 근거 페이지를 가리키지 않거나 citations에 기록이 없는 곳 | ① 7.3 "`GetId` 로 언제든 새 identity ID를 요청 … 캐시하는 것이 기대됩니다"는 `identity-pools.html` 에 없고 [authentication-flow.html](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html)에 있음 ② 7.7 "개발자 인증은 … 지름길 … 비밀을 보호" 경고도 `authentication-flow.html` 에 있고 `developer-authenticated-identities.html` 에는 없음 ③ 7.4 표 "계정 경계"(enhanced는 같은 계정, basic은 다른 계정 가능)는 `authentication-flow.html` 이 아니라 [iam-roles.html](https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html)에 있음(citations `enhanced-vs-basic-flow` claim도 이 페이지로 기록) ④ 4.12 "소셜 IdP를 만들기 전에 앱을 등록해 클라이언트 ID·보안 암호를 받아야"는 현재 `cognito-user-pools-social-idp.html`(공급자별 안내 링크만 있는 허브 페이지로 바뀜)에 없음. `social-idp-list` 가 `confirmed` 로 기록됨 ⑤ 6.3 "`kid` 는 2048비트 RSA 프라이빗 서명 키에 대한 잘린 참조"는 ID 토큰·JWT 개요 페이지가 아니라 [Verifying JSON web tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html)에 있음 ⑥ 11.3·yaml `implicit-grant-legacy` 의 "암묵적 그랜트는 … PKCE와 호환되지 않습니다"는 OAuth 그랜트 페이지가 아니라 [App client types](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html)("isn't compatible with PKCE")에 있고 citations에 기록 없음 ⑦ 4.10 출처 `cognito-user-pool-settings-message-customizations.html` 이 citations에 항목으로 없음(`sms-email-sending` recheck_note에만 언급) | 각 절에 실제 근거 페이지 출처 줄을 더하거나(ko·en 동시) 문장을 근거가 있는 절로 옮김. citations에 ⑥⑦ 근거를 기록하고 ③④의 claim·url을 실제 페이지에 맞춤. ④는 공급자별 하위 페이지(예: Google 추가 안내)를 찾아 근거로 쓰거나 문장을 뺌 |
| 권고 | L7 | `citations/M12.json` `lambda-triggers`, ko·en 4.11(809) | recheck_note "5초 안에 응답하지 못하고 재시도 가능하면 재시도 … 500~599 Invoke 오류는 재시도하지 않음. **본문 4.11 에 반영**" | 본문 4.11 표 "동기 호출과 5초" 행에는 재시도 서술이 없음(ko·en에 '재시도'·'retr' 없음). builder 보고서의 partial 표도 "5초 초과 시 재시도 가능 … 4.11 출처 URL" 이라고 적음 | 4.11 "동기 호출과 5초" 행에 "응답하지 않고 재시도 가능한 호출이면 다시 시도할 수 있고, 모든 재시도가 실패하면 시간 초과. 500~599 Invoke 오류는 재시도하지 않음"을 ko·en 함께 넣거나, recheck_note에서 "본문 반영"을 지움 |
| 권고 | 사실 누락 | ko·en 3.5(310) | (없음) | deprecations `feature-plans-added`(삭제됨)와 옛 N.2 행에 있던 "`AdvancedSecurityMode` 를 `AUDIT`·`ENFORCED` 로 두면 요금제가 `PLUS` 여야 하고 지정하지 않으면 `PLUS` 가 기본"이 N.4 이동 과정에서 본문에서 사라짐(`git show 015ecc7:…` 1906행). [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) "CLI/API/SDK" 절에 지금도 있음 | 3.5 `UserPoolTier` 문단에 한 문장으로 되살림(ko·en) |
| 권고 | L3 | ko·en 4.7 코드 주석(663–664) | "SRP 와 선택 기반 로그인만 허용하고 평문 암호 흐름은 켜지 않습니다." | API 참조 CreateUserPoolClient: `ALLOW_USER_AUTH` 는 "username-password, SRP, passwordless, passkey"를 포함하고 "다른 ExplicitAuthFlows 없이도 username-password와 SRP 인증을 할 수 있다". 본문 4.7 표도 `PASSWORD` 요소가 평문 암호와 SRP를 모두 포함한다고 적음. 주석만 보면 평문 암호 로그인이 막힌다고 읽힘 | "`ALLOW_USER_PASSWORD_AUTH` 는 켜지 않습니다. 단, 사용자 풀 `AllowedFirstAuthFactors` 에 `PASSWORD` 가 있으면 `USER_AUTH` 로 평문 암호 로그인도 됩니다"처럼 범위를 밝힘(ko·en) |
| 권고 | L2 / L3 | ko·en 10.3 표(1876–1881) | "OIDC 라이브러리가 필요합니다", 노력 열 "중간"·"가장 많음" | [Integrating Amazon Cognito … with web and mobile apps](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html)는 managed login을 "lowest-effort integration"이라고만 함. "OIDC 라이브러리가 필요"·Amplify "중간"·AWS SDK "가장 많음"은 문서에 없음(재검증 전부터 있던 서술) | 노력 열은 managed login "가장 적음(문서 표현)"만 두고 나머지는 `—` 로, "OIDC 라이브러리가 필요" 는 삭제하거나 "OIDC 개발자 도구를 쓸 수 있음"(문서 표현)으로 |
| 권고 | L1(범위) | ko·en 8.4 표 `REQUEST` 행(1742) | 열 제목 "캐싱 동작" 아래 "지정된 자격 증명 소스가 모두 있는지 확인하고 없거나 `null` 이거나 비어 있으면 함수를 호출하지 않고 `401`" | [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html): "clients must include all of them in every request, **whether or not authorization caching is turned on**". 열 제목 때문에 캐싱을 켰을 때만의 동작으로 읽힘. M10은 같은 지적을 수정 라운드 1에서 고침(cross-module-notes M10-4) | 열 제목을 "자격 증명 소스 검사와 캐싱"으로 바꾸고 "캐싱 여부와 관계없이"를 넣음. 캐싱을 켜면 지정한 소스가 순서대로 캐시 키가 된다는 문장을 덧붙임(ko·en) |
| 권고 | R6 | ko:54–71(1장 "이 모듈에서 다루는 것"), ko:201·225(3.2), ko:1134(6.3), ko:1870(10.2) 및 en 같은 줄 | "표지 · 어젠다 · 모듈 목표", "이 접근은 지금도 유효합니다", "요약 \| 문서 기준으로 읽으면", "이것이 이 모듈에서 가장 중요한 교정입니다", "실습 가이드가 이 자료에 없습니다" | 명시적 대조 문구("교재는", "슬라이드 N")는 없음. 다만 교재 구성·교재 대비를 전제로 한 간접 대조가 남음. builder 보고서 6장이 같은 곳을 윤문 단계로 넘김(cross-module-notes 14와 같은 유형) | 윤문 단계에서 현재 사실 서술로 바꿈("이 접근은 지금도 유효합니다" 삭제, "교정" → "알아 둘 점", 3.2 두 번째 표는 "요약 열"을 없애고 문서 서술만). 차단 아님 |
| 권고 | R3 | ko·en 4.9(736) ↔ 5.1(899), 3.3(261–268) ↔ 7.4(1464–1471), 3.2(230) ↔ 7.1(1391), 5.4(991)·6.5(1205)·8.2(1677) | 같은 사실 반복 | 앱 클라이언트 속성 권한 기본값(전체 읽기·쓰기, `*_verified` 쓰기 불가)이 4.9·5.1·9.3에, 공급자별 인증 아티팩트 표가 3.3·7.4에 같은 내용으로, "두 풀은 서로 통합을 요구하지 않는다"가 3.2·7.1에, `InitiateAuth` 토큰의 범위 제약이 5.4·6.5·8.2에 되풀이됨 | 한 곳(4.9, 7.4, 3.2, 5.4)에만 두고 나머지는 상호 참조 한 줄로. 9장은 모듈 목표 3번을 채우는 모음이라 유지 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | `check_consistency.py` | 집계 불일치 28건(M16 2.1 표·README) | 지시에 따라 참고. M12-1 메모에 수치가 있음 | M16 재집계 때 |
| 참고 | 표기 | en:1945 (11.2) | "A note in the original materialsay" | 오타(공백 누락, 동사 일치) | "A note in the original material says" |
| 참고 | 기록 | `deprecations/M12.yaml` 129행 근처 | `# ended — 지원 종료` 주석 아래 `state: discouraged` 항목 | 주석과 상태가 다름(게이트 영향 없음) | 주석을 `discouraged` 묶음으로 옮기거나 항목 이동 시 정리 |
| 참고 | 누락 | ko·en 3.5 표·4.7 | (없음) | API 참조 CreateUserPoolClient: `ALLOW_USER_AUTH` 를 켜려면 사용자 풀이 Essentials 이상이어야 함. 4.7 예제 코드가 `ALLOW_USER_AUTH` 를 쓰므로 Lite 풀에서는 실패함 | 3.5 요금제 의존 표에 "선택 기반 로그인(`ALLOW_USER_AUTH`) — Essentials 이상" 행 추가 검토 |
| 참고 | 누락 | ko·en 4.10 표(758–759) | "`EmailSubject` 는 자체 Amazon SES 구성(`EmailSendingAccount` 가 `DEVELOPER`)일 때만" | [MessageTemplateType](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_MessageTemplateType.html)은 `EmailMessage` 도 `DEVELOPER` 일 때만 허용한다고 적음 | 본문 행에도 같은 조건을 적을지 검토 |
| 참고 | L3(표현) | ko·en 8.2(1654) | "유예 기간을 두는 것이 모범 사례입니다" | HTTP API JWT 문서는 "allow a grace period when you rotate keys"(지시형)이고 "best practice" 표현은 없음 | "유예 기간을 두라고 안내합니다"로 |

### 판단 보류

| 항목 | 위치 | 이유 |
|---|---|---|
| `cognito:roles` 가 액세스 토큰에도 들어가는지 | ko·en 5.3 표(937), 6.4 | [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html)의 "In the user's access and ID tokens, the cognito:groups claim … The cognito:roles claim contains …" 문장은 범위가 모호하고, [Understanding the access token](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-access-token.html)의 클레임 설명에는 `cognito:roles` 가 없음. 액세스 토큰 페이로드 예시로 확인하거나 5.3 표의 "액세스 토큰" 표기를 거두는 것을 builder가 정할 것 |
| 간접 대조 문구의 처리 시점 | 권고 R6 행 | 명시적 R6이 아니라 차단으로 올리지 않음. builder 보고서와 cross-module-notes 14가 윤문 단계로 넘김 |

## 5. 확인한 것 (문제 없음)

- **cross-module-notes 10행**: managed login은 "업데이트된 사용자 경험", classic은 "1세대(first-generation) 버전, 더 단순한 디자인과 적은 기능(패스키 불가)"로 managed login 페이지 문구와 일치. "더 얇고 덜 사용자 지정 가능한 선행 버전"은 3.5 Lite 행에서 "문서 표현으로" 인용으로만 씀(M02 395행과 같은 기준). 날짜 없는 "최신"은 본문에서 사라짐. 요금제 선택 시점: 4.3·10.4·11.5 모두 "신규 기본값 Essentials, 생성 후 `Settings` → `Feature plans` 탭 또는 `UserPoolTier`"로 M02 399행과 일치(기능 요금제 페이지 "Select a feature plan" 절차와도 일치). 처리 완료로 봄.
- **cross-module-notes M10-1**: 8.1·8.2·8.5가 REST·HTTP 모두 JWT 권한 부여자 가능, 세 권한 부여자 선택 기준 표, REST JWT 세부(알고리즘 6종, 60초, 401/403, `client_id`)를 `rest-api-jwt-authorizer.html` 과 일치하게 씀.
- **M11-3**(Well-Architected 주소), **M13-4**(SAM `Auth` REST JWT): M12는 해당 페이지·서술이 없어 해당 없음.
- **partial 17건 전·후**: 위 차단·권고로 적은 `resource-server-custom-scopes`(11.4 잔존), `lambda-triggers`(본문 미반영) 외 15건은 본문이 문서와 일치. 수치: 사용자 풀당 사용자 1,000,000,000(조정 가능, 계정 팀), 리소스 서버 100(최대 300, What's new 2026-10-02), `jwks.json` 초당 50,000(조정 불가, What's new 2025-10-13), 세션 토큰 20/100·SSO 10·재사용 기본 60분 최대 129,600분(90일), refresh 토큰 30일(60분~10년)·유예 60초, ID·액세스 5분~1일, 이메일 하루 50(계정당, 조정 불가), 이메일 MFA 시간당 5~20, SMS 140·이메일 본문 20,000·제목 140, 패스키 20개, `PasswordHistorySize` 0~24, `TemporaryPasswordValidityDays` 기본 7(0~365), 최소 길이 6~99, 사용자 256자, MFA 5회 잠금, `UserCreation` 50 RPS, 챌린지 응답 3배 — 모두 일치.
- **새 근거 8건과 🆕**: SCIM 이름 규칙(문서 이력·What's new 2026-11-02), 예약 식별자(문서 이력 2026-10-02, `InvalidParameterException`), `GetClientToken`(문서 이력 07-29·What's new 08-31, 날짜 미단정), Secrets Manager 관리(What's new 2026-11-19), `acr`·`amr`(What's new 2026-11-17, ID 토큰 문서의 "점진적 제공" 단서 병기), 세션 관리(What's new 11-11·문서 이력 11-05), REST JWT 권한 부여자, Identity SDK for JavaScript(문서 이력 2026-12-16) — 날짜·범위 모두 문서와 일치. "교재 이후" 단정 없음.
- **deprecations 32→24**: 뺀 8건(managed login/classic, 기능 요금제, SMS 경로, 콘솔 생성 흐름, 선택 기반 로그인 → 교재 서술이 지금도 참이거나 교재에 없음 / `UnusedAccountValidityDays`·개발자 속성 → 교재에 없음 / `TOKEN` 권한 부여자 → 문서가 `REQUEST` 를 권장할 뿐 `TOKEN` 을 비권장이라 하지 않음)은 "교재가 틀렸다는 근거 없이 changed 금지", "교재가 권하지 않은 항목의 비권장 금지" 규칙에 맞고, 사실은 모두 11.4 행으로 옮겨짐(예외: `AdvancedSecurityMode` 문장, 권고로 적음). N.1 20 ↔ `incorrect` 20, N.2 1 ↔ `changed` 1, N.3 3 ↔ `discouraged` 3으로 양방향 1:1, 상태와 절도 맞음.
- **L4**: `ended` 항목 없음. Cognito Sync는 3.10·11.3·11.5에서 "신규 고객 불가(no longer open to new customers), 기존 고객 중단 없음·새 기능 없음, 대안 AppSync·DynamoDB, 6/30 공지·What's new 7/30·문서 이력 7/31"로 표시되고 공지 페이지·What's new·문서 이력과 일치. 현재 기능처럼 읽히는 서술 없음.
- **L5**: 지난 날짜를 미래형으로 쓴 곳 없음. 날짜 없는 "최신/최근/새로운" 없음(남은 "현재"는 문서 원문 표현 인용 또는 상태 서술).
- **301·200 표현**: 해당 서술 없음. 10.4 "이 링크는 2026년 12월 22일에 응답을 확인했습니다"는 리디렉션 없는 200으로 확인.
- **자격 증명 형태 문자열**: 본문·citations·deprecations에서 `AKIA`·`AIDA`·`ASIA` 형태 문자열을 찾지 못함(정규식 검색). 문서 예시 키를 인용한 곳 없음.
- **C5**: 본문 검증일 2026-12-22, citations `verified_on`·`rechecked_on`(68건 모두) 2026-12-22, deprecations `verified_on` 2026-12-22로 일치. **C6**: `navigationTree.js` 제목 ko·en, H1, README 모듈 표가 같은 모듈명.
- **L6**: ko·en 절별 숫자·인라인 코드 대조에서 사실 차이 없음(차이는 월 표기 방식뿐). 앵커 대상 차이 1건은 C7로 적음.

## 6. 검증 불가

없음. 52개 URL 모두 읽음.

## 7. 사용자 판단이 필요한 항목 (메인 에이전트가 "자율 진행" 표로 정함)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | Amazon Cognito Sync의 deprecations 등재 | (a) 지금처럼 N.3·`discouraged` 유지 (b) deprecations에서 빼고 11.4로 이동, 본문 3.10 표시는 유지 | **(b)**. 교재에 없는 항목을 N.4로 옮긴 M11(Step Functions Local)·M08(boto3 리소스)·이 모듈의 `UnusedAccountValidityDays` 처리와 기준을 맞춤. 3-1의 표시 의무는 본문 3.10이 이미 충족. 바꾸면 M12 deprecations (23, 20, 1, 2, 0), M12-1 메모 수치도 갱신 |
| 2 | 간접 대조 문구(R6 권고) 처리 시점 | (a) 이번 수정에서 (b) 윤문 단계(cross-module-notes 14) | **(a)** 가 가능하면 좋으나 차단이 아니므로 "자율 진행" 표(권고는 차단 수정 때 같이 반영)에 따라 이번 수정 라운드에 함께 처리하는 것이 기본 방침과 맞음 |

## 8. 중간 산출물

`_workspace/verify-M12/` (git 무시 대상): `progress.md`, `validate.log`, `consistency.log`, `citations_dump.txt`, `whatsnew.txt`, `dochistory.txt`, `authflows1.txt`, `kw.py`, `cache/`(페이지 텍스트 캐시).
