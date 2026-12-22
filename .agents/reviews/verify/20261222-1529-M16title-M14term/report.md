# 검증 보고: M16 제목 변경 + M14 용어 통일 (일관성만)

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | M16 `M16-NewFeatures_Summary.md`(ko·en) 제목, M14 `M14-Observability_Summary.md`(ko·en) 용어 |
| 범위 | `일관성만` (`module-consistency-review` C1·C2·C6·C7·C8 중심, 저장소 전체 grep) |
| 대상 커밋 | 0490339(M16 제목), 41c5725(규칙 문서·게이트 주석), 950c9b6(M14 용어) |
| 기준 커밋 | `c7c41dc` (`git log -1 --format=%h`, 작업 트리 변경 없음) |
| builder 보고서 | `.agents/tasks/builder/20261222-1524-M16-title-rename.md`, `.agents/tasks/builder/20261222-1525-M14-term-wallclock.md` |
| 다시 읽은 출처 수 | 0 (일관성 범위. 사실 변경 없음을 diff로 확인) |

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 3)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py` (전체, `/usr/local/bin/python3`) | `34개 대상 검사 완료 · 통과 34 · 실패 0`. 경고는 기존 지원 종료 등장 알림(9번)뿐 |
| `python3 pipeline/check_parity.py` | `17개 모듈 · 일치 17 · 불일치 0` |
| `python3 pipeline/check_consistency.py` (`--stats` 포함) | `집계 검사: 불일치 0건` |
| 앱 빌드·렌더 검사 | 지시에 따라 돌리지 않음 |

## 4. 확인 내용

### 4.1 M16 제목 (C6)

| 위치 | ko | en |
|---|---|---|
| `webapp/public/content/M16-NewFeatures_Summary.md:1` | 모듈 16: 교재에 없던 것과 바뀐 것 | |
| `webapp/public/content/en/M16-NewFeatures_Summary.md:1` | | Module 16: What Is Not in the Courseware or Has Changed |
| `webapp/src/data/navigationTree.js:222-223` | 모듈 16: 교재에 없던 것과 바뀐 것 | Module 16: What Is Not in the Courseware or Has Changed |
| `README.md:62` 모듈 표 | 모듈 16: 교재에 없던 것과 바뀐 것 🆕 | Module 16: What Is Not in the Courseware or Has Changed 🆕 |
| `pipeline/facts/citations/M16.json:2` `_note` | M16(교재에 없던 것과 바뀐 것) | |
| `.kiro/steering/content-rules.md:325` | M16(교재에 없던 것과 바뀐 것) | |
| `pipeline/check_consistency.py:5` | M16(교재에 없던 것과 바뀐 것) | |

- 옛 제목 `교재 이후 신규 기능`·`What Changed Since the Courseware`를 저장소 전체(`git grep`, `.agents/` 제외)와 추적 밖 파일(`grep -r`, `.git`·`node_modules`·`dist`·`.agents` 제외)에서 찾았습니다. M16 제목으로 쓰인 곳은 없습니다. 남은 비슷한 문구는 참고 N1·N2입니다.
- README 본문(28·65·160·163·166·283·390줄)은 "모듈 16"·"M16"으로만 가리키고 제목을 인용하지 않습니다. 다른 모듈 본문(M01~M15, M17)과 `webapp/src`에도 M16 제목 인용이 없습니다.
- 새 제목은 M16 본문 `표기 설명`(ko 28줄 "교재에 없던 것"이라고 쓰며, en 28줄 it says "not in the courseware")과 8장 제목 "교재에 없던 것"과 맞습니다. 문서 안 모순(C8)은 없습니다.
- 파일 이름·`id`(`M16-NewFeatures_Summary`)는 바뀌지 않았습니다. H1은 목차 앵커 대상이 아니고 validate가 통과했습니다.
- 0490339·41c5725 diff는 제목 줄 8줄(각 파일 1~2줄)만 바꿨습니다.

### 4.2 M14 용어 (C1, C8)

- `월 클럭`·`월클럭`: 추적 파일 전체에서 0건입니다(`.agents/` 제외). 추적 밖에는 `_workspace/`(`.gitignore:68`로 무시되는 이전 작업 사본)에만 남아 있습니다(참고 N3).
- ko 본문: 첫 등장 `M14-Observability_Summary.md:552` "벽시계 창(wall clock window)", 이후 554·555·556·558줄 "벽시계 창", 1841줄 "(슬라이딩·벽시계)". 첫 등장에만 영어 병기가 있습니다.
- en 본문: 571·573·574·577·579줄 "wall clock window", 1910줄 "(sliding and wall clock)". ko 병기와 같은 용어이고 en은 바뀌지 않았습니다.
- `pipeline/facts/citations/M14.json` 237·243·247·253·1208줄: claim·recheck_note의 한국어 설명만 바뀌었습니다. `id`(`cw-alarm-wallclock-no-lookback` 등), `url`, `section`("Wall clock window"), API 값(`EvaluationWindow`, `SlidingWindow`, `WallClockWindow`)은 그대로입니다.
- 950c9b6 `--word-diff`로 본 변경은 "월 클럭" → "벽시계" 치환 11곳뿐이고 수치·조건·URL·인라인 코드 변화는 없습니다. 헤딩에는 이 용어가 없어 앵커 영향이 없습니다.
- M16·다른 모듈·README·deprecations·그림 소스(`pipeline/diagrams/src/`)에는 이 용어가 없습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C6 | `.kiro/agents/content-builder.md:5` | "교재 이후 신규 기능 추가" | M16 제목 인용이 아니라 재검증 작업 내용("🆕 항목 추가")을 설명하는 일반 문구 | 고치지 않아도 됩니다. 옛 제목과 글자가 같아 grep에 걸리므로, 메인 에이전트가 원하면 "교재에 없는 기능 추가"로 바꿀 수 있습니다(`.kiro/`는 builder 수정 범위 밖) |
| 참고 | C6 | `.kiro/skills/no-ai-slop/SKILL.md:31` | "sees what changed since the courseware" | 영어 윤문 스킬의 목표 서술. M16 제목 인용이 아님 | 고치지 않아도 됩니다 |
| 참고 | C6 | `_workspace/m14-diagrams/00_source.ko.md:556` 등 | "월 클럭 창" | `_workspace/`는 `.gitignore:68`로 무시되는 이전 작업 사본(윤문·그림 작업 입력) | 게시물에 영향이 없습니다. 이 사본으로 다시 작업하면 옛 용어가 되살아날 수 있으니 다음 작업은 현재 본문에서 새로 만듭니다 |

판단 보류: README 모듈 표는 M16·M17에 🆕를 붙이고, H1은 M17에만 🆕가 있으며 내비게이션 제목에는 둘 다 없습니다. 이 표기는 이번 변경 전부터 같았고(153a31e README 62·63줄 확인) 사용자가 🆕 표기를 현행 유지로 정했으므로 발견으로 올리지 않았습니다.

## 6. 검증 불가 목록

없음.
