# M04 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M04 권한 부여 시작하기. `webapp/public/content/M04-Permissions_Summary.md`, `webapp/public/content/en/M04-Permissions_Summary.md` |
| 대장 | `pipeline/facts/citations/M04.json`(38건 + unverified 4건), `pipeline/facts/deprecations/M04.yaml`(20건) |
| 범위 | `전체` (ko·en 전 장, 비교 기준 `ff1360f..d402b5e`) |
| 기준 커밋 | `c43b973` (내용 커밋 `d402b5e`) |
| builder 보고서 | `.agents/tasks/builder/20261222-0353-M04-revalidation.md` (읽었으나 "고침"은 직접 다시 확인함) |
| 다시 읽은 출처 | 42건 전부. 본문 URL 40건 + citations에만 있는 URL 2건(`API_GetScopedCredentials`, `access-sso`). MCP 41건, `web_fetch` 1건(Cloud9 이전 블로그) |
| 판단용 추가 조회 | `sdk-for-java/v1/.../jvm-ttl-dns.html`, `sdk-for-java/v1/.../welcome.html`(Eclipse IDE Support), `docs.aws.amazon.com/awstoolkiteclipse/`, `search_documentation` 2회(Eclipse 지원 종료), curl로 교재 옛 경로 리다이렉트 9건(모두 301 뒤 200) |
| 범위(학습 목표) | IAM 인증·권한 부여 모델, 정책 유형과 평가 로직, 권한 테스트, 개발 환경의 자격 증명·IDE·SDK 구성. SCP/RCP·STS·SDK 자격 증명 체인·SigV4·재시도·JVM TTL까지가 교재 범위 안 |

## 2. 판정

**FAIL (차단 4)** · 권고 12 · 참고 8

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M04-Permissions_Summary` | ko 통과, en 통과. 경고는 게이트 9번(ended 항목 등장 알림) ko 6건, en 6건(Java 1.x 4, Cloud9 1, Eclipse 1). 표시 여부는 아래 L4에서 확인 |
| `python3 pipeline/check_parity.py M04-Permissions_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 8건. M16(ko·en) 2.1 표 M03·M04 행 4건, README 근거 기록 수(742 / 764), README 교재 대비 변경 합계, README 출처 인용 합계(1,414 / 1,432), README 로케일별 출처(707 / 716). 지시에 따라 `참고`로만 둠(M16 재집계 때 맞춤) |

## 4. 발견

### 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | C8, L1 | ko 537 / en 537 (대비: ko·en 527) | "실제 집행 코드는 정책 유형별로 정해진 순서를 따릅니다. **순서 자체가 결과에 영향을 줍니다.**" ↔ 527 "**정책이 평가되는 순서는 평가 결과에 영향을 주지 않습니다.**" | 같은 문서 안에서 정반대 서술. 원문은 "the order of the policies affects **how they are evaluated**"이고 결과(최종 결정)가 달라진다고 하지 않음. https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html | 537 둘째 문장을 "문서는 이 순서가 정책을 평가하는 방식에 영향을 준다고 설명합니다. 최종 결정 규칙(명시적 거부 우선, 허용이 있어야 허용)은 5.3과 같습니다."처럼 바꾸고 en도 같게 고칩니다. 527은 교재 서술이므로 그대로 둡니다 |
| 차단 | C3 | ko 1168 / en 1168, `deprecations/M04.yaml` `sigv4-replay-window` | 8.1(교재와 다른 점, N.1) 표에 "SigV4 재전송 방어 기간" 행이 있으나 YAML 상태는 `changed` | C3: `incorrect`→N.1, `changed`→N.2. `pipeline/facts/deprecations/M04.yaml` | 행을 8.2로 옮기거나 YAML을 `incorrect`로 바꿉니다. 교재 "n분, 서비스마다 다름"은 문서의 "In most cases … five minutes"와 모순은 아니므로 `incorrect`보다 8.2 이동이 맞습니다(존치 자체는 판단 보류 1 참조) |
| 차단 | C3 | `deprecations/M04.yaml` `courseware-doc-url-redirects`, `boto3-doc-domain-moved` | 두 `changed` 항목에 대응하는 8.2 행이 ko·en 모두 없음 | `pipeline/facts/deprecations/M04.yaml`, 본문 8.2 표(ko·en 1170–1181) | 8.2에 "교재 인용 문서 경로"(옛 경로 → 현재 경로, http 스킴) 행과 "Boto3 문서 도메인" 행을 더하거나 한 행으로 묶어 두 id를 모두 가리킵니다. 리다이렉트는 "301 뒤 200"으로 적습니다 |
| 차단 | C3 | ko 1174·1176·1180 / en 같은 줄 | 8.2의 "평가 로직", "IAM 사용자 생성 경로", "재시도 동작" 행에 대응하는 `changed` 항목이 YAML에 없음 | `pipeline/facts/deprecations/M04.yaml`(changed 7건: root-always, poweruser, credential-precedence, jvm-ttl, sigv4, url-redirects, boto3) | "평가 로직": 본문 5.4가 "2단 다이어그램은 결론을 정확히 요약"한다고 쓰므로 교재가 틀리지 않음 → 8.4로 옮깁니다. "IAM 사용자 생성 경로": `iam-user-long-term-keys-as-default`(discouraged)와 같은 내용이고 8.3에 이미 행이 있음 → 8.2에서 삭제합니다. "재시도 동작": 교재가 "개념만" 설명한 것은 틀린 서술이 아님 → 8.4로 옮깁니다(legacy 비권장은 8.3 행 유지). 세 행 모두 ko·en 동시에 |

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | C7 | ko·en 169, 471, 889 | `### 3.1 정책 유형 🔄`, `### 4.7 OIDC 페더레이션 🔄`, `#### 출력 형식 🔄` | 표기 설명은 🔄 항목의 변경 내용을 8장에 모았다고 하지만, builder가 `policy-types-two-only`·`web-identity-federation-naming`·`cli-output-formats-three`를 지우면서 세 절의 N.1–N.3 행이 없어짐. 남은 정보는 8.4(더한 점)에만 있음 | 세 헤딩의 🔄를 🆕로 바꿉니다(또는 표기 제거 후 행 안의 🆕 유지). 헤딩 텍스트는 그대로이므로 앵커는 바뀌지 않지만 parity의 표기 기호 수가 바뀌므로 ko·en을 함께 고칩니다 |
| 권고 | L3 | ko 1211 (en 1211과 문장 차이) | "AWS CLI 출력 형식 \| **쓸 수 있는 형식이 늘어서** 더했습니다" | 형식이 교재 이후 늘었다는 날짜 근거가 없음(M01 패턴 "교재 이후" 단정). en은 "Added because more output formats are available"로 변화 주장이 없어 ko·en 문장이 다름. https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-output-format.html | ko를 "교재가 예로 든 json·yaml·text 외에 yaml-stream·table·off도 있어서 더했습니다"로 바꿔 en과 맞춥니다. en 891 "now supports", 1119 "now standardized"도 "supports", "are standardized"로 줄이면 ko(현재 …)와 같아집니다 |
| 권고 | L3 | ko 580 / en 580 | "정리하면 루트 사용자의 완전한 액세스는 **단일 계정에서는 참, 조직 안에서는 거짓**입니다." | SCP는 "principals in **member accounts**, including each AWS account root user", RCP는 "resources in **member accounts**"를 제한. 관리 계정까지 포함한 "조직 안에서는 거짓"은 원문보다 넓음. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html | "단일 계정에서는 참이지만, 조직의 멤버 계정에서는 SCP·RCP가 루트 사용자도 제한할 수 있습니다." 또는 문장 삭제(R3: 바로 위 표와 반복) |
| 권고 | L3 | ko 975 / en 975 (관련: ko·en 1180 "standard(기본)") | "기본값은 `standard`와 `3`입니다." | 페이지 첫머리: "The behavior described on this page requires opting in … Without this setting, your SDK uses pre-2026 retry behavior, which differs in … service-specific defaults." 기본값 표는 옵트인 동작 기준이고, DynamoDB·DynamoDB Streams는 4. https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html | "문서가 설명하는 2026 동작 기준 기본값은 `standard`와 `3`(DynamoDB 계열 4)입니다"처럼 범위를 붙이거나 7.8의 옵트인 문장을 참조합니다. 옵트인 전 기본값이 SDK별로 어떤지는 문서로 확인하지 못했으므로 단정하지 않습니다 |
| 권고 | L3 | ko 1087 / en 1087 | `// 옵션 1: 애플리케이션에서 프로그래밍 방식으로 설정 (권장)` | 원문은 옵션 1만 권장하지 않고 "Use Options 1-2 when possible"이라고 씀. https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/jvm-ttl-dns.html | "(권장)"을 빼거나 옵션 2 주석에도 같은 표시를 둡니다. 옵션 3 주석의 "가능하면 옵션 1~2를 사용하세요"는 이미 원문과 맞음 |
| 권고 | L3 | ko 473 / en 473 | "…이 API 문서는 Login with Amazon·Facebook·Google 같은 공개 IdP와 GitHub Actions·Azure DevOps …를 함께 대상으로 설명합니다." | 이 서술이 있는 곳은 STS API 참조가 아니라 IAM 사용 설명서 "Request temporary security credentials"의 "Requesting credentials through an OIDC provider" 절. 내용은 맞음. https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html | "임시 자격 증명 요청 문서는 이 API가 Login with Amazon·… 를 함께 대상으로 한다고 설명합니다"로 지칭을 고칩니다(en "that API documentation"도 같이) |
| 권고 | L7 | ko·en 979, `citations/M04.json` | 7.5 출처 줄의 `cli/latest/userguide/cliv2-migration-changes.html` | citations에 이 URL의 항목이 없음(`api-versions-config-setting`의 `recheck_note`에 언급만). MCP로 다시 읽어 "The `api_versions` configuration file setting is not supported" 절을 확인함 | `cliv2-migration-changes` 항목을 따로 만들고(`fetched_with: mcp`, `section`: 위 절 제목) claim에 CLI v2 비지원과 "All AWS CLI commands now call the latest version"을 적습니다 |
| 권고 | L7 | `citations/M04.json` `cloud9-migration-blog` | `"fetched_with": "link_check"` | 본문 7.9는 이 글의 내용("AWS IDE 툴킷 또는 AWS CloudShell"로 이전 안내)을 근거로 씀. `link_check`는 내용 근거에 쓸 수 없음(content-rules 2-2). `web_fetch`로 읽힘: "close new customer access to AWS Cloud9, effective July 25, 2024", IDE Toolkits·CloudShell 안내. https://aws.amazon.com/blogs/devops/how-to-migrate-from-aws-cloud9-to-aws-ide-toolkits-or-aws-cloudshell/ | `fetched_with: web_fetch`로 바꾸고 claim에 두 대체 수단을 적습니다. 원하면 본문 7.9·8.3에 "2024년 7월 25일부터 신규 고객 제공 종료"를 출처와 함께 넣을 수 있습니다 |
| 권고 | L7 | `citations/M04.json` `eclipse-toolkit-doc-redirect`, `courseware-url-redirects`, `boto3-docs-moved`(claim) | "리다이렉트된다(HTTP 200, 최종 URL 확인)" | curl 재확인 결과 첫 응답은 모두 301, 최종 200. M01 패턴 "301 뒤 200"으로 적기 | 세 claim의 표현을 "301 뒤 200"으로 바꿉니다(`boto3-docs-moved`는 recheck_note만 맞게 되어 있음) |
| 권고 | 마스킹 | ko 853 / en 853 | `AWS Secret Access Key [None]: PsdaswtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` | 표기 설명(ko·en 22)은 예시 키의 5~8번째 글자를 `#`로 가렸다고 하지만 이 줄은 `swtn`이 그대로 있음. 나머지 예시 키 10곳은 규칙을 지킴 | `Psda####nFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`로 바꿉니다(ko·en) |
| 권고 | R7 | ko 217 / en 217 | "두 문장이 나뉜 이유를 짚어 둘 만합니다." | 정보 없는 도입 문장 | 문장을 지우고 "`s3:ListBucket`은 …"으로 바로 시작합니다 |
| 권고 | R8 | ko·en 816, ko·en 1017 | 6.3 "작업 정보 추적 시작일은 Amazon S3 2020년 4월 12일, …", 7.6 "(예: Java 2.x 2.61.0, Boto3 1.45.0, AWS CLI 버전 2 2.44.0). Kotlin용 SDK는 지원하지 않습니다." | 둘 다 문서와 일치하지만 강의·실무에서 쓰일 일이 적은 세부 | 필요하면 "서비스별 시작일은 문서 참조", "SDK별 최소 버전은 문서의 지원 표 참조"로 줄입니다. 유지한다면 이유만 보고서에 적으면 됩니다 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | `check_consistency.py` | M16 2.1 표 M04 행 (23, 7, 10, 3, 3) / deprecations (20, 7, 7, 3, 3) 등 8건 | 3장 결과 | M16 재집계 때 맞춤. 차단 3·4번을 고치면 M04 건수가 또 바뀔 수 있음 |
| 참고 | C4 | `M16-NewFeatures_Summary.md` 234, 864 | 234: Eclipse 툴킷을 지원 종료 표에 둠, 864: "정책 유형 9가지", "CLI 출력 6가지" | M04 현재 서술(10가지, CLI 출력은 8.4로 이동, Eclipse 분류는 사용자 판단 대기) | M16 재집계 때 반영. `cross-module-notes.md`에 M04 → M16 행이 없음(builder가 추가할 대상) |
| 참고 | C4 | `deprecations/M09.yaml` `aws-toolkit-eclipse-doc` | M09도 Eclipse를 `ended`로 등재 | 사용자 판단 1의 결과가 M09에도 적용됨 | 사용자 결정 뒤 M09 처리용 행을 `cross-module-notes.md`에 추가(builder 몫). 현재 해당 행 없음 |
| 참고 | R2 | `M03-Environment_Summary.md` 66, 1025 | M03에도 SigV4a 요약 문단과 8.4 행이 있음 | 교재에서 SigV4는 M04 슬라이드 29 범위이고 M04 7.7이 자세히 다룸 | M04는 그대로 두고, 중복 정리는 M03 쪽 판단 |
| 참고 | L7 | `citations/M04.json` `iam-identity-center-sdk`, `scoped-credentials-api` | `access-sso.html`은 본문 어디에도 인용되지 않음. `API_GetScopedCredentials.html`은 3.1 출처 줄에 없음 | 3.1 범위 축소 정책 행의 내용은 `access_policies.html`만으로 뒷받침됨(확인함) | 쓰이지 않는 항목 정리 여부는 builder 판단. 3.1 출처 줄에 GetScopedCredentials를 더해도 됨 |
| 참고 | 링크 | ko·en 1024 | `sdk-for-net/latest/developer-guide/creds-assign.html` | 301 뒤 200, 최종 `sdk-for-net/v4/developer-guide/creds-assign.html` | 다음 수정 때 v4 경로로 바꿔도 됨(ko·en 동시) |
| 참고 | 문체 | en 57 | "IAM credentials give a resource access to resources in your AWS account…" | ko "IAM 보안 인증 정보는 … 리소스에 대한 액세스 권한을 제공합니다"와 주어가 다름(사실 차이는 아님) | 영어 윤문 때 "IAM credentials provide access to …"로 |
| 참고 | 판단 | deprecations 삭제 3건, `jvm-ttl-60-seconds` 존치 | builder 판단 재확인 | 아래 5.3 | 동의. 근거는 5.3 |

## 5. 사용자 판단·판단 보류·검증 불가

### 5.1 사용자 판단이 필요한 것

| # | 주제 | 확인한 사실 | verifier 의견 |
|---|---|---|---|
| 1 | AWS Toolkit for Eclipse의 `ended` 분류 (M04 `aws-toolkit-for-eclipse`, M09 `aws-toolkit-eclipse-doc`) | (1) `toolkit-for-eclipse/v1/user-guide/welcome.html`·`setup-credentials.html`은 301 뒤 200으로 JetBrains `welcome.html`에 도착. (2) `docs.aws.amazon.com/awstoolkiteclipse/` 안내 페이지(generated_on 2026-12-21)는 툴킷을 "an open source plug-in for the Eclipse Java IDE"로 소개하며 지원 종료 언급이 없음. (3) `search_documentation` 두 번("AWS Toolkit for Eclipse end of support", "Toolkit for Eclipse deprecated no longer supported migrate")에서 지원 종료 공지를 찾지 못함. 비슷한 공지는 Amazon Q Developer IDE 플러그인(2027-04-30)만 나옴. (4) Java 1.x 개발자 안내서의 "Eclipse IDE Support" 절은 여전히 툴킷을 안내하지만 그 안내서 자체가 지원 종료됨. (5) `aws.amazon.com/eclipse/`는 `builder.aws.com/build/tools`로 이동하며 내용은 읽지 못함 | `ended`는 "서비스·버전 지원 종료"인데 그 근거가 없습니다. `discouraged`도 권장하지 않는다는 문구가 없어 맞지 않습니다. 확인된 사실은 "교재가 인용한 사용 설명서 경로가 사라져 JetBrains 문서로 이동"뿐이므로 **`changed`로 낮추는 것이 문서에 맞습니다.** 낮추면 8.3 행을 8.2로 옮기고(또는 `courseware-doc-url-redirects` 행에 합침), 본문 7.4의 🔄 문장은 그대로 둘 수 있습니다. M04 지원 종료 3 → 2, 변경 +1. M09도 같은 기준으로 맞춰야 하고 M16 234행도 바뀝니다 |
| 2 | builder가 지운 `changed` 3건 | 아래 5.3 | 세 건 모두 삭제에 동의합니다. 다만 해당 절의 🔄 표기가 남아 있어 권고 C7로 올렸습니다 |

### 5.2 판단 보류

| # | 항목 | 이유 |
|---|---|---|
| 1 | `sigv4-replay-window`를 변경 항목으로 둘지 | 교재 "n분, 정확한 기간은 서비스마다 다름"은 문서의 "In most cases … within five minutes"와 모순되지 않습니다. builder가 3건을 지운 기준("교재가 틀렸다는 근거 없이 등재하지 않음")을 똑같이 적용하면 삭제 후 8.4(5분 수치 보강)로 옮기는 쪽이 일관됩니다. 반면 "n분"은 값이 비어 있는 서술이라 보강을 변경으로 볼 여지도 있습니다. 차단 2번은 어느 쪽을 택해도 8.1 위치만 고치면 해소됩니다 |
| 2 | 옵트인 전 재시도 기본값 | 문서는 옵트인하지 않으면 "service-specific defaults"가 다르다고만 씁니다. 옵트인 전 `retry_mode` 기본값이 SDK마다 어떤지는 이번에 조회한 문서로 확인하지 못했습니다. 그래서 권고 4번은 "범위를 붙인다"까지만 제안합니다 |

### 5.3 builder 판단 재확인 (요청 항목)

| 항목 | 교재 서술 | 다시 읽은 문서 | 의견 |
|---|---|---|---|
| `policy-types-two-only` 삭제 | "가장 일반적인 두 가지 정책 유형은 자격 증명 기반 정책과 리소스 기반 정책" | `access_policies.html`: "listed in order from most frequently used to less frequently used"의 첫 두 항목이 identity-based, resource-based | 교재가 맞음. 삭제 적절 |
| `web-identity-federation-naming` 삭제 | "AWS STS 웹 ID 페더레이션은 Amazon, Facebook, Google 및 OIDC 호환 공급자" | `id_credentials_temp_request.html`: "public identity providers, such as Login with Amazon, Facebook, Google, and providers … compatible with OpenID Connect". `standardized-credentials.html`: "Federate with web identity or OpenID Connect … Login with Amazon, Facebook, Google" | 두 표기가 모두 쓰임. 삭제 적절 |
| `cli-output-formats-three` 삭제 | "옵션에는 json, yaml, text가 포함됩니다" | `cli-usage-output-format.html`: json, yaml, yaml-stream, text, table, off | "포함됩니다"는 전체 목록 주장이 아니므로 틀리지 않음. 삭제 적절. 단 8.4 ko 문구 "늘어서"는 권고 2번 |
| `jvm-ttl-60-seconds` 존치(`changed`) | "60초 이하의 TTL 값으로 JVM을 구성하는 것이 좋습니다" | 교재가 인용한 v1 경로(`java-dg-jvm-ttl.html` → 301 → `v1/.../jvm-ttl-dns.html`) 자체가 지금 "we recommend … a TTL value of 5 seconds"로 바뀌어 있음. 2.x 문서도 5초 | 같은 문서의 권장값이 60초에서 5초로 바뀐 것이므로 `changed` 존치에 동의 |

### 5.4 검증 불가

| 출처 | 이유 |
|---|---|
| `https://builder.aws.com/build/tools` (`aws.amazon.com/eclipse/`의 이동 대상) | `web_fetch`로 본문이 렌더링되지 않음(113바이트). 허용 도메인 목록에도 없음. Eclipse 판단(사용자 판단 1)의 보조 확인용이었고 본문 근거로 쓰이지 않음 |

## 6. 요청 항목별 확인 결과 (요약)

| 요청 | 결과 |
|---|---|
| refuted 1건: 정책 유형 9 → 10, 범위 축소 정책 | `access_policies.html` "AWS supports ten types of policies … session policies, and scope down policies" 확인. 3.1 행 설명("일반 정책 평가가 허용해도 범위 축소 정책에 Allow가 없으면 암시적 거부")도 원문과 일치. ko·en 동일 |
| 루트 MFA 35일 → 14일 (2.5, 8.4) | `root-user-best-practices.html` "within 14 days of their first sign-in attempt" 확인. 관리 계정 "14-day grace period"도 일치. YAML detail도 14일 |
| `PackedPolicySize` deprecated (4.5) | `API_AssumeRole.html` "This field is deprecated. Use `SessionTokenUtilization` instead." 확인. `SessionTokenSize`·`SessionTokenUtilization`(0–100) 일치 |
| 정책 시뮬레이터 RCP 미지원 (6.3) | `access_policies_testing-policies.html` "evaluates SCPs … but does not support resource control policies (RCPs)" 확인 |
| Access Analyzer 24시간 문장 (6.3) | "delivery issue with AWS CloudTrail log delivery or resource control policy (RCP) restriction changes … next periodic scan, which is within 24 hours" 확인. 100개 이상 검사는 `best-practices.html`에서 확인 |
| 4.7 웹 ID/OIDC 정정과 행 삭제 | 사실은 맞음. 지칭 문구만 권고 6번. 🔄 표기는 권고 1번 |
| `retry-behavior` time_sensitive 시제 (L5) | 문서 첫머리가 여전히 `AWS_NEW_RETRIES_2026=true` 옵트인을 안내. 본문 7.8·8.2는 현재형("옵트인이 필요합니다")이고 지난 날짜를 미래형으로 쓴 곳 없음. L5 문제 없음 |
| 7.5 `api_versions` CLI v2 비지원 | `feature-gen-config.html` 지원 표 "AWS CLI v2 Partial – api_versions not supported", `cliv2-migration-changes.html` 절 확인. citations 항목 누락은 권고 7번 |
| 7.6 갱신 동작 수치 | `feature-credential-refresh.html`: 5·15·60분(20분 이하 / 20 초과 90 미만 / 90 이상), 필수 1분 전·요청 차단, 1–10분 무작위 지연, 항상 켜짐, Java 2.x 2.61.0·Boto3 1.45.0·CLI v2 2.44.0, Kotlin 미지원 모두 일치 |
| 7.8 Java 1.x 지원 종료 표시 (L4) | `sdk-for-java/v1/.../getting-started.html` "reached end-of-support on December 31, 2025" 확인. 7.8 첫머리에 날짜·대체(2.x)·출처가 있고, 지원 종료 SDK를 쓰는 예제 코드는 없음. L4 통과. Cloud9(7.9, 8.3)도 통과 |
| deprecations 23 → 20, N장 양방향 | 삭제 3건은 동의(5.3). 그러나 양방향 대응은 깨져 있음(차단 2–4) |
| Eclipse `ended` | 사용자 판단 1 |
| 보안 예제 키 마스킹 | 11곳 중 10곳 준수, ko·en 853 한 곳 위반(권고 10번) |
| 본문 교재 대조 문구(R6) | N장·표기 설명 밖에서 "교재", "슬라이드", "강사", "책에는", en "courseware", "slide", "instructor" 없음 |
| 날짜 없는 시점어 | "최근 활동"(문서 "Recent activity" 옮김), "최신 API 버전"(문서 "latest API version")만 있음. 예외에 해당 |
| ko·en 사실 일치(L6) | 줄 단위 숫자 비교에서 차이는 모두 숫자 ↔ 영어 낱말(ten, nine, 월 이름)뿐. 부정·긍정·서비스 이름 차이 없음. 문장 차이는 권고 2번(8.4 출력 형식) |
| 검증일(C5) | ko·en 표기 설명 2026-12-22, citations·deprecations `verified_on` 2026-12-22, `rechecked_on` 최댓값 2026-12-22로 일치 |
| 제목(C6) | `navigationTree.js` ko·en, H1, README 모듈 표 일치 |

## 7. 분량

ko 1,224줄. 권고 R7·R8과 L3(5.5 문장 삭제)를 모두 받아들이면 약 3–5줄 줄어듭니다(문장 단위 축약이라 줄 수 변화는 작음). 게이트·렌더 최소 구조에는 영향 없음.
