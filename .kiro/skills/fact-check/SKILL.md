---
name: fact-check
description: >-
  Developing on AWS 정리 자료(webapp/public/content/MNN-*.md)의 기술적 주장(서비스 이름, 한도,
  수치, API 이름, 기본값, 지원 종료 일정, 런타임·SDK 버전, 권장 사항)을 AWS 공식 문서로 검증하고
  pipeline/facts/citations/MNN.json 과 deprecations/MNN.yaml 에 기록한다. 세 모드가 있다.
  신규(새 모듈·새 절의 근거 만들기), 재검증(기존 근거 전체를 다시 조회하고 교재 이후 바뀐 점과
  새 기능 찾기), 감사(본문 문장이 인용한 문서와 맞는지 대조하는 거짓 탐지, 파일은 쓰지 않음).
  "사실 확인", "팩트 체크", "재검증", "최신화", "근거 다시 확인", "거짓말 탐지", "인용 대조"
  요청에 쓴다. content-builder 는 신규·재검증, content-verifier 는 감사 모드로 쓴다.
---

# 사실 검증 (fact-check)

규칙의 정본은 `content-rules` steering 2장(사실 확인 규칙)과 `pipeline/facts/source-domains.yaml`이다. 이 스킬은 그 규칙을 지키며 일하는 순서만 정한다. 규칙과 이 문서가 다르면 steering을 따른다.

## 철칙

1. **기억으로 판정하지 않는다.** 이번 작업에서 실제로 조회한 페이지만 근거다. 조회하지 못하면 `not_found`로 기록하고 본문에서 단정하지 않는다.
2. **근거는 허용 목록 안에서만 찾는다.** tier1(`docs.aws.amazon.com`)을 먼저 찾고, 없을 때만 tier2를 쓴다. `path_prefix`가 있는 항목(예: `github.com/awslabs/aidlc-workflows`)은 그 경로 아래만 근거가 된다. 커뮤니티 글(`repost.aws`, Stack Overflow, 개인 블로그)은 쓰지 않는다.
3. **시점 의존 서술은 오늘 날짜로 다시 판단한다.** 지난 날짜를 미래형("~에 종료될 예정")으로 두지 않는다. "최신", "새로운", "최근"은 날짜 없이 쓰지 않는다.
4. **"도입 시점" 주장은 그 시점의 발표나 릴리스 노트로 확인한다.** 현재 문서에 기능이 있다는 것만으로 "2025년에 추가"라고 쓰지 않는다.
5. **"AWS 권장" 주장은 원문에 권장 표현(recommend, best practice, we suggest, should)이 있어야 한다.** 그 구절을 30단어 이내로 `claim`에 요약한다.

## 도구

| 대상 | 1순위 도구 | `fetched_with` |
|---|---|---|
| `docs.aws.amazon.com` | AWS Documentation MCP: `search_documentation` → `read_sections` 또는 `read_documentation`. 큰 표는 `search_table` | `mcp` |
| tier2 (`aws.amazon.com` 블로그·What's New·요금, `boto3.amazonaws.com` 등) | `web_fetch` | `web_fetch` |
| `github.com/awslabs/aidlc-workflows` | `web_fetch` (README, docs, releases). 조회한 릴리스 태그를 `section`에 적는다 | `web_fetch` |
| URL 생존만 주장할 때 | `python3 pipeline/validate.py` 의 링크 검사 | `link_check` |

새 서비스 기능을 찾을 때는 서비스 문서의 "Document history" 페이지와 What's New 공지를 함께 본다. Document history는 tier1이라 MCP로 읽을 수 있다.

## 근거 기록 형식

`pipeline/facts/citations/MNN.json`의 `citations[]` 항목이다. 필수 필드는 `content-rules` 2-2에 있다(`id`, `claim`, `url`, `fetched_with`, `section`, 해당하면 `corrects_courseware`). 재검증한 항목에는 다음을 더한다.

| 필드 | 값 | 언제 |
|---|---|---|
| `rechecked_on` | `YYYY-MM-DD` | 재검증으로 다시 읽은 날 |
| `verdict` | `confirmed` / `partial` / `refuted` / `not_found` / `time_sensitive` | 재검증 결과 |
| `recheck_note` | 한두 문장 | `partial`·`refuted`·`not_found`면 **필수**. 무엇이 달라졌고 본문을 어떻게 고쳤는지 |

판정 라벨의 뜻은 `content-rules` 2-3에 있다. 게이트가 값과 필수 여부를 검사한다.

페이지 주소가 바뀌었으면 `url`을 새 주소로 바꾸고 `recheck_note`에 옛 주소를 남긴다. 본문 출처 줄의 URL도 ko·en 두 로케일에서 같이 바꾼다(`check_parity.py`가 두 로케일의 URL 집합을 비교한다).

교재와 다른 점이 새로 생기면 `pipeline/facts/deprecations/MNN.yaml`에 항목을 더한다. `state`는 `ended` / `discouraged` / `changed` / `incorrect` 중 하나다. 값에 `: `가 들어가면 `python3 pipeline/fix_yaml_quotes.py`로 인용부호를 씌운다. 한 모듈의 YAML 오류가 전체 게이트를 죽이므로 저장할 때마다 `python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" <파일>`로 확인한다.

## 모드 1: 신규

새 모듈(M17 등)이나 새 절을 쓸 때다.

1. 쓸 내용에서 검증 가능한 주장을 뽑는다. 한 문장에 주장이 둘이면 둘로 나눈다.
2. 주장마다 도구 표대로 조회하고 `citations/MNN.json`에 기록한다.
3. 본문의 그 주장이 있는 H2 섹션에 출처 줄(`> — 출처: [제목](url)`, 영어 `> — Source: [title](url)`)을 단다.
4. 조회하지 못한 주장은 본문에 쓰지 않고 `N.5 검증하지 못한 항목`에 적는다(덱이 없는 모듈은 `content-rules` 7-1을 따른다).

## 모드 2: 재검증

기존 근거 전체를 다시 확인하는 작업이다(2026-12-22 사용자 결정: 742건 전체). **모듈 하나가 한 단위**다.

1. **목록 만들기.** `citations/MNN.json`의 모든 항목, `deprecations/MNN.yaml`의 모든 항목, `unverified[]` 목록을 읽는다. `unverified[]`는 이번에 확인할 수 있으면 확인한다.
2. **다시 읽기.** 항목마다 같은 `url`을 같은 도구(`fetched_with`)로 다시 읽고 `claim`과 대조한다. `link_check` 항목도 내용 근거가 필요하면 읽는다.
3. **판정과 기록.** `verdict`, `rechecked_on`, 필요하면 `recheck_note`를 쓴다.
   - `partial`·`refuted`: 본문(ko·en)의 해당 문장을 고친다. 교재와 달라진 것이면 deprecations에 반영하고 `N. 교재 대비 변경 사항` 표를 갱신한다.
   - `time_sensitive`: `recheck_note`에 언제 다시 봐야 하는지 적는다(예: 런타임 지원 종료일).
   - `not_found`: 같은 사실을 담은 다른 공식 페이지를 찾는다. 끝내 없으면 본문에서 단정을 거두고 N.5로 옮긴다.
4. **지원 종료 점검.** `state: ended` 항목이 본문에 나오는 곳마다 `content-rules` 3-1대로 지원 종료 사실과 대체 수단이 적혀 있는지 확인하고, 없으면 적는다. 본문에서 지우지 않는다.
5. **교재 이후 생긴 것 찾기.** 모듈이 다루는 서비스마다 Document history와 What's New를 `verified_on`(2026-08-25) 이후로 훑는다. 과정 범위(그 모듈의 학습 목표) 안에 드는 것만 고른다. 고른 것은 모드 1로 근거를 만들고 본문 해당 절에 🆕로 넣고 `N.4`에 적는다. 범위 밖이면 넣지 않고 보고서에 "범위 밖으로 제외"로 남긴다.
6. **날짜 갱신.** 모듈 파일 상단 `verified_on`과 본문 `표기 설명`의 검증일을 바꾼다(ko·en 둘 다).
7. **게이트.** `python3 pipeline/validate.py MNN-*`, `python3 pipeline/check_consistency.py`. M16은 M01~M15 재검증이 모두 끝난 뒤 마지막에 다시 집계한다.
8. **보고.** 판정별 건수, `refuted`·`partial` 목록(전·후), 새로 넣은 🆕 목록, 범위 밖으로 제외한 목록, `not_found` 목록.

여러 모듈을 동시에 할 때는 모듈별 파일만 쓰므로 서로 덮어쓰지 않는다. `source-domains.yaml`은 공용이고 읽기 전용이다. 새 도메인이 필요하면 작업을 멈추고 등재 여부를 사용자에게 묻는다.

## 모드 3: 감사 (거짓 탐지)

content-verifier가 쓴다. **파일을 고치지 않는다.** 결과는 보고서로만 낸다.

1. 대상 파일(ko·en)의 H2 섹션마다 검증 가능한 문장을 뽑는다.
2. 각 문장을 다음 기준으로 판정한다.

| 코드 | 찾는 것 | 확인 방법 |
|---|---|---|
| L1 | 인용과 본문 불일치 | 섹션의 출처 URL을 다시 읽고 본문 문장(수치, 조건, 범위, 기본값)과 대조한다 |
| L2 | 근거 없는 단정 | 검증 가능한 사실인데 섹션에 출처 줄이 없고 citations에도 대응 항목이 없다 |
| L3 | 과장·일반화 | "항상", "모든", "반드시", "AWS 권장", "가장" 같은 표현이 원문보다 넓다 |
| L4 | 지원 종료 미표시 | `ended` 항목을 현재 기능처럼 설명하거나, 예제 코드가 지원 종료 SDK·런타임을 쓰는데 그 앞에 표시가 없다 |
| L5 | 시점 오류 | 지난 날짜를 미래형으로 쓰거나, 날짜 없이 "최신"이라고 쓴다 |
| L6 | ko·en 사실 불일치 | 같은 절의 숫자, 날짜, 서비스 이름, 부정·긍정이 두 로케일에서 다르다 |
| L7 | 근거 기록 불일치 | citations의 `claim`과 본문 서술이 다르다(본문이 바뀌었는데 기록이 그대로) |

3. 표본 추출을 하지 않는다. 대상 파일의 출처 URL은 전부 다시 읽는다. 한 URL을 여러 섹션이 쓰면 한 번만 읽고 결과를 나눠 쓴다.
4. 심각도는 `content-verifier` 에이전트 문서의 기준(차단/권고/참고)을 따른다.
