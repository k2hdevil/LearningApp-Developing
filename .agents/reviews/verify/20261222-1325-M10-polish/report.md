# M10 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M10-Gateway_Summary.md`, `webapp/public/content/en/M10-Gateway_Summary.md` |
| 범위 | 바뀐 절만 (윤문 검증, `.agents/tasks/polish-verify-brief.md`) |
| 비교 | `git diff b355be4 46ab7c4 -- <두 M10 파일>` (ko 7줄, en 23줄). `b355be4..46ab7c4` 사이 M10 파일 커밋은 `f6afe61`(ko)·`46ab7c4`(en) 두 개뿐이고, `46ab7c4` 뒤 HEAD(`bc49980`)까지 M10 파일 변경은 없음 |
| 기준 커밋 | `46ab7c4` (검증 시점 HEAD `bc49980`) |
| builder 보고서 | `.agents/tasks/builder/20261222-1520-M10-polish.md` (보고서의 "기준 커밋 0213837" 표기는 프롬프트의 `b355be4`와 다르지만 두 기준 모두 M10 파일 변경 커밋이 같아 diff 결과가 같음) |
| 다시 읽은 출처 | 5건 (tier1, `@aws-docs` MCP): http-api-vs-rest, apigateway-control-access-aws-waf, rest-api-data-transformations, how-to-test-method, how-to-mock-integration |

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 5)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M10-Gateway_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0, 링크 검사 포함) |
| `python3 pipeline/check_parity.py M10-Gateway_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사: 불일치 0건 |
| humanize-korean 점수 (윤문 뒤 ko) | `risk_band` low, `risk_score` 1, `route_hint` heavy (사유: 53,816자 초장문, 지배 패턴 아님), `lexical_tell_count` 1 |

## 4. 사실 보존 대조

바뀐 줄을 하나씩 대조했습니다. 숫자, 서비스·API 이름, 날짜, 한정어, 표 행·열, 코드, URL, 출처 줄, 🆕🔄, 헤딩·앵커는 바뀌지 않았습니다. 그림 링크와 alt(`/diagrams/m10-apigw-request-response.ko.png`, `.en.png`, 230행)는 diff에 없고 게이트 12번을 통과했습니다.

| 줄 | 변경 | 출처 대조 |
|---|---|---|
| 98 (ko·en) | 비용 서술 "비용이 더 낮다는 서술은 문서와 일치" → "HTTP API가 더 저렴하다는 점은 문서에 있습니다", 대기 시간 미확인 서술의 따옴표 인용 제거 | http-api-vs-rest: "HTTP APIs are designed with minimal features so that they can be offered at a lower price". 대기 시간은 비교 항목에 없음. 9.5 참조 유지 |
| 134 (ko·en) | 수사적 도입 제거, REST 선택 이유를 한 문장으로 | 같은 문서 표: Request validation, Caching, Canary release deployments, API keys/usage plans, Request body transformation이 REST 전용. 범위("대부분") 유지 |
| 214 (ko·en) | "중요한 우선순위:" → "평가 순서:" | WAF 문서: "AWS WAF rules are evaluated before other access control features…". 내용 불변 |
| 390 (en) | robust → reliable | 한국어 "견고한"과 같은 뜻. 사실 불변 |
| 461 (ko·en) | "널리 알려져 있고" 삭제, "권장 순서는 다릅니다" → "권장 순서에서는 매핑 템플릿이 마지막입니다" | rest-api-data-transformations: proxy integration 권장 Note, "We recommend that you use parameter mapping … when possible", 그 밖의 경우 mapping template. 같은 절 표(1 프록시, 2 파라미터 매핑, 3 매핑 템플릿)와 일치. 범위가 좁아지거나 넓어지지 않음 |
| 747 (ko·en) | 동어 반복 제거 | 사실 불변 |
| 832 (ko·en) | 따옴표 인용 부정 구조 → "현재 문서의 절차에는 … TEST를 선택하는 단계가 없습니다" | how-to-test-method 절차: Resources 창 → 메서드 → Test 탭 → Test. Client 상자 단계 없음. 본문 절차 6단계와 일치 |
| 878 (en) | "make sure appropriate passthrough behaviors are set" → "you must set the passthrough behavior appropriately" | how-to-mock-integration: "Make sure appropriate passthrough behaviors are set." ko "적절히 설정해야 합니다"의 당위와 맞음 |
| 1399 (ko·en) | "정직하게 남겨 둡니다" → "아래는 문서로 확인하지 못한 항목입니다" | 사실 불변 |
| en 45, 671·681·691·693, 1062, 1277, 1318, 1363, 1376, 1411 | 본문 em dash → 콜론·쉼표·괄호·세미콜론 | 문장 의미 불변. 1318 "either success or failure"는 ko "성공·실패 상태"와 같음 |
| en 942, 1174, 1407 | 줄임말 풀기 | 불변 |

교재 대조 문구: 9장·표기 설명·목차 밖 본문에 "교재는/슬라이드/강사 노트/책에는"이 없습니다. 교재 문장을 따옴표로 인용해 부정하는 구조는 98·832행에서 제거됐고 본문에 더 남아 있지 않습니다(712행 "Swagger"라는 이름은 기능 이름 소개로, 부정 구조가 아님). 날짜 없는 "최근·최신·새로운"(en recent/latest/new 시점어)은 본문에 없습니다(en 800행 `latestswagger2.json`은 코드 블록 안 파일 이름).

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | 문체(no-ai-slop 줄임말) | `en/M10-Gateway_Summary.md:1175` | `**Don't rely on them to control costs**` | no-ai-slop "이 프로젝트에서 달라지는 점" 3번(줄임말 없음). 바로 위 1174행 `Don't use API keys`는 이번 윤문에서 `Do not use`로 고쳤는데 같은 표의 다음 행이 남음 | `**Do not rely on them to control costs**` |
| 참고 | 문체(ko 어색) | `M10-Gateway_Summary.md:461` | `매핑 템플릿은 지금도 그대로 동작합니다. 다만 …` | "널리 알려져 있고"를 지우면서 "지금도"가 무엇과 대비되는지 앞 문맥이 사라짐. 사실은 맞음 | 그대로 두어도 됨. 바꾼다면 "매핑 템플릿은 그대로 쓸 수 있습니다. 다만 …" 정도. en "exactly as described"도 같은 맥락 |
| 참고 | 문체(ko 어색) | `M10-Gateway_Summary.md:98` | `HTTP API가 더 저렴하다는 점은 문서에 있습니다` | "점은 문서에 있습니다"가 다소 딱딱함 | "…저렴하다는 점은 문서에 나옵니다" 정도. 고치지 않아도 됨 |
| 참고 | 문체(no-ai-slop 금지어) | `en/M10-Gateway_Summary.md:317`, `:465` | `streamlined integration setup`, `has a streamlined setup` | 금지어 streamline 계열이지만 AWS 문서 원문 표현("A proxy integration has a streamlined integration setup", rest-api-data-transformations)을 옮긴 것 | 문서 표현이므로 유지 가능 |
| 참고 | 문체(no-ai-slop 부사) | `en/M10-Gateway_Summary.md:1365` 등 9.4 표 | `this is essential to actually use proxy integration` | builder가 ko "실제로"에 대응한다며 유지 | 유지 가능 |
| 참고 | 문체(em dash) | `en/M10-Gateway_Summary.md:1338~1341` | `| — ([Section 9.5](…)) |` | 9.1 표 출처 칸의 빈 칸 표시. ko에도 같은 표시가 있는 표 형식 | 형식이라 유지 가능 |

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음 (다시 읽은 5개 출처 모두 MCP로 읽음)
- 판단 보류: 없음
