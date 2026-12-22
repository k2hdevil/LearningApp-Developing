# M01 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M01-Intro_Summary.md`(ko), `webapp/public/content/en/M01-Intro_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증). `git diff eed5b97 c0f6ec1 -- 두 M01 파일` |
| 기준 커밋 | 윤문 직전 `eed5b97`, 한국어 윤문 `df6c4d2`, 영어 윤문 `c0f6ec1`. 검증 시점 HEAD `c654f94`(M01 파일은 `c0f6ec1` 이후 바뀌지 않음) |
| builder 보고서 | `.agents/tasks/builder/20261222-1255-M01-polish.md`, 비교 HTML `.agents/reviews/humanize/M01/` |
| 다시 읽은 출처 | 0건. diff에서 사실 토큰(URL, 숫자, 인라인 코드, 굵은 글씨, 🆕/🔄, 출처 줄, 표 행)이 하나도 바뀌지 않았으므로 외부 출처는 다시 조회하지 않았습니다. 사실 대조는 M01 재검증 단계에서 끝났습니다. 3.2의 일정 서술은 교재 원문(`pipeline/extracted/M01.txt` 슬라이드 12)과 대조했습니다 |

## 2. 판정

**PASS** (차단 0, 권고 3, 참고 6)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M01-Intro_Summary` | `M01-Intro_Summary.md` 통과, `en/M01-Intro_Summary.md` 통과. 통과 2, 실패 0 |
| `python3 pipeline/check_parity.py M01-Intro_Summary` | 일치 1, 불일치 0 |
| `python3 pipeline/check_consistency.py` (참고로 실행) | 집계 검사: 불일치 0건 |

## 4. 확인 항목별 결과

### 4.1 사실 보존 (diff 전수)

윤문 전후를 기계로 비교했습니다(URL·숫자·인라인 코드·굵은 글씨 집합, 🆕/🔄 수, 출처 줄 수, 표 행 수, 헤딩).

| 비교 대상 | ko | en |
|---|---|---|
| URL·링크 목표 | 같음 | en 3.4 앵커 4곳만 바뀜(`#34-three-things-that-have-changed-since-the-class` → `#34-three-points-that-differ-now`) |
| 숫자 | 같음 | 같음 |
| 인라인 코드 | 같음 | 같음 |
| 굵은 글씨 | 같음 | 같음 |
| 🆕/🔄 | 같음 | 같음 |
| 출처 줄 | 같음 | 같음 |
| 표 행 수 | 같음 | 같음 |
| 헤딩 | 같음 | 3.4 하나만 바뀜 |
| 부정어 수 | 45→46 ("확인하지 못한 항목" 추가) | 73→72 ("and no further"의 no 제거, "only"로 대체) |

부정어 증감 두 건은 문장을 읽어 의미가 그대로인 것을 확인했습니다. ko 13곳, en 12곳 변경을 한 줄씩 읽었고 수치·서비스 이름·날짜·한정어·조건이 바뀐 곳은 없습니다. en 2장 "We verified only the response code and the redirect target"은 ko "확인한 것은 응답 코드와 리다이렉트 대상까지이며"와 같은 범위입니다. en 3.2는 "on the last afternoon"이 "on the first and last days"로 바뀌었는데 ko 원문("첫날과 마지막 날")에 맞춘 것이라 사실 변경으로 보지 않았습니다. 다만 문장이 모호해졌습니다(권고 A1).

### 4.2 en 3.4 헤딩과 앵커

- 헤딩 `### 3.4 Three Points That Differ Now 🔄`의 슬러그는 `34-three-points-that-differ-now`입니다.
- 본문 참조 4곳이 모두 새 앵커를 씁니다. en 99행(3.3 도입), 109행(Lambda 행), 111행(X-Ray 행), 211행(4.6 끝).
- 목차는 H2만 담으므로 3.4 항목이 없습니다. 옛 앵커는 `webapp/public`, `webapp/src`, `pipeline` 어디에도 남지 않았습니다.
- ko 3.4 "지금은 달라진 세 지점"과 뜻이 맞고, `check_parity.py`가 헤딩 수준·번호·🔄 대응을 통과했습니다.

### 4.3 교재 대조 문구(R6)

N장(5장), 표기 설명, 목차 밖 본문에서 "교재는", "슬라이드 N", "강사 노트", "책에는"(en: courseware, slide, instructor notes, the book)을 찾았습니다. 해당 표현은 모두 5장 안과 5.1 앵커 문자열(`#51-교재-기술이-사실과-다른-항목`)에만 있습니다. 윤문으로 새로 생긴 대조 문구는 없습니다.

### 4.4 문체 잔존

- 한국어: `protect_markup.py mask`(보호 160개) → `prepare_monolith_input.py --genre report`. `risk_score` 1, `risk_band` low, `route_hint` light. `lexical_diversity` z=-3.98로 S1 트리거가 떴지만 서비스 이름이 반복되는 표 비중이 커서 생기는 값으로 봅니다(참고 N5). 이중 피동·"~에 의해" 피동·have/make 직역·이중 조사 0건, 결론 전환어 "따라서" 1건.
- 영어(no-ai-slop detect): 금지어 0건. 본문 em dash 0건(5.1 표 근거 열의 `—`는 ko와 같은 빈칸 표시라 본문 문장이 아님). 남은 패턴은 아래 표에 적었습니다.

## 5. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | P6 모호 | ko `M01-Intro_Summary.md`:86, en `en/M01-Intro_Summary.md`:86 | "과정 첫날과 마지막 날에 같은 그림을 다시 봅니다." / "You see the same drawing again on the first and last days of the course." | 이 그림은 첫날 이 모듈(슬라이드 6·7)에서 처음 보고 3일 차 오후(슬라이드 12, 본문 4.6 "마지막 반나절에 처음의 그림으로 돌아옵니다")에 다시 봅니다. "첫날에 다시"는 논리가 맞지 않습니다. en은 윤문 전 "on the last afternoon"이 4.6과 더 정확히 맞았습니다 | ko "이 그림은 첫날 이 모듈에서 처음 보고, 마지막 날 오후([4.6절](#46-3일-차-오후))에 다시 봅니다." en "You see this drawing first in this module and again on the afternoon of the last day (see [Section 4.6](#46-day-3-afternoon))." 링크를 넣으면 ko·en 양쪽에 같이 넣습니다 |
| 권고 | P2 문체(ko) | ko `M01-Intro_Summary.md`:106 | "…**임시 보안 자격 증명**으로 새 세션을 만듭니다. 세션 권한은 역할 정책과 세션 정책의 교집합" | 3.3 표의 다른 행은 모두 명사형으로 끝납니다("~웹 서비스", "추적", "~지원", "~있음"). 윤문으로 이 행만 "~합니다"가 되어 같은 열 안에서 종결이 섞였고, 같은 셀의 뒷문장("교집합")과도 어긋납니다 | "…임시 보안 자격 증명으로 새 세션을 생성. 세션 권한은 역할 정책과 세션 정책의 교집합"처럼 표의 명사형에 맞춥니다. 3.1 표는 서술형 행이 다수라 그대로 둬도 됩니다 |
| 권고 | P3 반복 | ko `M01-Intro_Summary.md`:265, en `en/M01-Intro_Summary.md`:265 | "확인하지 못한 항목을 그대로 남겨 둡니다." / "These items are listed as unverified." | 바로 위 헤딩 "5.5 검증하지 못한 항목" / "Items We Could Not Verify"를 되풀이하는 문장입니다. 윤문으로 새로 들어간 문장이며 정보가 없습니다(no-ai-slop 요약 반복, humanize-korean 군더더기) | 첫 문장을 지우고 "강의에서 단정적으로 말하기 전에 확인하세요." / "Check these before stating them as fact in class."만 남깁니다 |
| 참고 | P2·P3 이항 대조 | ko:25, en:25 | "이 모듈은 기술 모듈이 아니라 **과정 운영 모듈**입니다." / "This module is not a technical module. It is a **course administration module**." | builder가 "기술 모듈이 아님"이 주장 자체라며 남겼습니다. 이유가 타당해 판단 보류로 둡니다 | 줄이려면 "이 모듈은 기술 내용 대신 과정 운영을 다룹니다." / "This module covers course administration rather than technical content." |
| 참고 | P2·P3 이항 대조 | ko:126, en:126 | "X-Ray 자체가 종료된 것은 아니고 **화면 경로가 달라진 것**입니다" / "X-Ray itself has not been discontinued: **the screen path changed**" | 윤문 대상이 아니었던 문장입니다. 종료 여부를 분명히 밝히는 사실 문장이라 고치지 않아도 됩니다 | 그대로 둡니다 |
| 참고 | P6 어색 | ko:37, ko:43 | "이 세 가지는 3일에 걸쳐 나눠 다룹니다." / "이 과정은 다음을 알고 있다고 가정하고 진행합니다." | 피동을 걷어 내면서 주제어("이 세 가지는", "이 과정은")가 동작 주체처럼 읽히게 되었습니다. 한국어에서 흔한 목적어 주제화라 뜻은 분명합니다 | 다듬는다면 "이 세 가지를 3일에 걸쳐 나눠 다룹니다.", "이 과정은 수강생이 다음을 알고 있다고 가정합니다." |
| 참고 | P3 헤딩 | en:119 | "### 3.4 Three Points That Differ Now 🔄" | ko "지금은 달라진 세 지점"과 대응하고 앵커가 모두 맞습니다. "Differ"의 비교 대상이 헤딩만으로는 드러나지 않지만 도입 문장과 🔄 표기가 보완합니다 | 그대로 둡니다 |
| 참고 | P2 지표 | ko 전체 | `lexical_diversity` z=-3.98 (S1 트리거) | 표에 서비스 이름·모듈 이름이 반복되어 생기는 값입니다. 다른 지표는 낮습니다 | 조치 없음 |
| 참고 | 판단 보류 | ko:25, en:25 | "…실습 환경과 가이드에 어떻게 접근하는지를 다룹니다" / "…and how to reach the lab environment and the guides." | builder가 "원문 의심"으로 올린 항목입니다. 실습 환경은 4.1 "실습 환경과 IDE" 문단이, 가이드 배포처는 5.5 표가 다루므로 완전히 빠진 것은 아닙니다. 윤문 범위 밖의 범위 서술 문제라 윤문 검증에서는 판단을 보류합니다 | 다음 재검증 때 1장 서술 범위를 4.1·5.5와 맞출지 판단합니다 |

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: 위 표의 "판단 보류" 1건(1장 범위 서술)과 이항 대조 1건(ko·en 25행).
