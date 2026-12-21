# M04 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M04 권한 부여 시작하기. `webapp/public/content/M04-Permissions_Summary.md`, `webapp/public/content/en/M04-Permissions_Summary.md` |
| 대장 | `pipeline/facts/citations/M04.json`(39건 + unverified 4건), `pipeline/facts/deprecations/M04.yaml`(19건) |
| 범위 | `바뀐 절만`. `git diff d402b5e..339d765`에 나온 절: 3.1·4.7 헤딩, 3.2 문단, 4.7 첫 문단, 5.4 첫 문단, 5.5, 6.3 추적 기간 행, 7.2 키 예시·출력 형식 헤딩, 7.4 Eclipse 문장, 7.5 기본값 문장, 7.6 갱신 동작 문단, 7.7 SigV4 표, 7.8 JVM 옵션 1 주석·재시도 문장, 7.9 첫 문단, 8.1~8.5 전체, deprecations 전체, citations 변경 6건 |
| 기준 커밋 | `339d765` (`git log -1 --format=%h`) |
| 이전 보고서 | `.agents/reviews/verify/20261222-0411-M04/report.md` (FAIL 차단 4, 권고 12) |
| builder 보고서 | `.agents/tasks/builder/20261222-0420-M04-fix-round1.md` (읽었으나 처리표는 믿지 않고 항목마다 직접 확인함) |
| 다시 읽은 출처 | 31건. MCP 28건(`reference_policies_evaluation-logic_policy-eval-denyallow`, `reference_policies_evaluation-logic`, `access_policies`, `id_credentials_temp_request`, `id_roles_providers_oidc`, `access_policies_last-accessed`, `cli-usage-output-format`, `feature-retry-behavior`, `feature-credential-refresh`, `feature-gen-config`, `cliv2-migration-changes`, `reference_sigv`, `jvm-ttl-dns`, `cloud9 welcome`, `bucketnamingrules`, `API_AssumeRole`, `reference_policies_evaluation-logic-cross-account`, `security-creds-programmatic-access`, `toolkit-for-jetbrains setup-credentials`, `toolkit-for-jetbrains welcome`, `PowerUserAccess`, `settings-reference`, `standardized-credentials`, `root-user-best-practices`, `sdk-for-java/v1 getting-started`, `access_policies_testing-policies`, `what-is-access-analyzer`, `cloudshell welcome`), `web_fetch` 1건(Cloud9 이전 블로그), curl 본문 확인 1건(`access_policies_boundaries`, NotPrincipal 절), 생존 확인 1건(`boto3/latest/guide/credentials.html` 200) |
| 판단용 추가 조회 | curl로 교재 옛 경로 6건 다시 확인(`AccessPolicyLanguage_EvaluationLogic`(http), `cli-configure-profiles`, `general/latest/gr/signature-version-4`, boto3 옛 도메인, Eclipse 툴킷 2경로). 모두 첫 응답 301, 최종 200. `docs.aws.amazon.com/awstoolkiteclipse/` 안내 페이지의 User Guide 링크가 `/toolkit-for-eclipse/v1/user-guide/`(→ JetBrains 문서)임을 확인 |

## 2. 판정

**PASS (차단 0)** · 권고 3 · 참고 7

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M04-Permissions_Summary` | ko 통과, en 통과(2개 대상 · 통과 2 · 실패 0). 경고는 게이트 9번 `AWS SDK for Java 1.x` 등장 알림 ko 4건, en 4건. 표시 여부는 L4에서 확인(통과). Cloud9·Eclipse 알림은 분류 변경으로 사라짐 |
| `python3 pipeline/check_parity.py M04-Permissions_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 10건. M16(ko·en) 2.1 표 M02·M03·M04 행 6건(M04: 문서 (23, 7, 10, 3, 3) / deprecations (19, 7, 7, 4, 1)), README 근거 기록 수(742 / 769), README 교재 대비 변경 합계, README 출처 인용 합계(1,414 / 1,432), README 로케일별 출처(707 / 716). 지시에 따라 `참고`로만 둠(M16 재집계 때 맞춤) |

## 4. 이전 지적 해소 여부

### 4.1 차단 4건

| # | 이전 지적 | 결과 | 확인 내용 |
|---|---|---|---|
| 차-1 | 5.3(527) "순서는 결과에 영향을 주지 않는다" ↔ 5.4(537) "순서 자체가 결과에 영향을 준다" (C8, L1) | **해소** | ko·en 537이 "문서는 이 순서가 정책을 평가하는 방식에 영향을 준다고 설명합니다. 최종 결정 규칙(명시적 거부 우선, 허용이 있어야 허용)은 5.3과 같습니다"로 바뀜. 원문 "the order of the policies affects how they are evaluated"(`reference_policies_evaluation-logic.html`)와 일치하고 527과 모순 없음 |
| 차-2 | 8.1에 SigV4 행, YAML은 `changed` (C3) | **해소** | `sigv4-replay-window` 삭제, 8.1 행 삭제, 8.4 "SigV4 요청 유효 시간" 행 추가. 7.7 표 셀 🔄→🆕. 원문 "In most cases, a request must reach AWS within five minutes of the time stamp" 확인 |
| 차-3 | `courseware-doc-url-redirects`, `boto3-doc-domain-moved`에 8.2 행 없음 (C3) | **해소** | 8.2에 "교재가 인용한 문서 경로", "Boto3 문서 도메인" 행이 ko·en 모두 있음. "301 뒤 200" 표현 사용. curl로 예시 경로 모두 301 → 200 재확인 |
| 차-4 | 8.2 "평가 로직", "IAM 사용자 생성 경로", "재시도 동작"에 YAML 항목 없음 (C3) | **해소** | "평가 로직" → 8.4 "AWS 집행 코드의 평가 순서", "재시도 동작" → 8.4 "SDK 재시도 모드", "IAM 사용자 생성 경로"는 8.2에서 삭제(8.3 `iam-user-long-term-keys-as-default` 행 유지). ko·en 동일 |

### 4.2 N장 ↔ deprecations 양방향 대응 (C3)

| 절 | 표 행 | YAML 항목(상태) | 대응 |
|---|---|---|---|
| 8.1 | 데모 버킷 이름, 데모 역할 이름, 데모 계정 ID, 임시 액세스 키 예시, JetBrains 툴킷 설정 경로, 우선순위 목록의 인스턴스 프로파일, "가장 제한적인 정책" (7행) | `demo-bucket-name-invalid`, `demo-role-name-inconsistency`, `demo-account-id-inconsistency`, `demo-temp-key-akia-prefix`, `jetbrains-eclipse-preferences-wording`, `instance-profile-in-precedence-list`, `most-restrictive-policy-wording` (모두 `incorrect`, 7건) | 1:1 |
| 8.2 | 루트 사용자 요청, `PowerUserAccess` 정의, 자격 증명 공급자, JVM DNS TTL 권장값, 교재가 인용한 문서 경로, Boto3 문서 도메인, AWS Toolkit for Eclipse 사용 설명서 (7행) | `root-always-allowed-wording`, `poweruseraccess-notaction-scope`, `credential-precedence-and-chain`, `jvm-ttl-60-seconds`, `courseware-doc-url-redirects`, `boto3-doc-domain-moved`, `aws-toolkit-for-eclipse` (모두 `changed`, 7건) | 1:1 |
| 8.3 | AWS Cloud9, AWS SDK for Java 1.x, IAM 사용자 장기 액세스 키, 루트 사용자 액세스 키 생성, SDK 재시도 legacy 모드 (5행) | `aws-cloud9-new-customers`(`discouraged`), `java-sdk-v1-m04`(`ended`), `iam-user-long-term-keys-as-default`·`root-user-access-keys`·`sdk-retry-legacy-mode`(`discouraged`) (5건) | 1:1 |

합계 19행 = YAML 19건(incorrect 7, changed 7, discouraged 4, ended 1). 상태와 절이 모두 맞습니다. en 표도 같은 행 구성입니다(`check_parity.py` 표 행 수 일치, 행 이름 대조).

본문 🔄 표기 위치(2.4, 3.5, 5.3 인용문, 5.5, 6.2, 7.2, 7.4, 7.6, 7.8, 7.8 JVM, 7.8 재시도, 7.9)는 모두 8.1~8.3의 행을 가집니다(재시도 H4 → 8.3 legacy 행).

### 4.3 권고 12건

| # | 이전 지적 | 결과 | 확인 내용 |
|---|---|---|---|
| 권-1 | 3.1·4.7·출력 형식 🔄에 N장 행 없음 (C7) | 해소 | 세 헤딩 🆕(ko·en). 앵커 불변, parity 일치. 4.7은 8.4 행이 없음(참고 2) |
| 권-2 | 8.4 ko "늘어서", en "now" (L3) | 해소 | ko "교재가 예로 든 json·yaml·text 외에도 …가 있어서 더했습니다. json이 기본값입니다", en 같은 뜻. en 891 "supports", 1119 "standardized" |
| 권-3 | 5.5 "조직 안에서는 거짓" (L3) | 해소(580) | 580은 "조직의 멤버 계정에서는 SCP·RCP가 루트 사용자도 제한할 수 있습니다"로 원문 범위와 맞음. 같은 절 571에 같은 범위 문제가 남음(권고 1) |
| 권-4 | 7.5 기본값 범위 (L3) | 해소 | "문서가 설명하는 2026 동작(7.8절)에서 … `standard`와 `3`(DynamoDB·DynamoDB Streams 클라이언트는 `4`)". 원문 Important 상자와 Note("The DynamoDB and DynamoDB Streams clients default to 4 max attempts") 확인. 8.5에 옵트인 전 기본값 미확인 행 추가 |
| 권-5 | JVM 옵션 1 "(권장)" (L3) | 해소 | ko·en 삭제. 옵션 3 주석 "가능하면 옵션 1~2"는 원문 "Use Options 1-2 when possible"과 일치 |
| 권-6 | 4.7 "이 API 문서" (L3) | 해소 | "임시 보안 인증 정보 요청 문서는 이 API가 …를 함께 대상으로 한다고 설명합니다". 원문 "Requesting credentials through an OIDC provider" 절에 Login with Amazon·Facebook·Google, GitHub actions·Azure Devops 확인 |
| 권-7 | `cliv2-migration-changes` citations 항목 없음 (L7) | 해소 | 독립 항목 추가(`mcp`). 절 원문 "doesn't support … `api_versions` … All AWS CLI commands now call the latest version" 확인 |
| 권-8 | `cloud9-migration-blog` `link_check` (L7) | 해소 | `web_fetch`로 변경, claim에 "close new customer access … effective July 25, 2024", 기존 고객 계속 사용, IDE 툴킷·CloudShell. `web_fetch`로 재확인 일치 |
| 권-9 | 리다이렉트 claim "HTTP 200" (L7) | 해소 | 세 claim 모두 "301 뒤 200". curl 재확인 일치 |
| 권-10 | 853 시크릿 키 마스킹 | 해소 | `Psda####nFEMI/…`(ko·en). 전체 예시 키 12곳(ko·en 각각) 모두 5~8번째 `#` 또는 `…` 생략 |
| 권-11 | 217 "짚어 둘 만합니다" (R7) | 해소 | ko·en 문장 삭제 |
| 권-12 | 6.3·7.6 세부 수치 (R8) | 해소 | "서비스마다 다릅니다(문서 참조)", "문서의 지원 표 참조". 원문(시작일 3종, 지원 표)과 모순 없음 |

### 4.4 정해진 결정의 반영 확인

| 항목 | 확인 내용 |
|---|---|
| Eclipse `changed` | YAML `state: changed`, 8.2 행. 본문 7.4 "지원 종료 공지는 확인하지 못했습니다", 8.2·8.5 같은 범위. 914의 "별도 문서가 없어 확인하지 못했습니다"와도 맞음. 안내 페이지 `awstoolkiteclipse/`가 남아 있지만 그 User Guide 링크가 JetBrains 문서로 가므로 "별도 사용 설명서는 확인되지 않고"는 사실과 맞음 |
| Cloud9 `discouraged` | YAML `state: discouraged`. 7.9 "2024년 7월 25일부터 신규 고객에게 제공되지 않습니다. 기존 … 계속 사용", 8.3 "비권장. 신규 고객에게는 제공되지 않습니다. 기존 고객은 계속 사용할 수 있습니다", 8.5 같은 범위. 날짜는 블로그 원문, 신규 불가·기존 계속은 Cloud9 문서 배너와 일치. "지원 종료"로 읽히는 서술 없음 |
| Java 1.x `ended` 표시 (L4) | 7.8 첫머리에 "2025년 12월 31일 지원이 종료되었습니다. 새 코드는 AWS SDK for Java 2.x를 쓰며", 출처 줄에 v1 getting-started. 원문 "reached end-of-support on December 31, 2025" 확인. 예제 코드는 2.x 기준이고 1.x 예제 없음. 8.3 행 있음 |
| 키 마스킹 | 4.3 권-10 참조. 유지됨 |

## 5. 발견

### 차단

없음.

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko 571 / en 571 | "다만 **AWS Organizations 안에서는 그렇지 않습니다.**" / "But **within AWS Organizations this is not so.**" | `access_policies.html`: SCP는 "principals in **member accounts**, including each AWS account root user", RCP는 "resources in **member accounts**"를 제한. 같은 절 580은 이번에 "조직의 멤버 계정에서는 … 제한할 수 있습니다"로 고쳤으나 571은 조직 전체로 넓게 남음(이전 권-3과 같은 범위 문제) | ko "다만 **AWS Organizations의 멤버 계정에서는 그렇지 않을 수 있습니다.**", en "But **in member accounts of AWS Organizations this may not hold.**" |
| 권고 | L3 | ko 1119·1214 / en 1119·1214 | 1119 "현재는 재시도 모드가 세 가지로 표준화되어 있습니다." / "Retries are standardized into three modes." 1214(8.4) "standard·adaptive·legacy 세 모드로 표준화되어 있고" | `feature-retry-behavior.html`: "Three modes are available", 비교 표 "Standardized across SDKs: Yes / Yes / **No**", "Legacy mode varies across SDKs". 같은 절 1126 표도 legacy 표준화 ❌로 씀 | 1119: "재시도 모드는 standard·adaptive·legacy 세 가지입니다. standard와 adaptive는 SDK 간에 표준화되어 있고 legacy는 SDK마다 다릅니다." 1214도 "세 모드가 있고(standard·adaptive는 SDK 간 표준화)"로. en 같게. 사실은 바뀌지 않음 |
| 권고 | L7 | `citations/M04.json` `policy-evaluation-logic` | claim에 "순서가 평가 방식에 영향" 내용이 없음 | 5.4 첫 문단(ko·en 537)이 새로 "문서는 이 순서가 정책을 평가하는 방식에 영향을 준다고 설명합니다"를 씀. 근거 문장은 `reference_policies_evaluation-logic.html` 3단계 설명 "AWS evaluates all of the policy types and the order of the policies affects how they are evaluated"(MCP로 확인) | 이 항목 claim에 위 원문 요약을 더합니다(`rechecked_on` 갱신, verdict `confirmed`) |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | `check_consistency.py` | 불일치 10건(M16 2.1 표 M02·M03·M04, README 수치) | 3장 | 지시대로 M16 재집계 때 맞춤. `cross-module-notes.md` 14행에 M04 몫 기록됨 |
| 참고 | C7 | ko·en 471 | `### 4.7 OIDC 페더레이션 🆕` | 3.1(8.4 정책 유형 행)·출력 형식(8.4 CLI 출력 행)과 달리 4.7은 8.4에 대응 행이 없음. 🆕 섹션에 N.4 행을 요구하는 규칙은 없고 출처 줄은 있음 | 원하면 8.4에 "OIDC 페더레이션 명칭·시계 오차 5분·Cognito 브로커" 행을 더합니다(ko·en) |
| 참고 | L7 | ko·en 1163, `deprecations/M04.yaml` `demo-account-id-inconsistency` | 8.1 "`111122223333`, `1234567891011`, `444455556666`, `112233445566` 혼용" ↔ YAML detail "111122223333, 1234567891011, 111722413196 … 112233445566" | `pipeline/extracted/M04.txt`에는 다섯 값이 모두 있음. 이번 수정 범위 밖의 기존 행 | 두 목록을 맞출지 builder 판단. 111722413196은 실제 계정일 수 있어 본문에서 뺀 것이라면 YAML detail에도 그 이유를 남기면 됩니다 |
| 참고 | L7 | `deprecations/M04.yaml` `aws-cloud9-new-customers` | detail "신규 고객 접근 종료(2024-07-25)" | `evidence`는 Cloud9 `welcome.html`인데 이 페이지에는 날짜가 없음(배너만). 날짜는 블로그(`cloud9-migration-blog`)에 있음 | 필요하면 detail에 날짜 출처(블로그)를 적습니다 |
| 참고 | 기존 | 이전 참고 항목 | 쓰이지 않는 citations(`iam-identity-center-sdk`, `scoped-credentials-api`), .NET 링크 `latest` → `v4`(301 뒤 200), en 57 문체 | 이전 보고서 4장 참고 | 그대로 둠(builder 처리표대로 미처리) |
| 참고 | 판단 | `feature-gen-config.html` `output` 설정 | 이 페이지의 `output` 유효 값 목록에는 `off`가 없음(5개). M04는 CLI 사용 설명서(6개)를 인용 | M04 서술은 인용 문서와 맞음 | 조치 불필요. 강의 중 질문이 나오면 두 문서 차이로 설명 |
| 참고 | 문체 | — | — | M04는 아직 윤문 전(묶음 7~12 예정)이므로 5단계(`humanize-korean` 점수, `no-ai-slop` detect)는 건너뜀 | — |

## 6. 검증 불가·판단 보류

### 검증 불가

없음. 대상 절의 출처는 모두 다시 읽었습니다.

### 판단 보류

| # | 항목 | 이유 |
|---|---|---|
| 1 | 5.3(527) "정책이 평가되는 순서는 평가 결과에 영향을 주지 않습니다" 존치 | 교재 서술을 옮긴 문장이고 5.4가 "최종 결정 규칙은 5.3과 같다"로 범위를 맞춰 모순은 없어졌습니다. 다만 원문은 "the order … affects how they are evaluated"라고만 쓰고 "결과에 영향이 없다"고 직접 말하지는 않습니다. 이전 보고서도 교재 서술로 두기로 했으므로 차단·권고로 올리지 않습니다 |
| 2 | 권고 2를 C8로 볼지 | 1119 "세 가지로 표준화"와 1126 "legacy 표준화 ❌"는 같은 절 안에서 다르게 읽힙니다. "모드 구성이 정해졌다"로 읽으면 모순이 아니어서 C8(차단)로 올리지 않고 L3 권고로 둡니다 |

## 7. 분량

ko 1,226줄. 권고를 모두 반영해도 줄 수 변화는 거의 없습니다(문장 단위 수정). 게이트·렌더 최소 구조에 영향 없음.
