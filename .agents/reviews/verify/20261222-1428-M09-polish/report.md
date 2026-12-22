# M09 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M09-Compute_Summary.md`, `webapp/public/content/en/M09-Compute_Summary.md` |
| 범위 | 바뀐 절만(윤문 검증). `git diff b355be4 5ba883e -- <두 M09 파일>` 전체 hunk |
| 커밋 | 윤문 전 `b355be4`, 한국어 윤문 `0ffcb4c`, 영어 윤문 `5ba883e`. 검증 시점 HEAD `adfae84`(M09 파일·그림은 `5ba883e` 이후 변경 없음, 작업 트리 깨끗함) |
| builder 보고서 | `.agents/tasks/builder/20261222-1520-M09-polish.md` |
| 다시 읽은 출처 | 1건. 윤문이 사실 토큰을 바꾸지 않아 출처 전체 재조회는 하지 않았고, 영어 문장의 동사가 바뀐 6.12절 `RevisionId` 문장만 [Working with Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html)(MCP)와 대조했습니다 |

참고: builder 보고서의 기준 커밋은 `bbf3f7f`로 적혀 있고 프롬프트는 `b355be4`입니다. 두 M09 파일은 `b355be4..HEAD` 사이에 `0ffcb4c`·`5ba883e` 두 커밋에서만 바뀌었으므로 diff 결과는 같습니다.

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 7)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M09-Compute_Summary` | ko 통과, en 통과 (`2개 대상 검사 완료 · 통과 2 · 실패 0`) |
| `python3 pipeline/check_parity.py M09-Compute_Summary` | 일치 (`1개 모듈 · 일치 1 · 불일치 0`) |
| `python3 pipeline/check_consistency.py` | `집계 검사: 불일치 0건` |

### 사실 토큰 대조

윤문 전(`b355be4`)과 영어 윤문 뒤(`5ba883e`)의 두 파일에서 다음 토큰 멀티셋을 비교했습니다. ko·en 모두 **추가 0, 삭제 0**입니다.

- 펜스 코드 블록 전체, 인라인 코드, 숫자, URL, 🆕·🔄, 헤딩 줄, 출처 줄(`> — 출처:`/`> — Source:`), 그림 링크와 alt(`![…](…)`)

그림은 로케일마다 **4개**입니다(`m09-event-source-flow`, `m09-execution-lifecycle`, `m09-push-model`, `m09-polling-model`, 각 `.ko.png`/`.en.png`). 프롬프트의 "5개"와 다르지만 윤문 전에도 4개였고 diff에 그림 줄이 없습니다. 링크·alt·순서는 그대로입니다.

### 의미 대조 (hunk별)

| 절 | 바뀐 것 | 판단 |
|---|---|---|
| 2.2 (ko·en 88) | 분열문 → "선택지의 폭이 달라졌습니다" | 의미 같음 |
| 2.3 (ko·en 118–119) | `—` → `:` | 구두점만 |
| 3.4 (ko·en 313) | "런타임 폐기는 실무에서 가장 자주 부딪히는 주제…" 삭제 | 근거 없는 빈도 서술 삭제. 사실 손실 없음 |
| 3.6 (ko·en 335) | 따옴표 인용 부정 구조 → 일반 서술 | 전제(내장됨)·결론(현재 권장과 반대) 유지. R6 해소. ko는 "코드와"가 빠졌고 en은 "with your code"를 남겼지만 의미 차이 없음 |
| 4.4 ESM (ko·en 416) | `—` → `:` | 구두점만 |
| 4.6 (ko·en 537) | 대구 정리 | 의미 같음 |
| 4.8 (en 629) | `make sure that event source points to` → `point it at` | 의미 같음 |
| 4.9 (ko·en 633) | "핵심은" → "특징은" | 의미 같음 |
| 5.2 (ko·en 688) | "흔한 오해와 달리" 삭제, en `still` → `also` | 같은 계정에서도 권한이 필요하다는 사실 유지. 10.1 표에 교재 대조 남아 있음 |
| 5.5 (ko·en 786) | "중요한 제약:" → "제약:" | 의미 같음 |
| 6.12 (en 1224) | `to ensure values don't change` → `to prevent values from changing` | 문서 원문 "This ensures that the values don't change between when you read the configuration and when you update it"와 같은 뜻이고 ko("바뀌는 것을 막을 수 있습니다")와도 맞음 |
| 6.14 (en 1275) | `be sure you know` → `confirm` | 의미 같음 |
| 7.2 (ko·en 1493) | "핵심은 …는 점입니다" 제거 | 굵게 범위 유지 |
| 7.6 (ko·en 1631) | "놓치기 쉬운 중요한 사실:", en "In other words," 삭제 | 200 OK·헤더·400/500 사실 유지 |
| 7.x (en 1430) | `if needed — a canary deployment` → `if needed. This is a canary deployment` | 의미 같음 |
| 10장 도입 (ko·en 1837) | `delta` → "강의 당시와 현재의 차이" | 표기 설명과 같은 표현. 비교 범위 그대로 |
| 10.1 (en 1844) | `maximum —` → `maximum, which is` | 권고 A1 참고 |
| 10.4 "왜 더했는가" 열 | `~기 때문입니다` → `~입니다/~합니다` 14행 | 이유 내용 유지. 참고 N2 |
| 10.5 (ko·en 1918) | "정직하게 남겨 둡니다" → "아래 항목은 문서로 확인하지 못했습니다" | 의미 같음 |
| en 전반 | 줄임말 39곳 풀기, 본문 em dash 20곳 | 코드·출처 줄·인용(10.1·10.3 교재 원문)의 줄임말은 남김. 확인함 |

### 교재 대조 문구·시점어

- 10장 밖 본문에 "교재는", "교재에는", "슬라이드 N", "강사 노트", "책에는", "흔한 오해"가 없습니다(ko). en도 `courseware`·`slide N`·`instructor note`·`common belief`가 목차·Notation 링크·10장 밖에는 없습니다.
- 날짜 없는 "최근·최신·새로운": ko 178("새로운 메시지"), 323("최신 기본 이미지"), 555("새로운 호출 요청"), 908("최신성"), 1170(boto3 인용), 1573("최신 버전" = `$LATEST`)은 모두 시점어가 아닌 일반 명사·문서 인용입니다. 윤문으로 새로 생긴 것은 없습니다.

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | P5 (윤문으로 모호해짐) | `en/M09-Compute_Summary.md:1844` | "so the Python figure matches the default and the Java and .NET figure matches the maximum, which is an **internal inconsistency**" | `5ba883e` diff (`maximum —` → `maximum, which is`). ko 1844 "…옮긴 것과 일치하는 **내부 불일치**입니다" | `which`가 바로 앞 `the maximum`에 걸려 "최댓값이 내부 불일치"로 읽힙니다. "…matches the maximum, so the two figures are an **internal inconsistency**." 또는 "…matches the maximum. The two figures are an **internal inconsistency**." |
| 참고 | P5 | `M09-Compute_Summary.md:688`, `en/…:688` | "호출 주체에게는 계정 관계와 무관하게 함수를 호출할 권한이 있어야 합니다. 같은 계정의 IAM 사용자·역할도 함수를 호출하려면 권한이 필요합니다." | `0ffcb4c` diff | 대조 구절을 걷어내 두 문장이 같은 사실을 연달아 말합니다. 원하면 "계정 관계와 무관하게, 같은 계정의 IAM 사용자·역할도 함수를 호출하려면 권한이 필요합니다." 한 문장으로. 그대로 둬도 됩니다 |
| 참고 | P2 (문체) | `M09-Compute_Summary.md:1890`, `en/…:1890` | "초기화가 무거운 함수의 시간 초과 원인을 실습에서 직접 만납니다" / "You meet the cause of timeouts … directly in the lab" | `0ffcb4c` diff | 종결을 바꾸면서 주어 없는 서술이 됐습니다. "실습에서 초기화가 무거운 함수의 시간 초과를 직접 겪습니다" 정도 |
| 참고 | P2 | `M09-Compute_Summary.md:444–445, 706, 1628, 1694–1696, 1798` | "- 동기식 — 함수를 직접 호출하면…" 등 | en 같은 줄은 `:`로 바뀜 | ko 본문 목록·라벨의 `—`가 남아 en과 구두점이 다릅니다. 2.3(118–119)만 ko도 `:`로 바꿨습니다. 사실 영향 없음. 윤문 일관성을 원하면 ko도 `:`로 |
| 참고 | P2 | `M09-Compute_Summary.md` 전체 | humanize-korean 점수 `risk_band=medium risk_score=4 route_hint=heavy` | `protect_markup.py mask` → `prepare_monolith_input.py`(마스크 후 78,430자). 윤문 전 `b355be4`도 같은 4/medium/heavy | builder 보고서의 "위험도 low"와 다릅니다. 주된 원인은 `ending_comma_rate` z=3.13과 `lexical_diversity` z=−5.65이고, 후자는 문서 길이 효과일 가능성이 큽니다. 윤문 전후 점수가 같으므로 이번 윤문이 악화시킨 것은 아닙니다 |
| 참고 | P2 | `en/M09-Compute_Summary.md:1178` | "The essential properties of layers." | ko 1178 "레이어의 핵심 성질입니다." (윤문 대상 밖, 기존 문장) | `essential`이 빈 형용사에 가깝습니다. "Layer properties:" 정도. 윤문 단계에서 남긴 것이라 고치지 않아도 됩니다 |
| 참고 | P2 | `en/M09-Compute_Summary.md:701` | "To summarize:" | ko 701 "정리하면 이렇습니다." | 표를 여는 라벨이라 요약 반복 패턴은 아닙니다. 유지 가능 |
| 참고 | P2 | `en/M09-Compute_Summary.md:1837` vs `:25` | "gap between the class and current documentation" / Notation "gap between then and now" | ko 두 곳 모두 "강의 당시와 현재의 차이" | en이 같은 개념을 두 표현으로 씁니다. 맞추려면 1837을 "the largest gap between then and now in this course"로 |

코드 표기: 이 검증은 윤문 지침(`.agents/tasks/polish-verify-brief.md`) 항목 번호를 씁니다. P1 사실 변경, P2 문체 잔존, P3 헤딩·앵커·구조, P4 교재 대조 문구·시점어, P5 윤문으로 어색하거나 모호해진 문장. P1·P3·P4 발견은 없습니다.

## 5. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: 없음.
