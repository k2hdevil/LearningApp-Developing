---
inclusion: always
---

# 빌드·검증 에이전트 위임 규칙

이 프로젝트의 콘텐츠 작업은 두 에이전트가 나눠 맡습니다.

| 에이전트 | 하는 일 | 쓸 수 있는 곳 |
|---|---|---|
| `content-builder` | 재검증·최신화, 새 모듈 작성, 번역, 한국어·영어 윤문, 검증 지적 수정. 게이트·빌드까지 통과시키고 커밋 | 콘텐츠, `pipeline/facts/citations`·`deprecations`, `navigationTree.js`, README |
| `content-verifier` | 거짓 탐지, 불필요한 내용 탐지, 일관성 점검, 지원 종료 표시 점검. 판정만 냄 | `.agents/reviews/verify/` 만 |

두 에이전트의 정의는 `.kiro/agents/`에 있습니다. 메인 에이전트는 콘텐츠를 직접 고치지 않고 이 둘에게 위임합니다. 위임은 서브에이전트로 하거나, 워크플로가 켜져 있으면 `run_workflow`의 `agent://content-builder` / `agent://content-verifier`로 합니다.

## 언제 위임하는가

| 요청 | 위임 |
|---|---|
| 모듈 재검증, 최신화, 새 모듈, 번역, 윤문 | builder → verifier → (차단이 있으면) builder 수정 → verifier 재검증 |
| "검증만", "거짓말 탐지", "불필요한 내용 찾기" | verifier만 |
| 오타 한 글자, 링크 하나처럼 사용자가 그 자리에서 고쳐 달라고 한 것 | 위임하지 않고 메인 에이전트가 고친 뒤 `python3 pipeline/validate.py <파일>` |
| `.kiro/`, 게이트 스크립트, `source-domains.yaml`, 앱 코드 변경 | 위임하지 않음. 메인 에이전트가 사용자와 정해서 고침 |

## 한 단위의 흐름

**모듈 하나 + 작업 종류 하나가 한 단위**입니다. 한 단위가 끝나면 멈추고 사용자에게 보고합니다. 사용자가 여러 단위를 한꺼번에 허락하지 않았다면 다음 모듈로 넘어가지 않습니다.

1. builder 호출 → builder 보고서(`.agents/tasks/builder/…md`)
2. verifier 호출(범위: builder가 바꾼 절, 재검증·신규 모듈이면 `전체`) → `report.md`, `findings.json`
3. `FAIL`이면 builder를 "검증 지적 수정"으로 다시 부르고, verifier를 `바뀐 절만`으로 다시 부릅니다. **이 수정·재검증은 두 번까지**입니다. 두 번 뒤에도 차단이 남으면 멈추고 남은 차단 항목을 사용자에게 보여 줍니다.
4. 사용자 보고: 커밋, 판정, 등급별 건수, 남은 권고, 사용자 결정이 필요한 것

## 모델 지정

에이전트 문서의 `model`은 `run_workflow`의 `agent://` 실행에서 적용되지 않습니다(2026-12-22 확인: verifier를 `modelId` 없이 실행하니 Opus가 아니라 메인 세션 모델로 시작했습니다). 그래서 `agent://`로 실행할 때는 **`modelId`를 직접 넘깁니다.**

| 에이전트 | `modelId` |
|---|---|
| `content-builder` | `claude-sonnet-5.5` |
| `content-verifier` | `claude-opus-5.5` |

## 위임 프롬프트에 반드시 넣을 것

서브에이전트는 이 대화를 보지 못합니다. 다음을 프롬프트에 직접 적습니다.

- 대상: 모듈 ID와 파일 이름(`M05-Storage1_Summary.md`, ko·en)
- 작업 종류: builder는 `재검증` / `신규 모듈` / `번역` / `한국어 윤문` / `영어 윤문` / `검증 지적 수정`, verifier는 `전체` / `바뀐 절만` / `일관성만`
- 이전 산출물 경로: builder 보고서, verifier `report.md`·`findings.json`
- 기준 커밋: 작업 전 `git rev-parse --short HEAD`
- 이 대화에서 사용자가 정한 것 중 그 단위에 해당하는 것(예: "M17은 덱이 없음", "이 서비스는 범위 밖으로 제외")

## 정해진 사용자 결정 (2026-12-22)

| 주제 | 결정 |
|---|---|
| 지원 종료 항목 | 본문에서 지우지 않고 지원 종료로 표시해 남김(`content-rules` 3-1). 게이트 9번 경고(2026-12-22 기준 101건)는 일괄 처리하지 않고, 모듈마다 재검증할 때 builder가 표시를 넣고 verifier가 L4로 확인 |
| 집계 수치 | README의 출처 인용 수치는 2026-12-22에 현재 본문 기준(로케일별 707건)으로 맞춤. 재검증으로 다시 바뀌므로 M16 재집계 때 README 전체 수치를 `check_consistency.py`로 다시 맞춤 |
| AI-DLC | 별도 모듈 M17로 신설. 1차 근거는 `github.com/awslabs/aidlc-workflows`(tier2, `path_prefix`) |
| 윤문 반영 | builder가 원본 자리에 직접 반영. 비교 HTML은 `.agents/reviews/`에 남김 |
| 재검증 범위 | citations 전체(742건)와 deprecations 전체를 다시 조회 |
| 작업 순서 | M01~M15 재검증 → M16 재집계 → M17 신설 → 모듈별 ko·en 윤문 |
