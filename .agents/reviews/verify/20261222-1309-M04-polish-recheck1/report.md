# M04 윤문 검증 재검증 1회차 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M04-Permissions_Summary.md`, `webapp/public/content/en/M04-Permissions_Summary.md` |
| 범위 | 바뀐 절만(윤문 검증 1차 FAIL 후 재검증). `git diff b83ecd0 0ee5afe -- <두 파일>`: ko 3줄, en 3줄(3.6 RCP 셀, 4.2·4.3 문장, 8.5 도입 문장). 지침 `.agents/tasks/polish-verify-brief.md` |
| 수정 커밋 | `3c06ef4`(콘텐츠), `0ee5afe`(builder 보고서) |
| 기준 커밋(검증 시점 HEAD) | `0ee5afe` |
| 이전 산출물 | `.agents/reviews/verify/20261222-1305-M04-polish/report.md`, `.agents/tasks/builder/20261222-1308-M04-polish-fix1.md` |
| 다시 읽은 출처 | 1건(tier1, `@aws-docs` MCP `read_sections`): [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) "Policy types" 절과 하위 절 "AWS Organizations resource control policies (RCPs)". 4.2(AssumeRole)·4.3·8.5 편집은 사실 문구가 그대로라 출처를 다시 읽을 대상이 아닙니다 |

## 2. 판정

**PASS (차단 0)** · 권고 0 · 참고 2

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M04-Permissions_Summary` | 통과 2 · 실패 0. 경고는 `AWS SDK for Java 1.x` 지원 종료 항목 등장 알림(ko 5, en 5)뿐이며 1차 검증과 같습니다 |
| `python3 pipeline/check_parity.py M04-Permissions_Summary` | 일치 1 · 불일치 0 |
| `python3 pipeline/check_consistency.py` | 불일치 0건 |

## 4. 이전 지적 처리 확인

| 1차 등급 | 위치 | 수정 후 | 확인 |
|---|---|---|---|
| 차단 L1 | en 341 RCP "Root user" 셀 | "Limits permissions for resources in member accounts and can affect the effective permissions of identities **including the root user**, regardless of organization membership" | 해소. access_policies RCP 절 원문 "The RCP limits permissions for resources in member accounts and can impact the effective permissions for identities, including the AWS account root user, regardless of whether they belong to your organization."과 구절마다 대응합니다. "applies to identities"가 사라져 RCP의 적용 대상이 리소스라는 표 첫 행("Restricts: Resources in an account")과도 맞습니다. 같은 페이지 "Policy types" 목록("RCPs limit permissions … to resources in accounts within your organization")과도 어긋나지 않습니다 |
| (차단 연동) | ko 341 같은 셀 | "멤버 계정 리소스에 대한 권한을 제한하며, 조직 소속 여부와 무관하게 **루트 사용자를 포함한** 자격 증명의 유효 권한에 영향을 줄 수 있음" | ko·en 의미 일치: 제한 대상(멤버 계정 리소스), 영향 대상(루트 사용자를 포함한 자격 증명의 유효 권한), 가능성 한정어(줄 수 있음 / can affect), 조직 소속 무관이 양쪽에 모두 있습니다. 1차 참고(L3, ko "영향" 단정)도 함께 해소되었습니다. 5.5 표(ko·en 560)의 같은 내용 셀과 표현이 맞춰졌습니다 |
| 권고 | ko 379 | "…추가해도 되는 것은 이 정책이 IAM 리소스 기반 정책으로 동작하기 때문입니다." | 반영. 지시 대상 "이 정책"은 같은 문장 앞의 "역할 신뢰 정책"으로 분명합니다. AssumeRole 문서("the role's trust policy acts as an IAM resource-based policy")와 내용이 같습니다 |
| 권고 | en 391 | "The flow of a development account user accessing a role in the production account:" | 반영. ko 391 "접근하는 흐름"과 대응합니다 |
| 권고 | ko·en 1202 | "아래 항목은 확인하지 못한 채로 남겨 둡니다." / "The items below remain unverified." | 반영. ko·en 의미가 같고, 다음 문장("강의에서 단정적으로 말하기 전에 확인하세요" / "Confirm them before …")과 이어집니다 |

새 사실 변경 확인: 6줄 외의 변경은 없습니다(`--stat` 양쪽 3+/3-). 숫자, 서비스 이름, 표 행·열, 코드, URL, 출처 줄, 🆕🔄 표기, 헤딩·앵커에 변화가 없습니다. 새 영어 문장에 no-ai-slop 금지어·본문 em dash가 없고, 새 한국어 문장에 교재 대조 문구나 날짜 없는 시점어가 없습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | L7 | M04-Permissions_Summary.md:347, en 347 (3.6 출처 줄) | "> — 출처: [How AWS enforcement code logic …], [Security best practices in IAM]" | [access_policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) | 341 셀의 "루트 사용자를 포함한 자격 증명의 유효 권한에 영향을 줄 수 있음"은 access_policies RCP 절이 근거인데, 3.6 출처 줄에는 이 페이지가 없습니다(5.5 출처 줄 566에는 있음). 이번 수정 전부터 그랬고 바뀐 줄이 아니므로 참고로 둡니다. 다음 손볼 때 3.6 출처 줄에 access_policies를 ko·en 함께 더하면 근거를 찾기 쉽습니다 |
| 참고 | L3 | M04-Permissions_Summary.md:1181, en 1181 (8.4 표) | "…권한을 부여하지는 않고 멤버 계정 루트에도 적용됩니다" / "apply even to member-account root" | access_policies SCP·RCP 절 | SCP는 "limits permissions for principals in member accounts, including each AWS account root user"라 맞지만, RCP는 문서가 "can impact the effective permissions for identities, including the AWS account root user"라는 가능성 표현입니다. SCP·RCP를 묶어 "적용"이라 쓴 것은 RCP 쪽이 조금 넓습니다. 윤문 전부터 있던 문구이고 바뀐 절이 아니므로 판단 보류에 가까운 참고로 둡니다 |

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음
- 판단 보류: 없음(위 1181 항목은 바뀐 절 밖이라 참고로만 기록)
