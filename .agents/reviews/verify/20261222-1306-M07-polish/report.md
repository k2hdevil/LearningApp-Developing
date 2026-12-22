# M07 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M07-Database1_Summary.md`(ko), `webapp/public/content/en/M07-Database1_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증). `git diff b355be4 a64c494 -- <두 M07 파일>` |
| 비교 커밋 | 윤문 직전 `b355be4`, 한국어 윤문 `b3b07cd`, 영어 윤문 `a64c494` |
| 기준 커밋(`git log -1 --format=%h`) | `e94b1e6` (a64c494 이후 M07 파일 변경 없음) |
| 다시 읽은 출처 수 | 0. 윤문 diff에 URL·출처 줄·수치·API 이름 변경이 없어 외부 출처를 다시 읽을 대상이 없었습니다 |
| builder 보고서 | `.agents/tasks/builder/20261222-1320-M07-polish.md` (보고서의 기준 커밋 `bbf3f7f`는 b355be4 이전 커밋이며, b355be4..a64c494 사이 M07 파일 커밋은 b3b07cd, a64c494 두 개뿐임을 확인) |

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 4)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M07-Database1_Summary` | ko·en 통과. 경고는 지원 종료 항목 'AWS SDK for Java 1.x' 등장 알림(로케일별 5건)뿐이며 윤문 전과 같음 |
| `python3 pipeline/check_parity.py M07-Database1_Summary` | 일치(불일치 0) |
| 헤딩 변경 | diff에 헤딩 줄 변경 없음. 목차·앵커 영향 없음 |
| 그림 | `![…](/diagrams/m07-sdk-request-flow.ko.png)`, `…en.png` 781행 그대로. diff에 그림 줄 변경 없음, alt 유지, PNG 파일 두 개 존재 |
| humanize-korean 점수(현재 ko) | `protect_markup.py mask` 657개 보호, 38,225자. `risk_band=low`, `risk_score=1`, `route_hint=heavy`(15,000자 초과로 인한 경로 힌트) |

## 4. 사실 보존 대조

diff의 바뀐 줄은 ko 8줄, en 10줄로 builder 보고서 표와 같습니다. 줄마다 대조한 결과는 다음과 같습니다.

| 위치 | 변경 | 판정 |
|---|---|---|
| ko·en 57행(1장) | "실행 가능한 솔루션을 제공합니다" → "저장할 수 있습니다" / "provides a viable solution for storing" → "can store" | 주장 범위 같음 |
| ko·en 157행(2.3) | "동적 스키마의 실제 모습" → "이런 구조를 동적 스키마라고 합니다" | 사실(`Favorite` 속성이 필요한 항목에만 존재)은 앞 문장에 그대로. 참고 N1 |
| ko 447행(3.8), ko 9.4 표 | "튀는" → "치솟는" | 의미 같음. 표 행·열 유지 |
| ko·en 771행(4.6) | "이해가 굳어집니다" → "이해에 도움이 됩니다", en em dash → 괄호 | 사실 없음 |
| en 934행(6.4) | em dash → 괄호. 세 계층 이름 그대로 | 유지 |
| ko·en 1010행(7.x) | 중요도 서술 제거, 표 도입문으로 | 사실 없음. 참고 N2 |
| en 42행, en 1170행 표 | em dash → 콜론. `HTTP/1.1 200 OK` 인라인 코드 그대로 | 유지. 참고 N3 |
| ko·en 1199행(8.4) | "함정" → "주의할 점" / "traps" → "points to watch for" | 두 가지 항목 수 유지 |
| en 1313행(9.3) | "is exactly what corresponds to the higher level" → "is the higher-level interface" | ko "상위 수준에 해당하는 것이 바로 이 리소스 인터페이스"와 같은 뜻 |
| ko·en 1336행(9.5) | "정직하게 남겨 둡니다" → "아래는 확인하지 못한 항목입니다" / "Recorded honestly." → "These items could not be confirmed." | 사실 없음. 참고 N2 |

수치, 서비스·API 이름, 날짜, 부정·긍정, 한정어, 코드, URL, 출처 줄, 🆕/🔄, 표 행·열, 그림 링크·alt 중 바뀐 것은 없습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | 문체(정의형 전환) | ko·en M07:157 | "이런 구조를 \"동적 스키마\"라고 합니다." / "This structure is called a \"dynamic schema.\"" | git diff b355be4 a64c494 | "동적 스키마"를 명명하는 문장이 되었습니다. 문서에서 이 용어가 쓰이는 곳은 이 줄뿐이라 정의로 읽혀도 문제는 없습니다. 원래의 "실제 예" 뉘앙스를 살리려면 "\"동적 스키마\"는 이런 구조를 말합니다" 정도도 가능합니다. 고치지 않아도 됩니다 |
| 참고 | 문체(헤딩 되풀이 도입문) | ko·en M07:1010, 1336 | "클라이언트 수명 관리에서 알아 둘 점은 다음과 같습니다." / "Here is what to know about client lifecycle management." / "아래는 확인하지 못한 항목입니다." | 바로 위 헤딩 `#### 클라이언트 수명 관리 🆕`, `### 9.5 검증하지 못한 항목` | 도입문이 헤딩을 되풀이합니다(no-ai-slop의 군더더기 도입 경계선). 표 앞 도입문이라 그대로 두어도 됩니다 |
| 참고 | ko·en 구두점 차이 | ko M07:42 / en M07:42 | ko "**데이터베이스 시작하기** — AWS 데이터베이스…" / en "**Getting started with databases**: Compare…" | 두 파일 42행 | en만 em dash를 콜론으로 바꿔 구두점이 다릅니다. 사실·구조 차이가 아니고 `check_parity.py`도 일치입니다. 윤문 규칙(영어 본문 em dash 금지)에 따른 차이라 그대로 둡니다 |
| 참고 | 영어 본문 em dash 잔존 | en M07:131 | "This is what the table's \"Querying — focuses on collection of documents\" row means in practice." | en 114행 표 행 `| Querying | Uses SQL | Focuses on collection of documents |` | 윤문으로 생긴 것이 아니고 표 행을 인용한 라벨이라 builder가 의도적으로 남겼습니다. 다음 윤문 때 `the "Querying" row ("Focuses on collection of documents")`처럼 em dash 없이 쓰는 방법도 있습니다 |

### 점검했으나 발견 없음

- 본문(9장·표기 설명·목차 밖)의 교재 대조 문구("교재는", "슬라이드 N", "강사 노트", "책에는", "흔한 오해" 구조): ko·en 모두 없음.
- 날짜 없는 "최근·최신·새로운": ko는 197행 "최근 **35일**"(PITR 복구 기간의 사실 서술)뿐. en의 `new`는 "new customers", "new table", "new code" 같은 일반 형용사이고 `latest`는 URL 경로에서만 나옴.
- 영어 금지어(no-ai-slop 목록): 바뀐 줄에 없음.
- 윤문으로 의미가 모호해진 문장: 없음.

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음
- 판단 보류: 없음
