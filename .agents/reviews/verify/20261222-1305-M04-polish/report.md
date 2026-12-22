# M04 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M04-Permissions_Summary.md`, `webapp/public/content/en/M04-Permissions_Summary.md` |
| 범위 | 바뀐 절만(윤문 검증). `git diff ad6499d b83ecd0 -- <두 파일>` 의 모든 변경 줄. 지침 `.agents/tasks/polish-verify-brief.md` |
| 윤문 커밋 | ko `5bf588e`·`bbf3f7f`, en `b83ecd0` (b83ecd0 이후 두 파일 변경 없음) |
| 검증 시점 HEAD | `b3b07cd` |
| builder 보고서 | `.agents/tasks/builder/20261222-1320-M04-polish.md` |
| 다시 읽은 출처 | 5건(모두 tier1, `@aws-docs` MCP): access_policies, policy-eval-denyallow, evaluation-logic-cross-account, API_AssumeRole, cli-usage-output-format. 의미가 걸린 편집(3.6 en 표 셀, 4.2, 4.3, 5.3, 7.2)의 근거만 골랐습니다. 나머지 편집은 연결어·라벨·대시 정리라 사실 문구가 그대로입니다 |

## 2. 판정

**FAIL (차단 1)** · 권고 3 · 참고 4

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M04-Permissions_Summary` | 통과 2 · 실패 0. 경고는 `AWS SDK for Java 1.x` 지원 종료 항목 등장 알림(ko 5, en 5)뿐이며 윤문 전과 같습니다 |
| `python3 pipeline/check_parity.py M04-Permissions_Summary` | 일치 1 · 불일치 0 |
| `python3 pipeline/check_consistency.py` | 불일치 0건 |
| humanize-korean 점수(`protect_markup.py mask` → `prepare_monolith_input.py --genre report`) | 보호 498개, `risk_score` 1, `risk_band` low, `route_hint` heavy(마스크 뒤 37,431자라 길이로 heavy) |
| no-ai-slop detect(en) | 바뀐 줄에서 금지어·이항 대조·요약 서두·본문 em dash 없음. 남은 `—`는 출처 줄, 표 빈 칸(5.4 단계 0), AWS 문서 링크 제목뿐입니다 |

builder가 알린 `verify_gates.py` `footnote_anchor` 경고 확인: ko 286·288·1158줄의 "(기본 버전 v12)"는 `PowerUserAccess` 관리형 정책의 기본 버전 번호이고 각주가 아닙니다. 본문에 각주 표기나 각주 정의는 없습니다. 오탐이 맞습니다.

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 | en/M04-Permissions_Summary.md:341 | "Affects the effective permissions on resources and applies to identities **including the root user**, regardless of organization membership" | [access_policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) RCP 절: "The RCP limits permissions for resources in member accounts and can impact the effective permissions for identities, including the AWS account root user, regardless of whether they belong to your organization." [policy-eval-denyallow](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html): "RCPs apply to resources of the account where the RCPs are attached." 같은 표 첫 행도 RCP의 제한 대상을 Resources로 적습니다. ko 341은 "자격 증명에 영향"입니다 | 윤문(#15)이 중복 표현을 고치면서 "affects"를 "applies to"로 바꿔, RCP가 자격 증명에 적용된다는 뜻이 되었습니다. 문서와 같은 표 첫 행, ko 셀과 어긋납니다. ko에 맞춰 "Affects the effective permissions on resources and, regardless of organization membership, affects identities **including the root user**"로 고칩니다. 문서의 "can impact"를 살리려면 ko·en 함께 "영향을 줄 수 있음 / can affect"로 맞추는 것도 방법입니다(5.5 표는 이미 "영향을 줄 수 있습니다") |
| 권고 | 윤문(5) | M04-Permissions_Summary.md:379 | "역할 신뢰 정책에 사용자를 직접 추가해도 되는 것은 역할 신뢰 정책이 IAM 리소스 기반 정책으로 동작하기 때문입니다." | `git diff ad6499d bbf3f7f` | 사실은 [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html)("You can do either because the role's trust policy acts as an IAM resource-based policy")과 맞습니다. 한 문장에 "역할 신뢰 정책"이 두 번 나와 어색합니다. "…추가해도 되는 것은 이 정책이 IAM 리소스 기반 정책으로 동작하기 때문입니다." en은 그대로 둡니다 |
| 권고 | 윤문(5) | en/M04-Permissions_Summary.md:391 | "The flow of a development account user reaching a role in the production account:" | ko 391 "역할에 접근하는 흐름" | "reaching"은 뜻이 흐립니다. ko에 맞춰 "The flow of a development account user accessing a role in the production account:"로 고칩니다 |
| 권고 | 윤문(5) | M04-Permissions_Summary.md:1202, en/M04-Permissions_Summary.md:1202 | "확인하지 못한 항목을 그대로 남겨 둡니다." / "We leave the items we could not verify as they are." | 헤딩 "8.5 검증하지 못한 항목" | 헤딩을 되풀이하고, en "as they are"는 무엇을 그대로 두는지 모호합니다. "아래 항목은 확인하지 못한 채로 남겨 둡니다." / "The items below remain unverified." |
| 참고 | 윤문(5) | M04-Permissions_Summary.md:749, en 749 | "이런 특성 때문에 …" / "This makes it …" | — | 지시 대상(권한 없이 호출 가능)이 표 앞 문단에 있어 표를 건너 가리킵니다. 바로 다음 문장이 같은 특성을 다시 말하므로 읽는 데 지장은 없습니다 |
| 참고 | L3 | M04-Permissions_Summary.md:341 | "…**루트 사용자를 포함한** 자격 증명에 영향" | access_policies RCP 절 "can impact" | 윤문 전부터 있던 문구입니다(바뀐 줄 아님). 문서는 가능성("can impact")으로 씁니다. 위 차단 항목을 고칠 때 ko·en을 함께 "줄 수 있음"으로 맞출지 builder가 판단합니다 |
| 참고 | 절차 | .agents/reviews/humanize/M04/en.html | — | no-ai-slop 스킬 규칙 10(`.agents/reviews/humanize-en/<RUN>/`) | 영어 비교 HTML이 한국어 폴더에 있습니다. 내용 문제는 아닙니다 |
| 참고 | 문체 | en 전반 | "can actually run"(732), "does not actually run"(769) 등 | no-ai-slop "Often-empty adverbs" | 바뀐 줄이 아니며 대비 의미를 가지므로 둡니다 |

### 사실 보존 확인(차단 아님)

| 편집 | 확인 |
|---|---|
| 2.4 굵은 라벨 뒤 대시 → 콜론 (ko·en) | 문구 동일 |
| 3.4 "다이어그램의" 삭제 (ko) | 본문에 그림이 없는 지시어 제거. en과 같아짐 |
| 3.1·5.5 en "In summary,", "In short," 삭제 | 문장 내용 동일 |
| 4.2 원인절에 주어 보강 (ko·en) | AssumeRole 문서 문장과 같은 내용 |
| 4.3 "양쪽 계정이 모두 허용해야 합니다" (ko·en) | cross-account 문서 "The request is allowed only if both evaluations return a decision of `Allow`"와 같은 절 표·"두 번 평가" 문장과 일치 |
| 4.3 흐름 라벨 화살표 → 문장, 표 첫 열 대시 → 괄호 | 셀 내용·행 수 동일 |
| 5.3 🔄 콜아웃 | 교재 문구 따옴표 인용 제거로 R6 기준 충족. "명시적 거부 우선", "어느 계층에든 `Deny`가 하나라도 있으면 거부 확정"이 denyallow 문서("If the enforcement code finds even one explicit deny that applies, … final decision of **Deny**", "An explicit deny overrides an explicit allow")와 일치. 🔄 표기와 5.4절 링크 유지. 교재 서술은 8.1 표에 남아 있음 |
| 6.1 "전제 조건:" | 문구 동일 |
| 6.2 연결어 변경 | 사실 문구 동일 |
| 7.2 우선순위 문장 | CLI 문서: 환경 변수가 `config` 값을, `--output`이 둘 다를 덮어씀. "뒤에 오는 것일수록 우선"과 나열 순서가 일치 |
| 7.6 해설 문장 삭제 | 앞 문장("만료 시 자동 갱신, 추가 코드 불필요")과 같은 내용이라 정보 손실 없음 |
| 7.9 "알아 둘 점" 삭제, "실습에서 유의할 점:" | Cloud9 날짜(2024년 7월 25일)·대체 수단 문구 동일 |
| 8.5 "정직하게" 삭제 | 사실 변화 없음(문체는 권고 항목) |

교재 대조 문구: 8장 앞 본문에서 "교재·슬라이드·강사 노트·책에는"은 목차(16줄)와 표기 설명(21줄)에만 있습니다. 날짜 없는 시점어는 ko 799 "최근 활동", 961 "최신 API 버전"(en 799·961 대응)뿐이고, 기능 이름(recent activity, latest API version)이라 대상이 아닙니다. 헤딩·앵커 변경은 없습니다.

## 5. 검증 불가, 판단 보류

- 검증 불가: 없음
- 판단 보류: 없음
