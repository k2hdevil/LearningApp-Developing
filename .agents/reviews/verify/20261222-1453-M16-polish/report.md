# M16 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `M16-NewFeatures_Summary.md` (ko `webapp/public/content/`, en `webapp/public/content/en/`) |
| 범위 | 바뀐 절만 (윤문 검증). `git diff 2239ce0 516b11c -- <두 M16 파일>` |
| 기준 커밋 | 윤문 직전 `2239ce0`, 한국어 윤문 `d89544c`, 영어 윤문 `516b11c`, 검증 시점 HEAD `a4daf54` |
| builder 보고서 | `.agents/tasks/builder/20261222-1449-M16-polish.md` |
| 다시 읽은 출처 | 1건 (AWS IAM credentials — Toolkit for JetBrains, `@aws-docs` MCP). 윤문으로 문구가 바뀐 인용 문장(en 345)의 원문 대조용 |
| 대조 기준 | M16은 N장이 없는 대조 문서이므로 표의 `교재`·`교재 위치` 열과 슬라이드 번호는 허용하고 산문만 봄 |

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 4)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `validate.py M16-NewFeatures_Summary` | 2개 대상 · 통과 2 · 실패 0. 경고는 9번(`AWS SDK for Java 1.x`·`AWS SDK for Go V1` 등장 알림)뿐 |
| `check_parity.py M16-NewFeatures_Summary` | 일치 1 · 불일치 0 |
| `check_consistency.py` | 불일치 0건 |

python: `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`

## 4. 사실 보존 대조

`2239ce0` ↔ `516b11c` 에서 두 파일마다 아래 토큰 집합을 정렬해 비교했습니다. 모두 같습니다.

| 토큰 | ko | en |
|---|---|---|
| 숫자 토큰 | 같음 | 같음 |
| URL | 같음 | 같음 |
| 인라인 코드 | 같음 | 같음 |
| 🆕/🔄 | 같음 | 같음 |
| 헤딩 줄 | 같음 | 같음 |
| 출처 줄(`> —`) | 같음 | 같음 |
| 표 행 | 381행, 한 글자도 안 바뀜 | 1행만 바뀜(8.1 Lambda 프리미티브 행 "All three share these traits:", ko 651 "…를 공유합니다"와 같은 뜻) |

바뀐 산문 줄(ko 10곳, en 11곳)을 하나씩 읽었습니다.

| 위치 | 확인 |
|---|---|
| ko 36~40 / en 38~42 (1장 도입) | "두 번째 일" 지시어를 "달라진 항목"으로 풀었고 당위("알아내야 합니다", "has to")가 남아 있음. "강의 마지막에"→"강의가 끝난 뒤", en "once the course is over"로 짝이 맞음 |
| ko 148 / en 153 (2.3 뒤 표 도입) | 뒤 표가 `교재 위치` 열이라 "문제가 되는 위치"가 맞음. en은 문장 조각(권고 A1) |
| ko 319 / en 327 (4.2) | "이 항목이 가장 중요합니다" 삭제. 굵은 결론 문장은 그대로 |
| en 234 (3.3) | "It gains no new capability, though," ko 228 "다만 새 기능이 들어오지 않고"와 대응. 사실 동일 |
| en 344~345 (4.2) | `purpose-built software`가 출처 원문 "don't use IAM users for authentication when developing purpose-built software or working with real data"와 일치. "plainly" 삭제로 의미 손실 없음(ko "명시합니다"는 "states"로 대응) |
| ko 361, 397~398 | 조사 수정과 줄바꿈 위치 수정. 렌더 결과 "목적으로 는" 띄어짐이 사라짐 |
| ko 449 / en 459 (4.8) | "숨은 함정"→"주의할 점", 뒤 문장 사실 그대로 |
| ko 518 / en 528 (6장 도입) | 비유·최상급 문장만 삭제. 8.6절 참조 링크 앵커 그대로 |
| ko 661 / en 671 (8.2) | 기준일 "2026년 12월 22일" 그대로 |
| ko 927~929 / en 939~941 (10장 도입) | "이 표만 지키면 … 피합니다"를 "아래 표로 확인할 수 있습니다"로 낮춤. 10장에 표가 둘(10.1, 10.2)이라 en "The tables below"가 맞음. 범위는 좁아지는 방향만 |

**"저장 중 암호화는 두 경우 모두 제공됩니다"**: ko 561, en 570("Encryption at rest is provided in both cases")에 있고 윤문 diff에 들어 있지 않습니다. 일부러 건드리지 않은 것이 맞습니다. builder 보고서 6장의 줄 번호(ko 551, en 559)는 실제와 10줄쯤 어긋나지만 문장은 같습니다.

교재 대조 문구와 시점어: 산문(표 밖)에서 "슬라이드", "강사 노트", "책에는", "흔한 오해", 날짜 없는 "최근·최신·새로운"이 ko에 없습니다. 표 안 "슬라이드" 7건은 허용 범위입니다. en 산문의 `latest`는 모두 출처 URL 경로이고 본문 em dash는 출처 줄 밖에 없습니다.

헤딩·앵커: 바뀌지 않았습니다(헤딩 줄 집합 동일, 구조 대응 일치).

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | STYLE-EN | `en/M16-NewFeatures_Summary.md:153` | "Where this causes problems in the courseware." | ko 148 "교재에서 문제가 되는 위치는 다음과 같습니다."는 완결 문장인데 en은 명사절만 있는 조각문. 윤문 전("Why this matters for the courseware.")도 조각문이었고 윤문 뒤에도 남음 | "The courseware locations where this causes problems are listed below." |
| 참고 | STYLE-KO | `M16-NewFeatures_Summary.md` 전체 | — | `humanize-korean` 점수: `risk_score` 1, `risk_band` low, `route_hint` heavy(사유는 42,122자 초장문뿐), 어휘 신호 1건(분열문 D-8) | 조치 불필요 |
| 참고 | STYLE-KO | `M16-NewFeatures_Summary.md:335` | "목적이 있는 소프트웨어를 개발하거나" | 출처 원문은 "purpose-built software"(https://docs.aws.amazon.com/toolkit-for-jetbrains/latest/userguide/setup-credentials.html). en은 이번 윤문으로 원문 표현에 맞췄고 ko는 윤문 전 번역 그대로. 의미 차이는 작음 | 다음 수정 때 "특정 목적으로 만든 소프트웨어를 개발하거나"로 맞추는 것을 검토 |
| 참고 | STYLE-KO | ko 4.2·4.8 등 굵은 머리말 문단(builder 집계 16개) | "**런타임 내장 SDK 항목에는 주의할 점이 있습니다.**" 외 | 사용자 선호상 굵은 머리말 문단은 AI 티로 봄. builder는 결론·검증일 문장이라 남겼다고 보고함 | 조치 불필요(윤문 묶음 전체 기준으로 판단) |
| 참고 | STYLE-EN | `en/M16-NewFeatures_Summary.md:50, 96, 123, 754` | `actually` | no-ai-slop detect. 50 "pages actually fetched", 96·123 실제로 막히는 것의 대비, 754 앞뒤 대비. 모두 대비·한정 의미가 있음 | 조치 불필요 |

no-ai-slop detect에서 금지어, 군더더기 구문(`it's worth noting`, `in order to`, `make sure` 등), 줄임말, 본문 em dash는 0건입니다.

## 6. 검증 불가, 판단 보류

**검증 불가**: 없음.

**판단 보류**

| 위치 | 내용 | 이유 |
|---|---|---|
| ko·en 10.2 "프로덕션에 Data tracing 켜기 \| … 문제 해결 중에만 임시로" | 재검증 1회차의 판단 보류를 builder가 사실 범위 문제라 윤문에서 건드리지 않음 | 이번 윤문 diff 밖이고 문체가 아니라 사실 범위 문제. 다음 수정 라운드에서 출처 문구("프로덕션 API 에는 쓰지 않도록 권장")와 대조해 정할 일 |
