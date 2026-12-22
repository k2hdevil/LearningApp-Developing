# M04 다이어그램 변환(D1) 검증 보고서

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M04 `M04-Permissions_Summary.md` (ko·en) |
| 작업 종류 | 다이어그램 변환(D1) |
| 범위 | `바뀐 절만`: 2.3 IAM의 작동 방식, 5.3 평가 로직 다이어그램. 그림 소스 2개, PNG 4개 |
| 기준 커밋 | `c72305e` (변환 커밋, `git log -1 --format=%h`), 변환 직전 `ba30955` |
| builder 보고서 | `.agents/tasks/builder/20261222-1045-M04-diagrams.md` |
| 다시 읽은 출처 | 1건. [How IAM works](https://docs.aws.amazon.com/IAM/latest/UserGuide/intro-structure.html) (tier1, MCP). 2.3 그림의 단계 순서와 권한 부여 단계 설명, 5.3 그림의 기본 규칙(기본 거부, 명시적 허용, 명시적 거부 우선)을 대조했습니다 |

검증 범위 밖: 이 모듈의 다른 재검증 내용(지시에 따라 다시 보지 않음).

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 3)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M04-Permissions_Summary` | ko·en 통과(2개 대상 · 통과 2 · 실패 0). 경고는 `AWS SDK for Java 1.x` 지원 종료 알림(9번) 로케일별 4건뿐이며 이번 변경과 무관 |
| `python3 pipeline/check_parity.py M04-Permissions_Summary` | 일치(1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | README·M16 집계 불일치가 있으나 M01~M15 재검증 진행 중의 집계 차이입니다(M04 행: 문서 (23, 7, 10, 3, 3) / deprecations (19, 7, 7, 4, 1)). 이번 커밋은 `facts/`·M16·README를 바꾸지 않았으므로 이 변경의 실패로 보지 않습니다. M16 재집계(묶음 6)에서 맞춥니다 |
| `kit.py check` (두 그림) | 둘 다 통과 |
| 게시 PNG ↔ `out/` PNG 해시 | 4개 모두 같음 |
| 남은 ASCII 그림 | ko·en 모두 박스 문자 검색 결과 0건. `ba30955`의 후보 2곳(2.3, 5.3)이 모두 바뀜 |

## 4. 대조 결과 요약

### 4.1 L8 그림 ↔ ASCII 원본 ↔ 본문

**m04-iam-request-flow (2.3)**

| ASCII 원본(`ba30955`) | 그림(ko·en) | 소스 | 본문·출처 |
|---|---|---|---|
| 보안 주체 ─ 로그인 ▶ 인증 | ① 로그인 / ① Sign in, 보안 주체 → 인증 | `principal >> … >> authn` | 목록 1, How IAM works "uses their sign-in credentials to authenticate" |
| 인증 ▶ 요청 | ②, 인증 → 요청 | `authn >> … >> request` | 목록 2·3 |
| 요청 ▶ 권한 부여 | ③, 요청 → 권한 부여 | `request >> … >> authz` | 목록 3·4, "IAM grants or denies access in response to an authorization request" |
| 권한 부여 ▼ 액션/작업 승인 (예: s3:CreateBucket) | ④, 권한 부여 → 액션/작업 승인 | `authz >> … >> approve` | 목록 4·5, "IAM approves the actions or operations in their request" |
| 액션/작업 승인 ▶ 리소스에서 수행 (예: S3 버킷) | ⑤, 승인 → 리소스(S3 버킷 아이콘) | `approve >> … >> resource` | 목록 5, "Examples include … an Amazon S3 bucket" |

노드 6개·간선 5개가 원본과 같고 방향도 같습니다. 본문에 없는 관계는 없습니다. 소스에 언어 분기가 없고 라벨이 모두 `bi()`라 ko·en 구조가 같습니다(ko 라벨의 "(Principal)" 같은 영어 병기는 라벨 차이일 뿐 구조 차이가 아닙니다). 아이콘은 보안 주체 `Users`, 권한 부여 `IAMPermissions`(체크리스트), 리소스 `SimpleStorageServiceS3Bucket`(버킷)으로 의미에 맞고 비어 보이지 않습니다.

**m04-policy-evaluation (5.3)**

| ASCII 원본 | 그림(ko·en) | 소스 | 본문 |
|---|---|---|---|
| 적용 가능한 모든 정책을 평가 ▼ 명시적 거부인가? | 시작 → 명시적 거부인가? | `start >> q_deny` | 5.3 목록 1 |
| 명시적 거부인가? ─ 예 ▶ 거부(명시적 거부) | 예/Yes → 거부(명시적 거부), 빨강 | `q_deny >> 예 >> r_explicit` | "명시적 거부 문이 있으면 최종 결정은 거부" |
| 명시적 거부인가? ─ 아니요 ▼ 명시적 허용인가? | 아니요/No → 명시적 허용인가? | `q_deny >> 아니요 >> q_allow` | — |
| 명시적 허용인가? ─ 예 ▶ 허용 | 예/Yes → 허용, 초록 | `q_allow >> 예 >> r_allow` | "허용 문이 있으면 최종 결정은 허용" |
| 명시적 허용인가? ─ 아니요 ▼ 거부(암시적 거부) | 아니요/No → 거부(암시적 거부), 빨강 | `q_allow >> 아니요 >> r_implicit` | "허용 문이 없으면 최종 결정은 거부" |

판단 순서(거부 먼저, 그다음 허용)와 예/아니요 분기 방향이 원본·본문과 같습니다. 그림에서 "예"는 오른쪽, "아니요"는 왼쪽 아래로 그려져 ASCII와 좌우 배치가 다르지만, 라벨로 분기가 명확히 구분되므로 의미 차이는 없습니다. 5.4의 "위 2단 다이어그램"/"The two-step diagram above"는 바로 위 5.3 그림(판단 2단)을 가리켜 맞습니다.

### 4.2 R9 ASCII 정보 보존

2.3 ASCII의 부가 정보(보안 주체 종류, "적용 정책으로 허용·거부 판단", "3a: 리소스 기반 정책으로 교차 계정", 예시 `s3:CreateBucket`·S3 버킷)는 모두 그림 또는 새 번호 목록(1~5)으로 옮겨졌습니다. 번호 목록은 그림의 ①~⑤와 대응하고 ASCII에 없던 사실을 더하지 않았습니다. 5.3은 ASCII 정보가 모두 그림에 있고 기존 글머리표는 그대로입니다.

### 4.3 이미지 참조 형식

ko는 `.ko.png`, en은 `.en.png`를 쓰고, alt가 있으며 "그림"·"다이어그램"으로 시작하지 않습니다. ko·en이 같은 그림을 같은 순서로 씁니다(`check_parity.py` 일치).

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L9 | `webapp/public/diagrams/m04-policy-evaluation.{ko,en}.png` (소스 `pipeline/diagrams/src/m04-policy-evaluation.py:22,25`) | 오른쪽으로 내려가는 두 간선의 라벨: en "Yes"(명시적 거부인가? → 거부), "No"(명시적 허용인가? → 암시적 거부), ko "예", "아니요" | 2배 확대해 보니 en "Yes"·"No"는 글자가 선에 겹치고, ko "예"·"아니요"는 글자 왼쪽 끝이 선에 닿습니다. 왼쪽 간선 라벨("아니요"/"No", "예"/"Yes")은 떨어져 있습니다 | 오른쪽 분기 라벨이 선에서 떨어지게 다시 렌더합니다. 예: `ranksep`을 0.6보다 키워 간선 기울기를 가파르게 하거나, 오른쪽 분기 라벨 앞에 공백을 두어 선에서 밀어내는 방법(`bi("  예", "  Yes")`)을 시험하고 ko·en을 모두 다시 확인합니다. 키트 코드는 고치지 않습니다 |
| 참고 | L9 | `webapp/public/diagrams/m04-iam-request-flow.{ko,en}.png` | ③ 화살표 끝과 ④ 화살표 시작, ⑤ 화살표 끝이 아이콘에서 약 15~30px 떨어져 있음 | 아이콘 노드의 폭이 아래 라벨("(Authorization)", "Perform on resource") 폭으로 잡혀 생기는 Graphviz 배치 특성입니다. 흐름 판독에는 지장이 없습니다 | 고치지 않아도 됩니다 |
| 참고 | L9 | 두 그림의 간선 라벨 | "① Sign in", "Yes", "No" 등 간선 라벨의 라틴 글꼴이 노드 라벨 글꼴과 다름 | 키트의 간선 라벨 글꼴 설정에서 오는 차이로 보입니다(키트 코드는 수정 대상 아님) | 고치지 않아도 됩니다. 다른 모듈 그림에도 같으면 키트 쪽 메모로 남길 만합니다 |
| 참고 | — | `webapp/public/content/M04-Permissions_Summary.md:91`, en 같은 줄 | "리소스 기반 정책으로 교차 계정을 판단하는 경우도 이 단계에 포함됩니다." | ASCII "(3a: 리소스 기반 정책으로 교차 계정)"을 같은 뜻으로 옮긴 것이라 이번 변환의 문제는 아닙니다. How IAM works는 "Resource-based policies can grant cross-account access"와 함께 "a policy in the other account must allow you to access the resource *and* the IAM entity … must have an identity-based policy that allows the request"라고 적어, 리소스 기반 정책만으로 판단된다고 읽힐 여지가 있습니다 | 그림 변환 범위 밖이므로 지금은 고치지 않습니다. 윤문이나 다음 재검증 때 "리소스 기반 정책이 교차 계정 액세스를 허용하는 경우도 이 단계에서 판단합니다" 정도로 문서 표현에 맞출지 검토합니다 |

## 6. 검증 불가 목록

없음.

## 7. 판단 보류 목록

| 항목 | 내용 | 의견 |
|---|---|---|
| 2.3 그림의 표시 크기 판독성(L9) | `m04-iam-request-flow`는 가로 2,074px(ko)·2,091px(en)라 본문 폭에서 축소됩니다. 이 검증 프롬프트에 `check:render`의 `그림=n(최소 축소 …%)` 값이 없어 판단하지 못했습니다 | 원본 해상도에서는 글자가 깨끗합니다. 메인 에이전트의 `check:render` 최소 축소율이 낮게 나오면(예: 40% 아래) 두 줄 배치(권한 부여 뒤에서 줄바꿈, ASCII 원본처럼 ▼로 꺾기)를 검토할 만합니다 |
| 5.3을 그림으로 바꾼 것이 스킬의 변환 기준에 맞는가 | 5.3은 서비스 사이 흐름이 아니라 판단 순서도라 "서비스·컴포넌트 흐름" 기준에 딱 맞지는 않습니다(builder도 보고서에 적음) | 변환을 유지하는 것이 낫다고 봅니다. ASCII 정보가 빠짐없이 옮겨졌고, 박스·화살표 흐름도라는 점에서 "바꾸지 않음" 목록(표, 코드 출력, JSON, 디렉터리 트리, 단순 목록)에도 해당하지 않으며, 거부·허용 색 구분이 판독을 돕습니다 |
