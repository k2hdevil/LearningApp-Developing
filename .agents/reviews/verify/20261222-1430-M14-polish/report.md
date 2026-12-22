# M14 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M14-Observability_Summary.md`(ko), `webapp/public/content/en/M14-Observability_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증). `git diff b355be4 adfae84 -- 두 M14 파일`의 변경 전부 |
| 커밋 | 기준 `b355be4`(M14 파일은 builder 보고서의 `bf04d48`과 같음, diff 0), 한국어 윤문 `87c9ab5`, 영어 윤문 `adfae84`. 검증 시점 HEAD `6b21944`(adfae84 이후 M14 파일 변경 없음) |
| 변경 규모 | ko 31 삽입 / 31 삭제, en 38 삽입 / 39 삭제 |
| builder 보고서 | `.agents/tasks/builder/20261222-1428-M14-polish.md` |
| 다시 읽은 출처 | 1건. 윤문으로 새로 생긴 개수 표현("선택지는 세 가지입니다")을 [Working with Lambda Event Function logs](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-logs.html)에서 확인했습니다(MCP). 나머지 변경은 숫자·URL·이름이 바뀌지 않아 본문 안의 다른 절(9.1, 12.3, 13.1, 13.3)과 대조했습니다 |

## 2. 판정

**PASS** (차단 0, 권고 2, 참고 3)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M14-Observability_Summary` (링크 검사 포함) | ko·en 모두 통과. 경고는 지원 종료 항목 `AWS SDK for Java 1.x` 등장 알림 로케일별 5건으로, 윤문 전과 같습니다 |
| `python3 pipeline/check_parity.py M14-Observability_Summary` | 일치 (1개 모듈 · 불일치 0) |

## 4. 사실 보존 대조

diff의 모든 변경을 하나씩 봤습니다. 숫자, 서비스 이름, 날짜, 표 셀 수, 코드, URL, 출처 줄, 🆕🔄 표기, 헤딩, 그림 링크와 alt(`m14-three-pillars`, `m14-trace-structure`, ko·en 각 2개)는 바뀌지 않았습니다. 의미가 바뀔 수 있는 변경은 다음과 같이 확인했습니다.

| 위치 | 변경 | 확인 |
|---|---|---|
| 1.2 표 "현재 권장되는 계측 방법" (ko 59, en 59) | "유일한 경로로 배우기 쉽지만, 지금은 OpenTelemetry" → "X-Ray SDK 는 유지 관리 모드이고, 권장 경로는 OpenTelemetry" | 12.3·12.5·13.3의 "2026년 2월 25일부터 유지 관리 모드", 문서의 OpenTelemetry 마이그레이션 권장과 같습니다. 새 사실 없음 |
| 1.2 표 "대시보드", 4.3 도입 (ko 58·231, en 58·233) | 교재 문장 인용 부정 → "Application Insights가 자동으로 만들어 주기도 하지만, 그 자체로 독립적인 기능" | 9.1 표(ko 930)의 "자동 대시보드를 만들고"와 같은 내용이고 출처가 있습니다 |
| 2.1 도입 (ko 82, en 82) | "이 모듈에서 가장 강조되는 한 문장" → "모니터링과 관측가능성의 차이는 다음 한 문장으로 정리됩니다" | 뒤 인용문(문제의 존재 / 문제의 이유)과 맞습니다. 교재 대조 문구가 사라졌습니다 |
| 4.2 도입 (ko 211, en 214) | "로만 알기 쉽지만" → "에 그치지 않고" | 아래 표 6행(EC2·Auto Scaling·Lambda·SNS·Systems Manager·Amazon Q Developer)과 "start 는 유효 값이 아님"이 그대로입니다 |
| 6.2 도입 (ko 460, en 472) | "연속 기간 3개라고만 이해하기 쉽지만" → "연속 기간 3개보다 유연하게 동작" | M out of N 서술과 맞습니다. 문장은 어색해졌습니다(권고 A2) |
| 7.7 도입 (ko 840, en 873) | "직접 만들어야 하는 것으로 보기 쉽지만, 지금은 함수 설정으로" → "함수 설정으로 형식과 수준을 정할 수 있으므로 직접 만들지 않아도 됩니다" | 13.4 7.7 행과 같은 서술입니다. 문서의 "Log format: plain text and structured JSON" 설정과 맞습니다 |
| 7.7 로그 대상 (ko 849, en 882) | "선택지가 더 있습니다" → "선택지는 세 가지입니다" | 문서가 CloudWatch Logs(기본), Amazon S3, Firehose 세 가지를 듭니다. 아래 표 3행과도 맞습니다 |
| 10.3 (ko 1039, en 1078) | "이름만이 아니라 위치도" → "이름과 위치가 모두" | 같은 주장 범위입니다 |
| 10.5 첫 문장 (ko 1093, en 1133) | "문서의 서술은 명확합니다" → "X-Ray 문서에 따르면" | 절의 출처가 X-Ray 개발자 안내서 [Use a console]이므로 맞습니다. "날짜를 밝히지 않는다"는 서술도 그대로입니다 |
| 11.4 (ko 1263·1296·1300, en 1308·1346·1350) | "핵심입니다", "흔한 함정", "중요합니다" → "좌우합니다", "주의할 점", "두는 위치에 따라 동작이 다릅니다" | 상위 기반 샘플링 서술과 위치 표가 그대로입니다 |
| 11.6 첫 문장 (ko 1344, en 1397) | 도식 언급과 `code-start` 오타 괄호 삭제 → "세 단계로 설명되기도 합니다" | 오타 지적과 정정 내용이 13.1 표(ko 1791, en 1859)에 남아 있습니다. 2026-12-22 결정의 허용 문형입니다 |
| 7.5, 13.4 EMF 행 (ko 806·1845, en 837·1914) | "청구서가 폭발합니다" → "청구 금액이 크게 늘어납니다" | 어조만 바뀌었습니다 |
| 5.4 (ko 364, en 374) | "반드시 한 번 걸립니다" → "섞어 쓰기 쉬우니 주의하세요" | 아래 표(쉼표 구분 / 공백 구분)가 그대로입니다 |
| 12.5 (en 1607) | "They just do not receive new capabilities" → "They receive no new capabilities" | 같은 뜻입니다. ko 대응 문장은 바뀌지 않았습니다 |
| en 본문 em dash 8곳 | 굵은 라벨 뒤, 6.1 표, 13.3 표 상태 칸의 `—` → `:` | 상태 값(Discouraged, End of support)과 날짜가 그대로입니다. 남은 `—`는 출처 줄과 13.1 표의 교재 인용 칸(`Slide 16: … protocols — Apache log4net`)뿐입니다 |

교재 대조 문구 잔존: 13장·표기 설명·목차 밖 본문에 "교재는", "슬라이드 N", "강사 노트", "책에는", "~기 쉽지만" 대조 구문이 남아 있지 않습니다. ko 571의 "교정 전 명령에서 무엇이 틀렸는지는 13.1절에 있습니다"는 교재를 이름으로 부르지 않는 상호 참조이고 이번 윤문의 변경이 아닙니다.

날짜 없는 시점어: ko의 "최근 데이터"(6.2·6.3, 경보 평가 데이터 순서), "최신 버전"(4.2, Lambda 함수 버전)은 사실 서술이라 해당하지 않습니다. en도 같습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | R3 | en/M14-Observability_Summary.md:214-215 (ko 211-212) | "The list of alarm action targets goes beyond stopping and terminating EC2 instances, EC2 Auto Scaling, and Amazon SNS. The current list is broader, and **starting an EC2 instance is not on it.**" | 윤문으로 "goes beyond"를 넣으면서 뒤 문장 "The current list is broader"가 같은 말을 되풀이합니다. ko "그치지 않고 더 넓습니다"도 같은 중복이 조금 남습니다 | en: "Alarm actions can target more than stopping and terminating EC2 instances, EC2 Auto Scaling, and Amazon SNS. **Starting an EC2 instance is not on the list.**" ko: "경보 조치 대상은 EC2 인스턴스 중지·종료, EC2 Auto Scaling, Amazon SNS 외에도 더 있습니다. 한편 EC2 인스턴스를 **"시작"하는 작업은 목록에 없습니다.**" |
| 권고 | 윤문-5 | M14-Observability_Summary.md:460 / en:472-473 | ko "경보는 "**연속** 기간 3개"보다 유연하게 동작합니다. 이 동작을 모르면" / en "An alarm behaves more flexibly than "three **consecutive** periods", and missing this leads to…" | 경보를 따옴표 속 구절과 직접 비교해 무엇과 비교하는지 흐려졌습니다. en은 "missing this"가 가리키는 대상이 사라졌습니다(원문은 "this difference") | ko: "경보는 6.1절의 "**연속** 기간 3개" 조건보다 유연하게 평가합니다. 이 평가 방식을 모르면 경보를 잘못 설계합니다." en: "Alarms evaluate more flexibly than the "three **consecutive** periods" rule in Section 6.1, and missing this behavior leads to badly designed alarms." (링크를 넣으면 ko·en 양쪽에 같이 넣어야 parity가 맞습니다. 위 제안은 링크 없는 문장입니다) |
| 참고 | 문체 | en/M14-Observability_Summary.md:48 | "yet the core tools are CloudWatch and X-Ray." | ko 48은 "핵심 도구는 CloudWatch와 X-Ray 둘입니다"로 "둘"이 남아 있습니다. 뜻은 같고 `check_parity.py` 범위 밖의 문장 수준 차이입니다 | 맞추려면 ko에서 "둘"을 빼거나 그대로 둡니다. 고치지 않아도 됩니다 |
| 참고 | 문체 | M14-Observability_Summary.md:1344 / en:1397 | "세 단계로 설명되기도 합니다. 문서는 단계를 다음과 같이 구분합니다." | 오타·정정 설명이 13.1로만 남아 본문에서 바로 찾기 어렵습니다. 사실 누락은 아닙니다 | 원하면 문장 끝에 13.1절 상호 참조를 ko·en 양쪽에 같이 둡니다 |
| 참고 | 문체 | M14-Observability_Summary.md(전체) | — | `protect_markup.py mask` → `prepare_monolith_input.py`: `risk_band=low`, `risk_score=3`, `route_hint=heavy`(길이 때문). 결론 접속 "따라서" 1건, 대구(antithesis) 4건. en은 본문 em dash 0, 금지어·군더더기 도입 잔존을 찾지 못했습니다 | 조치 불필요 |

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: builder가 올린 "월 클럭 창" 용어 교체 여부(6.4·13.4). 첫 등장에 "(wall clock window)" 병기만 했고 사실 변경은 없습니다. "월"이 달(月)로 읽힐 수 있다는 builder 지적에 동의하지만 용어 교체는 사용자 결정 사항이라 등급을 매기지 않았습니다.

## 7. 기타

- 문체 점수 계산 중 `_workspace/2026-12-22-001-m14v/`(gitignore 대상)가 생겼습니다. verifier 권한으로 지울 수 없어 남겨 두었습니다.
